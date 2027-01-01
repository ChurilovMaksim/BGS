"""Finite exact-structure Cayley rank controls, finite-field chirp comparator and mesoscopic tail checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,json,numpy as np

def main():
  rng=np.random.default_rng(202701011507);eigchecks=pencils=ranktests=abel=0;worst=0.
  def haar(n):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(Z);return q*(np.diag(r)/abs(np.diag(r)))
  def gen(S,K):
    vals,V=np.linalg.eigh(S);assert vals.min()>0;P=(V/np.sqrt(vals))@V.conj().T;return np.linalg.eigvalsh(P@K@P)
  def f(g,N):
    idx=np.arange(max(1,math.ceil(1.25*N)),math.floor(1.75*N)+1);w=16*np.maximum(0,1-4*abs(idx/N-1.5))**2
    z=-(1-1j*g)/(1+1j*g);return ((z[:,None]**idx[None,:]).real@w)/N
  for n in (3,4,5,7,9):
    for _ in range(10):
      V=haar(n);M=abs(V)**2;B=M@M.T
      if np.linalg.cond(B)>1e8:continue
      ph=rng.uniform(-np.pi,np.pi,n);lam=np.exp(1j*ph);U=(V*lam)@V.conj().T;W=np.kron(U,U.conj());ids=np.flatnonzero([i//n!=i%n for i in range(n*n)]);C=W[np.ix_(ids,ids)];I=np.eye(len(ids));A=I-C;S=(A+A.conj().T)/2;K=(A-A.conj().T)/(2j)
      if np.linalg.cond(S)>1e9:continue
      G=gen(S,K);theta=np.array([ph[i]-ph[j] for i in range(n) for j in range(n) if i!=j]);truth=np.sort(-1/np.tan(theta/2));err=np.max(abs(G-truth)/(1+abs(truth)));worst=max(worst,err);assert err<1e-5
      T=-np.linalg.solve(A,A.conj().T);idx=np.arange(max(1,math.ceil(1.25*n)),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*abs(idx/n-1.5))**2
      ref=w@np.array([abs(np.sum(lam**m))**2 for m in idx])/n**2;assert abs(ref-(w.sum()+f(G,n).sum())/n)<1e-6
      for m in (1,2,7):assert abs(np.trace(np.linalg.matrix_power(T,m)).real+n-abs(np.sum(lam**m))**2)<2e-6;eigchecks+=1
      # Exact generalized rank interlacing for a random codimension restriction.
      for r in (1,2,min(5,len(ids)-1)):
        Z=haar(len(ids))[:,:len(ids)-r];H=gen(Z.conj().T@S@Z,Z.conj().T@K@Z)
        assert np.all(H>=G[:-r]-1e-5) and np.all(H<=G[r:]+1e-5);ranktests+=1
        for a in (.1,.8,4.,9.):
          func=lambda x:x*x/(a*a*n*n+x*x);assert abs(func(G).sum()-func(H).sum())<=3*r+1e-9
      for a in (.3,1.1,2.7):
        r=math.exp(-a/n);lg=np.linalg.slogdet(A+r*A.conj().T)[1]-np.linalg.slogdet(A)[1];ll=np.sum(np.log(abs(1-r*np.exp(-1j*theta))));assert abs(lg-ll)<1e-5;abel+=1
      pencils+=1
  # Prime fields provide exact finite additive Gauss controls of the comparator construction.
  # The asymptotic sequence uses GF(41^n); these finite prime-field matrices independently
  # test the general quadratic-sum scaling mechanism, not the native modular map.
  field=0;count=0;maxfield=0.
  for p,alpha,H in ((11,3,5),(31,2,5),(71,20,7),(101,95,5)):
      if pow(alpha,H,p)!=1 or alpha==1:
        alpha=next(x for x in range(2,p) if pow(x,H,p)==1 and x!=1)
      assert pow(alpha,H,p)==1
      j=np.arange(p);F=np.exp(2j*np.pi*j[:,None]*j[None,:]/p)/np.sqrt(p)
      for m in range(1,2*H+1):
        a=pow(alpha,m,p);K=np.exp(2j*np.pi*(((1-a*a)*j*j)%p)/p);P=np.eye(p)[(a*j)%p]
        U=(F*K)@P@F.conj().T
        target=np.eye(p) if m%H==0 else np.ones((p,p))/np.sqrt(p)
        err=np.max(abs(abs(U)-target));maxfield=max(maxfield,err);assert err<1e-11;field+=1
      K0=(p-1)//H;cnt=np.full(H,K0,dtype=int);cnt[0]+=1
      for q in range(H):
        assert sum(cnt[i]*cnt[(i+q)%H] for i in range(H))==H*K0*K0+2*K0+(q==0);count+=1
  # Arithmetic supports H=5^k in GF(41^(5^k)), without constructing the giant field.
  lte=0
  for k in range(1,9):
      H=5**k;assert pow(41,H,H*5)==1
      assert pow(41,H,H*25)!=1;lte+=1
  # Direct numerical convergence of lattice Cauchy-tail comparator series.
  lattice=[]
  for a in (.5,1.,2.,3.):
      target=1/a/math.tanh(1/a);vals=[]
      for H in (5,25,125,625,3125):
          q=np.arange(1,(H+1)//2);x=1/(H*np.tan(np.pi*q/H));v=1+2*np.sum(x*x/(a*a+x*x));vals.append(float(v))
      assert abs(vals[-1]-target)<.0025
      assert target>1/a;lattice.append({'a':a,'limit':target,'last_H':3125,'last_value':vals[-1]})
  print(json.dumps({'pencil_eigen_spectrum_checks':pencils,'max_relative_cot_error':worst,'complete_trace_clock_checks':eigchecks,'arbitrary_rank_restrictions':ranktests,'local_abel_determinant_identities':abel,'finite_field_quadratic_power_controls':field,'max_field_flat_error':maxfield,'exact_field_pair_counts':count,'prime_power_lifting_controls':lte,'lattice_Cauchy_limit_controls':lattice},indent=2,sort_keys=True))
if __name__=='__main__':main()
