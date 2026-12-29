from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={x['id']:x for x in data['claims']};u=t
odd='mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md'
target='record/remaining_breakthrough_task_20261021.md'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
for n in (2029,2030):
 c=by[f'BGS-TRACE-{n}'];j=u.index('"id": "'+c['id']+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 fields={'proof_dependencies':c['proof_dependencies']+[odd if n==2029 else target]}
 if n==2029:fields['external_dependencies']=['EXT-POPESCU-2023']
 if n==2030:fields['dependencies']=c['dependencies']+['BGS-TRACE-1914']
 for key,new in fields.items():
  old=c[key];a='"'+key+'": '+json.dumps(old,indent=2).replace('\n','\n      ');b='"'+key+'": '+json.dumps(new,indent=2).replace('\n','\n      ')
  v=one(v,a,b);c[key]=new
 if n==2030:
  a=c['boundary'];b=a.replace('any sub-Heisenberg r,M with alpha+beta>1, eventual good-probe event: computable crowding flag either gives polynomial actual divergence of one fixed admissible positive factorial statistic (refuting all-order signed criterion on tower)','sub-Heisenberg r,M at fixed exponents alpha,beta with alpha+beta>1 and a predetermined passive unitary/input frame, eventual good-probe event: failing crowding flag certifies a polynomial excess of one fixed admissible positive factorial statistic (an infinite failing subsequence refutes all-order signed criterion on tower)')
  v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace2029-2030-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
fields=set()
for n in (2029,2030):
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
p=source(2029);t=(root/p).read_text();u=t
u=one(u,'Scoped mathematical and finite verification; integrated exact-head checks remain required.','The analytic proof and finite constituent verification are distinct.')
u=one(u,'An overall Weyl rephasing in the first equality does not affect the argument.','The raw covariance in the odd trace/algebraic rigidity proof (10.1) is exact; an overall rephasing would not affect the block permutation.')
patch(p,t,u,'trace2029-source.patch')
p='mathematics/fixed-map/native_three_letter_cyclotomic_density.md';t=(root/p).read_text();u=t
u=one(u,r'\(PDP^*=T_N(4h,3h)\) up to scalar.',r'\(PDP^*=T_N(4h,3h)\) by the exact raw covariance (odd trace/algebraic rigidity proof (10.1)).')
u=one(u,'nonzero algebraic-time rank transfer and identification','nonzero algebraic-time rank transfer (Lindemann–Weierstrass, EXT-POPESCU-2023 Theorem 3.2) and identification')
patch(p,t,u,'trace2029-three-companion.patch')
p='mathematics/fixed-map/native_five_nine_two_observer_density.md';t=(root/p).read_text();u=t
u=one(u,r'This does not claim that nine is the smallest single alphabet that works, or classify \(K=3\).',r'This uniform threshold is not the smallest individual working alphabet; the three-letter theorem below handles \(K=3\) separately.')
u=one(u,r'exponential-polynomial rank transfer at nonzero algebraic \(s\),',r'exponential-polynomial rank transfer at nonzero algebraic \(s\) (Lindemann–Weierstrass, EXT-POPESCU-2023 Theorem 3.2),')
patch(p,t,u,'trace2029-five-nine-companion.patch')
p=source(2030);t=(root/p).read_text();u=t
u=one(u,'The maximand is a real trigonometric polynomial.','The maximand is a real trigonometric polynomial. All threshold tests here are exact inequalities on the supplied record; no bit-complexity or finite-precision decision theorem at equality is claimed.')
u=one(u,r'\(\sum c_j^2/N\) is bounded above by the actual normalized number of ordered pairs at unfolded distance at most one (including the diagonal). Thus failure also certifies polynomial growth of the true positive Planck mass: the Poisson kernel at \(e^{-s/N}\), \(s>0\) fixed, is bounded below by \(c_sN\) on such pairs.',r'\(\sum_j c_j^2/N\) is bounded above by \(N^{-1}\#\{(i,j):|x_i-x_j|_N\le1\}\), including diagonal labels. Thus failure also certifies polynomial growth of the full normalized positive Planck mass (TRACE-1914 (5)), \(S_N(s)=N^{-2}\sum_{m\in\mathbb Z}e^{-s|m|/N}|\operatorname{Tr}U^m|^2\): the Poisson kernel at \(e^{-s/N}\), \(s>0\) fixed, is bounded below by \(c_sN\) on such pairs. In particular \(S_N(s)\ge c_s\sum_j c_j^2/N\).')
patch(p,t,u,'trace2030-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();j=t.index('% Dirac proof source SHA256: 72eaf8874ef958560edc3cd302c8c5e18a781ba3be1d0df1d089e0bd0ff25c0a');end=t.index('% Dirac proof source SHA256: 9a0e577417fa51f612a88b84f11f9f35b75f56a343418e44f49a215f96062093',j);s=t[j:end];u=s
u=one(u,'An overall Weyl rephasing in the first equality does not affect the\nargument.','The raw covariance in the odd trace/algebraic rigidity proof (10.1) is exact; an overall rephasing would not affect the block permutation.')
u=one(u,r'\(PBP^*=D=Z^h\), and \(PDP^*=T_N(4h,3h)\) up to scalar.',r'\(PBP^*=D=Z^h\), and \(PDP^*=T_N(4h,3h)\) by the exact raw covariance (odd trace/algebraic rigidity proof (10.1)).')
u=one(u,'This\ndoes not claim that nine is the smallest single alphabet that works, or\nclassify \\(K=3\\).',r'This uniform threshold is not the smallest individual working alphabet; the three-letter theorem below handles \(K=3\) separately.')
u=one(u,r'algebraic \(s\), and Haar identification from every mixed tensor then',r'algebraic \(s\) (Lindemann--Weierstrass, EXT-POPESCU-2023 Theorem 3.2), and Haar identification from every mixed tensor then')
u=one(u,'nonzero algebraic-time\nrank transfer and identification','nonzero algebraic-time rank transfer (Lindemann--Weierstrass, EXT-POPESCU-2023 Theorem 3.2) and identification')
u=one(u,'The maximand is a real trigonometric polynomial.','The maximand is a real trigonometric polynomial. All threshold tests here are exact inequalities on the supplied record; no bit-complexity or finite-precision decision theorem at equality is claimed.')
u=one(u,r'\(\sum c_j^2/N\) is bounded above by the actual normalized number of ordered pairs at unfolded distance at most one (including the diagonal). Thus failure also certifies polynomial growth of the true positive Planck mass: the Poisson kernel at \(e^{-s/N}\), \(s>0\) fixed, is bounded below by \(c_sN\) on such pairs.',r'\(\sum_j c_j^2/N\) is bounded above by \(N^{-1}\#\{(i,j):|x_i-x_j|_N\le1\}\), including diagonal labels. Thus failure also certifies polynomial growth of the full normalized positive Planck mass (TRACE-1914 (5)), \(S_N(s)=N^{-2}\sum_{m\in\mathbb Z}e^{-s|m|/N}|\operatorname{Tr}U^m|^2\): the Poisson kernel at \(e^{-s/N}\), \(s>0\) fixed, is bounded below by \(c_sN\) on such pairs. In particular \(S_N(s)\ge c_s\sum_j c_j^2/N\).')
for pattern in [r'\\tag\{[^}]+\}',r'\\label\{[^}]+\}']:
 if re.findall(pattern,s)!=re.findall(pattern,u):raise ArithmeticError(pattern)
patch(p,t,t[:j]+u+t[end:],'trace2029-2030-tex.patch')
Path('section.new.tex').write_text(u)
