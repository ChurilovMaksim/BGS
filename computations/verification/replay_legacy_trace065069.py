if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from math import factorial, comb
def edge(c): return {tuple(sorted((x,y))) for x,y in zip(c,c[1:]+c[:1])}
def mat(n,c):
    e=edge(tuple(range(n))); f=edge(c)
    return [[int(tuple(sorted((i,j))) in e)-int(tuple(sorted((i,j))) in f) for j in range(n)] for i in range(n)]
def rank(a,p):
    a=[list(map(lambda x:x%p,row)) for row in a]; r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None: continue
        a[r],a[i]=a[i],a[r]; z=pow(a[r][j],-1,p)
        a[r]=[(x*z)%p for x in a[r]]
        for i in range(r+1,len(a)):
            if a[i][j]: a[i]=[(x-a[i][j]*y)%p for x,y in zip(a[i],a[r])]
        r+=1
    return r
def restrict(a,i,j):
    b=[row[:] for row in a]
    for k in range(len(b)): b[i][k]+=b[j][k]
    for k in range(len(b)): b[k][i]+=b[k][j]
    return [[x for k,x in enumerate(row) if k!=j] for l,row in enumerate(b) if l!=j]
count=0
for n in range(3,9):
  for p in (3,5,7):
    c=Counter()
    for tail in permutations(range(1,n)):
      if tail[0]>tail[-1]:continue
      a=mat(n,(0,)+tail); r=rank(a,p); c[r]+=1; count+=1
      k=sum(any(row) for row in a); b=len(edge(tuple(range(n)))-edge((0,)+tail))
      assert k<=4*r and b<=k
      assert r!=1 and (r!=3 or (n,p)==(5,5))
      if r==2:
        zeros=0
        for i,j in combinations(range(n),2):
          rr=rank(restrict(a,i,j),p)
          assert rr in (0,2)
          zeros+=rr==0
        assert (k,zeros) in ((4,2),(6,1))
    if n>=5: assert c[2]==n*(n-4)
print("cycle classification and rank-two restrictions",count)
# Exhaustive exact coupling support, restricted to labels N=2,3 and n<=6.
def allpart(n):
  if n==0: yield ();return
  for a in allpart(n-1):
    for i in range(1+max(a,default=-1)+1):
      yield a+(i,)
cnt=0
for n in range(3,8):
  for x in allpart(n):
    groups=defaultdict(list)
    for i,v in enumerate(x):groups[v].append(i)
    k3=sum(comb(len(g),3) for g in groups.values())
    collisions=sum(comb(len(g),2) for g in groups.values())
    doubles=sum(len(g)==2 for g in groups.values())
    for pp in product(*(permutations(g) for g in groups.values())):
      h=list(range(n))
      for g,t in zip(groups.values(),pp):
        for i,j in zip(g,t): h[i]=j
      moved=[int(h[i]!=i) for i in range(n)]
      w=sum(moved[i]*(moved[(i+1)%n]+moved[(i+2)%n]) for i in range(n))
      t2=sum(len(g)==2 and h[g[0]]!=g[0] for g in groups.values())
      a=mat(n,tuple(h))
      for p in (2,3,5):
        r=rank(a,p)
        for b in (t2,t2+collisions-doubles):
          assert abs(r-2*b)<=12*k3+12*w
        if k3+w==0:assert r==2*t2
      cnt+=1
print("occupation/permutation couplings",cnt)
# Direct shift products and finite cumulant, no reliance on harmonic summand formulas.
def tr(N,shifts):
    total=F(0)
    for k in range(-2*N+1,2*N,2):
      v=F(1); j=k
      for s in shifts:
        l=j-2*s
        if not -2*N<l<2*N: v=0;break
        v*=F(j-s,j);j=l
      if j==k:total+=v
    return total
def H(r,m):return sum((F(2,2*j+1)**r for j in range(m)),F(0))
cnt=0
for N in range(2,31):
  for n in range(1,2*N+4):
    t1=tr(N,[n,-n]);t2=tr(N,[2*n,-2*n]);t3=tr(N,[n,n,-2*n]);t4b=tr(N,[n,n,-n,-n]);t4a=tr(N,[n,-n,n,-n])
    k=-N+2*t1-t2/2+2*t3-2*t4b-t4a
    if n<N:
      target=F(n,8)*(2*H(1,N-n)-H(1,N)-H(1,abs(N-2*n)))-F(n*n,8)*(H(2,N)-H(2,N-n))
    elif n<=2*N:
      target=N-n-F(n,4)*(H(1,N)-H(1,n-N))-F(n*n,8)*(H(2,N)-H(2,n-N))
    else:target=-N
    assert k==target
    assert N-t1/2==(F(n,2)+F(n,4)*(H(1,N)-H(1,abs(N-n))) if n<=2*N else N)
    cnt+=1
print("CSE exact direct shifts vs harmonic formulas",cnt)
# Weyl dimensions sharp modes using independently computed product.
for N in range(2,51):
  for beta,l,alpha in ((1,[2]+[0]*(N-2)+[-2],F(2)),(2,[1]+[0]*(N-2)+[-1],F(1)),(4,[1,1]+[0]*(2*N-4)+[-1,-1],F(1,2))):
    d=F(1)
    for i,j in combinations(range(len(l)),2):d*=F(l[i]-l[j]+j-i,j-i)
    f=N*N-alpha*N/(N-1+alpha)
    expected=(F(4*(N-1)*(N+2)**2,(N+1)**2*(N+3)) if beta==1 else F(1) if beta==2 else F((N-1)**2*(2*N+1),(2*N-1)**2*(2*N-3)))
    assert (f*f/d if beta!=2 else F(1))==expected
    if beta==2: assert d==f==N*N-1
print("Weyl dimension sharp variance",147)
# Exact symmetric Laurent eigenproblem with literal monomials, independent
# of archived checkpoint. Downward recursion uses coefficient dictionary.
def dom(a,b): return all(sum(a[:j])>=sum(b[:j]) for j in range(1,len(a)))
def ener(a,alpha): return sum(x*x for x in a)+sum((len(a)-1-2*i)*x for i,x in enumerate(a))/alpha
def action(a,alpha):
    n=len(a); out=defaultdict(F)
    for x in set(permutations(a)):
      out[x]+=sum(i*i for i in x)
      for i,j in combinations(range(n),2):
        if x[i]<=x[j]:continue
        m=x[i]-x[j]
        for r in range(m+1):
          y=list(x);y[i]-=r;y[j]+=r
          out[tuple(y)]+=F(m*(1 if r in (0,m) else 2),1)/alpha
    return out
cnt=0
for n in range(2,6):
  sigs=sorted({tuple(sorted(a,reverse=True)) for a in product(range(-2,3),repeat=n) if sum(a)==0},reverse=True)
  for alpha in (F(1,2),F(1),F(2),F(7,3)):
    acts={a:action(a,alpha) for a in sigs}
    for a in sigs:
      if not any(a):continue
      u={a:F(1)}; E=ener(a,alpha)
      for b in sigs:
        if b==a or not dom(a,b):continue
        u[b]=sum(c*acts[v].get(b,F(0)) for v,c in u.items())/(E-ener(b,alpha))
      assert all(c>=0 for c in u.values())
      zero=u.get((0,)*n,F(0)); S=sum(c*len(set(permutations(v))) for v,c in u.items())
      K=min(a[0],-a[-1])
      assert zero/S<=1/(1+alpha*E/(2*K))<=1/(n+alpha*K)<=1/(n+alpha)
      assert (zero/S==1/(n+alpha))==(a==(1,)+(0,)*(n-2)+(-1,))
      cnt+=1
print("Jack exact Laurent triangular signatures",cnt)
# Direct constant coefficient circular beta=4 density from pair factors.
# No weighted shifts; this gives independent p_n moments for tiny N.
for N in range(2,5):
  dens={(0,)*N:1}
  for i,j in combinations(range(N),2):
    out=defaultdict(int)
    for a,c in dens.items():
      for k in range(-2,3):
        b=list(a);b[i]+=k;b[j]-=k
        out[tuple(b)]+=c*(-1)**abs(k)*comb(4,k+2)
    dens=out
  def moment(n,r):
    val=0
    for x in product(range(N),repeat=r):
      for y in product(range(N),repeat=r):
        a=tuple(n*(x.count(i)-y.count(i)) for i in range(N))
        val+=dens.get(a,0)
    return F(val,dens[(0,)*N])
  for n in range(1,2*N+1):
    m=moment(n,1);k=moment(n,2)-2*m*m
    t1=tr(N,[n,-n]);t2=tr(N,[2*n,-2*n]);t3=tr(N,[n,n,-2*n]);t4b=tr(N,[n,n,-n,-n]);t4a=tr(N,[n,-n,n,-n])
    assert m==N-t1/2 and k==-N+2*t1-t2/2+2*t3-2*t4b-t4a
print("CSE direct density coefficient checks",18)
