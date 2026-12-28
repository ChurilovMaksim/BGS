#!/usr/bin/env python3
"""Exact finite tests for the time-tapered SVD proof. No asymptotic physical
input or native fractal/spectral count is being numerically certified.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import combinations, product


def I(n): return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def dg(v): return tuple(tuple(F(a) if k==j else F(0) for j in range(len(v))) for k,a in enumerate(v))
def tr(a): return sum((a[i][i] for i in range(len(a))),F(0))
def T(a): return tuple(zip(*a))
def dot(x,y): return sum((a*b for a,b in zip(x,y)),F(0))
def mm(a,b): return tuple(tuple(dot(x,y) for y in T(b)) for x in a)
def scale(s,a): return tuple(tuple(s*v for v in x) for x in a)
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def sub(a,b): return add(a,scale(-1,b))
def hs(a): return sum((x*x for row in a for x in row),F(0))
def norm(x): return dot(x,x)
def apply(a,x): return tuple(dot(r,x) for r in a)
def cp(a,ix): return tuple(tuple(r[i] for i in ix) for r in a)
def powers(a,h):
    ans=[I(len(a))]
    for _ in range(h): ans.append(mm(a,ans[-1]))
    return ans
def diagrot(n,i,j,c,s):
    assert c*c+s*s==1
    a=[list(r) for r in I(n)]
    a[i][i]=a[j][j]=c; a[i][j]=-s; a[j][i]=s
    return tuple(map(tuple,a))
def pair(r): return F(r*r-1,r*r+1),F(2*r,r*r+1)
def sums(al,base):
    out=scale(0,base)
    for a in al: out=add(out,a)
    return out
def det(a):
    if len(a)==1: return a[0][0]
    return sum(((-1)**j*a[0][j]*det(tuple(tuple(r[k] for k in range(len(a)) if k!=j) for r in a[1:]))
                for j in range(len(a))),F(0))
def psd(a):
    assert a==T(a)
    for n in range(1,len(a)+1):
        for ix in combinations(range(len(a)),n):
            if det(tuple(tuple(a[i][j] for j in ix) for i in ix))<0: return False
    return True

def fixture(m,r,columns):
    n=4; d=len(columns); s2=F(1,4); unit=I(n); p=dg((1,1,1,0))
    q=mm(diagrot(4,0,1,F(3,5),F(4,5)),
         mm(diagrot(4,1,3,*pair(r)),diagrot(4,2,3,*pair(r+2))))
    assert mm(q,T(q))==unit
    x=cp(unit,columns); vs=[x]; defects=[]; energies=[]
    for _ in range(m):
        free=mm(q,vs[-1]); v=mm(p,free); w=sub(free,v)
        defects.append(w); energies.append(hs(w)); vs.append(v)
        assert mm(p,v)==v and mm(p,w)==scale(0,w)
    assert sum(energies)==d-hs(vs[-1])<=d*(1-s2)
    for v in vs:
        gram=mm(T(v),v)
        assert psd(sub(gram,scale(s2,I(d)))) and psd(sub(I(d),gram))
    ell=m//4; b=[max(0,ell-abs(i-2*ell)) for i in range(m+1)]
    H=sum(x*x for x in b); jumps=sum((u-v)**2 for u,v in zip(b,b[1:]))
    assert 3*H==2*ell**3+ell and jumps==2*ell
    assert b[0]==b[-1]==0 and max(b)**2==ell*ell
    support=[i for i in range(m+1) if b[i]]
    mass=sum((b[t]**2*hs(vs[t]) for t in support),F(0))
    Z=mass/(H*d); assert s2<=Z<=1
    cov=scale(1/mass,sums([scale(b[t]**2,mm(vs[t],T(vs[t]))) for t in support],unit))
    assert tr(cov)==1 and psd(cov) and psd(sub(scale(1/(d*Z),unit),cov))
    mag=F(0); weighted_loss=F(0); shift_loss=F(0)
    for t in range(m):
        actual=sub(scale(b[t],mm(q,vs[t])),scale(b[t+1],vs[t+1]))
        left=scale(b[t],defects[t]); right=scale(b[t]-b[t+1],vs[t+1])
        assert actual==add(left,right)
        mag+=hs(actual); weighted_loss+=hs(left); shift_loss+=hs(right)
    assert mag<=2*(weighted_loss+shift_loss)
    assert weighted_loss<=max(b)**2*sum(energies) and shift_loss<=jumps*d
    assert mag/mass<=2*(max(b)**2*(1-s2)+jumps)/(H*s2)
    # Exact signs, projected remainders and averaged defects at signed dates.
    hp=ell-1; qplus=powers(q,hp); qminus=list(map(T,qplus))
    frames=[(F(1,3),z) for a in (unit,q,mm(q,diagrot(4,0,3,*pair(2)))) for z in T(a)]
    assert sum(w for w,_ in frames)==n
    mixed=0; pos=0
    for h in range(hp+1):
        fates=[]
        for w,z in frames:
            eligible=[]
            for j in range(-h,h+1):
                u=(qplus if j>=0 else qminus)[abs(j)]
                obs=norm(apply(p,apply(u,z)))
                if obs<=F(3,5): eligible.append((j,obs))
            if eligible:
                # A deterministic choice which exercises both orientations.
                j,obs=min(eligible,key=lambda jv:(jv[1],abs(jv[0]),jv[0]))
                fates.append((w,z,j,obs))
        mixed+=any(j<0 for _,_,j,_ in fates) and any(j>0 for _,_,j,_ in fates)
        btot=sum((w*e for w,_,_,e in fates),F(0))
        got=sum((w*dot(z,apply(cov,z)) for w,z,_,_ in fates),F(0)); pos+=(got>0)
        tw=F(0); centered_energy=F(0)
        for t in support:
            for j in range(-h,h+1):
                if j>=0:
                    part=[mm(qminus[k],defects[t+k-1]) for k in range(1,j+1)]
                    base=mm(qminus[j],vs[t+j])
                else:
                    part=[scale(-1,mm(qplus[k-1],defects[t-k])) for k in range(1,1-j)]
                    base=mm(qplus[-j],vs[t+j])
                assert vs[t]==add(base,sums(part,base))
            local=sum(energies[t-h:t+h],F(0))
            wt=b[t]**2
            budget=sum((w*norm(apply(T(vs[t]),z)) for w,z,_,_ in fates),F(0))
            assert budget<=2*btot+2*h*local
            tw+=wt*budget; centered_energy+=wt*local
        assert got==tw/mass
        assert centered_energy<=2*h*max(b)**2*sum(energies)
        assert got<=(2*H*btot+4*h*h*max(b)**2*sum(energies))/mass
    return hp+1,mixed,pos

def controls():
    for ell in (3,7,23,71):
        b=[max(0,ell-abs(t-2*ell)) for t in range(4*ell+1)]
        den=sum(u*u for u in b)
        grad=F(sum((x-y)**2 for x,y in zip(b,b[1:])), den)
        assert grad==F(2*ell,den)<=F(3,ell**2)
        # V_t=(-1)^t X, Q=-I: without the time shift defect has squared
        # norm 4. With the shift the only cost is exactly the taper gradient.
        v=[(-1)**i for i in range(len(b))]
        ag=sum((-x*a-y*c)**2 for x,y,a,c in zip(b,b[1:],v,v[1:]))
        ng=sum((-2*x*a)**2 for x,a in zip(b,v))
        assert F(ag,den)==grad and F(ng,den)==4
        # Rectangular indicator is not an O(1/m) gradient in l2.
        assert F(2,2*ell)>grad
    print("negative controls: 4 time-phase/ancillary-shift examples; hard rectangular time cutoff has a larger gradient")

if __name__=="__main__":
    total=mixed=positive=0; num=0
    for m,r,ix in product((12,16,20),(31,47),((0,),(1,),(0,1))):
        tests,a,c=fixture(m,r,ix); total+=tests; mixed+=a; positive+=c; num+=1
    assert mixed>0 and positive>0
    print(f"tapered purifications: {num} rational hard compressions, {total} signed horizons, {mixed} with both nonzero signs, {positive} with nonzero escaped probability")
    print("checked: both literal telescopes, summed energies, retained lower Gram, density cap, time-shift purity, frame and double-time budgets")
    controls()
    print("PASS (finite fixtures; analytic native inputs and asymptotic quantum ranks require separate proof)")
