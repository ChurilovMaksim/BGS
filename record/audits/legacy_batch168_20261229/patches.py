from pathlib import Path
import re,json,difflib,hashlib,subprocess
root=Path('/workspace/shared/bgs-cycle45-integration');base='aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6'
p='record/claims.json';t=(root/p).read_text();data=json.loads(t);by={x['id']:x for x in data['claims']};u=t
def one(t,a,b):
 if t.count(a)!=1:raise ValueError((t.count(a),a[:100]))
 return t.replace(a,b)
def patch(p,t,u,f):Path(f).write_text(''.join(difflib.unified_diff(t.splitlines(True),u.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=2)))
def source(n):return by[f'BGS-TRACE-{n}']['source']
# All direct dependencies already present in primary graph. Scope boundaries.
for n in [2006,2007]:
 c=by[f'BGS-TRACE-{n}'];a=c['boundary'];b=a.replace('absolute canonical MSE', 'absolute canonical MSE') if n==2006 else a.replace('Near-complete record signed square marginal vanishes and positive marginal approaches Born norm; second phase quadrature conditionally unguessable at stated gap.', 'If D² epsilon_g tends to zero, the near-complete record signed square marginal vanishes in counting variation and its normalized positive marginal approaches Born law; the second conditional phase harmonic tends to zero in mean.')
 if n==2006:b=b.replace('unconditionally even if V_N diverges.', 'unconditionally even if V_N diverges; deterministic self-mass subtraction gives a basis-independent, possibly signed factorial estimator.')
 u=one(u,json.dumps(a,ensure_ascii=False),json.dumps(b,ensure_ascii=False));c['boundary']=b
patch(p,t,u,'trace2006-2007-registry.patch')
graph={c['id']:c['dependencies'] for c in json.loads(u)['claims']};done=set();active=set()
def dfs(x):
 if x in active:raise ValueError(x)
 if x in done:return
 active.add(x)
 for d in graph[x]:dfs(d)
 active.remove(x);done.add(x)
for x in graph:dfs(x)
fields=set()
for n in range(2005,2009):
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
for n in range(2005,2009):
 p=source(n);t=(root/p).read_text();u=t
 if n==2005:
  u=one(u,'Analytic proof and scoped finite kernels below are distinct; integrate only on independently verified head.','The analytic proof and scoped finite algebraic verification are distinct.')
  u=one(u,'**Scope and snapshot.**','**Scope.**')
  u=one(u,' Relative to the Hilbert wave at commit 7378be3b9390f25f0136b165200f6b8442cef28c.','')
 if n==2006:
  u=one(u,'Candidate result pending independent audit and integrated-head checking; not a proof of the BGS law. This text is prepared against the research stack ending at TRACE-2004. Exact-head independent audit/integration is required.','Scoped readout theorem, not a proof of the BGS law.')
  u=one(u,r'For the basis-independent factorial gap version subtract the deterministic self mass \(\delta_0\) from both sides; no simple-spectrum premise is necessary.',r'For the basis-independent factorial gap version subtract the deterministic self mass \(\delta_0\) from both sides; the target is the nonnegative factorial gap measure, but the estimator so obtained can be signed. This is not the same as deleting the random diagonal entries of a chosen eigenbasis. No simple-spectrum premise is necessary.')
 if n==2007:
  u=one(u,'**Candidate registry ID:**','**Registry:**')
  u=one(u,'Core theorem proof below; independent checks must be reported separately.','The finite verification addresses constituent identities only.')
  u=one(u,r'accordingly has counting $\ell^1$ norm near 1. By contrast, after forgetting the consecutive gap,',r'has counting $\ell^1$ norm equal to $P_{\rm tot}$, hence tending to 1 whenever $D^2\epsilon_d\to0$. In particular this condition holds on the stated Heisenberg band. By contrast, after forgetting the consecutive gap, if $P_{\rm tot}>0$,')
  u=one(u,'This strengthens a small *global signed sum* into a small variation for every adversarial readout test of nearly the whole trajectory.',r'When $D^2\epsilon_g\to0$, the bounds imply $P_{\rm tot}\to1$ (since $g\le d$), and strengthen a small global signed sum into a small variation for every bounded exterior readout test of nearly the whole trajectory.')
 if n==2008:
  u=one(u,r'{Z_{2x}\choose 2}',r'\binom{Z_{2x}}{2}')
  u=one(u,'(on \\(N=41^n\\), the project cites BGS-FM-008 for','(on \\(N=41^n\\), BGS-FM-008 establishes simplicity for')
 if t!=u:patch(p,t,u,f'trace{n}-source.patch')
p='manuscript/unified_sections/fixed_map_frontier.tex';t=(root/p).read_text();out=t
j=t.index('\\section{Stable classical observation gap for a sufficiently large fixed')
end=t.index('% Dirac proof source SHA256: 12ae40fbbfedfffd83f7850b42c9fd8aeaf5332d138645c4190c09c7be417bd3',j)
s=t[j:end];u=s
u=one(u,'Analytic proof and scoped finite\nkernels below are distinct; integrate only on independently verified\nhead.','The analytic proof and scoped finite algebraic verification are distinct.')
u=one(u,r'\textbf{Scope and snapshot.}',r'\textbf{Scope.}')
u=one(u,' Relative to the Hilbert wave at commit\n7378be3b9390f25f0136b165200f6b8442cef28c.','')
u=one(u,'Candidate result pending independent\naudit and integrated-head checking; not a proof of the BGS law. This\ntext is prepared against the research stack ending at TRACE-2004.\nExact-head independent audit/integration is required.','Scoped readout theorem, not a proof of the BGS law.')
u=one(u,'mass \\(\\delta_0\\) from both sides; no simple-spectrum premise is\nnecessary.',r'mass \(\delta_0\) from both sides; the target is the nonnegative factorial gap measure, but the estimator so obtained can be signed. This is not the same as deleting the random diagonal entries of a chosen eigenbasis. No simple-spectrum premise is necessary.')
u=one(u,r'\textbf{Candidate registry ID:}',r'\textbf{Registry:}')
u=one(u,'Core theorem proof below; independent checks must be reported\nseparately.','The finite verification addresses constituent identities only.')
u=one(u,'accordingly has counting \\(\\ell^1\\) norm near 1. By contrast, after\nforgetting the consecutive gap,',r'has counting \(\ell^1\) norm equal to \(P_{\rm tot}\), hence tending to 1 whenever \(D^2\epsilon_d\to0\). In particular this condition holds on the stated Heisenberg band. By contrast, after forgetting the consecutive gap, if \(P_{\rm tot}>0\),')
u=one(u,'This strengthens a small \\emph{global signed sum} into a small\nvariation for every adversarial readout test of nearly the whole\ntrajectory.',r'When \(D^2\epsilon_g\to0\), the bounds imply \(P_{\rm tot}\to1\) (since \(g\le d\)), and strengthen a small global signed sum into a small variation for every bounded exterior readout test of nearly the whole trajectory.')
u=one(u,'the project cites\nBGS-FM-008 for nonzero algebraic coupling','BGS-FM-008 establishes simplicity for nonzero algebraic coupling')
u=one(u,r'{Z_{2x}\choose 2}',r'\binom{Z_{2x}}{2}')
u=one(u,"Outside the gap the two\nwords may have completely different arrangements in the two arcs. This\nestimate does not require the readout relation at the measured locations\nto give any three-date gap itself.","The exterior words may have completely different arrangements on the two arcs. The readout relation at these positions need not supply a three-date gap.")
for pattern in [r'\\tag\{[^}]+\}',r'\\label\{[^}]+\}']:
 if re.findall(pattern,s)!=re.findall(pattern,u):raise RuntimeError(pattern)
out=t[:j]+u+t[end:]
patch(p,t,out,'trace2005-2008-tex.patch')
Path('section.new.tex').write_text('\\begingroup\n\\setlength{\\emergencystretch}{6em}\n'+u)
