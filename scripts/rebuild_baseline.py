from pathlib import Path
import hashlib,json,zipfile
r=Path(__file__).resolve().parents[1];files={}
with zipfile.ZipFile(r/'assets/site-baseline.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted((r/'example').rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts:
   n=str(p.relative_to(r/'example'));z.write(p,n);files[n]=hashlib.sha256(p.read_bytes()).hexdigest()
a=r/'assets/site-baseline.zip'
(r/'assets/baseline-manifest.json').write_text(json.dumps(dict(sourceCommit='public-demo-v1',archiveSha256=hashlib.sha256(a.read_bytes()).hexdigest(),files=files),indent=2)+'\n')
