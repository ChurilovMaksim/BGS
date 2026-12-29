from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6';pref='mathematics/fixed-map/'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={x['id']:x for x in data['claims']};u=t
odd='mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md';rad=pref+'physical_arithmetic_radical_suppression_20261204.md'
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
direct={1989:([1917],[odd]),1990:([1917],[odd]),1991:([1613,1763,1897],[odd,rad])}
for n,(ids,paths) in direct.items():
 cid=f'BGS-TRACE-{n}';j=u.index('"id": "'+cid+'"');end=u.index('"id": "BGS-TRACE-'+str(n+1)+'"',j);s=u[j:end];v=s
 for key,new in [('dependencies',[f'BGS-TRACE-{x:03}' for x in ids]),('proof_dependencies',paths)]:
  old=by[cid][key]
  if set(old)&set(new):raise ValueError((n,key,new))
  pat='"'+key+'": '+json.dumps(old,indent=2).replace('\n','\n      ')
  repl='"'+key+'": '+json.dumps(old+new,indent=2).replace('\n','\n      ')
  v=one(v,pat,repl);by[cid][key]=old+new
 u=u[:j]+v+u[end:]
patch(p,t,u,'trace1989-1991-dependencies.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};done=set();active=set()
def dfs(x):
 if x in active:raise ValueError(x)
 if x in done:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);done.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(1989,1993):
 c=by[f'BGS-TRACE-{n}'];fields.add(c['source'])
 for key in ['verifiers','proof_dependencies','formalization','evidence']:fields.update(c.get(key,[]))
 for dep in c['dependencies']:
  r=by[dep];fields.add(r['source']);fields.update(r.get('proof_dependencies') or [])
fields.add('literature/metadata_audit.json')
hashes={};diff=[]
for f in sorted(fields):
 old=subprocess.check_output(['git','-C',str(root),'show',f'{base}:{f}']);new=(root/f).read_bytes()
 hashes[f]={'main':hashlib.sha256(old).hexdigest(),'union':hashlib.sha256(new).hexdigest()}
 if old!=new:diff.append(subprocess.check_output(['git','-C',str(root),'diff',base,'--',f],text=True))
Path('source-scope-hashes.json').write_text(json.dumps({'origin_main':base,'paths':hashes},indent=2)+'\n')
Path('prior-dependency-diff.txt').write_text('\n'.join(diff));print('graph',len(done),'pins',len(hashes),'modified',len(diff))
for n in range(1989,1993):
 p=source(n);t=(root/p).read_text();u=t
 if n==1989:
  u=one(u,'stable subgroup spectator theorem SHA527e043a…','stable subgroup spectator theorem TRACE1982')
  u=one(u,'(e.g. canonical fixed-model symmetry theorem and native degree-zero Weyl convention)','(exact odd trace and algebraic rigidity proof §§2, 5, 10)')
  u=one(u,'reviewed stable polynomial subgroup spectator+coset gauge theorem SHA527e043ab278779acd694d56f27f088cd9dd1738a2442cd75e7c08917e4fd7e6','stable polynomial subgroup spectator and coset gauge theorem TRACE1982 (original archival SHA-256 `527e043ab278779acd694d56f27f088cd9dd1738a2442cd75e7c08917e4fd7e6`)')
 if n==1990:
  u=re.sub(r'(\$[^$\n]+\$)(?=[A-Za-z(])',r'\1 ',u)
  u=one(u,'We prove the balanced extension beyond the squeezed $h=o(N^{3/5})$ range.','We prove the balanced extension beyond the squeezed endpoint $h=o(N^{2/3})$ of TRACE1989.')
  u=one(u,'Maintained native signed Weyl/transpose calculus, actual pair invariant uniqueness','Maintained native signed Weyl/transpose calculus (exact odd trace and algebraic rigidity proof §§2, 5, 10), actual pair invariant uniqueness TRACE1917')
  u=one(u,'independently reviewed squeezed frame/per-chart drift source SHA49e6d984… and iterated exact quantum echo SHA c4d9a6eb… .','squeezed frame and per-chart drift TRACE1989 and iterated exact quantum echo TRACE1988 (archival SHA-256 prefixes `49e6d984` and `c4d9a6eb`, respectively).')
 if n==1991:
  u=one(u,'At every generic 5∤h, the resulting retained score is exactly the static cyclic total seam on the complement of the k! collective permutations, up to exponential error.','For every clock with \\(5\\nmid h\\), the retained score agrees with the static cyclic total seam on the complement of the \\(k!\\) collective permutations, up to exponential error.')
  u=one(u,r'Indeed (H_k[N]\) is the same kernel of P_k(L^h) on the N_grid, integrally conjugate to the previous P_k(T^h).',r'Indeed \(H_k[N]\) is the kernel of \(P_k(L^h)\) on the \(N\)-torsion grid, integrally conjugate to the kernel of \(P_k(T^h)\).')
  u=one(u,'Previous exact proper-period difference fold and anti-periodic total fold, TRACE1458 exact 41 matrix lift, TRACE684 W17, TRACE1249 exact quantum diagonal pressure and pointwise bounds, TRACE1242 algebraic all-twist finite Fourier, actual physical quadratic polarization/autocorrelation source,','Previous exact proper-period difference fold TRACE1972 and anti-periodic total fold TRACE1985, actual cut and Bloch chronology TRACE1613/1763, TRACE1458 exact 41 matrix lift, TRACE684 W17, TRACE1249 exact quantum diagonal pressure, TRACE1897 pointwise modulus bound, TRACE1242 algebraic all-twist finite Fourier, exact odd trace and algebraic rigidity §§7–10 and physical arithmetic radical suppression §3 for bare quadratic polarization/autocorrelation,')
  u=one(u,'The number of improper x is at most O(m D_{m/2}) (use λ^{m/2} if odd m).',r'The number of improper roots is \(O(m\lambda^{m/2})\), since every proper divisor is at most \(m/2\).')
 if n==1992:
  u=one(u,'For example its one-spacing void is 36/41.','For example its unit-length void probability is \\(36/41\\); at one tooth spacing \\(a=41/5\\), the void probability is zero.')
 if t!=u:patch(p,t,u,f'trace{n}-source.patch')
p=pref+'native_stable_arithmetic_subgroup_squeezed_echo_endpoint_two_thirds.md';t=(root/p).read_text();u=t
u=one(u,'exact SHA49e6d9847bff6377570f8f759984cfe832fd3b678b96a96df1cc6cb96ead909d','(TRACE1989; original archival SHA-256 `49e6d9847bff6377570f8f759984cfe832fd3b678b96a96df1cc6cb96ead909d`)')
u=one(u,'exact iterative quantum echo theorem SHA c4d9a6eb9190a94cebfdf261ec369a7344abb22d43ba477d731d6d233000cafb','exact iterative quantum echo theorem TRACE1988 (original archival SHA-256 `c4d9a6eb9190a94cebfdf261ec369a7344abb22d43ba477d731d6d233000cafb`)')
patch(p,t,u,'trace1989-companion.patch')
# Matching localized TeX, preserve mathematical labels and tags.
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();out=t;parts=[]
for n in reversed(range(1989,1993)):
 j=re.search(r'^\\section\{[^\n]+?\}\\label\{bgs-'+str(n)+r'-0-',out,re.M).start();end=out.index('\n\\section{',j+1);s=out[j:end];u=s
 if n==1989:
  u=one(u,r'stable subgroup spectator theorem SHA527e043a\ldots:', 'stable subgroup spectator theorem TRACE1982:')
  u=one(u,r'support for h=o(N\^{}\{3/5\})',r'support for \texorpdfstring{\(h=o(N^{3/5})\)}{h=o(N to the power 3/5)}')
  u=one(u,r'High carriers beyond \ensuremath{\surd}N: exact sine difference',r'High carriers beyond \texorpdfstring{\(\sqrt N\)}{sqrt N}: exact sine difference')
  j0=u.index('uniformly in the allowed range along h')
  j1=u.index('All approximate inverse group times',j0)
  u=u[:j0]+r'Uniformly over the allowed range with \(h\to\infty\), the grid error in \(hs^2\) is \(O(h^{3/2}/N+h^3/N^2)=o(1)\). Also \(s=O(h^{-1/2})\) and \(K/\sqrt h\to\infty\). '+u[j1:]
  u=one(u,r'(e.g.~canonical fixed-model symmetry theorem and native degree-zero Weyl convention)','(exact odd trace and algebraic rigidity proof §§2, 5, 10)')
  u=one(u,r'reviewed stable polynomial subgroup spectator+coset gauge theorem SHA\nolinkurl{527e043ab278779acd694d56f27f088cd9dd1738a2442cd75e7c08917e4fd7e6}','stable polynomial subgroup spectator and coset gauge theorem TRACE1982')
 if n==1990:
  u=re.sub(r'(\\\))(?=[A-Za-z(])',r'\1 ',u)
  u=one(u,r'We prove the balanced extension beyond the squeezed \(h=o(N^{3/5})\) range.',r'We prove the balanced extension beyond the squeezed endpoint \(h=o(N^{2/3})\) of TRACE1989.')
  u=one(u,'Maintained native signed Weyl/transpose calculus, actual pair invariant uniqueness','Maintained native signed Weyl/transpose calculus (exact odd trace and algebraic rigidity proof §§2, 5, 10), actual pair invariant uniqueness TRACE1917')
  u=one(u,r'independently reviewed squeezed frame/per-chart drift source SHA49e6d984\ldots{} and iterated exact quantum echo SHA c4d9a6eb\ldots{} .','squeezed frame and per-chart drift TRACE1989 and iterated exact quantum echo TRACE1988.')
 if n==1991:
  u=one(u,r'Indeed (H\_k{[}N{]}) is the same kernel of P\_k(L\^{}h) on the N\_grid, integrally conjugate to the previous P\_k(T\^{}h).',r'Indeed \(H_k[N]\) is the kernel of \(P_k(L^h)\) on the \(N\)-torsion grid, integrally conjugate to the kernel of \(P_k(T^h)\).')
  j0=u.index(r'Set A\_T=')
  j1=u.index('The actual compatible twist mean',j0)
  u=u[:j0]+r'Set \(A_T=T^h\). Use the same actual uniform cut, with \(s_N=\lceil64\tau N\rceil\), error \(\varepsilon_N=2^{-s_N}\), and exact ordinary Weyl entry innovation \(n\equiv d^{\prime}-Td\pmod N\). The adapted components are at most \(16s_N\), with uniqueness from \(|n|_\infty\le9s_N\). For a closed one-copy history of length \(m\), denote \(d_{a,j},n_{a,j}\), \(0\le a<k\), \(0\le j<h\), with seam \(d_{a,h}=d_{a+1,0}\) cyclic. Set \(w_a=\sum_{j<h}T^{h-1-j}n_{a,j}\). '+u[j1:]

  j0=u.index('At every generic');j1=u.index('up to exponential error.',j0)+len('up to exponential error.')
  u=u[:j0]+r'For every clock with \(5\nmid h\), the retained score agrees with the static cyclic total seam on the complement of the \(k!\) collective permutations, up to exponential error.'+u[j1:]
  u=one(u,'Previous exact proper-period difference fold and anti-periodic total fold, TRACE1458 exact 41 matrix lift, TRACE684 W17, TRACE1249 exact quantum diagonal pressure and pointwise bounds, TRACE1242 algebraic all-twist finite Fourier, actual physical quadratic polarization/autocorrelation source,','Previous exact proper-period difference fold TRACE1972 and anti-periodic total fold TRACE1985, actual cut and Bloch chronology TRACE1613/1763, TRACE1458 exact 41 matrix lift, TRACE684 W17, TRACE1249 exact quantum diagonal pressure, TRACE1897 pointwise modulus bound, TRACE1242 algebraic all-twist finite Fourier, exact odd trace and algebraic rigidity §§7--10 and physical arithmetic radical suppression §3 for bare quadratic polarization/autocorrelation,')
  j0=u.index('The number of improper x');j1=u.index('if odd m).',j0)+len('if odd m).')
  u=u[:j0]+r'The number of improper roots is \(O(m\lambda^{m/2})\), since every proper divisor is at most \(m/2\).'+u[j1:]
 if n==1992:
  u=one(u,'For example its one-spacing void is 36/41.',r'For example its unit-length void probability is \(36/41\); at one tooth spacing \(a=41/5\), the void probability is zero.')
 assert re.findall(r'\\tag\{[^}]+\}',u)==re.findall(r'\\tag\{[^}]+\}',s)
 assert re.findall(r'\\label\{[^}]+\}',u)==re.findall(r'\\label\{[^}]+\}',s)
 out=out[:j]+u+out[end:];parts.insert(0,u)
patch(p,t,out,'trace1989-1992-tex.patch')
section='\n'.join(parts);section='\\begingroup\n\\setlength{\\emergencystretch}{6em}\n'+section[:section.rindex('\\endgroup')+len('\\endgroup')]+'\n';Path('section.new.tex').write_text(section)
