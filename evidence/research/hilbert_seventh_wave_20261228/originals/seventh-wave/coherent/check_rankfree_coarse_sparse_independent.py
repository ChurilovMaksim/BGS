"""Independent exact checks: native quotient-image kernels and sparse circular gap compression."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from random import Random
from math import gcd
from collections import Counter

L=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1); Z=(0,0,0,0)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(c,a): return tuple(c*x for x in a)
def mm(a,b):
    p,q,r,s=a; u,v,w,z=b
    return p*u+q*w,p*v+q*z,r*u+s*w,r*v+s*z
def det(a): return a[0]*a[3]-a[1]*a[2]
def adj(a): return a[3],-a[1],-a[2],a[0]
def pw(k):
    a=I; b=L if k>=0 else Li; k=abs(k)
    while k:
        if k&1:a=mm(a,b)
        k//=2;b=mm(b,b)
    return a
def poly(t):
    a=Z
    for c,k in t:a=add(a,sc(c,pw(k)))
    return a
def mv(a,x,d): return ((a[0]*x[0]+a[1]*x[1])%d,(a[2]*x[0]+a[3]*x[1])%d)
def aval(c,x,d): return tuple(t for a in c for t in mv(a,x,d))
def sumset(a,b,d): return {tuple((x+y)%d for x,y in zip(u,v)) for u in a for v in b}
def sub(u,v,d): return tuple((x-y)%d for x,y in zip(u,v))
def is_zero_g_m(a,m):
    D=add(pw(m),sc(-1,I)); ad=adj(D); Delta=det(D)
    # A descends to zero on all G_m iff A(D)^(-1) has integer entries.
    return all(v%Delta==0 for v in mm(a,ad))

def group(gens,d,k):
    o=(0,)*k; out={o}; todo=[o]
    while todo:
        u=todo.pop()
        for v in gens:
            w=tuple((a+b)%d for a,b in zip(u,v))
            if w not in out: out.add(w);todo.append(w)
    return out

def native(m,d):
    D=add(pw(m),sc(-1,I)); A=adj(D); z=det(D)
    assert all((d*v)%z==0 for v in A)
    a=tuple((d*v//z)%d for v in A)
    g=group([(a[0],a[2]),(a[1],a[3])],d,2)
    assert len(g)==abs(z)
    return g
rng=Random(716375)
d=56; gs={m:native(m,d) for m in (1,2,3)}
def col(r):
    coefficients=[rng.randint(-3,3) for _ in range(r)]
    if not any(coefficients):coefficients[0]=1
    return [sc(c,pw(rng.randint(-8,8))) for c in coefficients]

cases=kernelpts=isolatedpts=dualchecks=0
for r in (1,2):
    for _ in range(60):
        # True fine isolation at T=1: periods 1 and 2, other pair 3,3.
        ch,cv,ca,cb=(col(r) for i in range(4)); lag=rng.randrange(3)
        P=[add(a,mm(b,pw(lag))) for a,b in zip(ca,cb)]
        H={aval(ch,x,d) for x in gs[1]}; V={aval(cv,x,d) for x in gs[2]}; R={aval(P,x,d) for x in gs[3]}
        K=[x for x in gs[3] if aval(P,x,d) in H]
        kp=[x for x in gs[3] if aval(P,x,d)==(0,)*(2*r)]
        assert len(K)==len(kp)*len(H & R);kernelpts+=len(K)
        dh=next(D for D in ch if det(D));dv=next(D for D in cv if det(D))
        Q=mm(dh,mm(add(pw(1),sc(-1,I)),mm(add(pw(1),sc(-1,I)),add(pw(1),sc(-1,I)))))
        assert all(mv(Q,x,d)==(0,0) for x in gs[1] if aval(ch,x,d) in R)
        x0=rng.choice(sorted(gs[2])); h=rng.choice(sorted(H)); rr=rng.choice(sorted(R)); eta=tuple((a+b+c)%d for a,b,c in zip(aval(cv,x0,d),h,rr))
        joint=sumset(H,R,d); feasible=[x for x in gs[2] if sub(eta,aval(cv,x,d),d) in joint]
        assert x0 in feasible
        Qv=mm(dv,mm(add(pw(1),sc(-1,I)),mm(add(pw(1),sc(-1,I)),add(pw(1),sc(-1,I)))))
        assert all(mv(Qv,sub(x,x0,d),d)==(0,0) for x in feasible);isolatedpts+=len(feasible)
        if r==1:
            # Uniform quotient dual annihilator has exact coset delta: outside
            # coset each residue of a nontrivial image subgroup occurs equally.
            chars=[t for t in product(range(d),repeat=2) if all(sum(a*b for a,b in zip(t,h))%d==0 for h in H)]
            for v in [rng.choice(sorted(H)),rng.choice(sorted(R)),(rng.randrange(d),rng.randrange(d))]:
                vals=Counter(sum(a*b for a,b in zip(t,v))%d for t in chars)
                assert len(set(vals.values()))==1
                assert (set(vals)=={0})==(v in H)
                assert set(vals)==set(range(0,d,d//len(vals)))
                dualchecks+=1
        cases+=1
# Sparse circular compression across very long signed dates and large integer coefficients.
compressed=annihilators=0
for _ in range(1200):
    m=rng.randint(3,60);terms=[(rng.randint(-10,10),rng.randint(-350,350)) for _ in range(rng.randint(1,16))]
    D=poly(terms); c={}
    for a,t in terms:c[t%m]=c.get(t%m,0)+a
    c={t:a for t,a in c.items() if a}
    if not c:
        assert is_zero_g_m(D,m);annihilators+=1;continue
    dates=sorted(c);h=len(dates)
    gaps=[((dates[(i+1)%h]-dates[i])%m if h>1 else m,dates[(i+1)%h]) for i in range(h)]
    gap,anchor=max(gaps);new=[(a,(t-anchor)%m) for t,a in c.items()];span=max(t for a,t in new)
    assert span==m-gap and h*span<=(h-1)*m
    reduced=poly(new);difference=add(reduced,sc(-1,mm(pw(-anchor),D)))
    assert is_zero_g_m(difference,m)
    bound=h*h*max(abs(a) for a in c.values())**2
    trace=sum(pw(span)[i] for i in (0,3))
    assert abs(det(reduced))<=bound*trace
    if det(reduced)==0:
        assert reduced==Z and is_zero_g_m(D,m);annihilators+=1
    if not is_zero_g_m(D,m):assert det(reduced)!=0
    compressed+=1
print('PASS',cases,'native quotient pair cases;',kernelpts,'quotient kernel points;',isolatedpts,'visible-isolate feasible roots;',dualchecks,'exact quotient dual indicators')
print('PASS',compressed,'exact sparse circular gap compressions;',annihilators,'zero determinant/zero-carrier cases')
