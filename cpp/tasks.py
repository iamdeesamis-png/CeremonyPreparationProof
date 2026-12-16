from .model import TASKS
def tracker():
 return {"schema":"CeremonyPreparationTaskTracker/1","status":"NOT_STARTED",
 "tasks":[{"id":x.id,"title":x.title,"owner_role":x.owner,"depends_on":list(x.depends_on),
 "status":"NOT_STARTED","completion_evidence":None,"exit_criteria":x.exit_criteria} for x in TASKS]}
def validate_tracker(t):
 e=[];rows=t.get("tasks",[]) if isinstance(t,dict) else []
 by={x.get("id"):x for x in rows if isinstance(x,dict)}
 for x in TASKS:
  r=by.get(x.id)
  if not r:e.append("TASK_MISSING:"+x.id);continue
  if r.get("status") not in ("NOT_STARTED","IN_PROGRESS","BLOCKED","COMPLETE"):e.append("TASK_STATUS_INVALID:"+x.id)
  if r.get("status")=="COMPLETE" and not r.get("completion_evidence"):e.append("TASK_COMPLETION_EVIDENCE_MISSING:"+x.id)
  for dep in x.depends_on:
   if by.get(dep,{}).get("status")!="COMPLETE" and r.get("status")=="COMPLETE":e.append("TASK_DEPENDENCY_INCOMPLETE:"+x.id+":"+dep)
 return e
