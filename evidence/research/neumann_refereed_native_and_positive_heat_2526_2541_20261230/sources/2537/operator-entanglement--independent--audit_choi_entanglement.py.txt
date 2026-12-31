if not __debug__:raise RuntimeError('normal verification required')
from pathlib import Path
import numpy as np,itertools,hashlib,json
src=Path(__file__).resolve().parents[1]/'operator-entanglement/native_low_entanglement_charge_forces_polynomial_chord_erasure_escape.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='5e7f6f0cf6fafd7fb5c79a674a33233aba834b4bc32467f4d5ca38864d51199d'
rng=np.random.default_rng(6257963);c={};wrong=0
def C(s,b):
 if not b:raise AssertionError(s)
 c[s]=1+c.get(s,0)
def ent(x):
 x=np.ravel(x);x=x[x>0];return -np.sum(x*np.log(x))
def info(p):return ent(p.sum(axis=0))+ent(p.sum(axis=1))-ent(p)
def h2(d):return ent([d,1-d])
adj=lambda a:a.conj().T
for n in (3,5,7,9):
 j=np.arange(n);lab=np.array(list(itertools.product(range(n),repeat=2)));g=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-5,6));g/=np.linalg.norm(g)
 ws=np.stack([np.diag(np.exp(2j*np.pi*b*(j+a/2)/n))@np.roll(np.eye(n),-int(a),axis=0) for a,b in lab]);G=(ws@g).T
 kap=(abs(adj(G)@g)**2/n).reshape(n,n);diff=(lab[:,None,:]-lab[None,:,:])%n
 idx=(diff[:,:,0]*n+diff[:,:,1]).ravel()
 for r in (1,2,n):
  U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
  coeff=rng.exponential(1,size=r);coeff/=np.linalg.norm(coeff); X=(U[:,:r]*coeff)@adj(V[:,:r])
  if r==n:X=np.eye(n)/np.sqrt(n);U=np.eye(n)
  H=abs(adj(G)@X@G)**2/n**2;chord=(abs(np.einsum('aij,ij->a',ws.conj(),X))**2/n).reshape(n,n)
  diflaw=np.bincount(idx,weights=H.ravel(),minlength=n*n).reshape(n,n)
  conv=np.fft.ifft2(np.fft.fft2(chord)*np.fft.fft2(kap)).real
  C('full_correlated_Choi_measure_difference_equals_smoothed_Weyl',np.max(abs(diflaw-conv))<2e-13)
  pair=H.sum(axis=1)[:,None]*H.sum(axis=0)[None,:];indep=np.bincount(idx,weights=pair.ravel(),minlength=n*n).reshape(n,n)
  wrong+=int(np.sum(abs(indep-diflaw))>.04)
  C('actual_marginals_trace_and_rank',abs(H.sum()-1)<2e-12 and max(abs(H.sum(axis=1)-np.sum(abs(adj(G)@X)**2,axis=1)/n))<2e-12)
  for K in (3,7,17,31):
   sw=rng.exponential(1,size=(K,n*n));sw/=sw.sum(axis=0);p=sw@H;py=p.sum(axis=0)
   ref=sw@(np.sum(abs(adj(G)@U[:,:r])**2,axis=1)/(r*n))
   C('all_right_outcomes_common_rank_dominating_word_law',np.all(p<=r*ref[:,None]*py[None,:]+1e-13) and info(p)<=np.log(r)+1e-12)
   if r>1:
    l,t,h=np.linalg.svd(X,full_matrices=False);rr=max(1,r-1);keep=sum(t[:rr]**2);X1=(l[:,:rr]*(t[:rr]/np.sqrt(keep)))@h[:rr];H1=abs(adj(G)@X1@G)**2/n**2;p1=sw@H1;d=np.sum(abs(p-p1))/2
    C('pure_trace_distance_survives_measurement',d<=np.sqrt(max(0,1-keep))+1e-12)
    C('conditional_entropy_no_right_alphabet_loss',abs((ent(p)-ent(p.sum(axis=0)))-(ent(p1)-ent(p1.sum(axis=0))))<=d*np.log(K)+h2(d)+1e-12)
    C('mutual_information_continuity_rank_trim',info(p)<=np.log(rr)+2*d*np.log(K)+2*h2(d)+1e-12)
   allp=np.array([p,np.roll(p,1,axis=0),np.roll(np.roll(p,2,axis=0),1,axis=1)]);allp/=len(allp)
   combined=np.concatenate(list(allp),axis=1)
   C('date_is_revealed_only_once',info(combined)<=np.log(3)+sum(info(3*m) for m in allp)/3+1e-12)
C('assuming_independent_Choi_shores_false',wrong>=4)
print(json.dumps(dict(status='PASS',checks=c,total=sum(c.values()),wrong_marginal_product=wrong),sort_keys=True,indent=2))
