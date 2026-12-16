import hashlib,json
from pathlib import Path
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
class Audit:
 def __init__(self,path):self.path=Path(path)
 def append(self,event):
  rows=self.path.read_text().splitlines() if self.path.exists() else []
  prev=json.loads(rows[-1])["hash"] if rows else "0"*64
  allow=("event","area","decision","status","reason","item_count")
  safe={k:event[k] for k in allow if k in event}
  x={"seq":len(rows)+1,"previous_hash":prev,"event":safe,"personal_data_included":False,"secrets_included":False}
  x["hash"]=hashlib.sha256(canon(x)).hexdigest()
  self.path.parent.mkdir(parents=True,exist_ok=True)
  with self.path.open("a") as f:f.write(canon(x).decode()+"\n")
  return x
 def verify(self):
  prev="0"*64;n=0
  if not self.path.exists():return {"valid":True,"entries":0,"head":prev}
  for line in self.path.read_text().splitlines():
   x=json.loads(line);v=x.pop("hash")
   if x.get("seq")!=n+1 or x.get("previous_hash")!=prev or hashlib.sha256(canon(x)).hexdigest()!=v:raise ValueError("preparation audit chain invalid")
   prev=v;n+=1
  return {"valid":True,"entries":n,"head":prev}
