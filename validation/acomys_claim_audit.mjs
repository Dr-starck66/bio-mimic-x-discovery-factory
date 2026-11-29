// BIO-MIMIC X: structured animal-level claim audit, not a general scientific verifier.
// Evidence: existing animal phenotype registry. No external dependencies.
export function auditAnimalAnalysis(data,claim){
 const findings=[];const add=(id,note)=>findings.push({id,severity:"CRITICAL",confidence:"HIGH",status:"OPEN",note});
 if(!data||!Array.isArray(data.animal_measures)||!data.animal_measures.length||!claim||typeof claim!=="object"){add("INPUT_INVALID","Missing evidence or structured claim");return findings}
 const rows=data.animal_measures,ids=new Set(rows.map(r=>r.animal_id));
 if(ids.size!==rows.length||rows.some(r=>typeof r.animal_id!=="string"||!r.animal_id.trim()||!Number.isInteger(r.day_post_injury)||!Number.isInteger(r.whisker_pairs)||r.whisker_pairs<1||!Number.isFinite(r.regen_axons)||r.regen_axons<0||!Number.isFinite(r.uninjured_axons)||r.uninjured_axons<=0)){add("INVALID_ANIMAL_RECORD","Invalid or duplicate animal record");return findings}
 if(claim.unit!=="animal")add("UNIT_MISMATCH","Independent biological unit is the animal");
 const strata=new Map();for(const r of rows)strata.set(r.day_post_injury,(strata.get(r.day_post_injury)||0)+1);
 if(!Number.isInteger(claim.n)||claim.n!==ids.size)add("N_MISMATCH","Claimed independent N differs from distinct animals");
 if(!["descriptive","timepoint_inference","paired_rna_prediction"].includes(claim.analysis))add("ANALYSIS_UNKNOWN","Unsupported analysis");
 if(claim.analysis==="timepoint_inference"&&([...strata.values()].length<2||[...strata.values()].some(n=>n<2)))add("INSUFFICIENT_GROUP_REPLICATION","At least one timepoint lacks two independent animals; minimum is not evidence of adequate power");
 if(claim.analysis==="paired_rna_prediction"&&(!Number.isInteger(data.molecular_to_regeneration_matched_animals)||data.molecular_to_regeneration_matched_animals<2))add("UNLINKED_COHORTS","No adequate matched animal-level molecular/phenotype data");
 if(claim.analysis==="descriptive"&&claim.stratified!==true)add("MIXED_TIMEPOINTS","Descriptive results must be separated by timepoint");
 if(claim.clinicalEfficacy!==false)add("CLINICAL_OVERCLAIM","Animal morphology does not establish clinical efficacy");
 return findings;
}
