import copy
import unittest

from factory.external_validation_gate import build_report, validate_entry


class ExternalValidationGateTests(unittest.TestCase):
    def test_empty_registry_is_unverified(self):
        r = build_report({"validations": []})
        self.assertEqual(r["status"], "UNVERIFIED")
        self.assertEqual(r["accepted_supporting_validations"], 0)

    def test_positive_review_requires_immutable_source(self):
        e = {
            "validator_name": "External Scientist",
            "validator_affiliation": "Independent Lab",
            "received_at": "2026-10-05T00:00:00Z",
            "verdict": "SUPPORTS_FURTHER_TESTING",
            "rationale": "Worth testing.",
            "evidence_source": "email",
            "self_reported": True,
        }
        self.assertEqual(validate_entry(e)["status"], "UNVERIFIED")

    def test_local_positive_review_never_passes_gate(self):
        e = {
            "validator_name": "External Scientist",
            "validator_affiliation": "Independent Lab",
            "received_at": "2026-10-05T00:00:00Z",
            "verdict": "SUPPORTS_FURTHER_TESTING",
            "rationale": "Worth testing.",
            "evidence_source": "email",
            "source_message_id": "gmail-message-id",
            "self_reported": True,
        }
        self.assertEqual(validate_entry(e)["status"], "UNVERIFIED")

    def test_invalid_verdict_is_rejected(self):
        e = {
            "validator_name": "External Scientist",
            "validator_affiliation": "Independent Lab",
            "received_at": "2026-10-05T00:00:00Z",
            "verdict": "AMAZING",
            "rationale": "Strong.",
            "evidence_source": "email",
            "source_message_id": "x",
            "self_reported": True,
        }
        self.assertEqual(validate_entry(e)["status"], "UNVERIFIED")

    def test_negative_review_is_not_suppressed(self):
        e = {
            "validator_name": "External Scientist",
            "validator_affiliation": "Independent Lab",
            "received_at": "2026-10-05T00:00:00Z",
            "verdict": "SCIENTIFICALLY_FLAWED",
            "rationale": "Confounded.",
            "evidence_source": "email",
            "source_message_id": "fixture-negative-id",
            "self_reported": True,
        }
        r = build_report({"validations": [e]})
        self.assertEqual(r["status"], "UNVERIFIED")
        self.assertEqual(r["rejected_validations"], 0)
        self.assertEqual(r["unverified_adverse_claims"], 1)
        self.assertEqual(r["validations"][0]["verdict"], "SCIENTIFICALLY_FLAWED")

    def test_fake_hash_and_verified_flag_do_not_authenticate(self):
        e = {"validator_name": "Fixture", "validator_affiliation": "Fixture lab",
             "received_at": "2026-11-29", "verdict": "SUPPORTS_FURTHER_TESTING",
             "rationale": "Fixture", "evidence_source": "PDF",
             "source_file_sha256": "a" * 64, "self_reported": True,
             "verified": True, "provider_verified": True}
        r = build_report({"validations": [e, e]})
        self.assertEqual(r["accepted_supporting_validations"], 0)
        self.assertEqual(r["status"], "UNVERIFIED")
        self.assertEqual(validate_entry(e)["reason"], "LOCAL_REVIEW_NOT_AUTHENTICATED")

    def test_malformed_records_are_unverified(self):
        self.assertEqual(build_report({"validations": [None, "bad"]})["status"], "UNVERIFIED")
        with self.assertRaises(ValueError):
            build_report({"validations": {}})


if __name__ == "__main__":
    unittest.main()
