from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def source(n):return by[f'BGS-TRACE-{n}']['source']
angular='mathematics/fixed-map/native_order_zero_sublinear_chord_angular_egorov.md'
for n in range(2055,2059):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 fields={}
 if n==2055:fields['proof_dependencies']=c['proof_dependencies']+[angular]
 if n==2056:
  fields['dependencies']=c['dependencies']+['BGS-TRACE-2005','BGS-TRACE-2011']
  fields['proof_dependencies']=c['proof_dependencies']+[angular]
 if n==2057:fields['dependencies']=c['dependencies']+['BGS-TRACE-1967']
 if n==2058:fields['dependencies']=c['dependencies']+['BGS-FM-001','BGS-TRACE-1177']
 for key,new in fields.items():
  old=c[key];a='"'+key+'": '+json.dumps(old,indent=2).replace('\n','\n      ');b='"'+key+'": '+json.dumps(new,indent=2).replace('\n','\n      ');v=one(v,a,b);c[key]=new
 a=c['boundary'];b=a
 if n==2055:b=a.replace('smooth Hamiltonian generation','smooth Hamiltonian generation in the exact-covariance quantization convention')
 if n==2056:b=a.replace('relative normalization o(1) and superpolynomial fixed-degree balanced moment error when K_N diverges arbitrarily slowly','relative normalization o(1) (only polynomial decay is asserted at fixed C) and superpolynomial fixed-degree marked mixed and ungauged balanced moment comparison when K_N diverges arbitrarily slowly')
 if n==2057:b=a.replace('Parseval proves constant offdiagonal squared mass with exponentially large absolute mass','Parseval proves asymptotically constant offdiagonal squared mass with exponentially large absolute mass for m/log N→∞')
 if n==2058:b=a.replace('Both native physical axes:','Both native physical axes at the literal fixed coupling and sufficiently large odd N:')
 if a!=b:v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace2055-2058-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2055,2059):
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
for n in range(2055,2059):
 p=source(n);t=(root/p).read_text();v=t
 if n==2055:
  v=one(v,'**Candidate BGS-TRACE-2055 (not yet independently reviewed).**','**Scope (BGS-TRACE-2055).**')
  v=one(v,'The central sublinear chord argument of TRACE2049 extends','The central sublinear chord argument of TRACE2049 and its all-state angular Egorov companion extends')
 if n in (2056,2057):
  v=one(v,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
  v=one(v,f'**TRACE-{n} candidate.**','**Scope.**')
 if n==2058:
  v=one(v,'**BGS-TRACE-2058, candidate sequel to TRACE-2052 and TRACE-2053, awaiting independent audit.**','**Scope (BGS-TRACE-2058).**')
  v=one(v,"in the unmonitored coordinate's conjugate linear direction","in the primitive circle direction dual to the monitored translation axis")
 patch(p,t,v,f'trace{n}-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();a=t.index('% Dirac proof source SHA256: 7b3bd718');b=t.index('% Dirac proof source SHA256: a936ed93',a);s=t[a:b];v=s
v=one(v,r'\textbf{BGS-TRACE-2055 (scoped).}',r'\textbf{Scope.}')
v=one(v,r'\textbf{TRACE-2056 candidate.}',r'\textbf{Scope.}')
v=one(v,r'\textbf{TRACE-2057 candidate.}',r'\textbf{Scope.}')
v=one(v,'\\textbf{BGS-TRACE-2058, candidate sequel to TRACE-2052 and TRACE-2053,\nawaiting independent audit.}',r'\textbf{Scope.}')
v=one(v,'unmonitored coordinate\'s conjugate linear direction','primitive circle direction dual to the monitored translation axis')
v=re.sub(r'(\\subsection\{)[0-9]+\. ',r'\1',v)
v=one(v,'\\section{BGS-TRACE-2058: Mixed tape signs','\\section{Mixed tape signs')
Path('section.new.tex').write_text(v)
patch(p,t,t[:a]+v+t[b:],'trace2055-2058-tex.patch')
