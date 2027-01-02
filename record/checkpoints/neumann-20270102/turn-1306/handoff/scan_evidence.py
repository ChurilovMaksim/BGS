from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import json,zipfile,re
D=defaultdict(list);N=defaultdict(list);docs={}
for f in sorted(Path('scan').rglob('*')):
 if f.is_file():
  b=f.read_bytes();s=sha256(b).hexdigest();D[s].append(str(f));N[f.name].append(s)
  if f.suffix=='.md':docs[s]=b.decode(errors='replace')
for f in [Path('stable-80.zip'),Path('1241/jan2-id-free-admission-84.zip'),*sorted(Path('older').glob('*.zip'))]:
 z=zipfile.ZipFile(f)
 for n in z.namelist():
  b=z.read(n);s=sha256(b).hexdigest();D[s].append(str(f)+'::'+n);N[Path(n).name].append(s)
  if n.endswith('.md'):docs[s]=b.decode(errors='replace')
files={
'asymmetric_FUP':('35d555c1','e3bdcc60','replay_asymmetric_fup_peer.py','asymmetric_fup_peer.json'),
'final_return_genuine_comb':('69d059e8','210bf7b9','a1804c01','daeca176','8a216439','d2522144'),
'genuine_positive_unmarked_return':('f956e96b',),
'full_complement_tomography':('361c76ec','f5111ac1','c514f767','f7180704','176132d3','7598a17c'),
'calibrated_rank_plateau':('f88b4929','6a5cc0a9','b5d92ebc','7a89f950'),
'full_genuine_twist_gauss_returns':('8ab3bcf6','43666ff5','e14aa73e','f58af47c','3576f597','76bcc0bf','32b84b92'),
'whole_rank_frontier':('9ade9d4e','f6a96942','verify_peer_whole_rank_frontier.py','DeepToothExplicitPortFloor.lean'),
'regular_polygon_variation':('a3ab3f85','b14aee97','ac1a6b4d'),
'order_one_interferometry':('9a058c40',)}
report={}
for k,terms in files.items():
 report[k]={}
 for t in terms:
  hits=sorted(set(N[t] if '.' in t else [s for s in D if s.startswith(t)]));item={'hashes':hits,'paths':sorted(p for h in hits for p in D[h])};report[k][t]=item
  if len(hits)==1:
   s=hits[0];item['latest_markdown_citations']=sorted(a[:12] for a,doc in docs.items() if s[:8] in doc and not a.startswith(s[:8]) and len(doc)<150000)
print(json.dumps(report,indent=2,sort_keys=True));
