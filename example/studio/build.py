from pathlib import Path
import shutil
r=Path(__file__).resolve().parents[1]
for p in (r/'studio').iterdir():
 if p.suffix in {'.js','.css','.html','.json'}:shutil.copy2(p,r/'site'/p.name)
print('Built public demo:',r/'site')
