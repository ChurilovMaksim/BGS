import numpy as np,itertools,json,math
rng=np.random.default_rng(20270101)
def check(b):
    if not b: raise RuntimeError('finite control failed')
def kron_all(xs):
    r=np.array([[1]],complex)
    for x in xs: r=np.kron(r,x)
    return r
def randmat(n):
    return (rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(2*np.sqrt(n))
counts=dict(tensor=0,charge=0,slice=0,half=0)
maxerr=0.
for ds,ms,L in [([2,3],[3,5],2),([2,2,3],[4,2,5],2),([2,2,2],[3,4,5],3),([2,3],[2,4],2)]:
  k=len(ds)
  for _ in range(8):
    base=[[randmat(n) for t in range(m)] for n,m in zip(ds,ms)]
    coeff=[[rng.normal()+1j*rng.normal() for _ in range(3)] for t in range(L)]
    G=[[[randmat(n) for n in ds] for _ in range(3)] for t in range(L)]
    A=[]
    for t in range(L): A.append(sum(coeff[t][j]*kron_all([G[t][j][i]@base[i][t] for i in range(k)]) for j in range(3)))
    tails=[]
    for i,n in enumerate(ds):
      z=np.eye(n,dtype=complex)
      for t in range(L,ms[i]):z=base[i][t]@z
      tails.append(z)
    pref=np.eye(math.prod(ds),dtype=complex)
    for a in A:pref=a@pref
    lhs=np.trace(kron_all(tails)@pref);rhs=0j
    for js in itertools.product(range(3),repeat=L):
      rr=math.prod(coeff[t][j] for t,j in enumerate(js))
      for i,n in enumerate(ds):
        q=np.eye(n,dtype=complex)
        for t in range(ms[i]):
          B=G[t][js[t]][i]@base[i][t] if t<L else base[i][t]
          q=B@q
        rr*=np.trace(q)
      rhs+=rr
    ee=abs(lhs-rhs);maxerr=max(maxerr,ee);check(ee<=1e-10*max(1,abs(lhs)));counts['tensor']+=1
for ns in ([3,4],[4,6,9],[5,7,10]):
  M=math.lcm(*ns)
  for _ in range(10):
    C=np.zeros(M,complex); terms={}
    for xx in itertools.product(*(range(n) for n in ns)):
      val=rng.normal()+1j*rng.normal();terms[xx]=val
      c=sum((i+1)*M//n*x for i,(x,n) in enumerate(zip(xx,ns)))%M # n divides M, well-defined homomorphism
      # correct coefficient grouping: (i+1)*M//n, integer due n|M
      C[c]+=val
    hc=np.fft.fft(C)
    for chi in range(M):
      rhs=sum(val*np.exp(-2j*np.pi*chi*sum((i+1)*x/n for i,(x,n) in enumerate(zip(xx,ns)))) for xx,val in terms.items())
      ee=abs(hc[chi]-rhs); maxerr=max(maxerr,ee);check(ee<1e-8)
    check(np.linalg.norm(C)<=max(abs(hc))+1e-12);counts['charge']+=1
# Extracted scalar attenuation for fixed slices; exact pointwise product with variable hit sets.
for L in (7,11,19):
  for _ in range(20):
    hits=rng.integers(0,2,size=L).astype(bool);g=rng.random(L)*np.exp(1j*rng.uniform(-np.pi,np.pi,L));g[hits]*=.4
    gp=g.copy();gp[hits]/=.6
    check(np.max(abs(gp))<=1);check(abs(np.prod(g)-.6**sum(hits)*np.prod(gp))<1e-12);counts['slice']+=1
# Square-repeat schedule: after keeping one larger half, hit exponent is no larger than original;
# reroot at half period exact, including arbitrary finite calendar.
for d in (11,23,41):
  for _ in range(20):
    mask=rng.integers(0,2,size=2*d).astype(bool); q=rng.integers(0,2,size=d);H=int(np.dot(mask,np.tile(q,2)))
    first=int(np.sum(mask[:d]));second=int(np.sum(mask[d:])); keep=mask[:d] if first>=second else mask[d:]
    h=int(np.dot(keep,q));check(h<=H);check(np.sum(keep)*2>=np.sum(mask));check(.7**H<=.7**h+1e-15);counts['half']+=1
print(json.dumps(dict(status='PASS',counts=counts,max_absolute_error=maxerr),sort_keys=True,indent=2))
