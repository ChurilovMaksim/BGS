from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6';pref='mathematics/fixed-map/'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={x['id']:x for x in data['claims']};u=t
odd='mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
direct={1995:([1380],[]),1996:([1917],[odd]),1997:([],[]),1998:([1107],[odd])}
for n,(ids,paths) in direct.items():
 cid=f'BGS-TRACE-{n}';j=u.index('"id": "'+cid+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 for key,new in [('dependencies',[f'BGS-TRACE-{x:03}' for x in ids]),('proof_dependencies',paths)]:
  if not new:continue
  old=by[cid][key]
  if set(old)&set(new):raise ValueError((n,key,new))
  pat='"'+key+'": '+json.dumps(old,indent=2).replace('\n','\n      ')
  repl='"'+key+'": '+json.dumps(old+new,indent=2).replace('\n','\n      ')
  v=one(v,pat,repl);by[cid][key]=old+new
 if n in [1995,1997]:
  a=by[cid]['boundary']
  b=a.replace('native iid bounded','native independent bounded mean-zero') if n==1995 else a.replace('one row covers h^d original exact calendars','one row covers h^d original exact calendar-label arrays before sign-distinct deletion')
  v=one(v,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));by[cid]['boundary']=b
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace1995-1998-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};done=set();active=set()
def dfs(x):
 if x in active:raise ValueError(x)
 if x in done:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);done.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(1995,1999):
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
Path('prior-dependency-diff.txt').write_text('\n'.join(diff));print('graph',len(done),'pins',len(hashes),'modified',len(diff))
for n in range(1995,1999):
 p=source(n);t=(root/p).read_text();u=t
 if n==1995:
  u=one(u,'full native iid phase logarithmic window','full native independent-phase logarithmic window')
  u=one(u,'(frozen SHA75b07093…)','(TRACE1987; original archival SHA-256 prefix `75b07093`)')
  u=one(u,'exact dbf4ab02…','(TRACE1984; original archival SHA-256 prefix `dbf4ab02`)')
  u=one(u,'or the fixed compact Heisenberg-band weights of the sharp linear canonical theorem','or the fixed compact Heisenberg-band weights of the sharp linear canonical theorem, taken in their continuous representatives with the stated measure-valued second derivative bounds')
 if n==1996:
  u=one(u,'reviewed arbitrary-polynomial unbalanced theorem SHA c4d9a6eb… .','reviewed arbitrary-polynomial unbalanced theorem TRACE1988.')
  u=one(u,'full polynomial theorem SHA43e3a0c2…','full polynomial theorem TRACE1990')
  u=one(u,'exact mixed-sign gap (SHA81ec9328…)','exact mixed-sign gap TRACE1964')
  u=one(u,'squeezed AQ/operator','squeezed AW/operator')
  u=one(u,'The resulting real relation uses F_ε(z)=v0·[(G_0^{ε v})_*X_{θ1}−X_{θ1}](z)',r'The resulting real relation uses \(F_\varepsilon(z)=v_0\cdot[(G_0^{\varepsilon v})_*X_{\theta_1}-X_{\theta_1}](z)\)')
  u=one(u,'Exact mixed-sign native affine gap/class invariants SHA81ec9328c25d1d5b4c10e190733b609a4aee9e9e7d6d8eeb2cdcaad1501b9b92','Exact mixed-sign native affine gap/class invariants TRACE1964 (archival SHA-256 `81ec9328c25d1d5b4c10e190733b609a4aee9e9e7d6d8eeb2cdcaad1501b9b92`)')
  u=one(u,'exact polynomial-spacing right-generator finite-difference echo SHA c4d9a6eb9190a94cebfdf261ec369a7344abb22d43ba477d731d6d233000cafb','exact polynomial-spacing right-generator finite-difference echo TRACE1988 (archival SHA-256 `c4d9a6eb9190a94cebfdf261ec369a7344abb22d43ba477d731d6d233000cafb`)')
  u=one(u,'reviewed full polynomial paired sine residual/log-gap theorem SHA43e3a0c2487b065d30e7a8e4c43a05fa573e76a2f6bc3a634a05da5fb488fbf7,','full polynomial paired sine residual/log-gap theorem TRACE1990 (archival SHA-256 `43e3a0c2487b065d30e7a8e4c43a05fa573e76a2f6bc3a634a05da5fb488fbf7`), exact ordinary Weyl calculus (odd trace/algebraic rigidity proof §§2,5,10), TRACE1917 native stripe,')
 if n==1997:
  u=one(u,'full-polynomial mixed-sign subgroup theorem SHA9ec6d1eb…','full-polynomial mixed-sign subgroup theorem TRACE1996')
  u=one(u,'each specified congruence center is the union of **exactly h^d distinct original signed total-hop calendars**:', 'before imposing the full-record sign-distinct event F, each specified congruence center is the union of **exactly h^d distinct original signed total-hop calendar-label arrays**:')
  u=one(u,'The raw bounded or tiny signed score above sums all these original paths coherently, with exact underlying mod-N zero/sign-repeat deletion retained.','The raw bounded or tiny signed score above sums the surviving original paths coherently, with exact underlying mod-N zero/sign-repeat deletion retained. The cardinality h^d does not count surviving sign-distinct arrays or nonzero physical paths.')
  u=one(u,'Full polynomial signed mixed-row gap SHA9ec6d1eb8abb84ed0494a7606a2d79f456a73b4f00a51e7cdf75971769c75a39; exact original signed-incidence/async window theorem SHA85c0fab59a0e7507726bde93e9f4ce9d8ee6be4e27ef8122ae5431a491a7c413','Full polynomial signed mixed-row gap TRACE1996 (archival SHA-256 `9ec6d1eb8abb84ed0494a7606a2d79f456a73b4f00a51e7cdf75971769c75a39`); exact original signed-incidence/async window theorem (archival SHA-256 `85c0fab59a0e7507726bde93e9f4ce9d8ee6be4e27ef8122ae5431a491a7c413`)')
 if n==1998:
  u=one(u,'TRACE1973 actual finite Weyl support/covariance;','TRACE1973 and exact odd trace/algebraic rigidity proof (2.4), (10.1)–(10.2) for actual finite Weyl support/covariance;')
  u=one(u,'Independent analytic review must include character estimates, the crucial new depth-resolved gap bound, pole jumps incl actual eigenvalues at antipodes, higher moment exponents, and full bad-bin transfer.','The analytic ingredients are the character estimates, depth-resolved gap bound, pole jumps including actual eigenvalues at antipodes, higher moment exponents, and full bad-bin transfer.')
 if t!=u:patch(p,t,u,f'trace{n}-source.patch')
p=pref+'native_cubic_stationary_phase_sharper_cayley_factorial_corridor.md';t=(root/p).read_text();u=t
u=one(u,'Independent review must check logarithm modulo prime powers, content splitting, integrality of Taylor terms, discriminant center count even for degenerate cases, and all exponents.','The analytic ingredients are the logarithm modulo prime powers, content splitting, integrality of Taylor terms, discriminant center count including degenerate cases, and the resulting exponents.')
patch(p,t,u,'trace1998-companion.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();out=t;parts=[]
for n in reversed(range(1995,1999)):
 j=re.search(r'^\\section\{[^\n]+?\}\\label\{bgs-'+str(n)+r'-0-',out,re.M).start();end=out.index('\n\\section{',j+1);s=out[j:end];u=s
 if n==1995:
  u=one(u,'full native iid phase logarithmic window','full native independent-phase logarithmic window')
  u=one(u,r'(frozen SHA75b07093\ldots)','(TRACE1987)')
  u=one(u,r'exact dbf4ab02\ldots{}','(TRACE1984)')
  u=one(u,'or the fixed compact Heisenberg-band weights of the sharp linear canonical theorem','or the fixed compact Heisenberg-band weights of the sharp linear canonical theorem, taken in their continuous representatives with the stated measure-valued second derivative bounds')
 if n==1996:
  u=one(u,r'reviewed arbitrary-polynomial unbalanced theorem SHA c4d9a6eb\ldots{} .','reviewed arbitrary-polynomial unbalanced theorem TRACE1988.')
  u=one(u,r'unitary V\_B,D\_B, D\_B\^{}N=I, scalar commutator of D\_B and V\_B\^{}\{-1\}D\_BV\_B. Put V=V\_A\ensuremath{\otimes}V\_B,D0=D\_A\ensuremath{\otimes}D\_B, ',r'unitaries \(V_B,D_B\) with \(D_B^N=I\) and a scalar group commutator of \(D_B\) and \(V_B^{-1}D_BV_B\). Set \(V=V_A\otimes V_B\) and \(D_0=D_A\otimes D_B\), and put ')
  u=one(u,r'full polynomial theorem SHA43e3a0c2\ldots{}','full polynomial theorem TRACE1990')
  u=one(u,r'exact mixed-sign gap (SHA81ec9328\ldots)','exact mixed-sign gap TRACE1964')
  u=one(u,r'The resulting real relation uses F\_\ensuremath{\varepsilon}(z)=v0\ensuremath{\cdot}\href{z}{(G\_0\^{}\{\ensuremath{\varepsilon} v\})\_*X\_\{\ensuremath{\theta}1\}\ensuremath{-}X\_\{\ensuremath{\theta}1\}}',r'The resulting real relation uses \(F_\varepsilon(z)=v_0\cdot[(G_0^{\varepsilon v})_*X_{\theta_1}-X_{\theta_1}](z)\)')
  # Existing TeX may have already normalized the AQ typo.
  if 'squeezed AQ/operator' in u:u=one(u,'squeezed AQ/operator','squeezed AW/operator')
  u=one(u,r'Exact mixed-sign native affine gap/class invariants SHA\nolinkurl{81ec9328c25d1d5b4c10e190733b609a4aee9e9e7d6d8eeb2cdcaad1501b9b92}','Exact mixed-sign native affine gap/class invariants TRACE1964')
  u=one(u,r'exact polynomial-spacing right-generator finite-difference echo SHA \nolinkurl{c4d9a6eb9190a94cebfdf261ec369a7344abb22d43ba477d731d6d233000cafb}','exact polynomial-spacing right-generator finite-difference echo TRACE1988')
  u=one(u,r'reviewed full polynomial paired sine residual/log-gap theorem SHA\nolinkurl{43e3a0c2487b065d30e7a8e4c43a05fa573e76a2f6bc3a634a05da5fb488fbf7},','full polynomial paired sine residual/log-gap theorem TRACE1990, exact ordinary Weyl calculus (odd trace/algebraic rigidity proof §§2,5,10), TRACE1917 native stripe,')
 if n==1997:
  u=one(u,r'full-polynomial mixed-sign subgroup theorem SHA9ec6d1eb\ldots{}','full-polynomial mixed-sign subgroup theorem TRACE1996')
  u=one(u,r'each specified congruence center is the union of \textbf{exactly h\^{}d distinct original signed total-hop calendars}:',r'before imposing the full-record sign-distinct event \(F\), each specified congruence center is the union of \textbf{exactly \(h^d\) distinct original signed total-hop calendar-label arrays}:')
  u=one(u,'The raw bounded or tiny signed score above sums all these original paths coherently, with exact underlying mod-N zero/sign-repeat deletion retained.',r'The raw bounded or tiny signed score above sums the surviving original paths coherently, with exact underlying mod-N zero/sign-repeat deletion retained. The cardinality \(h^d\) does not count surviving sign-distinct arrays or nonzero physical paths.')
  u=one(u,r'Full polynomial signed mixed-row gap SHA\nolinkurl{9ec6d1eb8abb84ed0494a7606a2d79f456a73b4f00a51e7cdf75971769c75a39}; exact original signed-incidence/async window theorem SHA\nolinkurl{85c0fab59a0e7507726bde93e9f4ce9d8ee6be4e27ef8122ae5431a491a7c413}','Full polynomial signed mixed-row gap TRACE1996; exact original signed-incidence/async window theorem TRACE1966')
 if n==1998:
  u=one(u,'TRACE1973 actual finite Weyl support/covariance;','TRACE1973 and exact odd trace/algebraic rigidity proof (2.4), (10.1)--(10.2) for actual finite Weyl support/covariance;')
  j0=u.index('where \\(c,\\widetilde c\\) are fixed character coefficients')
  j1=u.index('When nonzero, its modulus',j0)
  u=u[:j0]+r'Here \(c,\widetilde c\) are fixed character coefficients modulo \(p^K\), while \(b\) is the unit additive frequency (up to sign). The exact factorizations are \((v+p^{\ell-r}t)/v=1+p^{\ell-r}t/v\) and \((x_0+a+p^\ell t)/(x_0+a)=1+p^\ell t/(x_0+a)\). '+u[j1:]
  u=one(u,'Independent analytic review must include character estimates, the crucial new depth-resolved gap bound, pole jumps incl actual eigenvalues at antipodes, higher moment exponents, and full bad-bin transfer.','The analytic ingredients are the character estimates, depth-resolved gap bound, pole jumps including actual eigenvalues at antipodes, higher moment exponents, and full bad-bin transfer.')
 assert re.findall(r'\\tag\{[^}]+\}',u)==re.findall(r'\\tag\{[^}]+\}',s)
 assert re.findall(r'\\label\{[^}]+\}',u)==re.findall(r'\\label\{[^}]+\}',s)
 out=out[:j]+u+out[end:];parts.insert(0,u)
patch(p,t,out,'trace1995-1998-tex.patch')
section='\n'.join(parts);section='\\begingroup\n\\setlength{\\emergencystretch}{6em}\n'+section[:section.rindex('\\endgroup')+len('\\endgroup')]+'\n';Path('section.new.tex').write_text(section)
