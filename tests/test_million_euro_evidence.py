import unittest
from pathlib import Path

from factory.million_euro_evidence import (
    MEMORY_PATH,
    PROGRAMS_PATH,
    REGISTRY_PATH,
    build_package,
    classify_program,
    classify_diligence_program,
    write_outputs,
    clean_genes,
    load_json,
)


class MillionEuroEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.programs = load_json(PROGRAMS_PATH)
        cls.memory = load_json(MEMORY_PATH)
        cls.registry = load_json(REGISTRY_PATH)
        cls.package = build_package(cls.programs, cls.memory, cls.registry)

    def test_text_fragments_are_excluded(self):
        rows = {r["title"]: r for r in self.package["portfolio"]["cleaned_rows"]}
        for title in ("This review", "These findings", "This study", "This narrative"):
            if title in rows:
                self.assertFalse(rows[title]["eligible_for_investor_package"])
                self.assertIn("NON_SPECIES_TEXT_FRAGMENT", rows[title]["quality_flags"])

    def test_known_gene_noise_is_quarantined(self):
        clean, suspect = clean_genes(["VEGF", "NF-", "RT-PCR", "OCTA"])
        self.assertEqual(clean, ["VEGF"])
        self.assertEqual(set(suspect), {"NF-", "RT-PCR", "OCTA"})

    def test_unverified_non_species_programs_cannot_enter_package(self):
        row = classify_program({
            "id": "x",
            "title": "Interesting findings",
            "status": "ACTIVE",
            "committee_score": 99,
            "genes": ["VEGF"],
            "mechanisms": ["regeneration"],
            "sources": ["PMID:1", "PMID:2"],
            "taxon_verified": False,
        })
        self.assertFalse(row["eligible_for_investor_package"])
        self.assertIn("TAXON_NOT_VERIFIED", row["quality_flags"])

    def test_flagship_is_acomys(self):
        self.assertEqual(self.package["flagship"]["title"], "Acomys cahirinus")
        self.assertTrue(self.package["flagship"]["taxon_verified"])
        self.assertGreaterEqual(self.package["flagship"]["source_count"], 3)
        self.assertEqual(self.package["flagship"]["source_scope"], "DISTINCT_PUBLICATION_IDS_NOT_INDEPENDENT_REPLICATION")
        original = next(p for p in self.programs["programs"] if p["title"] == "Acomys cahirinus")
        self.assertEqual(self.package["flagship"]["platform_sources"], sorted(set(original["sources"])))
        self.assertEqual(self.package["flagship"]["suspect_genes"], [])

    def test_flagship_has_multi_study_external_registry(self):
        ev = self.package["flagship"]["registry"]["literature_evidence"]
        primary = [x for x in ev if x["role"] == "primary"]
        self.assertGreaterEqual(len(primary), 4)
        self.assertTrue(any(int(x["year"]) >= 2025 for x in ev))

    def test_valuation_is_not_falsely_passed(self):
        readiness = self.package["valuation_readiness"]
        self.assertEqual(readiness["status"], "PARTIAL")
        self.assertEqual(
            readiness["valuation_statement"],
            "TECHNOLOGY/COMPANY_VALUATION_CASE_NOT_CASH_EXIT_PROOF",
        )
        gates = {g["gate"]: g["status"] for g in readiness["gates"]}
        self.assertEqual(gates["independent_lab_validation_of_biomimic_output"], "UNVERIFIED")
        self.assertEqual(gates["formal_ip_novelty_freedom_to_operate"], "UNVERIFIED")
        self.assertEqual(gates["paying_customers_or_contracts"], "UNVERIFIED")

    def test_positive_expert_letter_cannot_qualify_as_lab_discovery_or_1m_sale(self):
        favorable_opinion = {
            "validations": [{
                "validator_name": "External Scientist",
                "validator_affiliation": "Independent Lab",
                "received_at": "2026-10-16T00:00:00Z",
                "verdict": "SUPPORTS_FURTHER_TESTING",
                "rationale": "Worth a prospective wet-lab study.",
                "evidence_source": "email",
                "source_message_id": "example-review-id",
                "self_reported": True,
            }]
        }
        # This object is a synthetic regression fixture, not a real paid customer.
        pilot_fixture = {
            "evidence": [{
                "counterparty": "Simulated Company",
                "evidence_type": "PAID_PILOT",
                "received_at": "2026-10-16",
                "evidence_source": "contract",
                "source_file_sha256": "a" * 64,
            }]
        }
        r = build_package(self.programs, self.memory, self.registry,
                          favorable_opinion, pilot_fixture)
        gates = {g["gate"]: g["status"] for g in r["valuation_readiness"]["gates"]}
        self.assertEqual(gates["independent_expert_opinion_not_experiment"], "UNVERIFIED")
        self.assertEqual(gates["independent_lab_validation_of_biomimic_output"], "UNVERIFIED")
        self.assertEqual(gates["original_biological_discovery"], "UNVERIFIED")
        self.assertEqual(gates["acquisition_offer_at_least_1000000_eur"], "UNVERIFIED")
        self.assertEqual(r["valuation_readiness"]["status"], "PARTIAL")

    def test_known_memory_contamination_is_exposed(self):
        h = self.package["memory_hygiene"]
        self.assertGreaterEqual(h["suspicious_subject_count"], 1)
        self.assertIn("Mechanisms and", h["suspicious_subjects"])

    def test_package_has_reproducible_fingerprint(self):
        self.assertEqual(len(self.package["sha256"]), 64)

    def test_curated_ids_deduplicated_and_never_rescue_unverified_taxon(self):
        p = {"title": "Fixture species", "sources": ["PMID:1"], "taxon_verified": True,
             "mechanisms": ["regeneration"]}
        evidence = {"candidates": {"Fixture species": {"literature_evidence": [
            {"id": "PMID:1", "role": "primary", "title": "one"},
            {"id": "PMID:2", "role": "primary", "title": "two"},
            {"id": "PMID:2", "role": "primary", "title": "two"},
            {"id": "PMID:3", "role": "review", "title": "review"},
            {"id": "not-an-id", "role": "primary", "title": "invalid"}]}}}
        row = classify_diligence_program(p, evidence)
        self.assertEqual(row["source_count"], 2)
        self.assertEqual(row["platform_source_count"], 1)
        self.assertFalse(row["platform_eligible_for_investor_package"])
        self.assertTrue(row["eligible_for_investor_package"])
        self.assertEqual(p["sources"], ["PMID:1"])
        self.assertFalse(classify_diligence_program({**p, "taxon_verified": False}, evidence)["eligible_for_investor_package"])

    def test_private_rows_never_exported(self):
        for pkg in ({"commercial_evidence": {"evidence": [{"private": True}]}},
                    {"external_validation": {"validations": [{"private": True}]}}):
            with self.assertRaisesRegex(ValueError, "PRIVATE_EVIDENCE_EXPORT_BLOCKED"):
                write_outputs(pkg)

    def test_curated_dossier_does_not_prove_product_or_replication(self):
        gates = {g["gate"]: g["status"] for g in self.package["valuation_readiness"]["gates"]}
        self.assertEqual(gates["working_product"], "UNVERIFIED")
        self.assertEqual(gates["reproducible_provenance"], "PARTIAL")
        self.assertEqual(gates["replicated_flagship_literature"], "PARTIAL")
        self.assertEqual(gates["recent_independent_support"], "PARTIAL")

    def test_report_fingerprint_reproducible(self):
        self.assertEqual(self.package["sha256"], build_package(self.programs, self.memory, self.registry)["sha256"])


if __name__ == "__main__":
    unittest.main()
