if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd,isqrt,factorial
from itertools import product
from collections import Counter,defaultdict
# 311 independent rational interval evaluation of 30k cells with deliberately outward certificate scalars.
# Rounded scalar caps slightly inflate archive endpoints to account binary-to-decimal conversion.
S=10**38
def sqrt_lo(x):
    return F(isqrt(x.numerator*S*S//x.denominator),S)
def sqrt_hi(x):return sqrt_lo(x)+F(1,S)
eta=F('0.000001000000001'); lip=F('167.21345'); L2=F('4977.591')
nP=ps=F('1.00000000000001');np_lo=F('.99999999999999')
g=F('2.26e-15');om=F('1.75e-16');da=F('2.97e-16');eps0=F('5e-16')
b1=F('32.713021');c1=F('1.391150');rp=F('2.16e-16');rm=F('6.85e-16')
b2=F('12.503152');kapp=F('.450000901')
def norm2(a,b,c,d):
    p=a*a+c*c;r=b*b+d*d;s=a*b+c*d
    return sqrt_hi((p+r+sqrt_hi((p-r)**2+4*s*s))/2)
def bound(t):
    a=1+da+t*eps0*(1+om);b=nP*(c1*t+rp)
    tau1=om*nP*(1+(1+eta)**2)+(1+eta)*rm
    c=(b1*t*(1+om)+tau1)/np_lo;d=kapp+b2*t
    x1=nP*ps*L2*t*t/2;x2=(1+eta)*L2*t*t/2+(1+eta)*lip*t*om*nP
    return (norm2(a,b,c,d)*sqrt_hi(1+2*g*ps)+sqrt_hi(x1*x1+x2*x2))/sqrt_lo(1-2*g*ps)
D=10**30;t=F(1,10**9);end=F(1,256);C=4260;c0=F('1.01e-12');k=0
assert bound(t)<1+c0
while t<end:
    q=t*F('1.0005')*D
    t2=min(end,F((q.numerator+q.denominator-1)//q.denominator,D))
    assert t2>t and bound(t2)<1+c0+C*t*t,(k,float(t),float(bound(t2)-(1+c0+C*t*t)))
    k+=1;t=t2
print('TRACE311 independent outward scalar partition',k,'cells PASS')
# 312 exact reachability: state (a,b)->(b,c) if |c−6b+a|<=60.
states=list(product(range(-14,15),repeat=2))
edges={s:[(s[1],c) for c in range(-14,15) if abs(c-6*s[1]+s[0])<=60] for s in states}
back=defaultdict(list)
for a,bs in edges.items():
    for b in bs:back[b].append(a)
def reachable(g):
    seen={(0,0)}; stack=[(0,0)]
    while stack:
        for v in g[stack.pop()]:
            if v not in seen:seen.add(v);stack.append(v)
    return seen
closed=reachable(edges)&reachable(back)
assert len(closed)==633 and {a for a,b in closed}==set(range(-14,15))
print('TRACE312 633 reachable/co-reachable carry states, sharp14 PASS')
# exact quadratic ring
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(x,a):return (a*x[0],a*x[1])
def conj(x):return (x[0],-x[1])
def norm(x):return x[0]*x[0]-2*x[1]*x[1]
def power(n):
    r=(1,0);e=(1,1) if n>=0 else (-1,1)
    for _ in range(abs(n)):r=mul(r,e)
    return r
def h(n):return power(n)[0]
def divs(n):
    return [d for d in range(1,isqrt(n)+1) if n%d==0]+[n//d for d in range(1,isqrt(n)+1) if n%d==0 and d*d!=n]
for M in (3,5,7,9,11,13,15,17,21):
    k=(M-1)//2;sg=(-1)**k;g=(h(k+1),power(k)[1]);gb=conj(g);H=h(M)
    assert norm(g)==H
    assert add(power(M),(-sg,0))==mul(mul((0,1),g),power(k))
    assert add(power(M),(sg,0))==mul(mul((0,1),gb),power(k+1))
    for c in divs(H):
        if c<=1:continue
        assert gcd(gcd(g[0],g[1]),c)==1
        # exact trace periodic identity for both consistent lines, sample generators
        for gg,sig in ((g,-sg),(gb,sg)):
            for s in range(min(c,20)):
                beta=sc(gg,s)
                for i in range(-2,M+2):
                    lhs=mul(power(2*i),beta)[0]*2
                    rhs=sig*mul(power(2*i-M),beta)[0]*2
                    assert (lhs-rhs)%c==0
print('TRACE313 exact E1/E2 and both-line residual trace identity PASS')
# Local mixed nonprimitive beta norm zero, not an exact conductor line.
c=49;M=21;k=(M-1)//2;g=(h(k+1),power(k)[1])
beta=(7,0)
assert norm(beta)%c==0 and beta not in {(s*g[0]%c,s*g[1]%c) for s in range(c)} and beta not in {(s*g[0]%c,-s*g[1]%c) for s in range(c)}
# 4 fixed points of lambda on K/O^vee in 1/8 O coordinates: difference integral in O^vee means first coord /8 integer? O^vee=(1/(2sqrt2))O = (1/2) Z + sqrt2/4 Z. Thus x mod4, y mod2.
fixed=[]
for a,b in product(range(4),range(2)):
    v=mul((2,2),(a,b))
    if v[0]%4==0 and v[1]%2==0:fixed.append((a,b))
assert fixed==[(0,0),(0,1),(2,0),(2,1)]
print('TRACE313 four fixed points and prime-power nonprimitive counterexample PASS')
# K_p and exact exceptions
for p in range(3,102,2):
    H=h(p);K=4*H*H+3
    assert h(3*p)==H*K and gcd(H,K)==1
    if p%3:assert K%7==0
assert 4*h(3)**2+3==199 and 199%7!=0
assert h(15)==7*31**2*41
print('TRACE315 exact p=3 exception and triple identities PASS')
# TRACE316 at m=33, level d=hp=8119, actual physical nu.
d=h(11);H=h(33);assert d==23*353
for s in (-1,1):
    nu0=s*pow(4,-1,H)%H
    if nu0%2==0:nu0+=H
    J=[j for j in range(d) if gcd(j,d)==1]
    nu=lambda j:(nu0+(2*H//d)*j)%(2*H)
    full_zero=[j for j in J if nu(j)%d==0]
    assert len(J)==7744 and len(full_zero)==1
    raw=set(J)-set(full_zero); keep={j for j in raw if gcd(nu(j),2*H)==1}
    assert len(raw)==7743 and len(keep)==7371
    exc=raw-keep
    assert len(exc)==372 and all(gcd(nu(j),d) in (23,353) for j in exc)
print('TRACE316 both-sign CRT exact actual member labels PASS')
# TRACE317 threshold inherited from 273: exact scalar inclusion proof
mu=F('1.9154712'); epshi=F('2.415'); A=F('3012.4');m=15
B=(1-F(1,5**m))*(mu**m-A)/2
assert B>0 and B*B>2*m*epshi**m and mu**2/epshi*F(15,16)>1
print('TRACE317 exact inclusion monotonic threshold PASS')
# TRACE314 archived CA scalar assembly with outward rounding, no new spectral cert.
import json,re
from pathlib import Path
root=Path(__file__).resolve().parent
J=root/'lineJ/J3';N7=root/'lineN7';P=1+F(1,2**40)
def load(p):return json.loads(p.read_text(),parse_float=F)
def kappa(c):
    st=c['kappa_str'].strip('[]');parts=st.split('+/-')
    return (F(parts[0].strip())+(F(parts[1].strip()) if len(parts)>1 else 0))*P
mem=load(J/'logs/blocks16_reps.json')['members']; terms=defaultdict(list)
for r,lst in mem.items():
    for typ in ('V','E'):
        domfile=N7/f'logs/dom16_V_r{r}.json'
        if typ=='V' and domfile.exists():
            c=load(domfile);B=load(N7/f'data/V_r{r}_u.json');assert c['certified']
            ka=kappa(c);X=B['Xnorm']*P;tn=B['trace_norm']*P/2
            R=F(c['R']);r1=F(c['r1']);ab=c['mu_abs_upper']*P;z1=c['mu_abs_lower']/P
            f1=(ka*c['Rcore_r1']*P+1/z1)*(1+X/z1)+1/z1
            f2=(ka*c['Rcore_R']*P+1/R)*(1+X/R)+1/R
            tt=[(ab,tn*r1*f1/(1-c['F_R1']*P)/ab),(R,tn*f2/(1-c['F_R2']*P))]
        else:
            c=load(J/f'logs/cert/{typ}_r{r}_u_b0_rest.json');B=load(J/f'data/cert/{typ}_r{r}_u.json');assert c['certified']
            R=F(c['R']);ka=kappa(c); X=B['Xnorm']*P
            full=(ka*c['SY_R']*P+1/R)*(1+X/R)+1/R
            tt=[(R,B['trace_norm']*P/2*full/(1-c['F_R2']*P))]
        for case,blk in lst:terms[case].extend(tt)
domcap=max(sum(C for R,C in tt if R>1) for tt in terms.values())
restcap=max(sum(C for R,C in tt if R<=1) for tt in terms.values())
totalcap=max(sum(C for R,C in tt) for tt in terms.values())
assert domcap<F(707) and restcap<F(227300) and totalcap<F(227300)
assert all(R<F('1.635413') if R>1 else R<=F('.95') for tt in terms.values() for R,C in tt)
print('TRACE314 exact outward archive scalar assembly',float(domcap),float(restcap),float(totalcap),'PASS')
# Prove numerical comparison against F_min, not actual F_m, at claimed endpoints.
# For p>=339, 6<loglog h_3p< log(2.67p), and for fixed p lower bound 6.
# h_3p > eps^(3p)/3; eps>2.4; log eps>.88.
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(100))
epshi=F('2.414214');mu=F('1.9154712')
for p,C,r,llhi in [(339,707,F('1.635413'),F('6.81')),(498,227300,F('1.6355'),F('7.20'))]:
    m=3*p
    assert exp_lower(llhi)>F('2.67')*p
    B=F(C)*r**m+(F(227300)*F('.95')**m if p==339 else 0)
    z=(1-F(1,5**m))*(mu**m-F('3012.4'))/2
    # explicit h_p < epshi^p/2, conservative so even the crude endpoint is certified
    robin=F('1.782')*llhi+F('.6483')/6
    assert 2*B*B*robin*epshi**p/2 < F('.01')*F('.00206')*p*z*z
# For p>=endpoint both ratios decay: log(2.67p)/p decreasing, remainder 1/p decreasing, and
# each exponential rate squared times epshi per 3 steps decreases geometrically.
assert (F('1.6355')/mu)**6*epshi<1
print('TRACE314 exact scalar floor-vs-target threshold 339/498 (not actual F_m) PASS')
