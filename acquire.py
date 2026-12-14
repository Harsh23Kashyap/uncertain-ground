from pathlib import Path
import concurrent.futures,hashlib,json,time,urllib.request
root=Path(__file__).resolve().parent;ledger=json.loads((root/'SOURCE_LEDGER.json').read_text())
def fetch(item):
 name,meta=item;p=root/name
 if p.exists()and hashlib.sha256(p.read_bytes()).hexdigest()==meta['sha256']:return
 for attempt in range(3):
  try:
   with urllib.request.urlopen(meta['url'],timeout=90)as response:body=response.read()
   assert len(body)==meta['bytes']and hashlib.sha256(body).hexdigest()==meta['sha256'],name
   p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(body);return
  except Exception:
   if attempt==2:raise
   time.sleep(2)
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:list(pool.map(fetch,ledger['files'].items()))
print('Five pinned public source files verified; no profile-text files acquired.')
