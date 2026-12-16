from .model import HARDWARE
def empty_inventory():
 return {"schema":"CeremonyFacilityHardwareInventory/1","overall_status":"NOT_VERIFIED",
 "items":[{"item_id":i,"description":d,"status":"NOT_VERIFIED","inspection_reference":None,
 "inspected_by_role":None,"notes":None} for i,d in HARDWARE]}
def validate_inventory(inv):
 if not isinstance(inv,dict):return ["INVENTORY_NOT_OBJECT"]
 e=[]
 if inv.get("schema")!="CeremonyFacilityHardwareInventory/1":e.append("INVENTORY_SCHEMA_INVALID")
 rows={x.get("item_id"):x for x in inv.get("items",[]) if isinstance(x,dict)}
 for i,_ in HARDWARE:
  x=rows.get(i)
  if not x:e.append("HARDWARE_ITEM_MISSING:"+i)
  elif x.get("status")!="VERIFIED_READY":e.append("HARDWARE_NOT_READY:"+i)
  elif not x.get("inspection_reference") or not x.get("inspected_by_role"):e.append("HARDWARE_INSPECTION_EVIDENCE_MISSING:"+i)
 return list(dict.fromkeys(e))
