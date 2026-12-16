from .appointments import empty_register,validate_register
from .inventory import empty_inventory,validate_inventory
from .channels import plan,validate_channels
def evaluate(register=None,inventory=None,channels=None,rehearsal=None,evidence_kit=None,conflicts=None,task_tracker=None,schedule_confirmation=None):
 register=register or empty_register();inventory=inventory or empty_inventory();channels=channels or plan()
 gaps=[]
 gaps.extend(validate_register(register));gaps.extend(validate_inventory(inventory));gaps.extend(validate_channels(channels))
 if not isinstance(rehearsal,dict) or rehearsal.get("decision")!="PASS_REHEARSAL_ONLY":gaps.append("REPO33_REHEARSAL_NOT_CONFIRMED")
 if not isinstance(evidence_kit,dict) or evidence_kit.get("status")!="READY":gaps.append("EVIDENCE_KIT_NOT_READY")
 if conflicts is not None and conflicts.get("unresolved"):gaps.append("UNRESOLVED_CONFLICTS")
 if not isinstance(task_tracker,dict):gaps.append("PREPARATION_TASKS_NOT_COMPLETE")
 else:
  tasks=task_tracker.get("tasks",[])
  required=[x for x in tasks if isinstance(x,dict) and x.get("id")!="P10"]
  if not required or any(x.get("status")!="COMPLETE" or not x.get("completion_evidence") for x in required):
   gaps.append("PREPARATION_TASKS_NOT_COMPLETE")
 if not isinstance(schedule_confirmation,dict) or schedule_confirmation.get("facility_date_confirmed") is not True:
  gaps.append("FACILITY_DATE_NOT_CONFIRMED")
 if not isinstance(schedule_confirmation,dict) or schedule_confirmation.get("participant_attendance_confirmed") is not True:
  gaps.append("PARTICIPANT_ATTENDANCE_NOT_CONFIRMED")
 # Avoid leaking identity or conflict details in public verdict.
 return {"schema":"CeremonyPreparationGoNoGo/1","verdict":"GO" if not gaps else "NO_GO",
  "preparation_status":"READY" if not gaps else "INCOMPLETE","ceremony_scheduled":False,
  "production_trust":"BLOCKED_L0","missing_items":list(dict.fromkeys(gaps)),
  "go_criteria":["All nine seats appointed and identity/authority/independence verified.",
   "Four-person critical separation verified; no unresolved conflicts.",
   "All facility/HSM hardware inventory items inspected and ready.",
   "Two fingerprint channels independently administered and retrieval-tested.",
   "Repo33 rehearsal passed and open findings closed.",
   "Evidence kit schemas/forms and Repo32 mapping verified.",
   "All dependencies complete and participants/facility confirm date and access."],
  "no_go_policy":"Any missing, conflicting, stale or unverifiable prerequisite means NO-GO; no scheduling or ceremony authorization is inferred.",
  "live_evaluation":{"preparation":"INCOMPLETE","ceremony":"NOT_SCHEDULED","production":"BLOCKED_L0"}}
