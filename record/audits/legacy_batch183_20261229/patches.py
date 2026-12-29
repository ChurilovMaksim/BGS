from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={x['id']:x for x in data['claims']};u=t
odd='mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md'
three='mathematics/fixed-map/native_three_letter_cyclotomic_density.md'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
for n in (2037,2038,2040):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 if n==2037:
  fields={'proof_dependencies':c['proof_dependencies']+[odd,three],'external_dependencies':['EXT-POPESCU-2023'],'dependencies':c['dependencies']+['BGS-FM-008']}
  for key,new in fields.items():
   old=c[key];a='"'+key+'": '+json.dumps(old,indent=2).replace('\n','\n      ');b='"'+key+'": '+json.dumps(new,indent=2).replace('\n','\n      ')
   v=one(v,a,b);c[key]=new
  a=c['boundary'];b=a.replace('odd composite L, h>=3','odd L>=3 (including composite), odd h>=3')
 elif n==2038:
  a=c['boundary'];b=a.replace('of any fixed rank d, every fixed','of any fixed rank d and any predetermined passive unitary/frame, every fixed').replace('If marked weak resonance law holds, corresponding interior all-order factorial moments converge.','If the marked weak resonance law holds, corresponding interior all-order factorial moments converge; closed weak Sine2 with a prepared port supplies the forward law at every fixed rank via TRACE2025/2036 part 1, not an inverse arbitrary-rank theorem.')
 else:
  a=c['boundary'];b=a.replace('uniform positive macroloss with inverse-power remainder','uniform positive macroloss at each fixed degree and separation with inverse-power remainder')
 v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace2037-2040-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in (2037,2038,2039,2040):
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
p=source(2037);t=(root/p).read_text();u=t
u=one(u,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
u=one(u,r"\(D'=PDP^*=T_N(4h,3h)\) up to scalar",r"\(D'=PDP^*=T_N(4h,3h)\) by the exact raw covariance (odd trace/algebraic rigidity proof (10.1))")
u=one(u,'The same Lindemann–Weierstrass argument therefore transfers its nonvanishing','Lindemann–Weierstrass (EXT-POPESCU-2023, Theorem 3.2; no spectral-simplicity assumption is used) therefore transfers its nonvanishing')
patch(p,t,u,'trace2037-source.patch')
p='mathematics/fixed-map/resonant_jacobi_block_restoration_general.md';t=(root/p).read_text();u=t
u=one(u,'same Lindemann–Weierstrass transfer and left-Haar-translation','same Lindemann–Weierstrass transfer (EXT-POPESCU-2023, Theorem 3.2) and left-Haar-translation')
patch(p,t,u,'trace2037-companion.patch')
p=source(2038);t=(root/p).read_text();u=t
u=one(u,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
u=one(u,'**TRACE-2038 candidate.**','**Theorem.**')
u=one(u,'TRACE-2036 and (1) upgrade the weak resonance law','TRACE-2025 supplies the prepared marked closed law, TRACE-2036 part 1 supplies its forward weak resonance law for every fixed rank, and (1) upgrades that law')
u=one(u,'every deterministic orthogonal partition','each predetermined deterministic orthogonal partition')
u=one(u,'by TRACE-2036. Each compactly','by TRACE-2025 and the forward direction in TRACE-2036 part 1 (the inverse direction there is rank one only). Each compactly')
patch(p,t,u,'trace2038-source.patch')
p=source(2040);t=(root/p).read_text();u=t
u=one(u,'Scope-limited analytic proof and finite checks; independent review completed, integrated CI separate.','The analytic proof and finite constituent verification are distinct.')
u=one(u,'Fix a positive separation epsilon and any smooth compact test','Fix the balanced degree k and a positive separation epsilon, and take any smooth compact test')
u=one(u,'Here the constants need not be uniform as epsilon→0','Here the constants may depend on the fixed degree k and need not be uniform as epsilon→0')
patch(p,t,u,'trace2040-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();j=t.index('% Dirac proof source SHA256: fdfc11d73d909ea1deb1ee490ba4329308450b3e9739361c079490630faa25c8');end=t.index('% Dirac proof source SHA256: 5c02939cd205e79af88751016655771206b00d1c68910eb43fe9c78e388c8af4',j);s=t[j:end];u=s
u=one(u,r"\(D'=PDP^*=T_N(4h,3h)\) up to scalar",r"\(D'=PDP^*=T_N(4h,3h)\) by the exact raw covariance (odd trace/algebraic rigidity proof (10.1))")
u=one(u,'The same Lindemann--Weierstrass argument therefore transfers its\nnonvanishing','Lindemann--Weierstrass (EXT-POPESCU-2023, Theorem 3.2; no spectral-simplicity assumption is used) therefore transfers its nonvanishing')
u=one(u,'same\nLindemann--Weierstrass transfer and left-Haar-translation','same Lindemann--Weierstrass transfer (EXT-POPESCU-2023, Theorem 3.2) and left-Haar-translation')
u=one(u,r'\textbf{TRACE-2038 candidate.}',r'\textbf{Theorem.}')
u=one(u,'TRACE-2036 and (1) upgrade the weak resonance\nlaw','TRACE-2025 supplies the prepared marked closed law, TRACE-2036 part 1 supplies its forward weak resonance law for every fixed rank, and (1) upgrades that law')
u=one(u,'every deterministic\northogonal\npartition','each predetermined deterministic orthogonal\npartition')
u=one(u,r'by TRACE-2036. Each',r'by TRACE-2025 and the forward direction in TRACE-2036 part 1 (the inverse direction there is rank one only). Each')
u=one(u,'subsection{Translation generation and exact-character macroloss at all orders}',r'\section{Translation generation and exact-character macroloss at all orders}')
u=one(u,'The support condition alone bounds the test $b$;','The constants may depend on the fixed degree and separation. The support condition alone bounds the test $b$;')
for pattern in [r'\\tag\{[^}]+\}',r'\\label\{[^}]+\}']:
 if re.findall(pattern,s)!=re.findall(pattern,u):raise ArithmeticError(pattern)
patch(p,t,t[:j]+u+t[end:],'trace2037-2040-tex.patch')
Path('section.new.tex').write_text(u)
