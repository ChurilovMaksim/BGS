if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import json, math
import sympy as S
# E2 quadratic identity in Q(sqrt 2); exact periodic filter using pair arithmetic.
# λ^-1=3−2sqrt2, c=sqrt2/8. H inverse relation crosschecked through exact rational matrix.
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def inv(a):d=a[0]*a[0]-2*a[1]*a[1];return a[0]/d,-a[1]/d
def scale(a,x):return a[0]*x,a[1]*x
zero=(F(0),F(0));one=(F(1),F(0));r=(F(3),F(-2));c=(F(0),F(1,8))
cases=0
for m in (5,7,9,11):
 H=S.Matrix(m,m,lambda i,j:6*(i==j)-(j==(i+1)%m)-(j==(i-1)%m)); Hi=H.inv()
 rp=[one]
 for j in range(m):rp.append(mul(rp[-1],r))
 den=inv(sub(one,rp[m]))
 for d in range(m):
    g=mul(c,mul(add(rp[d],rp[m-d]),den))
    assert g==(F(Hi[0,d]),0)
 words=list(product((-1,0,1),repeat=m)) if m<=7 else [tuple(((i*k+i*i)%7)-3 for i in range(m)) for k in range(7)]
 for w in words:
    # fixed point shift from word and exact recurrence.
    s=mul(den,tuple(sum(w[-d]*rp[d][i] for d in range(1,m+1)) for i in (0,1)))
    initial=s; val=zero
    for n in w:
        val=add(val,add(scale(s,n),(F(n*n,2),F(0))))
        s=mul(r,add(s,(F(n),F(0))))
    assert s==initial
    q=F(sum(w[i]*Hi[i,j]*w[j] for i in range(m) for j in range(m)),2)
    assert mul(c,val)==(q,0)
    cases+=1
print('exact periodic state/Green quadratic checks',cases)
# Gauss sectors: use integer group ring, norm squared modulus via reducing ζ8^4=-1
for kap in (1,3,5,7):
 for a in range(8):
    v=Counter((kap*b*b-a*b)%8 for b in range(8))
    ns=Counter()
    for i,x in v.items():
        for j,y in v.items():ns[(i-j)%8]+=x*y
    coeff=[ns[i]-ns[i+4] for i in range(4)]
    assert coeff==([16,0,0,0] if a%2==0 else [0]*4)
print('exact Gauss sector cases',32)
# Verify all published scalar certificate inequalities independently using conservative
# decimal enclosures from the actual archived certified values, not unrounded midpoints.
root=Path(__file__).resolve().parents[2]/'computations/verification/lineE/logs'
# Rational Bessel enclosure for x in [1.125, 2.7], n≤60: tail alternating after first term;
# J0 alternation from k≥1 suffices and sign handled by abs bounds.
def jbound(n,x):
    t=(x/2)**n/F(math.factorial(n)); s=t
    for j in range(1,42):
        t *= -(x*x/4)/F(j*(n+j));s+=t
    # S_41 lower, S_42 upper: alternating decreasing at tail
    t *= -(x*x/4)/F(42*(n+42)); lo=s;hi=s+t
    assert hi>=lo
    return max(F(0),lo,-hi),max(abs(lo),abs(hi))
def hm(m):
    a,b=1,7
    for _ in range((m-3)//2):a,b=b,6*b-a
    return b
grids=[]; rows=0
for f in sorted(root.glob('cert*.json')):
 if '_bounds' in f.name:continue
 d=json.loads(f.read_text()); assert len(d['sectors'])==4 and all(x['certified'] for x in d['sectors'].values())
 assert max(d['sectors']['4'][k] for k in ['F_R1','F_R2'])<1
 assert all(d['sectors'][str(a)]['dR']<1 for a in [0,2,6])
 mu=F(str(d['sectors']['4']['mu_star_abs_lower']))*(1-F(1,2**47))
 T=F(str(d['trace_norm']))*(1+F(1,2**47))
 r2=F(29,20) if F(d['eta'])>=F(9,4) else F(1)
 assert mu>r2
 m0=next(m for m in range(5,402,2) if mu**m>4*T*r2**(m-1))
 expected=17 if F(d['eta'])<=2 and d['L']==6 else 19 if d['L']==8 else {F(9,4):41,F(5,2):49,F(11,4):63,F(3):103}[F(d['eta'])]
 assert m0==expected,(f.name,m0,expected)
 x=F(9,10)*F(d['eta']);L=d['L']
 # rational bounds for sum s0,tL, use generous exact decimal ceiling to keep exponent small.
 def ceilq(x):return F((x*10**18).__ceil__(),10**18)
 js=[jbound(n,x)[1] for n in range(61)]
 tail=2*(x/2)**61/F(math.factorial(61))/(1-(x/2)/62)
 s0=ceilq(js[0]+2*sum(js[1:])+tail); tl=ceilq(2*sum(js[L+1:])+tail)
 # λ>5.82. 1−λ^-m ≥ 1−(5.82)^-m.
 # Use exact positive lower bound before squaring.
 selected=[]
 for m in range(m0,42,2):
    a=(1-F(291,50)**(-m))*(mu**m-4*T*r2**(m-1))/2
    b=a-(s0**m-(s0-tl)**m)
    if b>0:
        z=b*b/(hm(m)-1)/(2*m); selected.append((m,float(z),float(2*z-4))); rows+=1
 grids.append((d['eta'],L,m0,selected))
 print(f.name,'m0',m0,'validated scalar rows',len(selected))
for eta in ('2.0','1.75','1.5'):
 vals={}
 for E,L,m0,rs in grids:
    if E==eta:
        for m,z,w in rs:vals[m]=max(vals.get(m,(0,0)),(z,w))
 ran={'2.0':(17,39),'1.75':(19,27),'1.5':(23,33)}[eta]
 assert all(vals[m][0]>2.5 for m in range(ran[0],ran[1]+1,2))
 print('physical violation grid',eta,[(m,round(vals[m][0],4)) for m in range(ran[0],ran[1]+1,2)])
print('scalar certificates fully recomputed from archived spectral enclosures',len(grids),rows)
# NSW congruence and h_m vs phi threshold: odd sequence h_{m+2}=6h_m−h_{m−2}.
a,b=1,7
for m in range(3,1003,2):
 assert (b%7==0)==(m%3==0)
 a,b=b,6*b-a
print('NSW mod7 finite controls',500)
