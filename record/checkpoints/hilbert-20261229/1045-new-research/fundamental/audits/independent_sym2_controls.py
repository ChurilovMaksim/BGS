"""Independent first-variation word replay with full ordinary Fourier h, exact rational
near-collision stability tests, finite invariant stripping. These complement the
author's genuine 180-digit finite-difference and Lean checks, not a proof of a
semiclassical norm gap at finite dimensions."""
from fractions import Fraction as Q
import itertools, math, random, json
from collections import Counter
import numpy as np
rng=random.Random(38491)
counts=Counter()

def conv(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items(): c[i+j]=c.get(i+j,0)+x*y
    return c
def sumrows(*rows):
    c={}
    for a in rows:
        for i,x in a.items(): c[i]=c.get(i,0)+x
    return c
def sc(s,row): return {i:s*x for i,x in row.items()}
C={-1:.5,1:.5};S={-1:.5j,1:-.5j};C7={-7:.5,7:.5};one={0:1}
r=conv(sumrows(one,sc(-1,C7)),sumrows(one,C))
D=sc(.01,conv(sumrows(one,C7),sumrows(one,sc(-1,C))))
A=sumrows(C7,sc(.1,r),sc(.01,conv(r,S)),{0:-.1})
h={(0,b):a for b,a in A.items()}
for b,v in D.items():
    h[(1,b)]=v*(-3-4j)/10
    h[(-1,b)]=v*(-3+4j)/10
assert all(abs(h[a,b]-h[-a,-b].conjugate())<1.e-15 for a,b in h)
modes=np.array(list(h))
co=np.array(list(h.values()))
assert sum(abs(co))<4 and np.max(np.sum(abs(modes),axis=1))<=9
chi=lambda t:np.exp(2j*np.pi*t)
ham=np.c_[-modes[:,1],modes[:,0]]*(1j*co)[:,None]
def field(z): return (chi(z @ modes.T) @ ham).real
a=np.array([-3,4]);b=np.array([-1,0]);z=np.array([5/29,8/31])
maxerr=0.
for K in (9,11,15,21,41,63):
    ij=np.array(list(itertools.product(range(K),repeat=2)))/K
    d=ij[:,0,None]*a+ij[:,1,None]*b
    base=(np.array([1,6]),np.array([1,7])) if K==9 else (np.array([1,0]),np.array([1,1]))
    for l in (*base,-base[0],-base[1]):
        k1,k2=l@a,l@b
        choices=np.arange(K)/K
        t=choices[np.argmax(abs(chi(k1*choices)-1))]
        s=choices[np.argmax(abs(chi(k2*choices)-1))]
        c=h[tuple(l)]*(chi(-t*k1)-1)*(1-chi(-s*k2))
        assert abs(c)>=3/800-1e-15
        # Compose actual maps A and B at tau=0, propagating exact first jet.
        x=np.tile(z,(K*K,1)); dx=np.zeros_like(x)
        for tag,param in [('A',-ij[:,0,None]),('B',-ij[:,1,None]),('B',-s),('A',-t),
                          ('B',s),('A',t),('B',ij[:,1,None]),('A',ij[:,0,None])]:
            if tag=='A': x=x+param*a
            else:
                xnew=x+param*b;dx+=field(xnew)-field(x);x=xnew
        assert np.max(abs(x-z))<2e-14
        # Reconstruct the native phase first probe independently, directly
        # on z+d. Y = d0 dot [X(z+sb+ta)-X(z+ta)-X(z+sb)+X(z)].
        zz=z+d
        obs=np.array([4,3])
        Y=(field(zz+s*b+t*a)-field(zz+t*a)-field(zz+s*b)+field(zz))@obs
        y=(1j*(3*l[0]-4*l[1]))*h[tuple(l)]*(chi(s*k2)-1)*(chi(t*k1)-1)
        err=abs(np.mean(chi(-d@l)*Y)/y-chi(z@l));maxerr=max(maxerr,err)
        assert err<2.e-10
        counts['native_phase_DFT_jets']+=1
        for j in (*base,-base[0],-base[1],base[0]+base[1],2*base[0]+base[1],base[0]+2*base[1]):
            det=int(l[0]*j[1]-l[1]*j[0])
            if not det:continue
            val=np.mean(chi(d@l)*(dx@j)*(2j*np.pi)*chi(z@j))/c
            err=abs(val/(-2*np.pi*det)-chi(z@(l+j)));maxerr=max(maxerr,err)
            assert err<2.e-10
            counts['native_relator_DFT_jets']+=1
        counts['explicit_true_word_first_jets']+=K*K
# Sharp unordered-pair tests with exact rational torus coordinates up to an
# arbitrarily tiny pair split; no floating or rounding at multiple roots.
def circle(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def p(u,v):return circle(u)+circle(v)
def phiQ(x):return list(x)+[a*b for i,a in enumerate(x) for b in x[i:]]
def errfeat(x):
    return [(x[(i+2)%4]**3+x[(i+1)%4]*x[i%4]-x[(i+3)%4])/31 for i in range(14)]
def diffpair(fn,x,y,X,Y):return [a+b-c-d for a,b,c,d in zip(fn(x),fn(y),fn(X),fn(Y))]
def check(x,y,X,Y):
    V=diffpair(phiQ,x,y,X,Y);e=diffpair(errfeat,x,y,X,Y)
    nv=sum(map(abs,V));ne=sum(map(abs,e))
    assert ne<=3*nv
    assert bool(nv)==(sorted([x,y])!=sorted([X,Y]))
    counts['exact_rational_C2_stability_cases']+=1
for d in range(1,63):
    t=Q(1,10**d);o=Q(0)
    x,y,X=p(t,2*t),p(-t,-2*t),p(o,o)
    check(x,y,X,X);check(x,y,p(-2*t,t),p(2*t,-t));check(x,y,y,x)
    if d>4:
        # A merely Lipschitz cusp has mean error O(t) vs ideal O(t^2).
        assert abs(x[1])+abs(y[1])>Q(1,120*t)*sum(map(abs,diffpair(phiQ,x,y,X,X)))
        counts['cusp_hessian_deletion_countertests']+=1
TQ=[Q(a,b) for a,b in [(0,1),(1,3),(1,2),(-2,3),(3,7),(-1,1),(13,19),(10,13)]]
for _ in range(750):
    check(*(p(rng.choice(TQ),rng.choice(TQ)) for j in range(4)))
# Rational points with identical linear moments but different second moments.
x=p(Q(0),Q(0));u=p(Q(1),Q(0))
f=lambda t:tuple(-i for i in t)
assert diffpair(list,x,f(x),u,f(u))==[0]*4
assert any(diffpair(phiQ,x,f(x),u,f(u))[4:])
# The all-small interval and catastrophic strip estimates kept rational.
p20=Q(2,100); tau=Q(1,10**80)
assert Q(1,2)*4*10**6*2000*64<10**12
assert Q(800,3)*(4000*10**12+Q(10**8*16000**2,2))<10**19
e=10**16*tau
for _ in range(3):e=2*10**10*e+10**22*tau
assert e<Q(1,10**33) and 8*e/(p20**2) < Q(1,10**27)
# Exact intertwiner and permutation-complement transfer under an arbitrary
# unitary, not just addition of approximate coinciding torus labels.
rg=np.random.default_rng(21675)
def act4(U,X):return np.einsum('ia,jb,kc,ld,abcd->ijkl',U,U,U.conj(),U.conj(),X,optimize=True)
for n in (2,3,4,5):
    sh=(n,)*4
    def A(Y):return np.einsum('ik,jl->ijkl',np.eye(n),Y)/math.sqrt(n)
    def B(X):return np.einsum('ijil->jl',X)/math.sqrt(n)
    phi=np.eye(n)/math.sqrt(n);d1=A(phi);d2=np.swapaxes(d1,2,3)
    pair=np.linalg.qr(np.column_stack([d1.ravel(),d2.ravel()]))[0]
    for _ in range(8):
        U=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
        X=rg.normal(size=sh)+1j*rg.normal(size=sh);vec=X.ravel()
        X=(vec-pair@(pair.conj().T@vec)).reshape(sh);X/=np.linalg.norm(X)
        Y=B(X)
        assert abs(np.vdot(Y,phi))<3e-15
        away=B(act4(U,X))-U@Y@U.conj().T
        assert np.linalg.norm(away)<4e-15
        assert np.linalg.norm(act4(U,A(Y))-A(U@Y@U.conj().T))<4e-15
        assert abs(np.vdot(X,A(Y)).real-np.linalg.norm(Y)**2)<3e-15
        counts['exact_insertion_formula_numeric_tests']+=1
print(json.dumps(dict(status='PASS',max_first_jet_error=format(maxerr,'.5e'),**counts),sort_keys=True))
