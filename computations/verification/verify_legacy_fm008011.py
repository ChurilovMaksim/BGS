#!/usr/bin/env python3
"""Independent finite arithmetic replay for historical FM-008–011.
No imported repository code; model coefficients reconstructed from raw symbol,
not copied from stored certificate. Laurent roots screened independently using
divisor-product recursion. It is not a Lean proof or proof of external inputs.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, prod, isqrt
from itertools import product
import csv,sys
from pathlib import Path
R=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
def check(cond, why):
    if not cond: raise AssertionError(why)
def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def times(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(v,w):return (v[0]+w[0],v[1]+w[1])
def om(v,w):return v[0]*w[1]-v[1]*w[0]
def mulpoly(P,Q):
    out=defaultdict(lambda:(0,0))
    for v,a in P.items():
        for w,b in Q.items():out[add(v,w)]=plus(out[add(v,w)],times(a,b))
    return dict(out)
I={(0,0):(1,0)}
def cosq(k):return {(0,k):(F(1,2),0),(0,-k):(F(1,2),0)}
def sum_p(*ps):
    d=defaultdict(lambda:(0,0))
    for p in ps:
        for v,c in p.items():d[v]=plus(d[v],c)
    return {v:c for v,c in d.items() if c!=(0,0)}
def scale(p,s):return {v:(a*s,b*s) for v,(a,b) in p.items()}
r=mulpoly(sum_p(I,scale(cosq(7),-1)),sum_p(I,cosq(1)))
sin={(0,1):(0,F(-1,2)),(0,-1):(0,F(1,2))}
pcos={(1,0):(F(-3,10),F(-2,5)),(-1,0):(F(-3,10),F(2,5))}
c=sum_p(cosq(7),scale(sum_p(r,scale(I,-1)),F(1,10)),scale(mulpoly(r,sin),F(1,100)),scale(mulpoly(r,pcos),F(1,100)))
d=scale(c,4000)
check(len(d)==32 and all(a.denominator==b.denominator==1 for a,b in d.values()),'raw coefficients')
d={v:(int(a),int(b)) for v,(a,b) in d.items()}
check(sum(abs(a)+abs(b) for a,b in d.values()) <= 4000*F(79,50),'conjugate norm')
# Focus FM-009: direct S and S² exponents, avoiding stored expanded formula.
pol=[defaultdict(lambda:(0,0)),defaultdict(lambda:(0,0))]
Q=lambda v:5*(2*v[1]**2-v[0]**2)
for v,w,u in product(d,repeat=3):
    t=add(v,w); coeff=times(times(d[v],d[w]),d[u])
    for mat,sign in [((3,4,2,3),-1),((17,24,12,17),1)]:
        a,b,c_,d_=mat; su=(a*u[0]+b*u[1],c_*u[0]+d_*u[1]); total=add(t,su)
        e=14*(om(v,w)+om(t,su))+Q(total)
        eclosed=Q(t)+Q(u)+14*om(v,w)-2*t[0]*u[0]+4*t[1]*u[1]-sign*2*om(t,u)
        check(e==eclosed,'expanded exponent')
        z=(sign*coeff[0],sign*coeff[1]); pol[0][e]=plus(pol[0][e],z)
        if total[0]%7==total[1]%7==0:
            check(e%7==0,'7-divisibility');pol[1][e//7]=plus(pol[1][e//7],z)
pols=[]
for p in pol:
    check(all(b==0 for a,b in p.values()),'real coeff')
    pols.append({e:a for e,(a,b) in p.items() if a})
for i,p in enumerate(pols):
    with (R/'archive/evidence/20260924/antireversor'/('certificate_polynomial'+('_7' if i else '')+'.csv')).open() as f:
        expected={int(row['exponent']):int(row['coefficient']) for row in csv.DictReader(f)}
    check(p==expected,'entire coeff table')
def remdiv(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        x=a.bit_length()-b.bit_length();q^=1<<x;a^=b<<x
    return q,a
# divisor-product cyclotomic construction: start X^n+1, remove every proper divisor factor
primes=(3,5,7,11,13,17,19,23,29,31)
top=13006
divs=[[] for _ in range(top+1)]
for k in range(1,top+1,2):
    for n in range(3*k,top+1,2*k):divs[n].append(k)
phis=list(range(top+1))
for p0 in range(2,top+1):
    if phis[p0]==p0:
        for n0 in range(p0,top+1,p0):phis[n0]-=phis[n0]//p0
cycl={}
for n in range(1,top+1,2):
    z=(1<<n)|1
    for m in divs[n]:
        z,r0=remdiv(z,cycl[m]);check(r0==0,'cyclotomic exact division')
    cycl[n]=z
    check(z.bit_length()-1==phis[n],'cyclotomic degree')
for p,seven,want in [(pols[0],False,[1,3]),(pols[1],True,[7])]:
    lo=min(p); deg=max(p)-lo; cont=gcd(*p.values())
    pp=[]; t=1
    for q in primes:
        if t*q>deg**2:break
        t*=q;pp.append(q)
    bound=int(deg*prod(F(q,q-1) for q in pp))
    bits=sum(1<<(i-lo) for i,k in p.items() if (k//cont)%2)
    cases=[n for n in range(1,bound+1,2) if (n%7==0)==seven and cycl[n].bit_length()-1<=deg]
    got=[n for n in cases if remdiv(bits,cycl[n])[1]==0]
    check(got==want,'cyclotomic survivors')
    print('FM009 exact: terms',len(p),'degree',deg,'content',cont,'upper',bound,'tested',len(cases),'survivors',got)
    rr=[sum(k//cont for i,k in p.items() if (i-lo)%3==j) for j in range(3)]
    if not seven:check([rr[0]-rr[2],rr[1]-rr[2]]==[0,-51462],'order 3 exact remainder')
    else:check(len({sum(k//cont for i,k in p.items() if (i-lo)%7==j) for j in range(7)})==1,'order7 exact remainder')
# FM010 Pell formula derived from conjugate, independently compute integer products and count kernels.
def matmul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
for n in range(3,64,2):
    mat=(1,0,0,1);u,v=1,0
    for m in range(1,25):
        u,v=u+2*v,u+v
        mat=matmul(mat,(3,2,4,3)); a,b,c_,d_=mat
        expected=(2*u*u,2*u*v,4*u*v,2*u*u) if m%2 else (4*v*v,2*u*v,4*u*v,4*v*v)
        check((a-1,b,c_,d_-1)==expected,'Pell matrix identity')
        count=sum(( (a-1)*x+b*y )%n==0 and (c_*x+(d_-1)*y)%n==0 for x,y in product(range(n),repeat=2))
        check(count==gcd(n,u if m%2 else v)**2,'kernel count')
# Nonzero orbit coefficient in frequency-label convention (q,p swapped), no alias above 18.
negative=-sum(min(0,a) for a,b in d.values())
check(negative==448 and d[0,7][0]==1800 and F(1800-negative,4000)==F(169,500),'positive orbit margin')
check(sum(abs(a)+abs(b) for a,b in d.values())<=6320,'l1 bound')
print('FM010 exact: 31*24 finite Pell kernel cases; independent symbol margin 169/500 and l1 <=79/50')
# FM009 character identity as congruence for every finite w, incl. 7-divisible branches.
for n in range(3,52,2):
    inv2=pow(2,-1,n)
    for x,y in product(range(n),repeat=2):
        Sw=(99*x+140*y,70*x+99*y);vx,vy=(x-Sw[0])%n,(y-Sw[1])%n
        lhs=om((x,y),Sw)*inv2%n
        if n%7:
            rhs=5*(2*vy*vy-vx*vx)*pow(28,-1,n)%n
        else:
            check(vx%7==vy%7==0,'7-image')
            rhs=35*(2*(vy//7)**2-(vx//7)**2)*pow(4,-1,n)%n
        check(lhs==rhs,'metaplectic trace phase')
print('FM009 character-phase congruence: all w, odd 3<=N<=51, including 7|N')
# FM010 one-step trace square companion from independent raw coefficient dict.
pt=defaultdict(lambda:(0,0))
Q1=lambda v:2*v[1]**2-v[0]**2
for v,w in product(d,repeat=2):
    cvw=times(d[v],d[w]); e1=Q1(add(v,w))+2*om(v,w);e2=Q1(v)+Q1(w)
    pt[e1]=plus(pt[e1],cvw); pt[e2]=plus(pt[e2],(-cvw[0],-cvw[1]))
check(all(b==0 for a,b in pt.values()),'trace-square real coefficients')
pt={e:a for e,(a,b) in pt.items() if a}
check(len(pt)==143 and min(pt)==-36 and max(pt)==648 and pt[-36]==-14 and pt[648]==-50,'trace-square coefficient support')
cont=gcd(*pt.values());check(cont==2 and sum(map(abs,pt.values()))==40256624,'trace-square content and l1')
bits=sum(1<<(e+36) for e,k in pt.items() if (k//2)%2)
orders=[n for n in range(1,1895,2) if phis[n]<=684]
check(len(orders)==446 and [n for n in orders if remdiv(bits,cycl[n])[1]==0]==[1,7],'trace-square root screen')
print('FM010 companion exact: 143 coefficients, 446 orders, only 1 and 7 survive')
print('Exact raw-symbol l1 triangle bound:',F(sum(abs(a)+abs(b) for a,b in d.values()),4000))
# FM008 balanced residues: exact exchange proof is in audit; verify root valuation decomposition
# independently for finite odd N with 5-adic factors, including ramification up to 5^5.
for n in (3,5,9,15,25,75,125,375,625,3125):
    a=0;M=n
    while M%5==0:a+=1;M//=5
    for k in range(1,n):
        ord_=n//gcd(k,n);b=0
        while ord_%5==0:b+=1;ord_//=5
        lhs=F(1,4*5**(b-1)) if ord_==1 and b else F(0)
        rhs=F(0) if not a or k%M else F(1,4*5**(a-1))+sum(F(5**h,5**a) for h in range(1,a) if k%(5**h)==0)
        check(lhs==rhs,'positive valuation layers')
print('FM008 exact: valuation layers on 10 selected odd dimensions through N=3125')
check({v for v,(a,b) in d.items() if a*a+b*b==200**2+20**2}=={(0,1),(0,-1)},'unique q-generator modulus')
check({v for v,(a,b) in d.items() if a*a+b*b==20**2}=={(1,0),(-1,0)},'unique p-generator modulus')
check(d[0,2]==(0,-10) and d[0,-2]==(0,10),'odd character obstruction')
check(len({(a%19,b%19) for a,b in d})==32 and all((a,b)!=(0,0) for a,b in d),'first nonalias dimension')
print('FM010 exact: normalizer coefficient classes and odd-character obstruction')
