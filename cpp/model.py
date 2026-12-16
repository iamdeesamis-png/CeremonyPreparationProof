"""Ceremony preparation model; all live facts default to unverified."""
from dataclasses import dataclass
SEATS = (
 ("root_custodian","Controls approved HSM custody and root ceremony."),
 ("ca_operator","Operates CA under approved certificate policy."),
 ("tsa_operator","Operates TSA and produces authenticated timestamp evidence."),
 ("auditor","Independently reviews all ceremony evidence; cannot produce it."),
 ("witness_a","Independent physical witness; no role overlap or self-witnessing."),
 ("witness_b","Second independent physical witness; independent from witness A."),
 ("monitor_operator_a","Operates monitor A in distinct infrastructure/control domain."),
 ("monitor_operator_b","Operates monitor B in distinct infrastructure/control domain."),
 ("owner","Approves scope, attends and records owner decisions; cannot self-certify ceremony evidence."),
)
FOUR_PERSON_CORE=("root_custodian","ca_operator","tsa_operator","auditor")
SEAT_CRITERIA={
 "root_custodian":["identity_verified_in_person","authority_verified","hsm_training_current","no_ca_tsa_auditor_or_witness_role"],
 "ca_operator":["identity_verified_in_person","authority_verified","ca_policy_training_current","not_root_custodian_or_auditor"],
 "tsa_operator":["identity_verified_in_person","authority_verified","tsa_policy_training_current","not_root_custodian_or_ca_operator"],
 "auditor":["identity_verified_in_person","audit_independence_confirmed","no_evidence_producer_role","conflict_reviewed"],
 "witness_a":["identity_verified_in_person","witness_independence_confirmed","no_producer_role","conflict_reviewed"],
 "witness_b":["identity_verified_in_person","witness_independence_confirmed","different_person_from_witness_a","different_control_relationship"],
 "monitor_operator_a":["identity_verified_in_person","monitor_authority_verified","infrastructure_domain_recorded","control_domain_recorded"],
 "monitor_operator_b":["identity_verified_in_person","monitor_authority_verified","different_operator_from_monitor_a","different_infrastructure_and_control_domain"],
 "owner":["identity_verified_in_person","owner_authority_verified","scope_approval_recorded"],
}
HARDWARE=(
 ("secure_facility","Approved secure facility and access controls"),
 ("hsm","Approved HSM, model/firmware and security boundary"),
 ("air_gapped_machine","Dedicated trusted air-gapped workstation"),
 ("tamper_evident_storage","Tamper-evident storage and seals"),
 ("dual_control_devices","Approved dual-control access devices"),
 ("trusted_boot_media","Verified clean boot media and toolchain"),
 ("time_source","Approved independent time source"),
 ("secure_evidence_storage","Restricted evidence storage and backup/recovery plan"),
)
CHANNEL_REQUIREMENTS=(
 {"channel_id":"channel_a","independence":"Separate administrator, credentials, infrastructure and control plane."},
 {"channel_id":"channel_b","independence":"Different administrator, credentials, infrastructure and control plane from Channel A."},
)
REPO32_GATE={"synthetic":"must be false","independent_review":"auditor independent review receipt",
 "source_provenance":"INDEPENDENTLY_VERIFIABLE","custody_record":"signed custody chain and HSM custody record",
 "fingerprint_crosscheck":"two separately administered publication channels agree",
 "verifications":"Repo32 independently verifies signatures, X.509 path, revocation and TSA evidence"}
READINESS={"L1_FOUNDATION":["trust-anchors","production-identity"],
 "L2_OWNER_AUTHORITY":["Muse checkpoint","David approval","AuthorityProof 3/3"],
 "L3_TECHNICAL_ASSURANCE":["independent-witnesses","authenticated-attestation","transparency-checkpoint","signer-binding","dependency-policy"]}
@dataclass(frozen=True)
class Task:
 id:str
 title:str
 owner:str
 depends_on:tuple
 exit_criteria:str
TASKS=(
 Task("P01","Approve ceremony scope and appoint owner","owner",(),"Signed scope decision; no execution authority implied."),
 Task("P02","Appoint four-person critical separation","owner",("P01",),"Custodian, CA, TSA and auditor distinct and verified."),
 Task("P03","Appoint two independent witnesses","owner",("P01",),"Both witness identities and independence verified."),
 Task("P04","Appoint two independent monitor operators","owner",("P01",),"Operators, infrastructure and control domains distinct."),
 Task("P05","Verify secure facility and hardware inventory","root_custodian",("P02",),"All mandatory facility/hardware items independently inspected."),
 Task("P06","Approve fingerprint publication channels","auditor",("P03","P04"),"Two independently administered channels validated."),
 Task("P07","Assemble evidence kit and forms","auditor",("P02","P03","P04"),"All schemas/forms and Repo32 mapping version-checked."),
 Task("P08","Complete conflict declarations and readiness reviews","owner",("P02","P03","P04"),"All conflicts declared and independently resolved."),
 Task("P09","Confirm rehearsal evidence and corrective actions","auditor",("P07","P08"),"Repo33 rehearsal pass evidence reviewed; open findings closed."),
 Task("P10","Schedule in-person ceremony appointment","owner",("P05","P06","P07","P08","P09"),"All go/no-go prerequisites PASS; facility and participants confirm."),
)
