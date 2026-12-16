def register():
 rows=[
 ("R01","Participant unavailable or substituted","HIGH","Appointment register, in-person identity and authority checks; NO-GO on absence."),
 ("R02","Role conflict, collusion or self-audit","CRITICAL","Four-person core separation, independent witness/auditor and written conflict mitigation."),
 ("R03","HSM or facility unsuitable","CRITICAL","Independent inspection of model/firmware, secure facility, dual control and tamper evidence."),
 ("R04","Fingerprint publication channels share control plane","CRITICAL","Different administrators, infrastructure, credentials and independent retrieval."),
 ("R05","Custody evidence gap","CRITICAL","Continuous witnessed custody log, sealed handoffs and stop on any gap."),
 ("R06","Evidence kit stale or schema drift","HIGH","Pin Repo33 schema hashes and Repo32 gate mapping; reverify before ceremony."),
 ("R07","TSA, revocation or time source unavailable","HIGH","Freshness checks and fail-closed acceptance; no ceremony continuation."),
 ("R08","Sensitive data leaks into preparation artifacts","HIGH","Reference-only forms, strict audit allowlist, no secrets or identity scans."),
 ("R09","Premature GO or scheduling claim","CRITICAL","Derived GO gate, no manual override, scheduling disabled until every prerequisite passes."),
 ("R10","Rehearsal mistaken for production proof","CRITICAL","Persistent labels and production state fixed BLOCKED_L0 until independent real evidence accepted."),
 ]
 return {"schema":"CeremonyPreparationRiskRegister/1","risks":[{"id":a,"risk":b,"severity":c,"mitigation":d,"status":"OPEN"} for a,b,c,d in rows]}
