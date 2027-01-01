import numpy as np,itertools,math,json
rng=np.random.default_rng(20270101)
def check(b):
    if not b: raise RuntimeError('finite control failed')
def parts(items):
    if not items: yield []; return
    a,*tail=items
    for p in parts(tail):
        yield [[a]]+[b[:] for b in p]
        for i in range(len(p)): yield [([a]+b if j==i else b[:]) for j,b in enumerate(p)]
counts=dict(harmonics=0,partitions=0,collapsed=0)
maxerr=0.
for _ in range(120):
    n=int(rng.integers(3,40));m=int(rng.integers(2,20));p=int(rng.integers(0,5));q=int(rng.integers(0,5));r=p+q;s=p-q
    if r<2 or s==0: continue
    a0=rng.normal(size=n)*.001;AN=m*a0+(rng.normal(size=n)+1j*rng.normal(size=n))*.01;AK=m*a0+(rng.normal(size=n)+1j*rng.normal(size=n))*.01
    angle=rng.normal(size=n);lh=np.log(3+2*np.sqrt(2));beta=np.exp(-m*lh/2+1j*angle+AN);aux=np.exp(-m*lh/2+1j*abs(s)*angle+AK)
    rhs=np.exp(-(r-1)*m*lh/2+p*AN+q*AN.conj()-(AK if s>0 else AK.conj()))*(aux if s>0 else aux.conj()); lhs=beta**p*beta.conj()**q
    ee=np.linalg.norm(rhs-lhs)/max(1e-100,np.linalg.norm(lhs));maxerr=max(maxerr,float(ee));check(ee<1e-11);counts['harmonics']+=1
n=7; P=range(1,7); L=2; m=3;orbit=lambda x:min(x,2*x%7,4*x%7)
for k in (3,4):
  for _ in range(20):
    cols=[int(rng.choice([-2,-1,1,2])) for _ in range(k)];signs=[int(rng.choice([-1,1])) for _ in range(k)];eta=int(rng.integers(0,n));chars=list(map(int,rng.integers(0,n,size=k)))
    vals={1:rng.normal()+1j*rng.normal(),3:rng.normal()+1j*rng.normal()}; f=lambda i,x:(vals[orbit(x)] if signs[i]==1 else vals[orbit(x)].conjugate())*np.exp(2j*np.pi*chars[i]*x/n)
    def score(inds):
        return sum(math.prod(f(i,x) for i,x in zip(inds,xs)) for xs in itertools.product(P,repeat=len(inds)) if (sum(cols[i]*x for i,x in zip(inds,xs))-eta)%n==0)
    # full distinct exact sum
    target=sum(math.prod(f(i,x) for i,x in enumerate(xs)) for xs in itertools.product(P,repeat=k) if (sum(c*x for c,x in zip(cols,xs))-eta)%n==0 and len(set(map(orbit,xs)))==k)
    full=0j;retained=0j;omitted=0j
    for pi in parts(list(range(k))):
      mu=math.prod((-1)**(len(B)-1)*math.factorial(len(B)-1) for B in pi)
      for ts in itertools.product(*[list(itertools.product(range(m),repeat=len(B)-1)) for B in pi]):
        v=0j
        for ys in itertools.product(P,repeat=len(pi)):
          xs=[0]*k
          for B,t,y in zip(pi,ts,ys):
            for i,ti in zip(B,(0,)+t):xs[i]=pow(L,ti,n)*y%n
          if (sum(c*x for c,x in zip(cols,xs))-eta)%n==0:v+=math.prod(f(i,x) for i,x in enumerate(xs))
        full+=mu*v
        ok=all(len(B)==1 or (len(B)==2 and t==(0,) and cols[B[0]]==-cols[B[1]] and signs[B[0]]==-signs[B[1]]) for B,t in zip(pi,ts))
        if ok:
          singles=[B[0] for B in pi if len(B)==1];pval=math.prod(sum(f(B[0],x)*f(B[1],x) for x in P) for B in pi if len(B)==2)*score(singles)
          ee=abs(pval-v);maxerr=max(maxerr,float(ee));check(ee<1e-8);retained+=mu*pval;counts['collapsed']+=1
        else:omitted+=mu*v
    check(abs(full-target)<1e-8);check(abs(retained+omitted-target)<1e-8);counts['partitions']+=1
print(json.dumps(dict(status='PASS',counts=counts,max_absolute_error=maxerr),sort_keys=True,indent=2))
