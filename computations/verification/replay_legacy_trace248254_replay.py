if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt, factorial
from itertools import product
import json, pathlib
# fixed point nonnegative upper arithmetic, decimal scale
D=10**220
def up(x):
    x=F(x)*D
    return -(-x.numerator//x.denominator)
def low(x):
    x=F(x)*D
    return x.numerator//x.denominator
def mul(a,b): return (a*b+D-1)//D
def div(a,b): return (a*D+b-1)//b
def powu(a,n):
    r=D
    for _ in range(n): r=mul(r,a)
    return r
def sqrtup(a): return isqrt(a*D)+1
def explow(x):
    # lower positive e^x, fixed-point rounded down; x>=0
    a=D; s=D
    for j in range(1,400):
        a=a*x//(D*j);s+=a
        if a==0: break
    return s
def expup(x):
    assert 0<=x<300*D
    a=D;s=a
    for j in range(1,1000):
        a=(mul(a,x)+j-1)//j; s+=a
        if a<=1 and j>2*x//D+2:
            return s+2
    raise AssertionError("exp series cutoff")
def expnegup(x): return div(D,explow(x))
lamlo=3*D+2*isqrt(2*D*D); lamhi=lamlo+2
# exact rational interval lambda and inverse
C0=div(D,lamlo-div(D,lamlo))
pi=up('3.14159265358979323846264338327950288419716939937511')
def atan_bounds(q,n=100):
    # alternating Taylor series with monotone terms and first omitted term error
    t=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0))
    return t,t+F(1,(2*n+1)*q**(2*n+1))
a,b=atan_bounds(5);c,d=atan_bounds(239)
assert 16*b-4*c < F(pi,D)
AM=60
J=[]
for n in range(AM+1):
    term=F(9,10)**n/factorial(n);s=term
    for j in range(1,80):
        term*=F(-81,100)/(j*(n+j));s+=term
    err=abs(term)*F(81,100)/(80*(n+80))
    J.append(up(abs(s)+err))
def A(t):
    et=expup(t)
    q=mul(up('0.9'),et)
    ratio=(q+AM+1)//(AM+2)
    assert ratio<D
    tail=div(2*((powu(q,AM+1)+factorial(AM+1)-1)//factorial(AM+1)),D-ratio)
    w=[mul(J[a],powu(et,a)) for a in range(AM+1)]
    return w,w[0]+2*sum(w[1:])+tail,tail
# exact enumeration independent of published implementation
cnt=0
for k in range(3,9):
    for E in product(range(-2,3),repeat=k-2):
        e=(0,0)+E+(0,0)
        v=[e[j+2]-6*e[j+1]+e[j] for j in range(k)]
        a,b=0,0
        for z in reversed(v):a,b=3*a+4*b+z,2*a+3*b
        assert (a,b)==(0,0);cnt+=1
# exact Green and trace congruence use Pell coordinates
for m in range(1,20,2):
    h,y=1,0
    for _ in range(m):h,y=h+2*y,h+y
    assert h*h+1==2*y*y and h%2 and y%2
    xy=[(1,0)]
    for _ in range(m):a,b=xy[-1];xy.append((3*a+8*b, a+3*b))
    for v in product(range(-2,3), repeat=min(m,3)):
        a=sum(z*xy[i][0] for i,z in enumerate(v));b=sum(2*z*xy[i][1] for i,z in enumerate(v))
        norm=a*a-2*b*b
        P=sum(v[i]*v[j]*(y*xy[abs(i-j)][0]-2*h*xy[abs(i-j)][1]) for i in range(len(v)) for j in range(len(v)))
        assert (P-y*norm)%(2*h)==0;cnt+=1
print("exact carry and phase checks",cnt)
# Archived certificate scalar replay, use explicit outward rounded all bounds.
root=pathlib.Path(__file__).resolve().parents[2]
rows=[json.loads(x) for x in (root/"computations/verification/lineL/logs/final_op_cert.jsonl").read_text().splitlines()]
def ball(s):
    v,r=s.strip('[]').split(' +/- ')
    return F(v)-F(r),F(v)+F(r)
# check exact decimal comparison with root powers, compute safe cW via rational powers at fixed rate.
for r,cap,acap,rcap in zip(rows,["1095.97","35.90","10608.6","1645.2"],["1.75e14","7.24e11","2.55e14","3.11e13"],["1.26278","1.13642","1.39244","1.30276"]):
    target=F('1.28359' if r['fam']=='8' else '1.4742')
    k=r['k']; I=ball(r['Ik_upper']); A_=ball(r['Ak_upper']); S=ball(r['Sk']); C=ball(r['Cpair'])
    assert C[1]*S[1]<F(cap) and I[1]<F(cap)
    assert I[1]<F(rcap)**(2*k)<target**(2*k)
    assert A_[1]<F(acap)
    assert ball(r['tail'])[1]<F('2.51e-14')
    # choose common conservative no float delta. rate lower from archived certified upper rate (not actual rate).
    rate=ball(r['Ik_rate_upper'])[0]
    delta=(1-F(rcap)/target)/2
    eta=(((1-delta/2)*target)**(2*k)-I[1])/3
    # original eta uses lower rate, thus certify its lower bound too
    eta0=((3*target/4+rate/4)**(2*k)-I[1])/3
    assert eta0>0
    c=(eta0/(6*A_[1]))**2
    assert c**50>F(10)**(-1281) # 10^-25.62
    print(r['fam']+r['typ'], "archive rate/target",float(F(rcap)/target),"cF lower",float(c))
# exact λ logs via rational exponential inequality, lower log Λ>0.12326, upper coefficient 4.282
B=F('1.6677')**2/F('2.4586893')
assert F(expup(up('0.12326')),D)<B
assert 1+F('0.4043')/F('0.12326')<F('4.282')
print("TRACE253 base and asymptotic coefficient",float(B),float(1+F('0.4043')/F('0.12326')))
# independent fixed-point upper evaluation of S_k and q0 with rational-conservative constants
for r in rows:
    k=r["k"];rho=up(r["rho"]);beta=up(r["beta"]); ns=r["NS"]
    inv=div(D,lamlo)
    taus=[mul(mul(mul(2*pi,C0 if r["fam"]=="8" else (C0+1)//2),rho),powu(inv,j))+mul(beta,powu(inv,k-j)) for j in range(k)]
    dev=div(lamhi,2*(lamlo-D)) if r["typ"]=="V" else div(D,2*(lamlo-D))
    theta=powu(inv,k)+div(dev,rho)
    # coth x=(exp(2x)+1)/(exp(2x)-1), decreasing
    z=2*beta*(D-powu(inv,k))//D
    ee=explow(z)
    Cpair=div(ns*mul(div(ee+D,ee-D),expup(mul(2*beta,dev+D))),D-mul(theta,theta))
    # direct polynomial products of truncated Bessel contributions plus safe tail
    table=[]
    for t in taus:
        w,a,tail=A(t)
        table.append([sum(mul(w[abs(x)],w[abs(x-d)]) for x in range(-AM,AM+1) if -AM<=x-d<=AM)+2*mul(tail,a) for d in range(-48,49)])
    vec={(0,0):D}
    for j in range(k):
        new={}
        for (a,b),val in vec.items():
            for e in (range(-6,7) if j<=k-3 else [0]):
                d=e-6*b+a
                new[b,e]=new.get((b,e),0)+mul(val,table[j][d+48])
        vec=new
    Sbox=vec[(0,0)]
    tail=0
    # exp(-2*7/C0); exact upper negative exponential
    ef=expnegup(14*D*D//C0)
    for j in range(k-2):
        val=ef
        for i in range(k):
            aa=A(taus[i]+2*powu(inv,abs(j+1-i)))[1]
            val=mul(val,mul(aa,aa))
        tail+=val
    I=mul(Cpair,Sbox+tail)
    Ak=Cpair
    for t in taus:
        aa=A(t)[1]; Ak=mul(Ak,mul(aa,aa))
    cap,acap,rcap={('8','V'):('1095.97','1.75e14','1.26278'),('8','E'):('35.90','7.24e11','1.13642'),('16','V'):('10608.6','2.55e14','1.39244'),('16','E'):('1645.2','3.11e13','1.30276')}[(r['fam'],r['typ'])]
    assert I<up(cap) and Ak<up(acap) and F(I,D)<F(rcap)**(2*k)
    target=F('1.28359' if r['fam']=='8' else '1.4742')
    # use independently fixed stricter smaller eta from archived estimate with margin; 160/148/8280/7100
    eta_min={('8','V'):162,('8','E'):148,('16','V'):8280,('16','E'):7100}[(r['fam'],r['typ'])]
    rr=ball(r['Ik_rate_upper'])[0]
    assert ((3*target/4+rr/4)**(2*k)-F(I,D))/3 > eta_min
    # Choose the same low slack using direct independently certified upper rate.
    delta = {('8','V'):F('.0081'),('8','E'):F('.0573'),('16','V'):F('.0277'),('16','E'):F('.0581')}[(r['fam'],r['typ'])]
    assert F(I,D) < ((1-2*delta)*target)**(2*k)
    assert (((1-delta/2)*target)**(2*k)-F(I,D))/3 > eta_min
    assert (F(eta_min*D,6*Ak)**2)**50>F(10)**(-1281)
    qmin={('8','V'):15848000000000,('8','E'):1995200000000,('16','V'):1995200000000,('16','E'):1584800000000}[(r['fam'],r['typ'])]
    # qmin below exact q0 (raise to tenth power)
    q0n={('8','V'):132,('8','E'):123,('16','V'):123,('16','E'):122}[(r['fam'],r['typ'])]
    assert qmin**10<10**q0n
    # w_j=lambda^(j-(k-1)/2)+lambda^(-j+(k-1)/2), both terms upper.
    rootlam=sqrtup(lamhi);invroot=div(D,isqrt(lamlo*D))
    def p2(n): return powu(rootlam,n) if n>=0 else powu(invroot,-n)
    w=[p2(2*j-k+1)+p2(k-1-2*j) for j in range(k)]
    good=None
    for f in ('0.05','0.1','0.2','0.3','0.5','0.7','1','1.5','2','2.5','3'):
        s=(up(f)*D)//w[0]
        val=Cpair
        for t,z in zip(taus,w):
            aa=A(t+mul(s,z))[1];val=mul(val,mul(aa,aa))
        exponent=2*s*isqrt(qmin*D*D)//D
        # avoid huge exponent; selected grid stays below 300.
        if eta_min*explow(exponent)>val:
            good=f;break
    assert good is not None
    print(r['fam']+r['typ'],"independent fixed-point",float(F(I,D)),"Ak",float(F(Ak,D)),"T(qmin)<",eta_min,"at factor",good)
