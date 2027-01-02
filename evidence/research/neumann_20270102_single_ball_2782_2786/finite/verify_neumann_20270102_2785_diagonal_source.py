from fractions import Fraction as Q
import json,itertools
# Exact integration of t·w for the given symmetric quadratic tent.
# w=256*(t−5/4)^2 on [5/4,3/2], reflected on [3/2,7/4].
half=Q(256,3)*Q(1,4)**3
if 2*half!=Q(8,3) or Q(3,2)*2*half!=4: raise ValueError('canonical integral')
def w(t): return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
errs=[]
for N in (3,5,7,9,13,41,81,101,1681):
    val=sum(w(Q(m,N))*m for m in range(2*N))/N**2
    if abs(val-4)>Q(20,N*N): raise ValueError('Riemann')
    errs.append((N,str(val)))
# Two actual distinct orbit names: one period1 repeat and one period2 repeat.
# Exact signed cross-root cyclic reindexing at m=4 with invariant weights.
m=4
roots=[(0,0),(1,0),(1,1),(2,0),(2,1)]
b={x: [Q(2,3),Q(-4,7),Q(5,11)][x[0]] for x in roots}
W={x: [Q(1),Q(3,5),Q(2,9)][x[0]] for x in roots}
def F(x,t): return (x[0],(x[1]+t)%(1 if x[0]==0 else 2))
def chi(x,y): return Q(1) if x[1]==y[1] else Q(1,3)
# Integrate forward cyclic gap of independent Bernoulli successes, here exact product telescoping.
# A certain success exists for every pair because each name visits state0.
def kernel(x,y,a0,b0):
    O=[((i+a0)%m,(j+b0)%m) for i in range(m) for j in range(m)]
    start=O.index((0,0)); U=O[start+1:]+O[:start]
    return chi(x,y)*sum((prod(1-chi(F(x,i),F(y,j)) for i,j in U[:k]) for k in range(m*m)),Q(0))
def prod(xs):
    p=Q(1)
    for x in xs: p*=x
    return p
p=Q(0); direct=Q(0); n=0
for x,y in itertools.product(roots,repeat=2):
    if x[0]==y[0]: continue
    factor=b[x]*b[y]*W[x]*W[y]
    direct+=factor
    p+=factor*sum(kernel(x,y,a,b0) for a,b0 in itertools.product(range(m),repeat=2))/m**2
    n+=1
if p!=direct: raise ValueError('distinct reroot')
# Noninvariant nonzero displacement condition under independent reroot: roots (name1,phase0), (name2,phase0)
# viewed as residues mod 6 with labels 1,4 at phase0 and 2,5 at phase1; K={0,3}.
labels={(0,0):0,(1,0):1,(1,1):2,(2,0):4,(2,1):5}
x,y=(1,0),(2,0)
rad=lambda x,y:(labels[y]-labels[x])%6 in (0,3)
if not rad(x,y) or rad(x,F(y,1)): raise ValueError('radical adversary')
print(json.dumps(dict(canonical=errs, distinct_pairs=n, exact_palm=str(p), radical_noninvariant=True),sort_keys=True))
