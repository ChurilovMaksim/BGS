"""Independent exact native low-exponent subgroup and residual carrier checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from random import Random
from math import gcd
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
d=56
def mv(a,x): return ((a[0]*x[0]+a[1]*x[1])%d,(a[2]*x[0]+a[3]*x[1])%d)
def aval(c,x): return tuple(t for a in c for t in mv(a,x))
def plus(u,v): return tuple((a+b)%d for a,b in zip(u,v))
def sub(u,v): return tuple((a-b)%d for a,b in zip(u,v))
def sumset(a,b): return {plus(u,v) for u in a for v in b}
def group(gens,k):
    o=(0,)*k; out={o}; todo=[o]
    while todo:
        u=todo.pop()
        for v in gens:
            w=plus(u,v)
            if w not in out: out.add(w);todo.append(w)
    return out

def native(m):
    D=add(pw(m),sc(-1,I)); A=adj(D); z=det(D)
    assert all((d*v)%z==0 for v in A)
    a=tuple((d*v//z)%d for v in A)
    g=group([(a[0],a[2]),(a[1],a[3])],2)
    assert len(g)==abs(z)
    return g
rng=Random(17041)
gs={m:native(m) for m in (1,2,3)}; full=sumset(gs[2],gs[3])
def col(r):
    a=[poly([(rng.randint(-3,3),rng.randint(-8,8)) for _ in range(rng.randint(1,3))]) for i in range(r)]
    if not any(det(x) for x in a): a[0]=pw(rng.randint(-8,8))
    return a

def random_K0(r,R):
    anchors=sorted(x for x in full if all(t*R%d==0 for t in x))
    vectors=[tuple(t for _ in range(r) for t in rng.choice(anchors)) for _ in range(rng.randint(0,2))]
    K=group(vectors,2*r)
    assert len(K)<=R**(2*r) and all(all(t*R%d==0 for t in x) for x in K)
    return K
cases=kernelpts=isolates=residualempty=residualnonempty=outsideK=noninvariant=0
for r in (1,2):
    E={tuple(t for x in v for t in x) for v in product(sorted(gs[2]),repeat=r)}
    for _ in range(60):
        R=rng.choice([1,2,4,7,8,14] if r==2 else [1,2,4,7,8,14,28,56])
        K0=random_K0(r,R)
        if any(x not in E for x in K0):outsideK+=1
        if any(tuple(t for j in range(r) for t in mv(L,x[2*j:2*j+2])) not in K0 for x in K0):noninvariant+=1
        ch,cv,ca,cb=(col(r) for i in range(4));lag=rng.randrange(3)
        P=[add(a,mm(b,pw(lag))) for a,b in zip(ca,cb)]
        H={aval(ch,x) for x in gs[1]}; Q={aval(P,x) for x in gs[3]}; Ktot=sumset(K0,H)
        K=[x for x in gs[3] if aval(P,x) in Ktot]
        kp=[x for x in gs[3] if aval(P,x)==(0,)*(2*r)]
        inter=Ktot & Q; assert len(K)==len(kp)*len(inter);kernelpts+=len(K)
        dh=next(D for D in ch if det(D));dv=next(D for D in cv if det(D))
        # True isolation threshold 1, all other periods 2,3,3 or 1,3,3: gcd factors all 1.
        Qg=add(pw(1),sc(-1,I));Qg=mm(Qg,mm(Qg,Qg))
        hid=[x for x in gs[1] if aval(ch,x) in sumset(K0,Q)]
        assert all(mv(sc(R,mm(dh,Qg)),x)==(0,0) for x in hid)
        assert len(inter)<=len(K0)*len(hid)
        joint=sumset(Ktot,Q); x0=rng.choice(sorted(gs[2])); eta=plus(aval(cv,x0),rng.choice(sorted(joint)))
        feasible=[x for x in gs[2] if sub(eta,aval(cv,x)) in joint]
        assert x0 in feasible and all(mv(sc(R,mm(dv,Qg)),sub(x,x0))==(0,0) for x in feasible)
        isolates+=len(feasible)
        # After removing zero pairs, K0 may lie in larger carrier but not E.
        if rng.randrange(2): eta=plus(rng.choice(sorted(E)),rng.choice(sorted(K0)))
        else: eta=tuple(t for _ in range(r) for t in rng.choice(sorted(full)))
        residual={plus(eta,x) for x in K0}&E
        if residual:
            a=min(residual);preserved=K0&E
            assert residual=={plus(a,x) for x in preserved}
            assert all(all(t*R%d==0 for t in x) for x in preserved)
            residualnonempty+=1
        else: residualempty+=1
        cases+=1
assert residualempty and residualnonempty and outsideK and noninvariant
print('PASS',cases,'combined arbitrary low-exponent native quotient cases;',kernelpts,'quotient kernel points;',isolates,'visible isolate feasible roots')
print('PASS residual coset intersections:',residualempty,'empty;',residualnonempty,'nonempty;',outsideK,'original K0 not in singleton carrier;',noninvariant,'non-L-invariant K0')
