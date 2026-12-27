if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import gcd,isqrt
import json, random
import sympy as S
root=(Path(__file__).resolve().parents[2]/'computations/verification/lineE')
def hm(m):
    a,b=1,7
    for _ in range((m-3)//2):a,b=b,6*b-a
    return b if m>=3 else 1
def quad(H,n):return F(sum(n[i]*H[i,j]*n[j] for i in range(len(n)) for j in range(len(n))))
# E12 exact phase reduction directly against original rational q, including composite a.
rng=random.Random(194); cases=0; configs=0; bad=0
for m in range(5,22,2):
 h=hm(m); yp=isqrt((h*h+1)//2);assert 2*yp*yp==h*h+1
 H=S.Matrix(m,m,lambda i,j:6*(i==j)-(j==(i+1)%m)-(j==(i-1)%m)).inv()
 for a in [7,17,23,31,49,119]:
    a2=a*a
    if gcd(a2,2*h)!=1:continue
    roots=[j for j in range(a2) if j*j%a2==2]
    for r in roots:
      ell=(3+2*r)%a2
      if gcd(pow(ell,m,a2)-1,a2)!=1:continue
      invl=pow(ell,-1,a2)
      for s in [-1,1]:
        nu=(-s*pow(4*a2,-1,h))%h
        if nu%2==0:nu+=h
        k=(4*a2*nu+s)//h;assert k*h==4*a2*nu+s and k%2
        u=pow(a2,-1,8);v=(1-u*a2)//8
        kap=(-k*u*yp)%8
        gamma=(-s*r*pow(8,-1,a2))%a2
        B=((2*yp+h*r)*pow(4,-1,a2))%a2
        assert gamma==(-k*v*2*B*(1-pow(invl,m,a2)))%a2
        configs+=1
        for _ in range(4):
            n=[rng.randint(-10,10) for _ in range(m)]
            q=quad(H,n)
            z=0
            for x in n:z=invl*(z+x)%a2
            sig=z*pow((1-pow(invl,m,a2))%a2,-1,a2)%a2
            start=sig; tot=0
            for x in n:
                tot+=x*sig+pow(2,-1,a2)*x*x
                sig=invl*(sig+x)%a2
            assert sig==start
            rhs=s*q/(2*a2)+F(kap*sum(n)**2,8)+F(gamma*tot,a2)
            assert (-2*nu*q-rhs).denominator==1
            bad+=( (-2*nu*q-rhs-F(tot,a2)).denominator!=1)
            cases+=1
print('E12 exact configurations',configs,'word checks',cases,'wrong gamma controls detected',bad)
# Prop G quadratic integer form, independently use unmodded recurrences
cases=0
for m in [3,5,7,9,11,13,15,17]:
 h=hm(m);yp=isqrt((h*h+1)//2)
 a,b=[1,0],[0,1]
 for j in range(2,m+2):a.append(6*a[-1]-a[-2]);b.append(6*b[-1]-b[-2])
 assert [a[m]%h,b[m]%h,a[m+1]%h,b[m+1]%h]==[1,0,0,1]
 def R(z):
    P=[6*z[i]-z[(i-1)%m]-z[(i+1)%m] for i in range(m)]
    assert all(x%h==0 for x in P)
    assert sum(z)%h==0
    return 2*sum(x*y for x,y in zip(P,z))//h%h
 A=R(a[:m]);C=R(b[:m]);B=(R([x+y for x,y in zip(a[:m],b[:m])])-A-C)%h
 assert [A,B,C]==[(-pow(yp,-1,h))%h,(6*pow(yp,-1,h))%h,(-pow(yp,-1,h))%h]
 pairs=product(range(h),repeat=2) if h<=41 else [(rng.randrange(h),rng.randrange(h)) for _ in range(1000)]
 for x,y in pairs:
    z=[(a[j]*x+b[j]*y)%h for j in range(m)]
    assert R(z)==(A*x*x+B*x*y+C*y*y)%h
    assert R([zj+h*rng.randint(-2,2) for zj in z])==R(z)
    # direct finite difference recurrence used by C kernel
    assert ((A*x*x+B*x*(y+1)+C*(y+1)**2)-(A*x*x+B*x*y+C*y*y))%h==(B*x+C*(2*y+1))%h
    cases+=1
 print('m,h,R',m,h,A,B,C)
print('Prop G exact form/representative/recurrence cases',cases)
# Exact rational recomputation of lower bounds from independently rounded interval endpoints.
for m,fn in [(11,'ivcert_m11_multi.out'),(13,'ivcert_m13.out')]:
 d=json.loads((root/'referee2/logs'/fn).read_text().strip().splitlines()[-1]);h=d['h'];phi=int(S.totient(h))
 assert phi==d['phi']
 L={r['N_mod_h']: F(str(r['Z2_lo']))*(1-F(1,2**45)) for r in d['residues']}
 assert {-196,196,-4,4}<=L.keys()
 two=(L[-196]+L[196])/(phi*2*m);four=sum(L.values())/(phi*2*m)
 target=(F('3.5221'),F('3.5227')) if m==11 else (F('6.4576'),F('6.4579'))
 assert two>target[0] and four>target[1]
 assert 2*two-4>1
 print('interval archivally certified scalar',m,float(two),float(four),float(2*two-4))
# Exact rounding map using rational + rational sqrt2, no floating error.
def sgn(a,b):
 if b==0:return (a>0)-(a<0)
 if a==0:return (b>0)-(b<0)
 if a*b>0:return (a>0)-(a<0)
 return ((a*a>2*b*b)-(a*a<2*b*b))*((a>0)-(a<0))
def floor2(a,b):
 # approximate is only seed; exact sign corrects.
 K=int(a+b*F(1414213562373095,10**15))
 while sgn(a-K,b)<0:K-=1
 while sgn(a-K-1,b)>=0:K+=1
 return K
def f(k,x):
 y=F(k)+x
 return floor2(3*y+F(1,2),-2*y)
cases=0
for den in [1,7,17]:
 for m in [1,2,3,4,5]:
    words=product([-2,-1,0,1,2],repeat=m) if m<=3 else [tuple(rng.randint(-30,30) for _ in range(m)) for _ in range(80)]
    for ns in words:
        xs=[F(n,den) for n in ns]
        def traj(k):
            v=k
            for x in xs:v=f(v,x)
            return v
        B=1+max(abs(n) for n in ns)
        fixed=[k for k in range(-B,B+1) if traj(k)==k]
        assert fixed and fixed==list(range(fixed[0],fixed[-1]+1))
        assert traj(-B)>-B and traj(B)<B
        edge=0
        for k in range(-B,B):
            u,v=k,k+1; good=True
            for x in xs:
                a,b=f(u,x),f(v,x)
                assert b-a in [0,1]
                if b-a!=1:good=False;break
                u,v=a,b
            if good and u==k and v==k+1:edge+=1
        assert len(fixed)-edge==1
        cases+=1
print('lift vertex-edge exact real-algebraic word checks',cases)
