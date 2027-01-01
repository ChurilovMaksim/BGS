if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,itertools,json,math,pathlib
import numpy as np
here=pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((here/'native_quantitative_robust_stationary_tensor_rank_from_discrete_phase_small_balls.md').read_bytes()).hexdigest()=='990f2d066ee2236e16705fa2790a0b0f70640c998621240a18d838f3f8fddea2'
rng=np.random.default_rng(20270101)
counts=dict(greedy=0,interpolation=0,conditional=0,tensor=0,negative=0)
for Q in [53,127,509,2003]:
  roots=np.exp(2j*np.pi*np.arange(Q)/Q)
  for r in range(1,7):
    for gamma in [.2,.5,.75,1.0]:
      if Q<16*(r+1)/gamma:continue
      sep=gamma/(8*(r+1))
      for _ in range(20):
        avail=set(rng.choice(Q,size=math.ceil(gamma*Q),replace=False).tolist())
        nodes=[]
        for j in range(r+1):
          assert avail
          i=min(avail);nodes.append(i)
          avail={k for k in avail if min((i-k)%Q,(k-i)%Q)/Q>=sep}
        z=roots[nodes]
        for x,y in itertools.combinations(z,2):assert abs(x-y)>=gamma/(2*(r+1))-1e-12
        counts['greedy']+=1
        coef=rng.normal(size=r+1)+1j*rng.normal(size=r+1)
        vals=np.polynomial.polynomial.polyval(z,coef)
        bound=(r+1)*max(abs(vals))*(4*(r+1)/gamma)**r
        assert np.max(abs(coef))<=bound
        counts['interpolation']+=1
# Exact small-value counts for random univariate polynomials (including fixed roots with actual zero).
for r in range(1,6):
  Q=509; gamma=.25
  roots=np.exp(2j*np.pi*np.arange(Q)/Q)
  kappa=(gamma/(4*(r+1)))**r/(2*(r+1))
  for _ in range(60):
    zero=rng.choice(roots,size=r,replace=False)
    coef=np.polynomial.polynomial.polyfromroots(zero)
    a=max(abs(coef))
    f=np.polynomial.polynomial.polyval(roots,coef)
    assert np.count_nonzero(np.abs(f)<=a*kappa)<gamma*Q
    counts['conditional']+=1
# Adverse: a degree-1 polynomial can vanish on the entire single-root grid, so grid order matters.
assert abs(np.polynomial.polynomial.polyval(1,[-1,1]))==0
counts['negative']+=1
for n in range(3,8):
  for r in range(1,4):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,_=np.linalg.qr(Z)
    C=abs(U)**2-np.ones((n,n))/n
    F=C.copy()
    for _ in range(1,r):F=np.einsum('xi,xj->xij',F,C).reshape(n,-1)
    for count in range(1,n+1):
      mask=rng.choice(n,size=count,replace=False)
      assert np.allclose(F[mask]@F[mask].T,(C@C.T)[np.ix_(mask,mask)]**r,atol=1e-12)
      counts['tensor']+=1
print(json.dumps({'status':'PASS','counts':counts},sort_keys=True))
