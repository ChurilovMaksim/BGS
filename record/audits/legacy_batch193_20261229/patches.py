from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def source(n):return by[f'BGS-TRACE-{n}']['source']
for n in range(2063,2067):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 a=c['boundary'];b=a
 if n==2063:
  b=a.replace('interlaced pair-only long records with positive repeated density via partition Möbius and log block length','interlaced pair-only long records of length at least C log N with positive repeated density via partition Möbius; prescribed near-class constraints only, not overlapping approximate-equality unions')
  key='dependency_scope';old=c[key];new='TRACE2053/2057/2059 are load-bearing exact gaps and trace identity; TRACE1893/1909/1934/1949 are predecessor scope comparisons and partition tools; TRACE2061 is context, not an input to the interlaced proof.'
  v=one(v,json.dumps(old,ensure_ascii=False),json.dumps(new,ensure_ascii=False));c[key]=new
 if n==2064:b=a.replace('give square mass 2 and nonzero mass 1','give square mass 2+o(1) and nonzero mass 1+o(1) for m/log N→∞; subsequent clean/liftable screening on fixed positive proportional bands')
 if n==2065:b=a.replace('exp(cN) distinct extensive target occupation profiles','for each fixed derivative order r≥3, exp(c_r N) distinct extensive target occupation profiles')
 if n==2066:b=a.replace('uniformly Heisenberg','uniformly on fixed positive proportional clock bands')
 if a!=b:v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace2063-2066-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2063,2067):
 c=by[f'BGS-TRACE-{n}'];fields.add(c['source'])
 for key in ['verifiers','proof_dependencies','formalization','evidence']:fields.update(c.get(key,[]))
 for dep in c['dependencies']:
  r=by[dep];fields.add(r['source']);fields.update(r.get('proof_dependencies') or [])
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
for n in range(2063,2067):
 p=source(n);t=(root/p).read_text();v=t
 if n==2063:
  v=one(v,'**BGS-TRACE-2063 candidate.**','**Scope (BGS-TRACE-2063).**')
  v=one(v,r'{p\choose j}',r'\binom{p}{j}')
 if n in (2064,2065,2066):
  v=one(v,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
 if n==2064:
  v=one(v,'**TRACE-2064 candidate.**','**Scope.**')
  v=one(v,'In its proof the same bound holds with an extra difference-only force character','This is the all-clock profile bound of TRACE-485 (1), not the individual-shadow absolute-sum bound restricted to m≤2.7N. In its proof the same bound holds with an extra difference-only force character')
 if n==2065:
  v=one(v,'**Provisional TRACE2065.**','**Scope.**')
  v=one(v,'## 3. Strong-law number of available blocks in the actual cyclic path law','## 3. Exponential concentration of available blocks in the actual cyclic path law')
 if n==2066:
  v=one(v,'**TRACE-2066 candidate (synthesis of TRACE-2063 and TRACE-2064).**','**Scope (synthesis of TRACE-2063 and TRACE-2064).**')
  v=one(v,'It too is $O(e^{-c_3m})$ uniformly on the fixed band.','The all-clock profile estimate TRACE-485 (1) is used, not its individual-shadow absolute-sum estimate limited to $m\\le2.7N$. It too is $O(e^{-c_3m})$ uniformly on the fixed band.')
 patch(p,t,v,f'trace{n}-source.patch')
p=by['BGS-TRACE-2063']['proof_dependencies'][0];t=(root/p).read_text();v=one(t,'**Companion candidate to TRACE-2063;','**Companion to TRACE-2063;');patch(p,t,v,'trace2063-companion.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();a=t.index('% Dirac proof source SHA256: 0fd81fda');b=t.index('% Dirac proof source SHA256: 08793152',a);s=t[a:b];v=s
v=one(v,r'\textbf{BGS-TRACE-2063 candidate.}',r'\textbf{Scope.}')
v=one(v,r'\textbf{Companion candidate to TRACE-2063;',r'\textbf{Companion to TRACE-2063;')
v=one(v,r'\textbf{TRACE-2064 candidate.}',r'\textbf{Scope.}')
v=one(v,r'\textbf{Provisional TRACE2065.}',r'\textbf{Scope.}')
v=one(v,'Strong-law number of available blocks','Exponential concentration of available blocks')
v=one(v,r'\textbf{TRACE-2066 candidate (synthesis of TRACE-2063 and TRACE-2064).}',r'\textbf{Scope (synthesis of TRACE-2063 and TRACE-2064).}')
v=one(v,'In its proof the same bound holds with an extra difference-only force','This is the all-clock profile bound of TRACE-485 (1), not the individual-shadow absolute-sum bound restricted to \\(m\\le2.7N\\). In its proof the same bound holds with an extra difference-only force')
v=one(v,'It too is','The all-clock profile estimate TRACE-485 (1) is used, not its individual-shadow absolute-sum estimate limited to \\(m\\le2.7N\\). It too is')
v=one(v,r'{p\choose j}',r'\binom{p}{j}')
v=re.sub(r'(\\subsection\{)[0-9]+\. ',r'\1',v)
Path('section.new.tex').write_text(v);patch(p,t,t[:a]+v+t[b:],'trace2063-2066-tex.patch')
