import argparse,json,hashlib
from pathlib import Path
from .appointments import empty_register,validate_register
from .inventory import empty_inventory,validate_inventory
from .channels import plan,validate_channels
from .readiness import evaluate
from .evidence import build_kit
from .tasks import tracker,validate_tracker
from .risks import register as risk_register
from .audit import Audit
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/"examples"
def dump(name,x):OUT.mkdir(parents=True,exist_ok=True);(OUT/name).write_text(json.dumps(x,indent=2,sort_keys=True)+"\n")
def main():
 ap=argparse.ArgumentParser(prog="ceremony-prep");sp=ap.add_subparsers(dest="cmd",required=True)
 for n in ("initialize","appointments","inventory","channels","evidence-kit","tasks","risks","go-no-go","live-evaluate","verify-audit","build-bundle","verify-bundle"):sp.add_parser(n)
 a=ap.parse_args()
 if a.cmd=="initialize":
  reg=empty_register();inv=empty_inventory();ch=plan();kit=build_kit();tk=tracker();risks=risk_register()
  dump("participant-appointments.json",reg);dump("facility-hardware-inventory.json",inv)
  dump("fingerprint-channel-plan.json",ch);dump("evidence-kit-manifest.json",kit)
  dump("preparation-task-tracker.json",tk);dump("preparation-risk-register.json",risks)
  schedule={"schema":"CeremonyScheduleReadiness/1","facility_date_confirmed":False,
   "participant_attendance_confirmed":False,"status":"NOT_CONFIRMED","scheduled":False}
  dump("schedule-readiness.json",schedule)
  decision=evaluate(reg,inv,ch,{"decision":"NOT_RUN"},kit,task_tracker=tk,schedule_confirmation=schedule)
  dump("go-no-go.json",decision)
  audit=Audit(OUT/"preparation-audit.jsonl")
  for name,x in (("appointments",reg),("inventory",inv),("channels",ch),("evidence-kit",kit),("tasks",tk),("go-no-go",decision)):
   audit.append({"event":"INITIALIZE_TEMPLATE","area":name,"decision":x.get("verdict",x.get("status","TEMPLATE")),"status":"PREPARATION_ONLY","item_count":len(x.get("appointments",x.get("items",x.get("channels",x.get("tasks",[])))))})
  dump("live-preparation-evaluation.json",{"schema":"CeremonyPreparationLiveEvaluation/1","preparation":"INCOMPLETE","ceremony":"NOT_SCHEDULED","production":"BLOCKED_L0","go_no_go":"NO_GO","production_trust":"NOT_VERIFIED","real_participants_appointed":False,"hardware_verified":False})
  print(json.dumps({"initialized":True,"evidence_kit":kit["status"],"go_no_go":decision["verdict"],"missing_items":len(decision["missing_items"])},indent=2));return
 if a.cmd=="appointments":
  x=json.loads((OUT/"participant-appointments.json").read_text());e=validate_register(x)
  print(json.dumps({"valid":not e,"status":x["status"],"errors":e},indent=2));return
 if a.cmd=="inventory":
  x=json.loads((OUT/"facility-hardware-inventory.json").read_text());e=validate_inventory(x)
  print(json.dumps({"valid":not e,"status":x["overall_status"],"errors":e},indent=2));return
 if a.cmd=="channels":
  x=json.loads((OUT/"fingerprint-channel-plan.json").read_text());e=validate_channels(x)
  print(json.dumps({"valid":not e,"status":x["status"],"errors":e},indent=2));return
 if a.cmd=="evidence-kit":
  x=json.loads((OUT/"evidence-kit-manifest.json").read_text());print(json.dumps(x,indent=2));return
 if a.cmd=="tasks":
  x=json.loads((OUT/"preparation-task-tracker.json").read_text());print(json.dumps({"valid":not validate_tracker(x),"tasks":len(x["tasks"]),"status":x["status"]},indent=2));return
 if a.cmd=="risks":
  print(json.dumps(json.loads((OUT/"preparation-risk-register.json").read_text()),indent=2));return
 if a.cmd=="go-no-go":
  reg=json.loads((OUT/"participant-appointments.json").read_text());inv=json.loads((OUT/"facility-hardware-inventory.json").read_text())
  ch=json.loads((OUT/"fingerprint-channel-plan.json").read_text());kit=json.loads((OUT/"evidence-kit-manifest.json").read_text())
  rp=Path.home()/"work/TrustCeremonyRehearsalProof/examples/rehearsal-scenarios.json"
  rehearsal=None
  if rp.is_file():
   scenarios=json.loads(rp.read_text());nom=scenarios.get("nominal",{})
   if nom.get("decision")=="PASS_REHEARSAL_ONLY" and nom.get("synthetic") is True and nom.get("production_performed") is False:
    rehearsal={"decision":"PASS_REHEARSAL_ONLY"}
  tk=json.loads((OUT/"preparation-task-tracker.json").read_text())
  sc=json.loads((OUT/"schedule-readiness.json").read_text())
  x=evaluate(reg,inv,ch,rehearsal,kit,task_tracker=tk,schedule_confirmation=sc);dump("go-no-go.json",x)
  Audit(OUT/"preparation-audit.jsonl").append({"event":"GO_NO_GO_EVALUATION","area":"readiness","decision":x["verdict"],"status":x["preparation_status"],"reason":"Derived from current appointment, inventory, channel, rehearsal and evidence-kit state","item_count":len(x["missing_items"])})
  print(json.dumps(x,indent=2));return
 if a.cmd=="live-evaluate":
  x={"schema":"CeremonyPreparationLiveEvaluation/1","preparation":"INCOMPLETE","ceremony":"NOT_SCHEDULED",
  "production":"BLOCKED_L0","go_no_go":"NO_GO","production_trust":"NOT_VERIFIED",
  "reason":"No actual participants are appointed/verified; facility and hardware are NOT VERIFIED; channels are NOT VERIFIED; ceremony scheduling requires all go criteria."}
  dump("live-preparation-evaluation.json",x);print(json.dumps(x,indent=2));return
 if a.cmd=="verify-audit":print(json.dumps(Audit(OUT/"preparation-audit.jsonl").verify(),indent=2));return
 if a.cmd=="build-bundle":
  names=("participant-appointments.json","facility-hardware-inventory.json","fingerprint-channel-plan.json","evidence-kit-manifest.json","preparation-task-tracker.json","preparation-risk-register.json","schedule-readiness.json","go-no-go.json","live-preparation-evaluation.json")
  contents={n:json.loads((OUT/n).read_text()) for n in names if (OUT/n).is_file()}
  b={"schema":"CeremonyPreparationOfflineBundle/1","contents":contents,
  "audit":Audit(OUT/"preparation-audit.jsonl").verify(),"preparation":"INCOMPLETE","ceremony":"NOT_SCHEDULED","production":"BLOCKED_L0"}
  b["bundle_sha256"]=hashlib.sha256(json.dumps(b,sort_keys=True,separators=(",",":")).encode()).hexdigest()
  dump("offline-preparation-bundle.json",b);print(json.dumps({"created":True,"sha256":b["bundle_sha256"],"files":list(contents)},indent=2));return
 if a.cmd=="verify-bundle":
  b=json.loads((OUT/"offline-preparation-bundle.json").read_text());v=b.pop("bundle_sha256","")
  print(json.dumps({"valid":hashlib.sha256(json.dumps(b,sort_keys=True,separators=(",",":")).encode()).hexdigest()==v,"sha256":v},indent=2));return
if __name__=="__main__":main()
