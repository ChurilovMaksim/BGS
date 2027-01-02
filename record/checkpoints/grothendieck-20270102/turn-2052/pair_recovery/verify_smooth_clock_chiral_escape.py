import numpy as np
from scipy.signal import fftconvolve
from scipy.integrate import quad
rng=np.random.default_rng(411)
a=.8;b=.2;d=1.3
def w(t):
    x=(np.asarray(t)-.7)/.24
    z=np.zeros_like(x,dtype=float);ok=np.abs(x)<1;z[ok]=np.exp(-1/(1-x[ok]**2))
    return z
# Independent quadrature for limiting two-cluster skew.
J=quad(lambda x:float(w(x))*np.sin(d*x),.46,.94,epsabs=1e-12)[0]
C=quad(lambda x:float(w(x))*np.cos(d*x),.46,.94,epsabs=1e-12)[0]
V=quad(lambda x:float(w(x)),.46,.94,epsabs=1e-12)[0]
limit=a*b*(a-b)*(2*J*V-2*J*C);assert limit>0
records=[]
for L in [243,729,2187,6561,19683,59049,177147]:
    K=int(L**(1/3));K=max(2,K);k=np.arange(2*L+1)
    ka=int(a*K);kb=K-ka
    # Distinct o(1) subclusters, normalized as actual cell phases.
    insert=np.r_[np.arange(ka)/max(1,ka)*L**(-1),d+np.arange(kb)/max(1,kb)*L**(-1)]
    ins=np.empty(2*L+1,dtype=complex)
    for start in range(0,len(k),4096):
      v=k[start:start+4096,None]
      ins[start:start+len(v)]=np.exp(1j*v*insert[None,:]/L).sum(1)
    p=ins
    A=w(k[:L+1]/L)*p[:L+1]
    cl=np.dot(fftconvolve(A,A),p.conj()).imag/L**3
    # Exact same-cell-only formula without distinct perturbations, with limits
    point=ka+kb*np.exp(1j*k*d/L)
    AA=w(k[:L+1]/L)*point[:L+1]
    direct=np.dot(fftconvolve(AA,AA),point.conj()).imag/L**3
    assert abs(cl-direct)<0.2*limit
    # For modest L build genuine reflection-symmetric jittered base with short/macro test.
    if L<=6561:
      j=np.arange(1,(L+1)//2);xi=rng.uniform(-np.pi,np.pi,len(j));yj=2*np.pi*j+xi
      base=np.ones(2*L+1,dtype=complex)
      for start in range(0,len(k),128):
        v=k[start:start+128,None]
        base[start:start+len(v)]+=2*np.cos(v*yj[None,:]/L).sum(1)
      # Remove K base labels (spread to keep local density uniformly bounded).
      yy=np.r_[-yj[::-1],0,yj];rem=yy[np.linspace(0,L-1,K,dtype=int)]
      removed=np.exp(1j*k[:,None]*rem[None,:]/L).sum(1)
      p=base-removed+ins;A=w(k[:L+1]/L)*p[:L+1]
      full=float(np.dot(fftconvolve(A,A),p.conj()).imag/L**3)
      macro=float(np.max(np.abs(p[1:]))/np.sqrt(L*np.log(L)))
    else: full=None;macro=None
    records.append(dict(L=L,K=K,cluster_skew=float(cl),cluster_exact_two_atom=float(direct),full_skew=full,cell_macro_bound_ratio=macro,pair_escape=K*K/L))
assert abs(records[-1]['cluster_skew']-limit)<.2*limit
print('limit=',limit)
for r in records: print(r)
