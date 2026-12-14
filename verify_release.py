from pathlib import Path
import hashlib,json,shutil,subprocess,sys,tempfile
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,'acquire.py'],cwd=root,check=True)
for manifest in ['FROZEN.json','WEBSITE_RELEASE.json']:
 for name,digest in json.loads((root/manifest).read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
for checker in ['check.py','audit_primary.py','check_application_grid.py']:subprocess.run([sys.executable,checker],cwd=root,check=True)
with tempfile.TemporaryDirectory()as folder:
 p=Path(folder)
 for name in ['run.py','SOURCE_LEDGER.json']:shutil.copy(root/name,p/name)
 shutil.copytree(root/'sources/released',p/'sources/released')
 subprocess.run([sys.executable,str(p/'run.py')],check=True,stdout=subprocess.DEVNULL)
 for name in ['summary.json','scenarios.json','bootstrap.json']:assert(root/'results'/name).read_bytes()==(p/'results'/name).read_bytes(),name
subprocess.run(['node','check_browser_math.mjs'],cwd=root,check=True)
print('Fresh execution matches all three frozen result files; independent checks and browser projection pass.')
