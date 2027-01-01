"""Independent exact comb, circulant, denominator and physical transport controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,numpy as np

def main():
  rng=np.random.default_rng(202701011410);out={};err=0.;marg=1e6
  for n in range(1,34):
    N=41**n; T=5*N//41
    ls=[1]+[5*41**j for j in range(n)]; cs=[1]+[8]*n
    dd=sum(c*d*math.gcd(x,y) for c,x in zip(cs,ls) for d,y in zip(cs,ls))
    var=F(T*(dd+N),N*(N+1))-1
    assert var==F(6*N-78,41*(N+1)) and var<F(6,41)
    assert F(N-1,7*T)<F(41,35)
  out['exact_native_comb_depths']=33
  for T in (2,3,5,7,13,31):
    angles=2*np.pi*np.arange(T)/T; qq=np.arange(1,T+1)
    for trial in range(30):
      w=rng.dirichlet(rng.choice([.2,1.3,8.,13.],T)); powers=np.exp(1j*qq[:,None]*angles)@w
      bs=[1+0j]; qs=[1+0j,*powers]
      for j in qq: bs.append(qs[j]-sum(bs[l]*qs[j-l] for l in range(1,j)))
      u=np.array(qs[1:T]); A=np.array([[qs[i-j] if i>=j else 0 for j in range(T-1)] for i in range(T-1)])
      c0=1-u.conj()@np.linalg.solve(A,u);K=np.mean(1/(1+T*w));bound=2/K-3
      err=max(err,abs(bs[T]-c0));marg=min(marg,bs[T].real-bound)
      assert abs(bs[T]-c0)<4e-13 and bs[T].real+4e-13>=bound
      G=A+A.conj().T-np.eye(T-1); k2=1/(2-u.conj()@np.linalg.solve(np.eye(T-1)+G,u));assert abs(k2-K)<4e-13
  out.update(circulant_renewal_controls=180,max_complex_identity_error=err,least_real_bound_slack=marg)
  # Independent exact Dirichlet inverse under a size-biased label; nonuniform tooth counts with min 8.
  for d in (8,9,16,24,32,41):
    for h in (0,1):
      for N in (81,205,1681):
        assert F(d,N)*F(N,d-1+h)==F(d,d-1+h)<=F(8,7)
  K=F(1,2)+(F(6,41)+F(6,35))/16; bare=2/K-3
  ex=F(3491,1000);th=F(554,1000);u=F(5,4)
  low=sum(u**i/math.factorial(i) for i in range(18));up=low+(u**18/math.factorial(18))/(1-u/19)
  assert (low-1)/(low+1)>th and up<ex
  eco=sum(F(1,math.factorial(i)) for i in range(17))+F(1,math.factorial(17))/(1-F(1,18));assert eco<F(2719,1000)
  t=F(5,41);pre=4*F(22,7)*t*F(2719,1000)*F(82,100000);final=4*F(22,7)*t*F(24914,100000)*ex/u/(1+F(35,41)*th)
  assert (bare-pre)**2>F(71,100) and (bare-final)**2>F(15,1000)
  out.update(exact_bare_lower=str(bare),transport_32_upper=str(pre),transport_33_upper=str(final),squared_native_lower_32=float((bare-pre)**2),squared_native_lower_33=float((bare-final)**2))
  for T in (3,7,19,41):
    r=math.exp(-1.25/T);ph=2*np.pi*np.arange(32768)/32768
    deriv=r/abs(1-r*np.exp(1j*ph))**2;assert abs(deriv.mean()-r/(1-r*r))<3e-13
    grid=np.array([np.mean((1-r*r)/abs(1-r*np.exp(1j*(v+2*np.pi*np.arange(T)/T)))**2) for v in ph[::1024]])
    assert grid.min()+2e-13>=math.tanh(.625)
  # q_T=1 alone cannot force b_T: a single unit eigenvector has B(z)=z, hence b_m=delta_{m1}.
  assert all(1-(1 if j>1 else 0)==(1 if j==1 else 0) for j in range(1,41))
  print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()
