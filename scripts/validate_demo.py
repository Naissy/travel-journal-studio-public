from pathlib import Path
import json,re,datetime
r=Path(__file__).resolve().parents[1];s=r/'example/site';m=json.loads((s/'journal-model.json').read_text());ids=set()
for i,d in enumerate(m['days']):
 assert d['date']==str(datetime.date.fromisoformat(m['trip']['start'])+datetime.timedelta(days=i))
 assert (s/d['artwork']).is_file()
 visits={v['visitId'] for v in d['visits']}
 for v in d['visits']:
  assert v['visitId'] not in ids;ids.add(v['visitId']);assert v['placeId'] in m['places']
 for h in d['hotspots']:
  assert h['visitId'] in visits
  x,y,w,t=h['rect'];assert x>=0 and y>=0 and w>0 and t>0 and x+w<=100 and y+t<=100
 for leg in d['legs']:assert leg['fromVisitId'] in visits and leg['toVisitId'] in visits
for p in m['places'].values():assert not p.get('photo')
for p in s.rglob('*'):
 if p.suffix in {'.js','.css','.html','.json','.svg'}:
  assert not re.search(r'Helen|Billy|Coco|Parry|helenbilly|深圳|2027-01|AIza|/Users/',p.read_text()),p
assert json.loads((r/'example/studio/journal-model.json').read_text())==m
print('PASS: fictional dates, references, hotspots, no photos, source/output consistency and private marker scan')
