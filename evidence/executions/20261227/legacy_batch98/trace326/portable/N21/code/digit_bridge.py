if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
"""Exact integer quadratic-ring redecision of the actual N21 digit windows."""
import sys,pathlib,json,math,collections
from fractions import Fraction as F
from flint import arb,ctx
ctx.prec=256
P=pathlib.Path('/tmp/legacy-recheck326')
sys.path.insert(0,str(P/'N14/code')); import digits as Dg
import mpmath as mp
mp.mp.dps=160;Dg.S2=mp.sqrt(2);Dg.LAM=3+2*Dg.S2
LAM=arb(3)+2*arb(2).sqrt(); S2=arb(2).sqrt()
def mul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sign(a,b):
    if b==0:return (a>0)-(a<0)
    if a==0:return (b>0)-(b<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    z=a*a-2*b*b
    return ((z>0)-(z<0))*(1 if a>0 else -1)
def ab(x):return x if sign(*x)>=0 else (-x[0],-x[1])
def Lof(x):
    a,b=ab(x);a+=8; v=(8,0);k=0
    while sign(v[0]-a,v[1]-b)<0:v=mul(v,(3,2));k+=1
    return k
def floor_ring(a,b,den):
    bfloor=math.isqrt(2*b*b) if b>=0 else -math.isqrt(2*b*b)-1
    return (a+bfloor)//den
def reduce_ring(x):
    a,b=x;f=floor_ring(a+4,b,8);return a-8*f,b
def powmul(x,j):
    for _ in range(j):x=mul(x,(3,-2))
    return x
def cmp_q(x,r):
    r=F(r);return sign(x[0]*r.denominator-8*r.numerator,x[1]*r.denominator)
def check_float(x,d):
    global zero_noise,wrapped,max_zero
    if x==(0,0):
        if d!=0:
            assert abs(d)<1e-100
            zero_noise+=1;max_zero=max(max_zero,abs(d))
        return x
    z=F(d); tol=F('2.3e-16')*abs(z)
    for sh in (0,1,-1):
        q=x[0]+8*sh,x[1]
        if cmp_q(q,z-tol)>=0 and cmp_q(q,z+tol)<=0:
            if sh:wrapped+=1
            return q
    raise AssertionError((x,d))
def actual_cell(x):
    # floor((d+.5)*2048) on [-.5,.5)
    a,b=x; return floor_ring((a+4)*2048,b*2048,8)
def seeds(ea,eb):
    fu=-ea+2*eb;fv=ea-eb
    return (2*eb,ea),(-2*fv,-fu)
def check(e,KK):
    global windows,positions,small
    for z,q in zip(seeds(*e),Dg.seeds(*e)):
        zbar=(z[0],-z[1]);l1,l2=Lof(z),Lof(zbar)
        ds=Dg.core(q,KK)
        assert len(ds)==2*KK+l1+l2+1
        # Same window boundaries (verify mpmath log ceiling independently).
        etas=[q[0]+q[1]*Dg.S2,q[0]-q[1]*Dg.S2]
        assert [max(0,int(mp.ceil(mp.log(abs(t)+1)/mp.log(Dg.LAM)))) for t in etas]==[l1,l2]
        for j,d in zip(range(-KK-l1,KK+l2+1),ds):
            v=powmul(z,-j) if j<=0 else powmul((-zbar[0],-zbar[1]),j)
            x=check_float(reduce_ring(v),d)
            if abs(d)<=1/256:
                assert cmp_q(ab(x),F(1,256))<=0
                small+=1
            else:
                y=(d+0.5)*2048;k=min(max(math.floor(y),0),2047);allowed={k}
                if y-k<1e-9 and k>0:allowed.add(k-1)
                if k+1-y<1e-9 and k+1<2048:allowed.add(k+1)
                assert min(max(actual_cell(x),0),2047) in allowed
            positions+=1
        # Actual analytic l1 tail bound is dominated by the floating output in N21.
        exact=(abs((arb(z[0])+arb(z[1])*S2)/8)*LAM**(-KK-l1-1)+abs((arb(zbar[0])+arb(zbar[1])*S2)/8)*LAM**(-KK-l2-1))/(1-1/LAM)
        e1,e2=etas
        fl=float(abs(e1)*Dg.LAM**(-KK-l1-1)/(1-1/Dg.LAM)+abs(e2)*Dg.LAM**(-KK-l2-1)/(1-1/Dg.LAM))*(1+1e-12)
        assert exact<arb(fl)
        windows+=1
rows=[json.loads(l) for l in open(P/'full_replay.jsonl')]
assert len(rows)==3660
windows=positions=small=zero_noise=wrapped=0;max_zero=0.0
for r in rows:check(r['e'],18)
TY=[(2,0),(0,2),(4,0),(0,4),(8,0)]
# Every anchor pair input, including negative/equivalent e epsilon.
for e in TY:check(e,16)
for e in TY:
 for h in (0,1):
  for sg in (1,-1):
   z=mul(e,(1,1)) if h else e;check((sg*z[0],sg*z[1]),16)
# Exact no-wrap thresholds for every single seed and tail cut: all accepted floating
# comparisons imply the original exact ring value is strictly <9/20.
anchors=0;cutchecks=0
for e in TY:
 for h in (0,1):
  for sg in (1,-1):
   z=mul(e,(1,1)) if h else e;z=(sg*z[0],sg*z[1])
   for q,qmp in zip(seeds(*z),Dg.seeds(*z)):
    qb=(q[0],-q[1]);em=[float(qmp[0]+qmp[1]*Dg.S2),float(qmp[0]-qmp[1]*Dg.S2)]
    for x,f in zip((q,qb),em):
        assert cmp_q(ab(x),F(abs(f))*(1+F(1,2**40)))<=0
    for k in range(1,16):
        for x,f,pow_ in ((q,em[0],k+1),(qb,em[1],k)):
            if abs(f)*float(Dg.LAM)**(-pow_)<.45:
                assert cmp_q(ab(powmul(x,pow_)),F(9,20))<0
                anchors+=1
    for G in range(36,61):
        for x,pow_ in ((q,G//2+1),(qb,G-G//2)):
            assert cmp_q(ab(powmul(x,pow_)),F(9,20))<0
            cutchecks+=1
out=dict(anchors=anchors,cutchecks=cutchecks,windows=windows,positions=positions,small=small,zero_noise=zero_noise,wrapped_representatives=wrapped,max_zero_error=max_zero,complete=True)
assert windows==7370
print(json.dumps(out));json.dump(out,open(P/'digit_bridge.json','w'),indent=2)
