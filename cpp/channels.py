from .model import CHANNEL_REQUIREMENTS
def plan():
 return {"schema":"FingerprintPublicationChannelPlan/1","status":"NOT_VERIFIED",
 "algorithm":"SHA-256","fingerprint_source":"Root public key reference from approved HSM ceremony; no key material stored here.",
 "channels":[{"channel_id":x["channel_id"],"independence_requirement":x["independence"],
  "administrator_reference":None,"infrastructure_reference":None,"control_domain_reference":None,
  "authentication_method_reference":None,"publication_receipt_reference":None,
  "independent_retrieval_reference":None,"status":"NOT_VERIFIED"} for x in CHANNEL_REQUIREMENTS],
 "verification_procedure":["Derive fingerprint from public-key reference using independently reviewed SHA-256 procedure.",
 "Publish through Channel A; preserve authenticated publication receipt.",
 "Publish through Channel B under a different administrator, credentials, infrastructure and control plane.",
 "Independent witness retrieves both publications directly, not through the publisher.",
 "Compare exact lowercase fingerprint strings and algorithm; mismatch or unavailable channel means NO-GO.",
 "Record references and hashes only; never put private keys or secrets in the evidence package."]}
def validate_channels(p):
 e=[]
 if not isinstance(p,dict):return ["CHANNEL_PLAN_NOT_OBJECT"]
 rows=p.get("channels",[])
 if not isinstance(rows,list) or len(rows)!=2:e.append("TWO_CHANNELS_REQUIRED");rows=[]
 if len({x.get("channel_id") for x in rows if isinstance(x,dict)})!=2:e.append("CHANNEL_IDS_NOT_DISTINCT")
 for x in rows:
  if not isinstance(x,dict):e.append("CHANNEL_RECORD_INVALID");continue
  for k in ("administrator_reference","infrastructure_reference","control_domain_reference","authentication_method_reference","publication_receipt_reference","independent_retrieval_reference"):
   if not x.get(k):e.append("CHANNEL_FIELD_MISSING:"+x.get("channel_id","unknown")+":"+k)
  if x.get("status")!="VERIFIED":e.append("CHANNEL_NOT_VERIFIED:"+x.get("channel_id","unknown"))
 if len(rows)==2:
  for field in ("administrator_reference","infrastructure_reference","control_domain_reference"):
   vals=[x.get(field) for x in rows]
   if vals[0] and vals[0]==vals[1]:e.append("CHANNEL_SHARED_"+field.upper())
 return list(dict.fromkeys(e))
