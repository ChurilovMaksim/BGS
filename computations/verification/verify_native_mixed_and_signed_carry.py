"""Exact rational/whole arithmetic replays; never computes nor substitutes for the true pinned root phases."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import math,json
I=(1,0,0,1);L=(3,-4,-2,3);v=(1,-1)
def matmul(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def step(x):return(3*x[0]-4*x[1],-2*x[0]+3*x[1])
words=sites=seams=0;Lm=I
for m in range(1,14):
    Lm=matmul(Lm,L);a,b,c,d=1-Lm[0],-Lm[1],-Lm[2],1-Lm[3];det=a*d-b*c;assert det<0;D=-det; points=set();counts=[0]*(m+1)
    for bits in product(range(2),repeat=m):
        x=y=0
        for t in bits:x,y=3*x-4*y+t,-2*x+3*y-t
        u0=(-d*x+b*y,c*x-a*y);u=u0
        for t in bits:
            assert -D<=2*u[0]<=0 and -D<2*u[1]<D
            u=(3*u[0]-4*u[1]+D*t,-2*u[0]+3*u[1]-D*t);sites+=1
        assert u==u0 and u0 not in points;points.add(u0);counts[sum(bits)]+=1;words+=1
        if min(bits)==1: assert u0==(-D//2,0);seams+=1
    assert counts==[math.comb(m,k) for k in range(m+1)]
def center(x,D):return ((x+D//2)%D)-D//2
def digits(a,b,D,t):
    u=(center(a,D),center(b,D));ds=[]
    for k in range(t):
        w=step(u);v=(center(w[0],D),center(w[1],D));d=((v[0]-w[0])//D,(v[1]-w[1])//D)
        assert (v[0]-w[0])%D==0 and (v[1]-w[1])%D==0 and max(map(abs,d))<=4;ds.append(d);u=v
    return tuple(ds)
blocks=points=hoelder=0
for Q in range(2,22):
    J=0
    while 5**J<=3*Q*Q:J+=1
    t=2*J
    base=[(x,y,D) for D in range(2,Q+1) for x in range(D) for y in range(D) if math.gcd(math.gcd(x,y),D)==1]
    ds=[digits(x,y,D,3*t) for x,y,D in base];points+=len(ds)
    for i in range(3):
        seen={w[i*t:(i+1)*t] for w in ds};assert len(seen)==len(ds) and tuple([(0,0)]*t) not in seen;blocks+=len(seen)
    for q in (1,2,3):
        rhs=(1+80*F(1,2)**q)**t-1
        ss=[[sum(d!=(0,0) for d in x[i*t:(i+1)*t]) for i in range(q)] for x in ds]
        left=sum(F(1,2)**sum(s) for s in ss);fs=[sum(F(1,2)**(q*s[i]) for s in ss) for i in range(q)]
        assert left**q<=math.prod(fs)<=rhs**q;hoelder+=1
# Low support does not force low termwise mass: complete cyclic model illustrates exact inner cancellation with each term of modulus one.
models=0
for p in (3,5,7,11,13,17,19):
    for a in range(1,p):
        h=[((x+a)**2-x*x)%p for x in range(p)];assert len(set(h))==p;models+=1
assert len([a for a in range(12) if (2*a)%12==2])==2  # kernel cost cannot just be omitted
print(json.dumps(dict(status='pass',exact_centered_binary_words=words,exact_centered_chart_sites=sites,exact_negative_seam_periods=seams,exact_mixed_denominator_points=points,exact_window_injection_checks=blocks,exact_holder_products=hoelder,exact_non_native_inner_cancellation_controls=models,physical_asymptotic_simulated=False),sort_keys=True))
