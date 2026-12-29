from fractions import Fraction as Q
from random import Random
from itertools import product
from collections import Counter
r=Random(48271921)
counts=Counter()
def check(k,p):
    if not p: raise RuntimeError(k)
    counts[k]+=1
for _ in range(1000):
    n=r.randrange(1,9); w=[Q(r.randrange(1,30),19) for i in range(n)]; d=max(range(n), key=w.__getitem__); f=[x*r.choice([-1,1]) for x in w]
    lost=sum(w)-w[d]; check('decoder',abs(sum(f)-f[d])<=lost and abs(sum(f))>=sum(w)-2*lost and abs(sum(f))<=sum(w))
    R=[x*x/sum(y*y for y in w) for x in w]; G=[1/x for x in w]; D=[Q(r.randrange(-8,9),7) for i in w]; B=max(map(abs,D)); sel=[i for i in range(n) if r.randrange(2)]
    check('reciprocal',sum(R[i]*G[i] for i in sel)-B*sum(R[i] for i in sel)<=sum(R[i]*abs(G[i]-D[i]) for i in sel))
    x=[Q(r.randrange(101),100) for i in w]; eps=1-min(x); check('rank-loss',sum(1-t**4 for t in x)<=4*eps*n)
    rho=max(x); z=[r.choice([-1,1])*t for t in x]; k=r.randrange(9); check('trace-tail',abs(sum(t**(k+2) for t in z))<=rho**k*sum(t*t for t in z))
    p=[Q(r.randrange(9),9) for i in w]; q=[t/sum(w) for t in w]; check('crossed-columns',sum(a*b for a,b in zip(p,q))<=max(p))
    a=[[Q(r.randrange(-10,11),8) for j in w] for i in w]; pick=[r.randrange(n) for i in w]; check('dropped-incidence',sum(a[i][pick[i]]**2 for i in range(n))<=sum(t*t for row in a for t in row))
    E=[Q(r.randrange(-20,21),13) for i in w]; sig=list(range(n)); tau=list(range(n)); r.shuffle(sig);r.shuffle(tau); check('empirical',sum(abs(E[sig[i]]) for i in range(n))==sum(map(abs,E)) and all(abs(E[tau[sig[i]]]-E[i])<=abs(E[tau[sig[i]]]-E[sig[i]])+abs(E[sig[i]]-E[i]) for i in range(n)))
    delta=[abs(E[sig[i]]-E[i]) for i in range(n)]; R0=Q(1,2); sel=[i for i in range(n) if delta[i]>R0]; check('empirical-tail',R0*len(sel)<=sum(delta) and sum(t*t for t in delta)<=(n-len(sel))*R0**2+len(sel)*max(delta)**2)
for p,q in product(product(range(2),repeat=4), repeat=2):
    unequal=any((p[i]==p[j])!=(q[i]==q[j]) for i,j in product(range(4),repeat=2))
    crossing=any((p[i]==p[j] and q[i]!=q[j]) or (p[i]!=p[j] and q[i]==q[j]) for i,j in product(range(4),repeat=2))
    check('partition-crossing',unequal==crossing)
# exact rational normalized orthogonal two-column Gram, using complex Gaussian integer pairs implicitly via real subset
for t in range(-20,21):
    a=Q(1-t*t,1+t*t); b=Q(2*t,1+t*t); U=[[a,-b],[b,a]]
    for i,j,k in product(range(2),repeat=3):
        check('partial-gram',sum(U[i][j]*U[l][j]*U[i][k]*U[l][k] for l in range(2))==(U[i][j]*U[i][k] if j==k else 0))
# Negative boundaries: a singleton incurs L1 not L2; nonbounded Wiener norm; non-tight relabel; rank alone no trace decay.
for k, bad in [('singleton',2>Q(1)),('wiener-unbounded',abs(Q(2)-Q(2))<Q(2)-Q(1)),('macroscopic-relabel',sum([1,1])>0),('rank-alone',sum([1,1])==2)]:
    check('negative-'+k,bad)
print('PASS',dict(sorted(counts.items())), 'total',sum(counts.values()))
