from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:150]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={c['id']:c for c in data['claims']};u=t
def source(n):return by[f'BGS-TRACE-{n}']['source']
for n in (2045,2046,2048):
 c=by[f'BGS-TRACE-{n}']; j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 if n in (2045,2048):
  key='dependencies';old=c[key];new=old+['BGS-TRACE-'+('1793' if n==2045 else '1979')]
  a='"'+key+'": '+json.dumps(old,indent=2).replace('\n','\n      ');b='"'+key+'": '+json.dumps(new,indent=2).replace('\n','\n      ');v=one(v,a,b);c[key]=new
 a=c['boundary']
 if n==2045:b=a.replace('(full product for blocks with repeat entries)','(full product when every block has a repeated entry)')
 elif n==2046:b=a.replace('fixed all-degree balanced design errors superpolynomial and true conditioned pulse trace moments Gaussian','all fixed-degree operator design errors superpolynomial and true conditioned marked trace mixed moments Gaussian; the ungauged translated pulse retains balanced/radial moments only').replace('At each fixed prescribed degree and sufficiently large fixed K','At each fixed prescribed degree, uniformly for K above a degree-dependent fixed threshold')
 else:b=a.replace('At every fixed balanced degree','At every fixed balanced degree and all sufficiently large odd dimensions')
 v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b;u=u[:j]+v+u[end:]
patch(p,t,u,'trace2045-2048-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2045,2049):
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
# Preserve original 2045 primary and its dated correction; move the correction to the beginning of its maintained TeX.
p=source(2046);t=(root/p).read_text();v=t
v=one(v,'**Companion to TRACE-2043 / TRACE-2046 candidate.**','**Scope.**')
v=one(v,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
v=one(v,'These are exactly the admissible constant, high-character and low-bit weights from §2.','These are exactly the admissible constant, high-character and low-bit weights from §2 (take the high projector index to be the negative of the coefficient in the displayed character).')
patch(p,t,v,'trace2046-source.patch')
p=source(2048);t=(root/p).read_text();v=t
v=one(v,'**TRACE-2048 candidate.**','**Scope.**')
v=one(v,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
v=one(v,'[the polynomial native pairing proof, §§3–4]','[TRACE-1979, the polynomial native pairing proof, §§3–4]')
patch(p,t,v,'trace2048-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text()
a=t.index('% Dirac proof source SHA256: 2ef9530f');b=t.index('% Dirac proof source SHA256: 78297952',a);s=t[a:b];v=s
v=one(v,'Registry: BGS-TRACE-2045 (provisional). Scope.','Scope. An alternative proof of the earlier all-level projective independence theorem (TRACE-1474), with an exact mixed charge-degree formula.')
v=one(v,'This removes the dimension separation requirement for simultaneous', 'The earlier theorem already removed the dimension separation requirement for simultaneous')
v=one(v,r'\textbf{Companion to TRACE-2043 / TRACE-2046 candidate.}',r'\textbf{Scope.}')
v=one(v,r'\textbf{TRACE-2048 candidate.}',r'\textbf{Scope.}')
# Add early qualification of prior scope while retaining historical correction.
v=one(v,'These are exactly the admissible constant, high-character and low-bit weights', 'These are exactly the admissible constant, high-character and low-bit weights') if False else v
# The manuscript wraps this prose across lines.
needle='These are exactly the admissible constant, high-character and low-bit\nweights from'
if needle in v:v=one(v,needle,'The high projector index is the negative of the displayed character coefficient. These are exactly the admissible constant, high-character and low-bit\nweights from')
needle='the\npolynomial native pairing proof,'
if v.count(needle)==1:v=one(v,needle,'TRACE-1979, the polynomial native pairing proof,')
v=re.sub(r'(\\subsection\{)[0-9]+\. ',r'\1',v)
Path('section.new.tex').write_text(v)
patch(p,t,t[:a]+v+t[b:],'trace2045-2048-tex.patch')
