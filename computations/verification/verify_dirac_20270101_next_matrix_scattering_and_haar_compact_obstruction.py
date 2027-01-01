"""Finite diagnostics: matrix Hardy conservation, exact Haar intensity moments and compact clock kernels."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,numpy as np

def main():
  rng=np.random.default_rng(202701011431)
  def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*(np.diag(r)/abs(np.diag(r)))
  # Matrix inner colligations: boundary Φ is unitary; use powers (not scalar traces) in H².
  orth_count=0;worst=0.;trace_checks=0;poisson=0
  for n,b in ((3,1),(3,2),(4,2),(6,3),(8,4)):
    for _ in range(3):
      U=haar(n);I=np.eye(b);J=np.eye(n-b);r=U[b:,b:];a=U[:b,:b];d=U[:b,b:];c=U[b:,:b]
      ph=2*np.pi*np.arange(8192)/8192+.000071
      zs=np.exp(1j*ph);Ph=zs[:,None,None]*a+zs[:,None,None]**2*(d@np.linalg.solve(J-zs[:,None,None]*r,np.broadcast_to(c,(len(zs),*c.shape))))
      assert np.max(abs(Ph.conj().transpose(0,2,1)@Ph-I))<1e-10
      powers=[np.broadcast_to(I,(len(zs),b,b))]
      for k in range(1,7):powers.append(Ph@powers[-1])
      for k in range(1,7):
        for l in range(1,7):
          q=np.sum(powers[k]*powers[l].conj(),axis=(1,2)).mean();err=abs(q-b*(k==l));worst=max(worst,err);assert err<5e-2;orth_count+=1
      L=sum(powers[k]/k for k in range(1,7));g=np.trace(L,axis1=1,axis2=2);cent=L-g[:,None,None]*I/b
      val=np.sum(abs(L)**2,axis=(1,2)).mean();assert abs(val-b*sum(1/k**2 for k in range(1,7)))<.03
      assert abs(np.mean(abs(g)**2)+b*np.sum(abs(cent)**2,axis=(1,2)).mean()-b*val)<2e-13
      # Independent coefficient-level trace determinant identity of actual first returns.
      M=16;Bs=[np.zeros((b,b),complex),a];cur=c
      for j in range(2,M+1):Bs.append(d@cur);cur=r@cur
      P0=[np.zeros((b,b),complex) for j in range(M+1)];P0[0]=I;Ls=[x.copy() for x in P0];Ls[0]*=0
      for k in range(1,M+1):
        Q0=[np.zeros((b,b),complex) for j in range(M+1)]
        for m in range(1,M+1):Q0[m]=sum((Bs[j]@P0[m-j] for j in range(1,m+1)),np.zeros((b,b),complex));Ls[m]+=Q0[m]/k
        P0=Q0
      for m in range(1,M+1):
        target=(np.trace(np.linalg.matrix_power(U,m))-np.trace(np.linalg.matrix_power(r,m)))/m
        assert abs(np.trace(Ls[m])-target)<3e-13;trace_checks+=1
      X=(.63*np.exp(.37j))*a+(.63*np.exp(.37j))**2*d@np.linalg.solve(J-(.63*np.exp(.37j))*r,c)
      om=np.exp(2j*np.pi*np.arange(128)/128);G=(I+om.conj()[:,None,None]*X)@np.linalg.inv(I-om.conj()[:,None,None]*X);K=(G+G.conj().transpose(0,2,1))/2
      assert np.linalg.eigvalsh(K).min()>-1e-13
      for k in range(5):assert np.max(abs((K*om[:,None,None]**k).mean(axis=0)-np.linalg.matrix_power(X,k)))<1e-12;poisson+=1
  # Exact rational moment simplifications for every small and native-size integer N.
  exact=0
  for n in list(range(2,121))+[41**k for k in range(1,34)]:
    S2=F(2,n+1);S3=F(6,(n+1)*(n+2));S22=F(4*(n+5),(n+1)*(n+2)*(n+3));Eoff=F(1,n*(n-1))*(1-S2-2*S3+2*S22)
    assert n*S22+n*(n-1)*Eoff-1==F(2*(n-1)*(n+4),(n+1)*(n+2)*(n+3))
    var=S22-S2**2;assert (n+2)*var==F(4*(n-1),(n+1)**2*(n+3));exact+=1
  gram_mc=[];n_tot=0
  for n in (2,3,5,8,13,24):
    c=F(n-1,n+1);v=F(4*(n-1),(n+1)**2*(n+3));e2=F(2*(n-1)*(n+4),(n+1)*(n+2)*(n+3));rows=[]
    for _ in range(2800):
      M=abs(haar(n))**2;B=M@M.T-1/n;rows.append((np.trace(B),np.sum(B*B)));n_tot+=1
    S=np.array(rows);mu=S.mean(axis=0);sd=S.std(axis=0,ddof=1)
    assert abs(mu[0]-float(c))<6*sd[0]/np.sqrt(len(S)) and abs(mu[1]-float(e2))<6*sd[1]/np.sqrt(len(S))
    assert abs(sd[0]**2/float(v)-1)<.25
    gram_mc.append({'N':n,'trace_mean':float(mu[0]),'exact_trace_mean':float(c),'trace_square_mean':float(mu[1]),'exact_trace_square_mean':float(e2),'variance':float(sd[0]**2),'exact_variance':float(v)})
  # Check the literal rank-N coincidence H against the original doubled matrix and
  # the fixed row conditional K formula for genuinely complex eigenphase choices.
  reschecks=0
  for n in (3,5,9,13):
    for _ in range(10):
      V=haar(n);l=np.exp(2j*np.pi*rng.random(n));U=(V*l)@V.conj().T
      for z in (.6,.9*np.exp(.4j),math.exp(-.6/n)*np.exp(1.7j)):
        d=1/(1-z*l[:,None]*l[None,:].conj());Hs=np.empty((n,n),complex)
        for x in range(n):
          a=V[x];K=d*a[:,None]*a[None,:].conj();Hs[x]=[b.conj()@K@b for b in V]
        if n<=5:
          W=np.kron(U,U.conj());ids=np.arange(n)*(n+1);direct=np.linalg.inv(np.eye(n*n)-z*W)[np.ix_(ids,ids)];assert np.max(abs(Hs-direct))<5e-13
        assert np.max(abs(Hs.sum(axis=1)-1/(1-z)))<5e-13
        if np.isreal(z):assert np.min(Hs.real)>-1e-13 and np.max(abs(Hs.imag))<1e-13
        reschecks+=1
  # Adverse: equally spaced scalar inner channels have trace norm ζ(2) at every b,
  # repeated identical channels have b² ζ(2); same total matrix energy.
  spread=0
  for b in (1,2,3,5,11,41):
    for m in range(1,4*b+1):
      z=np.exp(2j*np.pi*np.arange(b)*m/b).sum();assert abs(z-b*(m%b==0))<1e-10;spread+=1
  for n in (3,5,9,41):
      V=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n);M=abs(V)**2;assert np.sum(abs(M@M.T-1/n)**2)<1e-20
  print(json.dumps({'matrix_power_Hardy_inner_products':orth_count,'max_angular_orthogonality_error':worst,'exact_trace_coefficient_controls':trace_checks,'matrix_poisson_moments':poisson,'exact_Haar_gram_rational_controls':exact,'haar_basis_draws':n_tot,'haar_gram_checks':gram_mc,'direct_position_resolvent_checks':reschecks,'sharp_spread_counterexamples':spread},indent=2,sort_keys=True))
if __name__=='__main__':main()
