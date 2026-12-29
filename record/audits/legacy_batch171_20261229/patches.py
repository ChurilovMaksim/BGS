from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
data=json.loads((root/'record/claims.json').read_text());by={x['id']:x for x in data['claims']}
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
fields=set()
for n in (2013,2014):
 c=by[f'BGS-TRACE-{n}'];fields.add(c['source'])
 for key in ['verifiers','proof_dependencies','formalization','evidence']:fields.update(c.get(key,[]))
 for dep in c['dependencies']:
  r=by[dep];fields.add(r['source']);fields.update(r.get('proof_dependencies') or [])
fields.add('mathematics/fixed-map/archive_continuation/resolution_precision/BGS_Resolution_Precision.tex')
hashes={};diff=[]
for f in sorted(fields):
 old=subprocess.check_output(['git','-C',str(root),'show',f'{base}:{f}']);new=(root/f).read_bytes()
 hashes[f]={'main':hashlib.sha256(old).hexdigest(),'union':hashlib.sha256(new).hexdigest()}
 if old!=new:diff.append(subprocess.check_output(['git','-C',str(root),'diff',base,'--',f],text=True))
Path('source-scope-hashes.json').write_text(json.dumps({'origin_main':base,'paths':hashes},indent=2)+'\n')
Path('prior-dependency-diff.txt').write_text('\n'.join(diff));print('pins',len(hashes),'modified',len(diff))
graph={c['id']:c['dependencies'] for c in data['claims']};seen=set();active=set()
def dfs(x):
 if x in active:raise ArithmeticError(x)
 if x in seen:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);seen.add(x)
for x in graph:dfs(x)
print('acyclic',len(seen))
# Primary changes clarify stated general input and N=2, plus explicit existing adverse control.
p=source(2013);t=(root/p).read_text();u=t
u=one(u,'For a finite control, take six unfolded-relative weights','For a finite control, take six normalized gap weights')
u=one(u,'an integrality loss; also the exact fixed-phase curve need not be monotone.',r'an integrality loss. The same array has three double sites at \(s=3/30\) but only two at \(s=7/30\) (choose the first and third gaps, giving left/right costs \(2/30,18/30\)); thus even on the first half-turn the exact fixed-phase curve need not be monotone.')
u=one(u,"Choose vectors \\(e'_N\\) cyclic for the **native** \\(U_N\\) with","Choose vectors \\(e'_N\\) cyclic for the given simple input unitary \\(U_N\\) with")

patch(p,t,u,'trace2013-source.patch')
p=source(2014);t=(root/p).read_text();u=t
u=one(u,'For simple input this is the closed-gap interlacing in TRACE-2008 §1 (cotangent equation, followed by approximation of zero spectral weights).','For simple input this is the closed-gap interlacing proved in TRACE-2008 §1 (cotangent equation, followed by approximation of zero spectral weights). That proof of the rank-one interlacing identity applies without change for N=2: there are two cyclic gaps, the cotangent sum is strictly decreasing on each when both weights are positive, and the same compact-limit and determinant arguments apply at zero weights.')
patch(p,t,u,'trace2014-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();j=t.index('\\section{BGS-TRACE-2013: fixed-phase doublet control');end=t.index('% Dirac proof source SHA256: a2bcce66c74baf2c6ba566ba20851c7ee78ca1eba83d5d5d4e0e628f5944d7ec',j);s=t[j:end];u=s
u=one(u,'For a finite control, take six unfolded-relative weights','For a finite control, take six normalized gap weights')
u=one(u,'an integrality loss; also the exact fixed-phase curve need not be monotone.',r'an integrality loss. The same array has three double sites at \(s=3/30\) but only two at \(s=7/30\) (choose the first and third gaps, giving left/right costs \(2/30,18/30\)); thus even on the first half-turn the exact fixed-phase curve need not be monotone.')
u=one(u,"Choose vectors \\(e'_N\\) cyclic for the \\textbf{native} \\(U_N\\) with","Choose vectors \\(e'_N\\) cyclic for the given simple input unitary \\(U_N\\) with")
u=one(u,'does not belong to the support of the intermediate cost:\n* after a first-index start','does not belong to the support of the intermediate cost:\n\\begin{itemize}\n\\item after a first-index start')
u=one(u,'* after a second-index start','\\item after a second-index start')
u=one(u,"first-index block at this step, since \\(i<p\\le k\\).","first-index block at this step, since \\(i<p\\le k\\).\n\\end{itemize}")
u=one(u,'For simple input this is the closed-gap interlacing in TRACE-2008 §1 (cotangent equation, followed by approximation of zero spectral weights).',r'For simple input this is the closed-gap interlacing proved in TRACE-2008 §1 (cotangent equation, followed by approximation of zero spectral weights). That proof of the rank-one interlacing identity applies without change for \(N=2\): there are two cyclic gaps, the cotangent sum is strictly decreasing on each when both weights are positive, and the same compact-limit and determinant arguments apply at zero weights.')
for pattern in [r'\\tag\{[^}]+\}',r'\\label\{[^}]+\}']:
 if re.findall(pattern,s)!=re.findall(pattern,u):raise RuntimeError(pattern)
patch(p,t,t[:j]+u+t[end:],'trace2013-2014-tex.patch')
# 2013 has two preceding group opens, 2014 has own group; use exact balanced wrapper.
Path('section.new.tex').write_text('\\begingroup\n\\setlength{\\emergencystretch}{6em}\n\\begingroup\n'+u)
