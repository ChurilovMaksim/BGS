"""Exact known toral orbit/finite subgroup controls, not simulation of the physical Gibbs dynamics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math, json, random
from fractions import Fraction as F
from itertools import product
I=(1,0,0,1);L=(3,-4,-2,3)
def mul(A,B,M):
    a,b,c,d=A;e,f,g,h=B
    return tuple(x%M for x in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
def mp(m,M):
    A=I;B=tuple(x%M for x in L)
    while m:
        if m&1:A=mul(A,B,M)
        B=mul(B,B,M);m//=2
    return A
def ap(A,x,M):return ((A[0]*x[0]+A[1]*x[1])%M,(A[2]*x[0]+A[3]*x[1])%M)
def add(x,y,M):return ((x[0]+y[0])%M,(x[1]+y[1])%M)
def signed(x,M):return (x+M//2)%M-M//2
def norm(x,M):return max(min(i,M-i) for i in x)
rr=random.Random(415301);lifts=0
for s in range(1,12):
    M=41**s
    for u in (1,2,7,40,43,83):
        A=mp(5*(41**(s-1))*u,41*M)
        assert all((A[t]-I[t])%M==0 and ((A[t]-I[t])//M-u*(82,-116,-58,82)[t])%41==0 for t in range(4));lifts+=1
    for _ in range(24):
        x=(rr.randrange(M),rr.randrange(M));
        if all(y%41==0 for y in x):continue
        if s>1:
            y=ap(mp(5*41**(s-2),M),x,M);d=((y[0]-x[0])%M,(y[1]-x[1])%M);assert max(d)>0 and all((41*z)%M==0 for z in d)
        assert ap(mp(5*41**(s-1),M),x,M)==x;lifts+=1
subtests=greentests=occupied=0
for M in (6,7,10,14,15,21,35,41,82,123):
    prim41=41 if M%41==0 else 1
    for m in (1,2,3,4,5,6,8,10,12,15,20,30):
        Lm=mp(m,M);G=set(x for x in product(range(M),repeat=2) if ap(Lm,x,M)==x)
        H=set(x for x in G if not any((prim41*t)%M for t in x))
        where=((0,1), (1,-1)); test=[((0,1),),where,((0,-1),(m//2,1)),((0,2),(m-1,-1)),((0,3),(1,-1),(3,2))]
        for coeff in test:
            ps=[(mp(j,M),w) for j,w in coeff];B=sum(abs(w) for j,w in coeff)
            P=tuple(sum(w*A[j] for A,w in ps)%M for j in range(4)); Z=(0,0)
            K=set(x for x in G if ap(P,x,M)==Z); pre=set(x for x in G if ap(P,x,M) in H)
            assert len(pre)*len(K&H)==len(K)*len(H) and all(ap(P,h,M) in H for h in H)
            assert all(any(((x[0]-h[0])%M,(x[1]-h[1])%M) in K for h in H) for x in tuple(sorted(pre))[::max(1,len(pre)//15)])
            for x in tuple(sorted(pre-K))[::max(1,len(pre-K)//10)]:
                assert not ap(P,x,M)==Z;orb=[ap(mp(j,M),x,M) for j in range(m)]; b=ap(P,x,M); distb=sum(norm(ap(mp(j,M),b,M),M) for j in range(m));dista=sum(norm(v,M) for v in orb)
                assert 82*distb>=m*M and distb<=B*dista;occupied+=1
            subtests+=1
        for x in tuple(sorted(G))[::max(1,len(G)//10)]:
            O=[tuple(signed(z,M) for z in ap(mp(j,M),x,M)) for j in range(m)]
            ns=[]
            for v,w in zip(O,O[1:]+O[:1]):
                nu=(w[0]-3*v[0]+4*v[1],w[1]+2*v[0]-3*v[1]);assert all(t%M==0 for t in nu);ns.append(tuple(t//M for t in nu))
            sig=sum(n!=(0,0) for n in ns);dists=sum(max(map(abs,v)) for v in O)
            assert sig*M<=8*dists and dists<=40*M*sig;greentests+=1
# Exact Fourier restriction via exponent multiplicities: every nontrivial scalar character average is a whole cyclic sum.
chars=0
for d in (1,2,3,4,5,7):
    M=41*d
    for step in (v for v in range(1,M+1) if M%v==0):
        for a in range(M):
            roots=[(j*(M//step)*a)%M for j in range(step)]; R=set(roots)
            assert (len(R)==1)==(a%step==0) and all(roots.count(t)*len(R)==step for t in R);chars+=1
# Bare contribution at the clock 5N/41 and explicit large-radical formula.
for n in range(1,13):
    N=41**n;m=5*N//41
    assert 4*m<N and F(N*N,m)==F(41*N,5) and mp(m,N)==tuple(x%N for x in I)
# Wrong zero-target deletion would include identity; all pure co-prime inputs escape this nonzero-primary test.
assert occupied and (0,0) in G and ap(I,(0,0),M)==(0,0)
print(json.dumps(dict(status='pass',exact_primary_lifts=lifts,exact_kernel_preimage_counts=subtests,exact_nonzero_primary_relation_orbits=occupied,exact_centered_carry_orbits=greentests,exact_finite_character_restrictions=chars,exact_native_bare_radical_clocks=12,physical_Hellinger_or_asymptotic_simulated=False),sort_keys=True))
