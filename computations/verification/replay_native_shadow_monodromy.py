#!/usr/bin/env python3
"""Independent exact deck, moving-frame, aliased-source and shadow-character controls."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict, Counter, deque
from functools import lru_cache, reduce
from math import gcd,factorial
import random,json
def ck(v,s):
    if not v:raise ArithmeticError(s)
def cd(x,n):
    x%=n;return x if x<=n//2 else x-n
def mm(X,Y):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*Y)) for row in X)
def mv(X,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in X)
I=((1,0),(0,1))
def pw(M,k):
    A=I
    while k:
        if k&1:A=mm(A,M)
        k//=2
        if k:M=mm(M,M)
    return A
def L(t,x):return tuple(t*v-x[i-1]-x[(i+1)%len(x)] for i,v in enumerate(x))
def vv(d,m):return tuple(d**((-i)%m) for i in range(m))
def dot(x,y):return sum(u*v for u,v in zip(x,y))
@lru_cache(None)
def centers(t,m):
    T=pw(((0,1),(-1,t)),m)
    (a,b),(c,d)=((T[0][0]-1,T[0][1]),(T[1][0],T[1][1]-1));G=abs(a*d-b*c)
    # The columns of the adjugate generate T^{-1}Z²/Z² on this denominator.
    gen=[(d,-c),(-b,a)];seen={(0,0)};queue=deque([(0,0)])
    while queue:
        p=queue.popleft()
        for u,v in gen:
            z=((p[0]+u)%G,(p[1]+v)%G)
            if z not in seen:seen.add(z);queue.append(z)
    ck(len(seen)==G,'all classical fixed points')
    res=[]
    for x0,x1 in sorted(seen):
        p=[];a,b=x0,x1
        for _ in range(m):
            p.append(a);a,b=b,(t*b-a)%G
        ck((a,b)==(x0,x1) and not any(w%G for w in L(t,p)),'closed true positions')
        res.append(tuple(p))
    return G,res

def inverse(M):
    n=len(M);Q=[[F(v) for v in x]+[F(i==j) for j in range(n)] for i,x in enumerate(M)]
    for h in range(n):
        k=next(k for k in range(h,n) if Q[k][h]);Q[h],Q[k]=Q[k],Q[h];p=Q[h][h];Q[h]=[x/p for x in Q[h]]
        for k in range(n):
            if k!=h:
                f=Q[k][h];Q[k]=[x-f*y for x,y in zip(Q[k],Q[h])]
    return [x[n:] for x in Q]
@lru_cache(None)
def Linv(t,m):
    A=[[0]*m for j in range(m)]
    for j in range(m):A[j][j]+=t;A[j][(j+1)%m]-=1;A[j][(j-1)%m]-=1
    return inverse(A)
def rounded(num,den,n):return (2*(-n*num)+den)//(2*den)%n
def phaseW(n,g,x):
    l,k=g;return (n*l*k+2*k*(x+pow(2,-1,n)*l))%(2*n)
def phaseM(n,A,x,y):
    a,b,c,d=A;return (2*pow(2*b,-1,n)*(d*x*x-2*x*y+a*y*y))%(2*n)
def fphase(n,j,x):return (2*((2*j-1)*x**3+x*x+3*x))%(2*n)
def lift(A,q,G,ell):
    a,b,c,d=A;sgn=1 if b>0 else -1
    q1=q[1%len(q)]
    return (abs(b)*q[0],sgn*(a*q[0]-q1+G*ell)),abs(b)*G
def gauge_case(A,m,n,ell,q,G,rng):
    a,b,c,d=A;R=((a,-b),(-c,d));z,den=lift(A,q,G,ell);z=tuple(u%den for u in z)
    seq=[]
    for j in range(m+1):
        seq.append(tuple(rounded(v,den,n) for v in z));z=tuple(v%den for v in mv(R,z))
    ck(seq[0][0]==seq[m][0],'exact identical terminal position label')
    shiftmax=0;entrychecks=0
    for j in range(m):
        u=seq[j];v=seq[j+1]; jump=tuple((a-b)%n for a,b in zip(mv(R,u),v))
        shiftmax=max(shiftmax,max(abs(cd(x,n)) for x in jump))
        ck(2*shiftmax<=max(sum(abs(x) for x in row) for row in R)+1,'bounded roundoff kick')
        scal=set()
        for X,Y in product(range(n),repeat=2):
            orig=fphase(n,j,X-v[0])+phaseM(n,A,X-v[0],Y-u[0])
            gauged=orig-phaseW(n,v,X-v[0])+phaseW(n,u,Y-u[0])
            other=fphase(n,j,X-v[0])+phaseW(n,jump,X)+phaseM(n,A,X+jump[0],Y)
            scal.add((gauged-other)%(2*n));entrychecks+=1
        ck(len(scal)==1,'native Weyl factors differ by one fixed scalar per edge')
    x=tuple(rng.randrange(n) for _ in range(m));xp=tuple((v+g[0])%n for v,g in zip(x,seq))
    summed=original=0
    for j in range(m):
        i=(j+1)%m;xo,xi=x[i],x[j]
        original+=fphase(n,j,xo)+phaseM(n,A,xo,xi)
        summed+=fphase(n,j,xp[i]-seq[j+1][0])+phaseM(n,A,xp[i]-seq[j+1][0],xp[j]-seq[j][0])-phaseW(n,seq[j+1],xp[i]-seq[j+1][0])+phaseW(n,seq[j],xp[j]-seq[j][0])
    seam=phaseW(n,seq[m],x[0])-phaseW(n,seq[0],x[0])
    ck((summed+seam-original)%(2*n)==0,'exact restored terminal gauge product')
    return entrychecks, bool(seam%(2*n)),seq[0]!=seq[m]

native=(3,-4,-2,3); cats=[native,(1,2,1,3),(2,1,1,1),(-3,4,2,-3),(1,3,1,4)]
geo=[];gchecks=gseams=gaugepaths=gresh=0
for A,ms in [(native,[1,2,3,4,5]),(cats[1],[1,2,3,4]),(cats[2],[1,2,3,4]),(cats[3],[1,2,3]),(cats[4],[1,2,3])]:
    a,b,c,d=A;t=a+d;R=((a,-b),(-c,d));rng=random.Random(sum(A)*93)
    for m in ms:
        G,qs=centers(t,m);h=gcd(abs(b),d**m-1);v=vv(d,m);types=Counter(); liftable=0
        T=pw(R,m)
        for q in qs:
            w=tuple(y//G for y in L(t,q));ka=(-dot(v,w))%h;types[ka]+=1
            phases=[]
            for l in range(abs(b)):
                z,den=lift(A,q,G,l);z=tuple(y%den for y in z);final=tuple(y%den for y in mv(T,z))
                ck(final[0]==z[0] and (final[1]-z[1])%G==0,'all possible real torus deck lifts')
                deck=((1 if b>0 else -1)*(final[1]-z[1])//G)%abs(b)
                ck(deck%h==ka,'intrinsic holonomy equals stated cyclic winding index')
                phases.append(deck)
            ck((0 in phases)==(ka==0),'periodic lift iff zero obstruction');liftable+=0 in phases
        ck(set(types.values())=={G//h} and len(types)==h,'full fixed-group obstruction fibers')
        # sample both possible deck types; all of the small fixed groups.
        choices=qs if len(qs)<=16 else rng.sample(qs,min(23,len(qs)))
        for q in choices:
            en,se,sh=gauge_case(A,m,7,rng.randrange(abs(b)),q,G,rng)
            gchecks+=en;gseams+=se;gaugepaths+=1;gresh+=sh
        geo.append(dict(t=t,b=b,m=m,total=G,deck_order=h,liftable=liftable))

# Complete actual coordinate grids. Independent momentum lifts already tested above,
# compare force wrap congruence, q reconstruction and every sampled character.
gwords=0;individuals=0;charchecks=0
for A,n,m in [(native,7,3),(native,5,4),(native,3,5),(native,11,2),(cats[1],5,4),(cats[4],7,3)]:
    a,b,c,d=A;t=a+d;h=gcd(abs(b),d**m-1);v=vv(d,m);I0=Linv(t,m);G,qs=centers(t,m);qset=set(qs)
    rng=random.Random(m*n+4);ng=tuple(rng.randrange(-7,8) for _ in range(m));theta=mv(I0,ng)
    for D in product(range(n),repeat=m):
        LD=L(t,D);r=tuple(cd(x,n) for x in LD);wi=tuple((x-y)//n for x,y in zip(LD,r));q=mv(I0,wi)
        Q=tuple(int((x%1)*G) for x in q);ck(Q in qset,'integer winding chooses an actual center')
        k1=(-dot(v,wi))%h
        k2=(pow(n,-1,h)*dot(v,r))%h if h>1 else 0
        ck(k1==k2,'intrinsic deck read solely from truncated force')
        H=tuple(x+n*rng.randint(-3,3) for x in r);wrap=tuple((u-y)//n for u,y in zip(H,r))
        ck((dot(ng,q)-(F(dot(ng,D),n)-dot(theta,H)/n+dot(theta,wrap))).denominator==1,'uniform physical character split')
        gwords+=1;individuals+=bool(k1);charchecks+=1

# Strict full-source image cokernel, even with composite |b|. Independently
# enumerate low integer lifts modulo b and solve the cyclic scalar system.
lattice=0
for b,d,m in [(-4,3,1),(-4,3,2),(-4,3,3),(-4,3,4),(6,5,3),(5,2,3),(9,2,2)]:
    n=abs(b);h=gcd(n,d**m-1);v=vv(d,m)
    xs=list(product(range(n),repeat=m));im={tuple((d*x[i-1]-x[i])%n for i in range(m)) for x in xs}
    for x in xs:ck((x in im)==(dot(v,x)%h==0),'entire integral source lattice mod b');lattice+=1

# Source words with large and small raw coefficients, varying clock/root; direct
# double Weyl insertions, the holonomy wrap identity and factorization over edges.
raw=wrapped=nonlift=0
for A in cats:
    a,b,c,d=A;t=a+d;rng=random.Random(9+sum(A)*79)
    for m in range(1,11):
        n=11;h=gcd(abs(b),d**m-1);v=vv(d,m);theta=tuple(F(rng.randint(-13,13),17) for _ in range(m))
        for test in range(99):
            H=[0]*m;factor=0;expense=0
            for sg in (-1,1):
                for i in range(m):
                    k,l=(rng.randint(-19,19),rng.randint(-7,7)) if test%3 else (0,rng.randint(-1,1))
                    j=(i+1)%m
                    H[j]+=sg*(b*k+d*l);H[i]-=sg*l
                    factor+=sg*((b*k+d*l)*theta[j]-l*theta[i]);expense+=abs(b*k+d*l)+abs(l)
            ck(dot(v,H)%h==0 and dot(theta,H)==factor,'generator congruence and local unit phase')
            r=tuple(cd(x,n) for x in H);w=tuple((x-y)//n for x,y in zip(H,r))
            ka=pow(n,-1,h)*dot(v,r)%h if h>1 else 0
            ck(ka==(-dot(v,w))%h and (not ka or max(map(abs,H))>=F(n,2)),'compulsory actual raw alias')
            ck(sum(map(abs,H))<=expense,'two-speed tail weight budget')
            raw+=1;wrapped+=any(w);nonlift+=bool(ka)

# Exact character orthogonality on the whole centers group. Center enumeration and
# character construction are independent of sampled coordinate near-shadow checks.
ortho=0
for t,m in [(6,1),(6,2),(3,3),(4,2),(-6,2)]:
    G,qs=centers(t,m)
    chars=[tuple(x//G for x in L(t,q)) for q in qs]
    for q in qs:
        vals=Counter(dot(k,q)%G for k in chars)
        if not any(q):ck(vals=={0:G},'trivial exact character')
        else:
            d0=gcd(G,reduce(gcd,vals.keys()))
            ck(d0<G and vals=={j:d0 for j in range(0,G,d0)},'exact uniform nontrivial character sum = zero')
        ortho+=1
# Literal numerical constants, entirely rational.
expupper=sum(F(1,factorial(i)) for i in range(11))+F(1,factorial(11))*F(12,11)
ck(expupper<F(68,25) and F(68,25)**173<2*10**75,'rigorous exponential upper bound')
ck(F(24,5)/2-F(4*52*2*10**75,10**80)>F(239,100),'strict native alias rate')
delta=F(1,10**75);ck(delta/36-F(4*52*3,10**80)>delta/50,'native geometric rate')
ck(sum(F(177,100)**i/factorial(i) for i in range(9))>F(583,100)
       and (F(583,100)-3)**2>8 and F(177,100)*F(27,10)/2<F(239,100),'strict full individual-tube window')
print(json.dumps(dict(scope='exact torus deck counts, Weyl gauge phases, source and shadow character arithmetic; not evidence of spectral universality',
    classical_shadow_centers=sum(r['total'] for r in geo),all_deck_lifts=sum(r['total']*abs(r['b']) for r in geo),
    ordered_native_gauge_path_tests=gaugepaths,individual_twoN_phase_entry_checks=gchecks,
    genuinely_nonidentity_seams=gresh,nonzero_sampled_terminal_phases=gseams,
    actual_grid_difference_words=gwords,nonliftable_grid_words=individuals,exact_character_factorizations=charchecks,
    complete_integral_lattice_checks=lattice,independent_raw_source_words=raw,wrapped_sources=wrapped,
    nonliftable_raw_sources=nonlift,full_group_orthogonality_characters=ortho,
    exact_alias_rate='>2.39',full_L1_native_initial_plateau='m <= 2.7 N',geometric_cases=geo),indent=2))
