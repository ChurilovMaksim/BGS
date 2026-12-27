"""Independent exact controls of TRACE-1891. No native spectrum computation."""
from fractions import Fraction as Q
from itertools import permutations
import random

def dist(x,y,N): return min((x-y)%N,(y-x)%N)

def partial(y,x,h,T,R,s):
    N=len(x)
    formula=Q(0)
    for j in range(T):
        a=y[h*j]
        d=sorted(dist(a,z,N) for z in x)[:h]
        formula+=sum(min(v,R)**s for v in d)
    formula/=h*T
    brute=min(sum(min(dist(y[i],x[p[i]],N),R)**s for i in range(h*T))
              for p in permutations(range(N)))/(h*T)
    assert formula==brute
    return formula

if __name__=="__main__":
    rng=random.Random(10191)
    # N=6, two source teeth, two designated copies each; filler labels arbitrary.
    # Touching open balls, tied boundaries and repeated target atoms included.
    for j in range(25):
        N=6; t=Q(rng.randrange(12),2)
        y=[t,t,(t+3)%N,(t+3)%N,Q(1,2),Q(5,2)]
        x=[Q(rng.randrange(12),2) for _ in range(N)]
        for R,s in [(Q(1),1),(Q(3,2),2)]:
            partial(y,x,2,2,R,s)
    print("50 exhaustive partial-matching identities (720 labeled permutations each) passed.")

    D=Q(41,5); Ast=Q(24914,100000)
    rows=[(0,32,Q('.0191')),(1,32,Q('.0127')),(2,64,Q('.0101')),
          (3,128,Q('.0057')),(4,256,Q('.0014')),(5,65536,Q('.000008'))]
    for p,m,tv in rows:
        a=8-p;R=Q(a,2);g=Q(a,4)-D*Ast/a
        assert 0<g<D/2 and 2*R<D
        value=(2*g**3/(3*D)-R**2/(4*m))/R**2
        assert value>tv
        print("Rank",p,"certified lower",float(value),">",float(tv))

    for R in [Q('5.3'),Q('41.2'),Q('92.4')]:
        for off in [Q(0),Q(1,10),D/2,D-Q(1,10)]:
            pts=[off+j*D for j in range(-20,21)]
            for s in [1,2,3]:
                got=sum(max(Q(0),min(x,R-x))**s for x in pts)
                expect=R**(s+1)/(2**s*(s+1)*D)
                assert abs(got-expect)<=2*(R/2)**s
    print("36 independent discrete-grid tent power checks passed.")
