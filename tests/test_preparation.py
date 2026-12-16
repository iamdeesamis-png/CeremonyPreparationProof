import json,tempfile,unittest,copy
from pathlib import Path
from cpp.model import SEATS,FOUR_PERSON_CORE,HARDWARE
from cpp.appointments import empty_register,validate_register
from cpp.inventory import empty_inventory,validate_inventory
from cpp.channels import plan,validate_channels
from cpp.readiness import evaluate
from cpp.evidence import build_kit
from cpp.tasks import tracker,validate_tracker
from cpp.risks import register
from cpp.audit import Audit
ROOT=Path(__file__).resolve().parents[1]
class PreparationTests(unittest.TestCase):
 def test_nine_seats_present(self):
  r=empty_register();self.assertEqual(len(r["appointments"]),9)
  self.assertEqual({x["seat"] for x in r["appointments"]},{x[0] for x in SEATS})
 def test_live_appointments_all_unappointed(self):
  r=empty_register();self.assertTrue(all(x["appointment_status"]=="UNAPPOINTED" for x in r["appointments"]))
  self.assertTrue(validate_register(r))
 def test_conflicted_participant_blocked(self):
  r=empty_register();x=r["appointments"][0]
  x.update(appointment_status="APPOINTED",participant_reference="P-1",authority_reference="A-1",
   appointment_record_reference="R-1",verification_receipt_reference="V-1",verified_by_role="auditor",
   identity_verification="VERIFIED_IN_PERSON",independence_verification="VERIFIED_INDEPENDENT",
   conflict_declaration={"status":"SUBMITTED","conflicts":["financial interest"],"mitigation":None})
  self.assertIn("CONFLICT_UNMITIGATED:root_custodian",validate_register(r))
 def test_forged_appointment_without_independent_receipt_blocked(self):
  r=empty_register();x=r["appointments"][0]
  x.update(appointment_status="APPOINTED",participant_reference="MADE-UP",identity_verification="VERIFIED_IN_PERSON")
  errors=validate_register(r)
  self.assertIn("APPOINTMENT_PROOF_REFERENCE_MISSING:root_custodian:verification_receipt_reference",errors)
 def test_four_person_core_conflation_blocked(self):
  r=empty_register()
  by={x["seat"]:x for x in r["appointments"]}
  by["root_custodian"]["participant_reference"]="PERSON-X"
  by["ca_operator"]["participant_reference"]="PERSON-X"
  self.assertIn("PARTICIPANT_IDENTITY_REUSE",validate_register(r))
 def test_missing_hardware_blocks(self):
  i=empty_inventory();self.assertTrue(all(x["status"]=="NOT_VERIFIED" for x in i["items"]))
  e=validate_inventory(i);self.assertTrue(any(x.startswith("HARDWARE_NOT_READY") for x in e))
 def test_missing_hardware_record_blocks(self):
  i=empty_inventory();i["items"]=[]
  self.assertTrue(any(x.startswith("HARDWARE_ITEM_MISSING") for x in validate_inventory(i)))
 def test_hardware_verified_without_inspection_receipt_blocks(self):
  i=empty_inventory()
  for x in i["items"]:x.update(status="VERIFIED_READY",inspected_by_role="root_custodian")
  self.assertTrue(any(x.startswith("HARDWARE_INSPECTION_EVIDENCE_MISSING") for x in validate_inventory(i)))
 def test_single_publication_channel_blocks(self):
  p=plan();p["channels"]=p["channels"][:1]
  self.assertIn("TWO_CHANNELS_REQUIRED",validate_channels(p))
 def test_shared_publication_admin_blocks(self):
  p=plan()
  for x in p["channels"]:x.update(administrator_reference="SAME")
  self.assertIn("CHANNEL_SHARED_ADMINISTRATOR_REFERENCE",validate_channels(p))
 def test_channel_missing_retrieval_receipt_blocks(self):
  p=plan()
  for x in p["channels"]:x["status"]="VERIFIED";x["administrator_reference"]="a";x["infrastructure_reference"]="i";x["control_domain_reference"]="d"
  self.assertTrue(any("independent_retrieval_reference" in x for x in validate_channels(p)))
 def test_premature_go_claim_blocks(self):
  x=evaluate(empty_register(),empty_inventory(),plan(),{"decision":"PASS_REHEARSAL_ONLY"},{"status":"READY"})
  self.assertEqual(x["verdict"],"NO_GO");self.assertFalse(x["ceremony_scheduled"])
  self.assertIn("SEAT_NOT_APPOINTED:root_custodian",x["missing_items"])
  self.assertIn("HARDWARE_NOT_READY:hsm",x["missing_items"])
  self.assertIn("PREPARATION_TASKS_NOT_COMPLETE",x["missing_items"])
  self.assertIn("FACILITY_DATE_NOT_CONFIRMED",x["missing_items"])
 def test_forged_rehearsal_pass_label_does_not_override_other_gates(self):
  x=evaluate(rehearsal={"decision":"PASS_REHEARSAL_ONLY"},evidence_kit={"status":"READY"})
  self.assertEqual(x["verdict"],"NO_GO")
  self.assertIn("SEAT_NOT_APPOINTED:owner",x["missing_items"])
 def test_no_go_exact_live_state(self):
  x=evaluate()
  self.assertEqual(x["verdict"],"NO_GO");self.assertEqual(x["live_evaluation"],{"preparation":"INCOMPLETE","ceremony":"NOT_SCHEDULED","production":"BLOCKED_L0"})
 def test_evidence_kit_contains_repo33_schemas(self):
  x=build_kit();self.assertEqual(x["status"],"READY")
  self.assertEqual(len(x["repo33_schema_copies"]),4)
  self.assertTrue(all(y["status"]=="COPIED_READ_ONLY_SOURCE" for y in x["repo33_schema_copies"]))
 def test_evidence_kit_not_production_evidence(self):
  x=build_kit();self.assertIn("not real evidence",x["warning"])
 def test_task_dependencies_valid(self):
  t=tracker();self.assertFalse(validate_tracker(t));self.assertEqual(len(t["tasks"]),10)
 def test_task_cannot_complete_before_dependency(self):
  t=tracker();t["tasks"][-1]["status"]="COMPLETE";t["tasks"][-1]["completion_evidence"]="fabricated"
  self.assertTrue(any(x.startswith("TASK_DEPENDENCY_INCOMPLETE") for x in validate_tracker(t)))
 def test_task_completion_requires_evidence(self):
  t=tracker();t["tasks"][0]["status"]="COMPLETE"
  self.assertIn("TASK_COMPLETION_EVIDENCE_MISSING:P01",validate_tracker(t))
 def test_risk_register_has_critical_premature_go(self):
  r=register();self.assertTrue(any(x["id"]=="R09" and x["severity"]=="CRITICAL" for x in r["risks"]))
 def test_audit_hash_chain(self):
  with tempfile.TemporaryDirectory() as d:
   a=Audit(Path(d)/"audit.jsonl");a.append({"event":"INIT","area":"appointments","secret":"never"})
   self.assertTrue(a.verify()["valid"]);self.assertNotIn("never",(Path(d)/"audit.jsonl").read_text())
 def test_audit_tampering_detected(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"audit.jsonl";a=Audit(p);a.append({"event":"INIT"})
   p.write_text(p.read_text().replace("INIT","EDIT"))
   with self.assertRaises(ValueError):a.verify()
 def test_audit_allowlist_redacts_names(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"a";Audit(p).append({"event":"APPOINT","participant_name":"Alice Example","area":"seat"})
   self.assertNotIn("Alice Example",p.read_text())
 def test_fuzz_register_inputs_fail_closed(self):
  for x in (None,True,[],0,"x",{}):self.assertTrue(validate_register(x))
 def test_fuzz_inventory_inputs_fail_closed(self):
  for x in (None,True,[],0,"x",{}):self.assertTrue(validate_inventory(x))
 def test_fuzz_channels_inputs_fail_closed(self):
  for x in (None,True,[],0,"x",{}):self.assertTrue(validate_channels(x))
 def test_fuzz_tracker_inputs_fail_closed(self):
  for x in (None,True,[],0,"x",{}):self.assertTrue(validate_tracker(x))
 def test_duplicate_person_refs_blocked(self):
  r=empty_register()
  for x in r["appointments"]:
   x.update(participant_reference="same")
  self.assertIn("PARTICIPANT_IDENTITY_REUSE",validate_register(r))
 def test_monitor_common_domain_conflict_blocked(self):
  r=empty_register();by={x["seat"]:x for x in r["appointments"]}
  by["monitor_operator_a"]["infrastructure_domain_reference"]="INFRA-X"
  by["monitor_operator_b"]["infrastructure_domain_reference"]="INFRA-X"
  self.assertIn("MONITOR_SHARED_INFRASTRUCTURE_DOMAIN_REFERENCE",validate_register(r))
 def test_witness_shared_organization_blocked(self):
  r=empty_register();by={x["seat"]:x for x in r["appointments"]}
  by["witness_a"]["organizational_domain_reference"]="ORG-X"
  by["witness_b"]["organizational_domain_reference"]="ORG-X"
  self.assertIn("WITNESS_SHARED_ORGANIZATIONAL_DOMAIN_REFERENCE",validate_register(r))
 def test_conflict_missing_declaration_blocks(self):
  r=empty_register();r["appointments"][0]["conflict_declaration"]={}
  self.assertIn("CONFLICT_DECLARATION_MISSING:root_custodian",validate_register(r))
 def test_four_person_core_definition(self):
  self.assertEqual(len(FOUR_PERSON_CORE),4)
 def test_inventory_exact_hardware_count(self):
  self.assertEqual(len(empty_inventory()["items"]),len(HARDWARE))
if __name__=="__main__":unittest.main(verbosity=2)
