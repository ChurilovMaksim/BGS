"""Finite constituent checks: actual integer T and independent rational frames."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from random import Random
import json


def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def tr(A):return tuple(zip(*A))
def mulv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def diag(d):return tuple(tuple(x if a==b else 0 for b in range(len(d))) for a,x in enumerate(d))
def plus(v,u):return tuple(x+y for x,y in zip(v,u))
def sub(v,u):return tuple(x-y for x,y in zip(v,u))
def subm(A,B):return tuple(sub(a,b) for a,b in zip(A,B))
def addm(mats):return tuple(tuple(map(sum,zip(*rows))) for rows in zip(*mats))
def scale(v,s):return tuple(x*s for x in v)
def sm(A,s):return tuple(scale(v,s) for v in A)
def power(A,t):
    B=eye(len(A))
    for _ in range(t):B=mul(A,B)
    return B

def inv2(A):
    (a,b),(c,d)=A;q=a*d-b*c;return ((F(d,q),F(-b,q)),(F(-c,q),F(a,q)))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def centered(x):return x-(x+F(1,2)).__floor__()
def modv(v,n):return tuple(i%n for i in v)
def near(v,n,R):
    p,q=(min(i%n,(-i)%n) for i in v);return p<=R and q*q<=2*(R-p)*(R-p)
def norm2(v):return sum(i*i for i in v)


def tests():
    rng=Random(3682103);cs={};gram=compress=noncomm=0;T=((3,2),(4,3));Ti=((3,-2),(-4,3)); I=eye(2)
    for n in (3,4,5):
        H=sm(tuple(tuple((1 if i==j else 0)*n-2 for j in range(n)) for i in range(n)),F(1,n))
        assert mul(tr(H),H)==eye(n)
        V=sm(eye(n),F(3,5))+sm(H,F(4,5));assert mul(tr(V),V)==eye(n)
        for trial in range(10):
            charts=[[] for _ in range(3)]
            for i in range(2*n):
                k=rng.randrange(3); phi=[0]*3;phi[k]=F(3,5);phi[(k+1)%3]=F(4,5)
                for j in range(3):charts[j].append(phi[j])
            C=[mul(tr(V),mul(diag(phi),V)) for phi in charts]
            assert all(tr(c)==c for c in C)
            if mul(C[0],C[1])!=mul(C[1],C[0]):noncomm+=1
            S=addm(mul(c,c) for c in C)
            A=subm(eye(2*n),mul(V,tr(V)));assert mul(A,A)==A
            for _ in range(9):
                x=tuple(F(rng.randint(-5,5)) for j in range(n));v=mulv(V,x)
                true=norm2(x)-sum(norm2(mulv(c,x)) for c in C)
                hidden=sum(norm2(mulv(A,tuple(t*s for t,s in zip(phi,v)))) for phi in charts)
                assert true==hidden>=0;gram+=1
                flag=diag(tuple(rng.choice((0,1)) for j in x));u=mulv(flag,x)
                assert sum(norm2(mulv(flag,mulv(c,u))) for c in C)<=norm2(u);compress+=1
    assert noncomm>0;cs.update(kadison_exact_frame=gram,flag_compression=compress,explicit_noncommuting_chart_sets=noncomm)
    geometry=0;honest=0;sel=uns=0;closed=0;scans=0;centered_checks=0
    n=131;R=7
    for k,h in [(3,2),(3,3),(4,2),(5,2),(3,4),(4,3)]:
        m=k*h;A=power(T,h); M=power(T,m); Nminus=subm(I,M)
        if det(Nminus)%n==0:continue
        P=addm(power(A,i) for i in range(k));Mi=inv2(subm(M,I));Pi=inv2(P);Ri=inv2(Nminus)
        for trial in range(10):
            ag=mulv(Mi,(rng.randint(-45,46),rng.randint(-54,57)));ax=tuple(map(centered,ag));ar=[ax];b=[]
            for t in range(m):
                av=mulv(T,ar[-1]);an=tuple(map(centered,av));bb=sub(av,an)
                assert all(i.denominator==1 and abs(i)<=4 for i in bb);b.append(tuple(map(int,bb)));ar.append(an)
            assert ar[-1]==ax
            winding=lambda ns:tuple(sum(x) for x in zip(*(mulv(power(T,m-1-j),v) for j,v in enumerate(ns))))
            assert winding(b)==mulv(subm(M,I),ax); honest+=1
            if trial%2==0:
                us=[(rng.randrange(2),rng.randrange(2)) for s in range(m)];qq=[(rng.randint(-1,1),rng.randint(-1,1)) for s in range(h)]
                nb=[plus(sub(us[(t+1)%m],mulv(T,us[t])),qq[t%h]) for t in range(m)]
            else:nb=[(rng.randint(-1,1),rng.randint(-1,1)) for t in range(m)]
            raw=[plus(a,b0) for a,b0 in zip(nb,b)];w=winding(raw);wb=winding(nb)
            selected=all(i.denominator==1 for i in mulv(Pi,wb)); sel+=selected;uns+=not selected
            dv=mulv(Ri,w);d=[tuple((v.numerator*pow(v.denominator,-1,n))%n for v in dv)]
            for v in raw:d.append(modv(plus(mulv(T,d[-1]),v),n))
            assert d[-1]==d[0];closed+=1
            dif=lambda vs,t:sub(vs[(t+h)%m],vs[t%m]);forced=[dif(b,t) for t in range(m)]
            rr0=mulv(Ri,winding([dif(nb,t) for t in range(m)]));rr=rr0
            assert all(v.denominator==1 for v in rr)==selected
            if selected:
                z=modv(sub(dif(d,0),tuple(map(int,rr))),n)
                for t in range(m):
                    assert near(sub(dif(d,t),z),n,R); rr=plus(mulv(T,rr),dif(nb,t)); zn=modv(plus(mulv(T,z),forced[t]),n)
                    x=plus(z,dif(ar,t)); y=plus(zn,dif(ar,t+1));assert modv(sub(y,mulv(T,x)),n)==(0,0)
                    centered_checks+=1;z=zn
            if trial in (0,1,2,3):
                # Any admissible first small lift fixes the center; enumerate all such possibilities,
                # not just the predicted center. n>8R supplies the no-wrap margin.
                count=0
                for i,j in product(range(-R*2,R*2+1),repeat=2):
                    if not near((i,j),n,R):continue
                    z0=modv(sub(dif(d,0),(i,j)),n);z=z0
                    for t in range(m):
                        if not near(sub(dif(d,t),z),n,R):break
                        z=modv(plus(mulv(T,z),forced[t]),n)
                    else:count+=(z==z0)
                    scans+=1
                assert count==int(selected);geometry+=1
    assert sel and uns;cs.update(affine_reference_windings=honest,selected_closed_paths=sel,unselected_closed_paths=uns,
      congruence_closed_paths=closed,exhaustive_first_lifts=scans,once_counted_affine_pencils=geometry,rational_center_coboundary_checks=centered_checks)
    for n in [41,101,197]:
        for v in product(range(n),repeat=2):
            if v==(0,0):continue
            f=b=v
            for lag in range(5):
                if max(min(x,n-x) for x in f+b)>n/20:break
                # The two-sided unwrapped eigen-coordinate bound (lambda>5, both ends in r4).
                assert max(min(x,n-x) for x in v)*5**lag<=F(3*n,20);cs['two_sided_first_exit_point_tests']=cs.get('two_sided_first_exit_point_tests',0)+1
                f=modv(mulv(T,f),n);b=modv(mulv(Ti,b),n)
    cs['scope']='finite positive frames, exact affine windings and classical T; not a numerical proof of the analytic escape'
    return cs


if __name__=='__main__':print(json.dumps(tests(),indent=2,sort_keys=True))
