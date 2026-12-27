"""Exact independent replay of symbolic Fourier and seven-cut arithmetic.
No exponential ranks or nonlinear long-time estimates are evaluated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import defaultdict
from math import gcd
import json
Z=(Q(0),Q(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,b):return a[0]*b,a[1]*b
def poly_add(*terms):
    z=defaultdict(lambda:Z)
    for p in terms:
        for k,v in p.items(): z[k]=add(z[k],v)
    return {k:v for k,v in z.items() if v!=Z}
def poly_mul(a,b):
    z=defaultdict(lambda:Z)
    for (i,j),x in a.items():
        for (k,l),y in b.items(): z[i+k,j+l]=add(z[i+k,j+l],mul(x,y))
    return {k:v for k,v in z.items() if v!=Z}
def smul(a,k): return {v:scale(c,k) for v,c in a.items()}
one={(0,0):(Q(1),Q(0))}
def cos(k,l):return {(k,l):(Q(1,2),Q(0)),(-k,-l):(Q(1,2),Q(0))}
def sin(k,l):return {(k,l):(Q(0),Q(-1,2)),(-k,-l):(Q(0),Q(1,2))}
r=poly_mul(poly_add(one,smul(cos(7,0),-1)),poly_add(one,cos(1,0)))
diagonal=poly_add(cos(7,0),smul(r,Q(1,10)),smul(poly_mul(r,sin(1,0)),Q(1,100)),smul(one,Q(-1,10)))
phase=poly_add(smul(cos(0,1),Q(-3,5)),smul(sin(0,1),Q(4,5)))
raw=poly_add(diagonal,smul(poly_mul(r,phase),Q(1,100)))
g={v:scale(c,(-1)**(v[0]*v[1]%2)) for v,c in raw.items()}
assert len(g)==32 and (0,0) not in g
def dual(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def q(v):return 4*v[0]**2-2*v[1]**2
assert sum(mul(c,(c[0],-c[1]))[0] for c in g.values()) == Q(66033,160000)
cv=[]
for n in range(2):
    # Match frequencies in the product, moving the SECOND coefficient
    # by the dual cat map before the equality test.
    z=Z
    for v,a in g.items():
        for w,b in g.items():
            wn=w if n==0 else dual(w)
            if (v[0]+wn[0],v[1]+wn[1])==(0,0):
                z=add(z,scale(mul(a,b),q(v)*q(w)))
    cv.append(z)
assert cv==[(Q(313386243,20000),Q(0)),(Q(-7,500000),Q(0))]
assert cv[0][0]+2*cv[1][0]==Q(7834656061,500000)
assert all(q(dual(v))==q(v) and abs(v[1])<=1 and (lambda w:w[0]*w[1]>0 and abs(w[1])>=7)(dual(dual(v))) for v in g)
for i,j,e in [(0,0,-19606),(0,1,-19594),(1,0,24306),(1,1,24894)]:
    z=Z
    for (k,l),a in g.items():
        z=add(z,scale(a,-4*k*k*((-1)**((i*k+j*l)%2))))
    assert z==(Q(e,125),Q(0))
def acc(res,exponent,c,n):
    ex=exponent%n
    res[ex]=add(res.get(ex,Z),c)
def clean(d):return {k:v for k,v in d.items() if v!=Z}
rows=0
for N in range(3,152,2):
    h=(N+1)//2
    zero=[x for x in range(N) if 7*(x+h)%N==0]
    assert len(zero)==gcd(N,7)
    for x in range(N):
        for l in (-1,0,1):
            a={}
            for (k,j),c in raw.items():
                if l==j: acc(a,k*(x+h*j),c,N)
            b={}
            if l==0:
                for (k,j),c in diagonal.items():acc(b,k*x,c,N)
            else:
                fac=(Q(-3,1000),Q(-l,250))
                for (k,j),c in r.items():acc(b,k*(x+h*l),mul(c,fac),N)
            assert clean(a)==clean(b)
            rows+=1
    if N>=15:
        s=[(j*N+3)//7 for j in range(8)]
        e=[7*s[j]-j*N for j in range(7)]
        assert s[7]==N and all(s[j+1]-s[j] in {N//7,(N+6)//7} for j in range(7))
        if N%7:
            assert max(map(abs,e))==3 and sum(x*x for x in e)==28
            assert sum(7*z%N!=0 for z in s[:7])==6
        else:assert set(e)=={0}
        assert len({(s[j]-h+i)%N for j in range(7) for i in (0,1)})==14
print(json.dumps({"status":"PASS","variance":"66033/160000","lag0":str(cv[0][0]),"lag1":str(cv[1][0]),"raw_Weyl_rows_exact":rows,"odd_dimensions":75,"scope":"Q(i) Fourier coefficient identities in group ring, modular zero bonds, rounded cuts; not pressure or exponential rank"}))
