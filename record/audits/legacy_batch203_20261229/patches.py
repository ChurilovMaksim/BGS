import json,difflib,hashlib,subprocess
from pathlib import Path
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
for n in range(2089,2093):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 a=c['boundary'];b=a
 if n==2089:
  b='Specified compulsory-active syndetic primitive calendar at fixed spacing, separated occupation differences and macroscopic modular force total: exponentially opposed microscopic path sectors with absolutely exponentially small union; halo relative cancellation requires free common buffer labels and revealed boundary labels, absolute record TV only for the specified enlarged-spacing family, retaining force and occupation difference but not individual full histograms. Neither deletes arbitrary complete force fibres.'
 if n==2090:
  b='Complete dilute physical discrepancy record TV for at most αm changes and βm/log N short contacts; deterministic moving offset templates with that discrepancy budget, library size at most exp(cm/2) and first-template once counting based on recorded d. Full-fibre saturation uses library size at most exp(cm/3) before adding all ker L shifts; removes nonzero force image of T+E, not arbitrary force-Hamming neighborhoods; zero force separately calibrated. No generic dense residual deletion.'
 if n==2091:
  b='Discarded primitive positive rotations and corresponding signed nonrotation sector: all-divisor force-fold individual atom estimates, full folded TV when k=m/p≥C_D log(Np). Full all-date colored signed record requires named far residues; arbitrary named residues valid for positive rotations or the explicitly high-defect restricted signed sector, and single-date discarded primitive marginal has its separate all-residue bound. Full exact profile cancellation only for at least K log N bad sites. The unfiltered canonical hit deficit uses a nonempty far hit; no inference on clean residual or full BGS.'
 if n==2092:
  b=a.replace('For the stated lag','For H=41^5/5 mean spacings, intrinsic fair binary slope')
 v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b;u=u[:j]+v+u[end:]
Path('trace2089-2092-registry.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2089,2093):
 c=by[f'BGS-TRACE-{n}'];fields.add(c['source'])
 for key in ['verifiers','proof_dependencies','formalization','evidence']:fields.update(c.get(key,[]))
 for dep in c['dependencies']:
  r=by[dep];fields.add(r['source']);fields.update(r.get('proof_dependencies') or [])
# direct imported finite helper byte sources required by registered replays:
fields.update(['computations/verification/verify_native_cyclic_force_codes_finite.py','computations/verification/verify_sparse_position_relation.py'])
hashes={};diff=[]
for f in sorted(fields):
 old=subprocess.check_output(['git','-C',str(root),'show',f'{base}:{f}']);new=(root/f).read_bytes()
 hashes[f]={'main':hashlib.sha256(old).hexdigest(),'union':hashlib.sha256(new).hexdigest()}
 if old!=new:diff.append(subprocess.check_output(['git','-C',str(root),'diff',base,'--',f],text=True))
Path('source-scope-hashes.json').write_text(json.dumps({'origin_main':base,'paths':hashes},indent=2)+'\n')
Path('prior-dependency-diff.txt').write_text('\n'.join(diff));print('pins',len(hashes),'modified',len(diff),'acyclic',len(seen))
manifest=[]
for f in sorted(fields):
 if f.endswith('/MANIFEST.json'):
  m=json.loads((root/f).read_text())
  for x in m['files']:
   if x['path'] not in fields:continue
   old=hashes[x['path']]['main'];manifest.append({'wave':Path(f).parent.name,'path':x['path'],'manifest':x['sha256'],'main':old,'matches':old==x['sha256']})
Path('historical-provenance.json').write_text(json.dumps({'manifest':manifest},indent=2)+'\n')
print('manifest',len(manifest),sum(v['matches'] for v in manifest))
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();a=t.index('% BGS-TRACE-2089 primary source SHA256');b=t.index('% BGS-TRACE-2093 primary source SHA256',a)
Path('section.new.tex').write_text(t[a:b])
