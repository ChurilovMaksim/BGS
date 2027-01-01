import math,itertools,random,json
from fractions import Fraction
rng=random.Random(20270101)
def check(b):
    if not b: raise RuntimeError('finite control failed')
A=((3,-2),(-4,3)); I=((1,0),(0,1)); p=41;lam=3+2*math.sqrt(2)
def mul(X,Y,mod=None):
    Z=tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return Z if mod is None else tuple(tuple(x%mod for x in row) for row in Z)
def power(X,n,mod=None):
    Y=I
    while n:
      if n&1:Y=mul(Y,X,mod)
      X=mul(X,X,mod);n//=2
    return Y
def vec(X,v):return tuple(sum(X[i][j]*v[j] for j in range(2)) for i in range(2))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(X,Y):return tuple(tuple(X[i][j]-Y[i][j] for j in range(2)) for i in range(2))
def det(X):return X[0][0]*X[1][1]-X[0][1]*X[1][0]
def adj(X):return ((X[1][1],-X[0][1]),(-X[1][0],X[0][0]))
def lattice(v,B):
    D=det(B);u=vec(adj(B),v);return all(a%D==0 for a in u)
counts=dict(gap=0,valuation=0,echo=0,charge=0);maxratio=0.
for m in (120,211,400,700):
  B=sub(power(A,m),I)
  for _ in range(30):
    r=rng.randint(1,7);K=4;Q=rng.randint(1,100);ts=sorted(rng.randrange(m) for j in range(r));ns=[tuple(rng.randint(-K,K) for _ in range(2)) for j in ts]
    ds=sorted(set(ts)); gaps=[((ds[(j+1)%len(ds)]-ds[j])%m or m,ds[j]) for j in range(len(ds))];g,t=max(gaps);s=-(t+g//2)
    us=[(t+s)%m for t in ts];check(min(min(us),m-max(us))>=g/2-1)
    k=(0,0)
    for t,n in zip(us,ns):k=add(k,vec(power(A,t),n))
    condition=100*Q*K*r*lam**(-m/(3*r))
    if condition<1:
      check(not lattice(tuple(Q*x for x in k),B) or k==(0,0));counts['gap']+=1
      maxratio=max(maxratio,condition)
# exact mod-p valuation of L^5-I, and all small prime-power lag echoes.
C=sub(power(A,5),I);check(all(x%p==0 for row in C for x in row));check(det(tuple(tuple(x//p for x in row) for row in C))%p!=0)
for a in (1,2,3,4):
  d=5*p**(a-1);q=p**a;bins=[0]*(a+1)
  for t in range(d):
    if t%5:b=0
    elif t==0:b=a
    else:
      u=t//5;v=0
      while u%p==0:u//=p;v+=1
      b=min(a,1+v)
    bins[b]+=1
    if t<100 or t%d==d-1:
      X=sub(power(A,t,q),I)
      check(all(x%p**b==0 for row in X for x in row))
      if b<a:check(det(tuple(tuple(x//p**b for x in row) for row in X))%p!=0)
      counts['valuation']+=1
  probs=list(map(lambda x:Fraction(x,d),bins));expect=[Fraction(4,5)]+[Fraction(40,5*p**b) for b in range(1,a)]+[Fraction(1,5*p**(a-1))]
  check(probs==expect and sum(probs)==1)
  for c in range(1,a+1):check(sum(probs[c:])==Fraction(1,5*p**(c-1)));counts['echo']+=1
# Exact independent uniform quotient mixture of two collapsed diagonal charges.
for n in (6,9,15):
  for a,b,c,d in ((1,2,3,4),(2,4,0,3),(1,-1,2,0)):
    C=[0]*n
    for x,y in itertools.product(range(n),repeat=2):C[((a+b)*x+(c+d)*y)%n]+=1
    H1=sorted({(a+b)*x%n for x in range(n)});H2=sorted({(c+d)*y%n for y in range(n)});R=[0]*n
    for x,y in itertools.product(H1,H2):R[(x+y)%n]+=1
    check([Fraction(v,n*n) for v in C]==[Fraction(v,len(H1)*len(H2)) for v in R]);counts['charge']+=1
print(json.dumps(dict(status='PASS',counts=counts,max_gap_guard=maxratio),sort_keys=True,indent=2))
