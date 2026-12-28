"""Exact finite constituent controls for growing-calendar winding information.
Tests divisor sums, distinct calendar native preimages, complex decoder and
conditional probability product inequalities. No semiclassical asymptotic simulation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from math import gcd,isqrt,lcm
from fractions import Fraction
from random import Random
from collections import defaultdict
rng=Random(9182026)

def divisors(n):
    ds=set()
    for i in range(1,isqrt(n)+1):
        if n%i==0:ds.add(i);ds.add(n//i)
    return sorted(ds)
def phi(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))
phis={n:phi(n) for n in range(1,401)}
checks=calendar_checks=0
for m in range(1,401):
    ds=divisors(m);assert sum(phis[d] for d in ds)==m
    direct=0
    for L in range(1,121):
        direct+=gcd(m,L)
        formula=sum(phis[d]*(L//d) for d in ds)
        assert direct==formula<=L*len(ds)
        assert all(phis[d]*(L//d)<=L for d in ds)
        checks+=1
for _ in range(600):
    m=rng.randint(1,400);L=rng.randint(1,100)
    ints=[i for i in range(max(1,m-L),m+L+1) if i!=m]
    chosen=rng.sample(ints,rng.randint(0,len(ints)))
    lhs=sum(gcd(m,i) for i in chosen)
    assert lhs<=2*L*len(divisors(m));calendar_checks+=1
print('Divisor identities / distinct nearby calendar bounds:',checks,calendar_checks)

# Exact native groups intersected with finite rational torus grids; every
# tested point is a true fixed point of the same integer L.
Lmat=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(c,a):return tuple(c*x for x in a)
def mm(a,b):
    p,q,r,s=a;u,v,w,z=b
    return p*u+q*w,p*v+q*z,r*u+s*w,r*v+s*z
def det(a):return a[0]*a[3]-a[1]*a[2]
def pw(k):
    a=I;b=Lmat if k>=0 else Li;k=abs(k)
    while k:
        if k&1:a=mm(a,b)
        k//=2;b=mm(b,b)
    return a
def mv(a,x,d):return ((a[0]*x[0]+a[1]*x[1])%d,(a[2]*x[0]+a[3]*x[1])%d)
def aval(c,x,d):return tuple(t for a in c for t in mv(a,x,d))
def sumset(a,b,d):
    out=set(a)
    for v in b:
        if v in out:continue
        base=tuple(out);x=v
        while x not in out:
            out.update(tuple((i+j)%d for i,j in zip(u,x)) for u in base)
            x=tuple((i+j)%d for i,j in zip(x,v))
    return out
def roots(m,d):return [x for x in product(range(d),repeat=2) if mv(pw(m),x,d)==x]
preimages=kerpoints=large_blocks=0
for d in (4,6,8,10,12):
  for r in (1,2):
    G={m:roots(m,d) for m in range(1,31)}
    for _ in range(12):
        s=rng.randint(3,14);ms=rng.sample(range(1,31),s)
        cols=[]
        for j in range(s):
            cs=[rng.randint(-3,3) for _ in range(r)]
            if not any(cs):cs[0]=1
            cols.append([sc(c,pw(rng.randint(-6,6))) for c in cs])
        As=[{aval(c,x,d) for x in G[m]} for c,m in zip(cols,ms)]
        for j,m in enumerate(ms):
            B={(0,)*(2*r)};Q=I
            for u,n in enumerate(ms):
                if u==j:continue
                B=sumset(B,As[u],d)
                Q=mm(Q,add(pw(gcd(m,n)),sc(-1,I)))
            D=next(a for a in cols[j] if det(a));T=mm(D,Q);bound=abs(det(T));assert bound>0
            K=[x for x in G[m] if aval(cols[j],x,d) in B]
            assert len(K)<=bound
            for x in K:
                assert mv(T,x,d)==(0,0) and all(t*bound%d==0 for t in x)
                kerpoints+=1
            preimages+=1
        large_blocks+=s>=10
print('Native grid distinct-period column preimages / rational order checks / blocks of >=10:',preimages,kerpoints,large_blocks)

# Complex decoding uses amplitudes with exact integer magnitudes and unit
# Gaussian integer phases, so all budgets below are exact before normalization.
def cm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cabs2(a):return a[0]**2+a[1]**2
def csum(xs):return sum(x[0] for x in xs),sum(x[1] for x in xs)
phase=[(1,0),(-1,0),(0,1),(0,-1)]
decodes=nontrivial=tuples=0
for _ in range(150):
    s=rng.randint(2,7);gs=[rng.randint(2,4) for _ in range(s)];n=lcm(*gs)
    coeff=[(rng.randint(-3,3),rng.randint(-3,3)) for _ in gs]
    arrays=[]
    for g in gs:
        a=[(rng.randint(0,4),rng.choice(phase)) for _ in range(g)]
        if not any(x[0] for x in a):a[0]=(1,(1,0))
        arrays.append(a)
    fibers=defaultdict(list)
    for x in product(*(range(g) for g in gs)):
        eta=tuple(sum(c[k]*(n//g)*v for c,g,v in zip(coeff,gs,x))%n for k in range(2))
        p=1;z=(1,0)
        for j,v in enumerate(x):
            mag,u=arrays[j][v];p*=mag;z=cm(z,u)
        z=(p*z[0],p*z[1]);assert cabs2(z)==p*p
        fibers[eta].append((p,z))
        tuples+=1
    total=cross=nonmax=loss=residual=0
    for f in fibers.values():
        f=sorted(f,reverse=True);p,z=f[0];ps=[a[0] for a in f[1:]]
        E=sum(a[0] for a in f)**2-sum(a[0]**2 for a in f)
        C=p*sum(ps);D=sum(ps)**2-sum(a*a for a in ps)
        Ls=sum(a*a for a in ps);R=cabs2(csum([a[1] for a in f[1:]]))
        assert E==2*C+D and Ls<=C and R<=Ls+D<=E
        total+=E;cross+=C;nonmax+=D;loss+=Ls;residual+=R
    assert total==2*cross+nonmax and residual<=loss+nonmax<=total
    decodes+=1;nontrivial+=total>0
print('Exact complex decoders / nonzero total coherence / product root labels:',decodes,nontrivial,tuples)

# Conditional-measurability and multiplicative mgf checks on an exact finite
# common dual. Functions of each slot's character are arbitrary finite tests;
# conditional expectations use all other slot image restrictions.
mgf_cases=cond_fibers=nontrivial_caps=0
for n,primes in [(30,(2,3,5)),(42,(2,3,7)),(105,(3,5,7)),(210,(2,3,5,7))]:
  for _ in range(6):
    s=rng.randint(3,min(7,2*len(primes)))
    # Distinct primary factors and overlaps in the two coordinates.
    gens=[]
    for j in range(s):
        p=primes[j%len(primes)];q=rng.choice(primes)
        gens.append(((n//p,0),(rng.randint(0,q-1)*(n//q),n//q)))
    B=rng.randint(2,4);base=2
    event_tables=[];bounded_tables=[]
    for gen in gens:
        poss={(sum(a*b for a,b in zip(g,gen[0]))%n,sum(a*b for a,b in zip(g,gen[1]))%n) for g in product(range(n),repeat=2)}
        event_tables.append({v:rng.randrange(2) for v in poss})
        bounded_tables.append({v:rng.randrange(B+1) for v in poss})
    rows=[]
    for g in product(range(n),repeat=2):
        sig=tuple(tuple(sum(a*b for a,b in zip(g,h))%n for h in hs) for hs in gens)
        ev=[event_tables[j][sig[j]] for j in range(s)]
        bs=[bounded_tables[j][sig[j]] for j in range(s)]
        rows.append((sig,ev,bs))
    totals=0;totalb=0
    for _,ev,bs in rows:
        totals+=base**sum(ev);totalb+=base**sum(bs)
        assert all(B*base**v<=B+(base**B-1)*v for v in bs)
    cap=Fraction(1);capb=Fraction(1)
    for j in range(s):
        fibers=defaultdict(lambda:[0,0,0])
        for sig,ev,bs in rows:
            vals=fibers[sig[:j]+sig[j+1:]];vals[0]+=1;vals[1]+=ev[j];vals[2]+=bs[j]
        pj=max(Fraction(a,k) for k,a,b in fibers.values());tj=max(Fraction(b,k*B) for k,a,b in fibers.values())
        nontrivial_caps+=pj<1;cond_fibers+=len(fibers)
        cap*=1+pj*(base-1);capb*=1+tj*(base**B-1)
    assert Fraction(totals,len(rows))<=cap and Fraction(totalb,len(rows))<=capb
    mgf_cases+=1
print('Conditional indicator/secant mgf product controls / fibers / nontrivial caps:',mgf_cases,cond_fibers,nontrivial_caps)
print('PASS: exact finite constituents, not native analytic W6 asymptotics.')
