from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={x['id']:x for x in data['claims']};u=t
odd='mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
for n in (2023,2024):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 old=c['proof_dependencies'];new=old+[odd]
 a='"proof_dependencies": '+json.dumps(old,indent=2).replace('\n','\n      ');b='"proof_dependencies": '+json.dumps(new,indent=2).replace('\n','\n      ')
 v=one(v,a,b);c['proof_dependencies']=new
 if n==2024:
  a=c['dependency_scope'];b=a.replace('fixed N literal word freeness prior.','fixed nonzero algebraic coupling, N→∞ word freeness prior.')
  v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['dependency_scope']=b
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace2023-2024-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in (2023,2024):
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
p=source(2023);t=(root/p).read_text();u=t
u=one(u,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
u=one(u,r'By exact native bare covariance, \(M_N^*T_lM_N=T_{S^{-1}l}\), up to an irrelevant character if rephased, where',r'By the exact native bare covariance and trace orthogonality (odd trace/algebraic rigidity proof (10.1)--(10.2)), \(M_N^*T_lM_N=T_{S^{-1}l}\) in this raw convention, where')
u=one(u,'A lower gap uniform in phase is false.','A positive lower bound for the gap uniform over nonzero algebraic kick parameters approaching zero is therefore false at those dimensions.')
u=one(u,'EXT-POPESCU-2023 Theorem 3.2) makes its value nonzero','the independently reviewed EXT-POPESCU-2023 Theorem 3.2; no spectral-simplicity assumption on the kick or the propagator is used) makes its value nonzero')
patch(p,t,u,'trace2023-source.patch')
p=source(2024);t=(root/p).read_text();u=t
u=one(u,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
u=one(u,'The exact metaplectic covariance of M_N for this cat is compatible with ordinary integer Weyls (the off-diagonal entries are even and diagonals odd);','The exact metaplectic covariance of M_N for this cat (odd trace/algebraic rigidity proof (5.1), (10.1)--(10.2)) is compatible with ordinary integer Weyls (the off-diagonal entries are even and diagonals odd);')
patch(p,t,u,'trace2024-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text()
j=t.index('% Dirac proof source SHA256: c24675e0be43d1e0435ab9a60ea1fb9019ea7b0e733a29ef6760ec035cb73bbb')
end=t.index('% Dirac proof source SHA256: 86f8cc9aba9731373acfa9c3b0a238d4f9efe5d2e1c2bb59976c69201df9da1f',j)
s=t[j:end];u=s
u=one(u,r'By exact'+'\nnative bare covariance, '+r'\(M_N^*T_lM_N=T_{S^{-1}l}\), up to an irrelevant'+'\ncharacter if rephased, where',r'By the exact native bare covariance and trace orthogonality (odd trace/algebraic rigidity proof (10.1)--(10.2)), \(M_N^*T_lM_N=T_{S^{-1}l}\) in this raw convention, where')
u=one(u,'A lower gap uniform in phase is false.','A positive lower bound for the gap uniform over nonzero algebraic kick parameters approaching zero is therefore false at those dimensions.')
u=one(u,'EXT-POPESCU-2023 Theorem 3.2) makes its value nonzero','the independently reviewed EXT-POPESCU-2023 Theorem 3.2; no spectral-simplicity assumption on the kick or the propagator is used) makes its value nonzero')
u=one(u,'The cat has odd diagonals and even off-diagonals, so ordinary integer Weyls respect its covariance with their own midpoint phases.','The exact bare covariance and ordinary Weyl convention (odd trace/algebraic rigidity proof (5.1), (10.1)--(10.2)) apply here: the cat has odd diagonals and even off-diagonals, so ordinary integer Weyls respect its covariance with their own midpoint phases.')
for pattern in [r'\\tag\{[^}]+\}',r'\\label\{[^}]+\}']:
 if re.findall(pattern,s)!=re.findall(pattern,u):raise RuntimeError(pattern)
patch(p,t,t[:j]+u+t[end:],'trace2023-2024-tex.patch')
Path('section.new.tex').write_text(u)
