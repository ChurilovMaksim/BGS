#!/usr/bin/env python3
"""Exact finite controls: strict subcubic inverse-log-squared annulus.
Native spectrum, native long-time localization, and the one-copy gap are
not computed. All matrix values, shell weights and small exponents are
integers or fractions; no floating-point tolerance is used.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product


def eye(n):
    return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def diag(v):
    return tuple(tuple(F(a) if i==j else F(0) for j in range(len(v))) for i,a in enumerate(v))
def tr(a): return sum((a[i][i] for i in range(len(a))),F(0))
def t(a): return tuple(zip(*a))
def mm(a,b):
    return tuple(tuple(sum((x*y for x,y in zip(row,col)),F(0)) for col in t(b)) for row in a)
def diff(a,b):
    return tuple(tuple(x-y for x,y in zip(row,col)) for row,col in zip(a,b))
def hs(a): return sum((x*x for row in a for x in row),F(0))
def dot(a,b): return sum((x*y for x,y in zip(a,b)),F(0))
def vec(a,b): return tuple(dot(r,b) for r in a)
def norm2(x): return dot(x,x)
def rot(n,i,j,c,s):
    assert c*c+s*s==1
    a=[list(r) for r in eye(n)]
    a[i][i]=a[j][j]=c; a[i][j]=-s; a[j][i]=s
    return tuple(map(tuple,a))
def pair(r): return F(r*r-1,r*r+1),F(2*r,r*r+1)
def outer(x): return tuple(tuple(a*b for b in x) for a in x)
def matpower(a,j):
    b=eye(len(a))
    for _ in range(j): b=mm(b,a)
    return b

def spectral_projection_suite():
    p=diag((1,1,1,0)); j=diag((1,1,0,0)); I=eye(4)
    other=diff(I,j); bnd=F(1,10)
    r12=rot(4,0,1,F(3,5),F(4,5))
    r34=rot(4,2,3,F(5,13),F(12,13))
    cases=positive=0
    for m in (3,7,17,31):
        c,s=pair(m); q=mm(r12,mm(rot(4,1,3,c,s),r34))
        assert mm(q,t(q))==I
        d=mm(p,mm(q,p)); ej=mm(j,mm(q,j)); delta=1-c
        assert hs(mm(other,mm(d,j)))==0
        assert hs(mm(j,mm(d,other)))>0 # truly nonreducing generalized subspace
        two=tuple(tuple(r[:2]) for r in ej[:2]); det=two[0][0]*two[1][1]-two[0][1]*two[1][0]
        assert tr(two)**2 < 4*det and det==c>=(1-delta)**2
        assert d[2][2]<1-delta  # other retained algebraic eigenvalue is outside
        assert hs(diff(mm(q,mm(j,t(q))),j))==2*(2-hs(ej))
        for u in (q,t(q)):
            assert hs(mm(other,mm(u,j)))==2-hs(ej)<=2*2*delta
            cc=mm(j,mm(u,j)); frames=[]
            for base in (I,mm(r12,r34),mm(u,rot(4,0,2,*pair(7)))):
                for col in t(base): frames.append((F(1,3),col))
            for h in range(7):
                escaped=expected_b=F(0); direct_budget=F(0); selected=[]
                for w,z in frames:
                    zt=z; seen=None
                    for k in range(h+1):
                        val=norm2(vec(p,zt))
                        if val<=bnd: seen=(k,val); break
                        zt=vec(u,zt)
                    if seen is not None:
                        k,val=seen; selected.append((w,z,k)); expected_b+=w*val
                        escaped+=w*norm2(vec(j,z))/2
                defs=[]
                for k in range(1,h+1):
                    vprev=mm(matpower(cc,k-1),j)
                    df=mm(matpower(t(u),k),mm(other,mm(u,vprev)))
                    assert hs(df)<=2-hs(ej)
                    defs.append(df)
                for k,df in enumerate(defs,1):
                    dc=sum((w*norm2(vec(t(df),z)) for w,z,l in selected if l>=k),F(0))
                    assert dc<=hs(df)
                    direct_budget+=dc
                assert escaped<=expected_b+h*direct_budget<=expected_b+4*h*h*delta
                cases+=1; positive+=escaped>0
    assert positive>0
    # A time unitary need not itself fix the canonical purification.
    q=diag((-1,1)); z=eye(2)
    assert hs(diff(mm(q,z),z))==4 and hs(diff(mm(q,mm(z,t(q))),z))==0
    print(f"Schur, shared signed exit and temporal purification: {cases} nonreducing projection/horizon tests; {positive} with nonzero escaped mass; phase counterexample")

def shells():
    tests=0
    for b,h,noise in product((2,3,5),(2,5,10,20),(F(0),F(1,10000))):
        radii=[F(1,2*b**j) for j in range(h+1)]
        delta=F(1,4*(h+1)**2)
        atoms=[(F(1),noise)]
        for j in range(h): atoms.append((radii[j],(2*j+1)*delta))
        used=sum((m for _,m in atoms),F(0)); assert used<1
        atoms.append((radii[h],1-used))
        prob=lambda r:sum((mass for y,mass in atoms if y>r),F(0))
        assert all(prob(radii[j])<=delta*(j+1)**2+noise for j in range(h+1))
        m2=sum((y*y*mass for y,mass in atoms),F(0))
        bound=prob(radii[0])+sum((radii[j]**2*prob(radii[j+1]) for j in range(h)),F(0))+radii[h]**2
        assert m2<=bound<=5*(delta+noise)+radii[h]**2
        tests+=1
    print(f"geometric shell integration: {tests} exact next-radius distributions including outer atom and final ball")

def modulus():
    n=3; I=eye(n)
    a=rot(3,0,1,F(3,5),F(4,5)); b=rot(3,1,2,F(5,13),F(12,13))
    reps=(I,a,b,mm(a,b))
    cases=0
    for l,r,sp,tp in product(reps,reps,((0,-1,2),(-2,3,3)),((0,2,-3),(-1,-1,3))):
        s=mm(l,mm(diag(sp),t(l))); z=mm(r,mm(diag(tp),t(r)))
        abs_s=mm(l,mm(diag(tuple(abs(x) for x in sp)),t(l)))
        abs_z=mm(r,mm(diag(tuple(abs(x) for x in tp)),t(r)))
        overlap=mm(t(l),r)
        num=sum(((abs(x)-abs(y))**2*overlap[i][j]**2 for i,x in enumerate(sp) for j,y in enumerate(tp)),F(0))
        den=sum(((x-y)**2*overlap[i][j]**2 for i,x in enumerate(sp) for j,y in enumerate(tp)),F(0))
        assert num==hs(diff(abs_s,abs_z))<=hs(diff(s,z))==den; cases+=1
    # Rank-one rectangular witnesses show coefficient 1 is false and sqrt(2)
    # is approached: sqrt(xx*)=xx* for unit columns.
    for m in (3,11,101,1001):
        c,s=pair(m); x=(F(1),F(0)); y=(c,s)
        a2=hs(diff(outer(x),outer(y))); b2=norm2(tuple(i-j for i,j in zip(x,y)))
        assert b2<a2<2*b2 and a2/b2==1+c
    # Positive trace-one sqrt marginal -> scalar conversion; dim 4 is a
    # square so the Hilbert-Schmidt-normalized identity is rational.
    for x in ((F(1,2),)*4,(F(3,5),F(4,5),F(0),F(0)),(F(1),F(0),F(0),F(0))):
        assert norm2(x)==1
        c=sum(x)/2
        def2=sum((v-c/2)**2 for v in x)
        err2=sum((v-F(1,2))**2 for v in x)
        trace1=sum(abs(v*v-F(1,4)) for v in x)
        assert err2==2*(1-c)<=2*(1-c*c)==2*def2 and trace1**2<=4*err2
    print(f"matrix-modulus Hilbert--Schmidt: {cases} separate-basis selfadjoint realizations; 4 strict rectangular counterexamples to coefficient 1; 3 normalized marginal budgets")

def exponents():
    alpha=F(1,2)+F(1,10**160); d=2-F(1,10**244); delta=F(1,10**161)
    assert 4-alpha*d<3-delta and 4-F(1,2)*d>3
    for c1,c2 in ((1,1),(3,7),(79,23)):
        r=F(1,16*(c1+c2+1)); c=r*r
        assert c1*r+c2*c<F(1,4)
    print("exponent gates: actual published rational floors at the enhanced and half clocks, and 3 small-annulus constant budgets")

if __name__=="__main__":
    spectral_projection_suite(); shells(); modulus(); exponents()
    print("PASS (finite checks only; no native spectral values, asymptotic or BGS claim numerically measured)")
