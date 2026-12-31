"""Finite constituent checks for continuous soft proper-period sub-seams."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from random import Random
import json


def norm(x):return sum(u*u for u in x)


def dot(x,y):return sum(t*s for t,s in zip(x,y))


def circ(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def mv(A,x):return tuple(dot(row,x) for row in A)


def T(x,n):a,b=x;return ((3*a+2*b)%n,(4*a+3*b)%n)


def dist(x,y,n):return max(min((a-b)%n,(b-a)%n) for a,b in zip(x,y))


def tests():
    rng=Random(60173310);gram=0;local=0;stack=0;nowrap=0;runcount=0;unknown=0;failures=0
    for u in (F(i,35) for i in range(-31,32)):
        for v in (F(j,37) for j in range(-29,30)):
            x,y=circ(u),circ(v);g=dot(x,y);e=norm(tuple(a-b for a,b in zip(x,y)))
            assert norm(x)==norm(y)==1;assert 2*(1-g)==e==4*(u-v)**2/((1+u*u)*(1+v*v))
            assert 1-g<=2*(u-v)**2;gram+=1
    for eta in [F(1,2),F(1,7),F(1,100),F(1,900)]:
        for ar in range(-5,6):
            for ai in range(-5,6):
                z=F(ar,10),F(ai,10)
                if norm(z)>F(1,4):continue
                for v in [F(0),F(1,3),F(2,3),F(1)]:
                    for good,inside in [(False,False),(False,True),(True,True)]:
                        A=1-eta*v if good else v;D=(F(1),F(0)) if good else (z if inside else (F(0),F(0)))
                        ell=1-norm(D)
                        assert 1-A*A<=2*ell+2*eta
                        assert (A-D[0])**2+D[1]**2<=3*ell+eta*eta
                        local+=1
    # Noncommuting dates and nonprojective A, with all estimates checked
    # before any fractional square roots, using exact rational arithmetic.
    v=(1,2,-1);Q=tuple(tuple(F(i==j)-F(2*a*b,norm(v)) for j,b in enumerate(v)) for i,a in enumerate(v))
    for L in range(1,12):
        for _ in range(30):
            eta=F(1,rng.choice([9,23,100])); x=y=tuple(F(rng.randint(-5,7)) for _ in v); start=norm(x); z=F(rng.randint(-3,3),6)
            obs=imp=F(0)
            for t in range(L):
                xx=mv(Q,x); yy=mv(Q,y); masks=tuple(rng.choice([0,1,2]) for _ in v)
                A=tuple((1-eta*F(rng.randint(0,5),5)) if m==2 else F(rng.randint(0,5),5) for m in masks)
                D=tuple(F(1) if m==2 else z if m==1 else F(0) for m in masks)
                obs+=sum((1-u*u)*w*w for u,w in zip(A,xx));imp+=sum((u-vv)**2*w*w for u,vv,w in zip(A,D,xx))
                x=tuple(a*b for a,b in zip(D,xx));y=tuple(a*b for a,b in zip(A,yy))
            true=start-norm(x);base=start-norm(y)
            assert obs<=2*true+2*L*eta*start and imp<=3*true+L*eta*eta*start
            # sqrt(base) <= sqrt(obs) + sqrt(L*imp) by impulse contraction.
            excess=base-obs-L*imp;assert excess<=0 or excess*excess<=4*obs*L*imp;stack+=1
    for n,R in [(17,1),(29,2),(41,2),(59,4),(97,6)]:
        rt=1
        while 5**rt<=8*R**2:rt+=1
        for a in range(n):
            for b in range(n):
                if a==b==0:continue
                x=(a,b); run=0
                for t in range(2*rt+4):
                    if dist(x,(0,0),n)<=R:run+=1
                    else:run=0
                    assert run<=rt;nowrap+=1;x=T(x,n)
        for length in (14,19,24):
            for q in range(1,4):
                if (length-2*q)>(2*q+1)*rt:runcount+=1
    n=41; r=25; tol=1; bad=2
    for _ in range(8):
        src=(rng.randrange(n),rng.randrange(n));x=src;rec=[];err=set(rng.sample(range(r),bad))
        for t in range(r):
            if t in err:rec.append(((x[0]+7)%n,(x[1]-9)%n));failures+=1
            else:rec.append(((x[0]+rng.choice([-1,0,1]))%n,(x[1]+rng.choice([-1,0,1]))%n))
            x=T(x,n)
        accepted=[]
        for a in range(n):
            for b in range(n):
                x=(a,b);cost=0
                for yy in rec:
                    cost+=dist(x,yy,n)>tol
                    if cost>bad:break
                    x=T(x,n)
                if cost<=bad:accepted.append((a,b))
        assert accepted==[src];unknown+=n*n
    return {'smooth_gram_controls':gram,'complex_soft_defect_controls':local,'full_uncut_soft_impulse_stacks':stack,
            'nonzero_hyperbolic_no_wrap_window_steps':nowrap,'sparse_failure_run_controls':runcount,'unknown_center_scans':unknown,
            'introduced_bad_dates':failures,'scope':'finite multipliers, nested soft losses and true modular T; no native asymptotic inference'}


if __name__=='__main__':print(json.dumps(tests(),indent=2,sort_keys=True))
