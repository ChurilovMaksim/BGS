if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb
# Independently form triangular direct/reflected coefficient expansion of reference ratio
def direct_reflect(N,p,r,s,maxm):
    out=Counter()
    def insert(j,u,v,sign):
        if u+v<=N and j<=maxm:
            out[j]+=sign*u*v
        if u+v<N:
            jj=j+N-u-v
            if jj<=maxm:
                out[jj]+=sign*(N-u)*(N-v)
    insert(p,r,s,1)
    for m0 in range(1,maxm-p+1):
        for n in range(m0):
            for a,b in product((0,1),repeat=2):
                insert(p+m0,r+n+a,s+n+b,(-1)**(a+b))
    return out
def formula(N,p,r,s,m):
    D=N-r-s
    if D>0:return r*s*(m==p)+min(max(0,m-p),D)
    if D==0:return r*s*(m>=p)
    return 0
count=0
for N in range(1,14):
    M=2*N+3
    for p in range(N+2):
        for r,s in product(range(p+1),repeat=2):
            out=direct_reflect(N,p,r,s,M)
            for m in range(M+1):
                assert out[m]==formula(N,p,r,s,m),(N,p,r,s,m,out[m],formula(N,p,r,s,m))
                count+=1
print("pointwise triangular direct/reflected coefficients",count)
# Independent Abel source Fourier functional exact rational t compared to pointwise identity geometric sum.
count=0
for N in range(1,16):
    for t in (F(1,3),F(2,3),F(7,8)):
        def H(r,s):
            return (F(r*s,N*N) if r+s<=N else 0)+(t**(N-r-s)*F((N-r)*(N-s),N*N) if r+s<N else 0)
        for r,s in product(range(N+2),repeat=2):
            actual=H(r,s)+t/(1-t)*sum(t**n*(H(r+n,s+n)-H(r+n+1,s+n)-H(r+n,s+n+1)+H(r+n+1,s+n+1)) for n in range(N+1))
            d=N-r-s
            exp=(F(r*s,N*N)+t*(1-t**d)/((1-t)**2*N*N)) if d>0 else F(r*s,N*N)/(1-t) if d==0 else 0
            assert actual==exp,(N,t,r,s,actual,exp)
            count+=1
print("exact Abel projected shifted derivatives",count)
# Wedge identity after p-shell zero margins using independent four-cell differences
count=0
for N in range(1,23):
    for m in range(1,2*N+1):
        for p in range(1,m+1):
            # test all square-adjacent 2x2 arrays; these span row/column-zero arrays
            for r,s in product(range(max(0,p)),repeat=2):
                if r>s:continue
                x=y=0
                for a,b in product((0,1),repeat=2):
                    u,v=r+a,s+b;sg=(-1)**(a+b)
                    x+=sg*formula(N,p,u,v,m)
                    y+=sg*(max(u+v-N,0)-max(N+p-u-v-m,0)+u*v*((u+v==N)+(p==m and u+v<N)))
                assert x==y
                if m>N and p<=min(m-N,(N-1)//2):assert x==0
                count+=1
print("unmatched zero-margin wedge and exact low-shell tests",count)
# Exact primitive deck repetition phase correction per lap independently computed on general parity-preserving L powers.
count=0
for L in [((3,-4),(-2,3)),((1,4),(4,17)),((1,2),(0,1))]:
  for d in range(1,5):
    def apply(v):
        for _ in range(d):v=(L[0][0]*v[0]+L[0][1]*v[1],L[1][0]*v[0]+L[1][1]*v[1])
        return v
    for n in product(range(-2,3),repeat=2):
      q=F(3,7); Nj=(0,0); correction=F(0); rhs=0
      for k in range(1,10):
        v=apply(Nj); new=(v[0]+n[0],v[1]+n[1])
        correction+=v[1]*(q+n[0])-Nj[1]*q+F(v[0]*v[1]-Nj[0]*Nj[1],2)
        S=correction-new[1]*(q+F(new[0],2))+k*n[1]*(q+F(n[0],2))
        rhs+=n[0]*new[1]-n[1]*new[0]
        assert 2*S==rhs;assert S.denominator==1
        assert (new[0]*new[1]-k*n[0]*n[1])%2==0
        Nj=new; count+=1
print("primitive winding repeat phases and signs",count)
# threshold expansion exact, including absent and overlapping events via test counts
count=0
for m in range(1,40):
    for h in range(1,m+1):
        for n in range(m+1):
            assert sum((-1)**(k-h)*comb(k-1,h-1)*comb(n,k) for k in range(h,n+1))==(n>=h)
            count+=1
print("signed threshold binomial identity",count)
# Hyperbolic high multiplicity constants exist rationally; choose q=.5, R*=1.05, verify lambda*(q sqrt(R*))^3<1 via squaring.
Q=F(1,2); RR=F(21,20); lam=F(5829,1000)
assert Q*Q>F(1,5)
assert lam*lam*Q**6*RR**3<1
assert RR*Q*Q<1 and F(49,100)*RR**3<1
print("triple-imbalance geometric summability rational guards")
