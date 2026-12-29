import json,difflib,hashlib,subprocess
from pathlib import Path
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
for n in range(2103,2107):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 a=c['boundary'];b=a
 if n==2103:
  b='One common uniform scalar closed gauge, moving deterministic unitary supports satisfying k sqrt(mu_+ mu_-)=o(1); full independent Weyl variant uses k=o(sqrt N). Bounded-rank disjoint moving coordinate aperture occupations yield coherent complex coefficient GAF, not probabilities of raw words. No deterministic zero-gauge law.'
 if n==2104:
  b='Same common independent primitive scalar marks, or actual exact closed/affine anchored history with minimum gap H/log(NL)→∞. Critical N^{-3/2} physical coupling or finite fixed trigonometric Hamiltonian pulses, bilinear classical gauge-quotient metric. Cocycle-free translated field retains common-phase quotient law and normalized ratios where defined; limiting analytic trace-function zero intensity 2a/pi, not finite-N expected counts or physical eigenvalues. No unmarked law.'
 if n==2105:
  b='Literal full hard clean force |6d_j-d_{j-1}-d_{j+1}|_N<10^{-75} N at fixed tau=10^{-80}; actual signed unmarked memory transfer has N² slow eigenvalues multiplicity-matched exponentially to all physical pair gaps, fast square exponentially small in invariant coordinates (not orthogonal). After scalar memory removal at least N−1 near-unit poles remain. Ordinary complete clean traces agree exponentially uniformly up to exp(cN); not a single force fibre, nor evaluation of residual pair-gap statistics or BGS.'
 if n==2106:
  b='Actual exact one-step four-image or raw-only soft Boolean stationary mark at delta=N^{-1/2+epsilon}, fixed 0<epsilon<1/2. All nonempty pattern bins have superpolynomial signed TV after summation inside each bin on each/both shores for 3≤m≤N^B; not absolute path variation or sharp indicators. Consistent branch all-good gives exact finite periodic-root weights and global superpolynomial error. Raw protocol positive rotations canceled on nonempty complement at Heisenberg clock; distinct stationary-root interaction unevaluated.'
 v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b;u=u[:j]+v+u[end:]
Path('trace2103-2106-registry.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2103,2107):
 c=by[f'BGS-TRACE-{n}'];fields.add(c['source'])
 for key in ['verifiers','proof_dependencies','formalization','evidence']:fields.update(c.get(key,[]))
 for dep in c['dependencies']:
  r=by[dep];fields.add(r['source']);fields.update(r.get('proof_dependencies') or [])
# direct imported finite helper byte sources required by registered replays:
fields.update(['computations/verification/verify_native_closed_history_sparse_date.py'])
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
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();a=t.index('% BGS-TRACE-2103 primary source SHA256');b=t.index('% BGS-TRACE-2107 primary source SHA256',a)
Path('section.new.tex').write_text(t[a:b])
