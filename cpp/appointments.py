from .model import SEATS,SEAT_CRITERIA,FOUR_PERSON_CORE
def empty_register():
 return {"schema":"CeremonyParticipantAppointmentRegister/1","status":"PREPARATION_INCOMPLETE",
 "appointments":[{"seat":r,"role_description":d,"appointment_status":"UNAPPOINTED",
  "participant_reference":None,"authority_reference":None,"organizational_domain_reference":None,"infrastructure_domain_reference":None,"control_domain_reference":None,"appointment_record_reference":None,"verification_receipt_reference":None,"verified_by_role":None,"identity_verification":"NOT_VERIFIED",
  "independence_verification":"NOT_VERIFIED","conflict_declaration":{"status":"NOT_SUBMITTED","conflicts":[],"mitigation":None},
  "criteria":SEAT_CRITERIA[r],"criteria_results":{k:"NOT_VERIFIED" for k in SEAT_CRITERIA[r]}} for r,d in SEATS]}
def validate_register(reg):
 e=[]
 if not isinstance(reg,dict):return ["REGISTER_NOT_OBJECT"]
 if reg.get("schema")!="CeremonyParticipantAppointmentRegister/1":e.append("REGISTER_SCHEMA_INVALID")
 rows=reg.get("appointments",[])
 if not isinstance(rows,list):return e+["APPOINTMENTS_NOT_LIST"]
 by={x.get("seat"):x for x in rows if isinstance(x,dict)}
 for role,_ in SEATS:
  x=by.get(role)
  if not x:e.append("SEAT_MISSING:"+role);continue
  if x.get("appointment_status")!="APPOINTED":e.append("SEAT_NOT_APPOINTED:"+role)
  if not x.get("participant_reference"):e.append("PARTICIPANT_REFERENCE_MISSING:"+role)
  for field in ("appointment_record_reference","verification_receipt_reference","verified_by_role","authority_reference"):
   if not x.get(field):e.append("APPOINTMENT_PROOF_REFERENCE_MISSING:"+role+":"+field)
  if x.get("verified_by_role")==role:e.append("SELF_VERIFICATION_FORBIDDEN:"+role)
  if x.get("identity_verification")!="VERIFIED_IN_PERSON":e.append("IDENTITY_NOT_VERIFIED:"+role)
  if x.get("independence_verification")!="VERIFIED_INDEPENDENT":e.append("INDEPENDENCE_NOT_VERIFIED:"+role)
  c=x.get("conflict_declaration",{})
  if c.get("status")!="SUBMITTED":e.append("CONFLICT_DECLARATION_MISSING:"+role)
  if c.get("conflicts") and not c.get("mitigation"):e.append("CONFLICT_UNMITIGATED:"+role)
  for k in SEAT_CRITERIA[role]:
   if x.get("criteria_results",{}).get(k)!="PASS":e.append("CRITERION_NOT_PASS:"+role+":"+k)
  if role in ("monitor_operator_a","monitor_operator_b"):
   for f in ("infrastructure_domain_reference","control_domain_reference"):
    if not x.get(f):e.append("MONITOR_DOMAIN_REFERENCE_MISSING:"+role+":"+f)
  if role in ("witness_a","witness_b") and not x.get("organizational_domain_reference"):
   e.append("WITNESS_ORGANIZATION_REFERENCE_MISSING:"+role)
 ids=[x.get("participant_reference") for x in rows if isinstance(x,dict) and x.get("participant_reference")]
 if len(ids)!=len(set(ids)):e.append("PARTICIPANT_IDENTITY_REUSE")
 for pair,fields,tag in (
  (("monitor_operator_a","monitor_operator_b"),("infrastructure_domain_reference","control_domain_reference"),"MONITOR"),
  (("witness_a","witness_b"),("organizational_domain_reference","control_domain_reference"),"WITNESS")):
  left,right=(by.get(r,{}) for r in pair)
  for field in fields:
   a,b=left.get(field),right.get(field)
   if a and b and a==b:e.append(tag+"_SHARED_"+field.upper())
 for r in FOUR_PERSON_CORE:
  x=by.get(r,{})
  if x.get("appointment_status")!="APPOINTED" or x.get("identity_verification")!="VERIFIED_IN_PERSON":e.append("FOUR_PERSON_CORE_NOT_VERIFIED:"+r)
 return list(dict.fromkeys(e))
