from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
REPO33=Path.home()/"work"/"TrustCeremonyRehearsalProof"
FILES=("ceremony-transcript-v1.schema.json","custody-record-v1.schema.json",
 "fingerprint-publication-v1.schema.json","production-ceremony-intake-v1.schema.json")
def build_kit():
 entries=[]
 for name in FILES:
  src=REPO33/"schemas"/name
  dst=ROOT/"schemas"/("repo33-"+name)
  if src.is_file():
   raw=src.read_bytes();dst.write_bytes(raw)
   entries.append({"artifact":name,"copied_as":dst.name,"source_repository":"TrustCeremonyRehearsalProof",
    "sha256":hashlib.sha256(raw).hexdigest(),"status":"COPIED_READ_ONLY_SOURCE"})
  else:entries.append({"artifact":name,"copied_as":None,"status":"MISSING_UPSTREAM_SCHEMA"})
 forms=("participant-appointment-form.json","conflict-of-interest-form.json","hardware-inspection-form.json",
 "fingerprint-channel-receipt-form.json","ceremony-scheduling-form.json","go-no-go-signoff-form.json",
 "chain-of-custody-form.json","auditor-evidence-review-form.json")
 for name in forms:
  p=ROOT/"forms"/name
  if not p.exists():p.write_text(json.dumps({"schema":"PreparationForm/1","form":name,"status":"BLANK_TEMPLATE_ONLY","fields":[],"no_real_data":True},indent=2)+"\n")
 return {"schema":"CeremonyEvidenceKitManifest/1","status":"READY" if all(x["status"]=="COPIED_READ_ONLY_SOURCE" for x in entries) else "BLOCKED",
  "repo33_schema_copies":entries,"repo32_gate_mapping":{"source":"Repo33 tcrp/spec.py","fields":{
  "synthetic":"false only after real ceremony","independent_review":"independent auditor receipt",
  "source_provenance":"INDEPENDENTLY_VERIFIABLE","custody_record":"signed HSM custody chain",
  "fingerprint_crosscheck":"two independent channels agree","verifications":"Repo32 cryptographic validation"}},
  "forms":[{"name":x,"status":"BLANK_TEMPLATE_ONLY"} for x in forms],
  "required_evidence":["signed ceremony transcript","continuous custody log","two fingerprint publication receipts and independent retrievals",
  "CA certificate chain and policy","fresh authenticated CRL/OCSP","authenticated TSA token","independent monitor identity evidence",
  "participant appointment/separation record","independent auditor review"],
  "warning":"Evidence kit readiness means templates and mappings exist only. It is not real evidence or production acceptance."}
