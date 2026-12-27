if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from math import isqrt
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
import json
R=Path(__file__).resolve().parents[2]
# Independent recurrence exact Q(sqrt2) arithmetic. Fixed window verified at both ends.
def sgn(a,b):
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if a*b>0:return (a>0)-(a<0)
    return ((a*a>2*b*b)-(a*a<2*b*b))*((a>0)-(a<0))
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def powe(k):
    x=(1,0)
    for j in range(abs(k)):x=mul(x,(1,1) if k>=0 else (-1,1))
    return x
P={k:powe(k) for k in range(-24,30)}
def nfloor(A,B):
    # exact floor((2B+2+A sqrt2)/4)
    q=isqrt(2*A*A);q=q if A>=0 else -q-1
    return (2*B+2+q)//4
def half(A,B):return sgn(4*B*B+2*A*A-4,4*A*B)>=0
def word(a,b):
    T={k:mul((a,b),P[k]) for k in range(-20,21)}
    assert not half(*T[-20]); assert not half(-T[20][0],T[20][1])
    KL=min(k for k,(A,B) in T.items() if half(A,B)); KR=max(k for k,(A,B) in T.items() if half(-A,B))
    n={k:nfloor(A,B) for k,(A,B) in T.items()}
    E=[n[k]-2*n[k-1]-n[k-2] for k in range(-18,21)]
    while E[0]==0:E.pop(0)
    while E[-1]==0:E.pop()
    nz=[i for i,e in enumerate(E) if e]
    zr=max((j-i-1 for i,j in zip(nz,nz[1:])),default=0)
    return E,zr,KL,KR
def lt2eps(k,N):
    a,b=P[k];return sgn(N-2*a,-2*b)>0
def floorlog(N):return max(k for k,(a,b) in P.items() if sgn(N-2*a,-2*b)>=0)
C={};hist=Counter(); shells=Counter()
for a in range(888):
 for b in range(888):
    N=abs(a*a-2*b*b)
    if not 0<N<2**17:continue
    sign=sgn(a,-b)
    u,v=mul((3,2),(sign*a,-sign*b))
    if sgn(u-a,v-b)<=0:continue
    E,zr,KL,KR=word(a,b);s=len(E);j=N.bit_length()-1
    assert all(e in (-1,0,1) for e in E)
    assert s==(2 if N==2 else KR-KL+3)
    assert lt2eps(s-3,N) and not lt2eps(s-1,N) and sgn(N-2*P[s-1][0],-2*P[s-1][1])<0
    assert j<2 or s<=2*j
    hist[s-floorlog(N)]+=1;shells[j]+=1;C[a,b]=(s,zr,E)
assert len(C)==81709 and hist=={2:43304,3:38405}
print('independent complete shell 0..16 census',len(C),dict(sorted(shells.items())),dict(hist))
rows=[json.loads(x) for x in (R/'computations/verification/lineN14/logs/a_enum.jsonl').read_text().splitlines()]
wrong=0
for r in rows:
    s,zr,E=C[r['a'],r['b']];assert (s,zr)==(r['span'],r['zr'])
    if E!=r['word']:
        wrong+=1;assert all(x==e or x==0 for x,e in zip(r['word'],E))
assert len(rows)==5109 and wrong==2182
nc=nb=0
for f in (R/'evidence/executions/20261101/lineNgas/N20/logs').glob('a_cert_ext*.jsonl'):
    for l in f.read_text().splitlines():
        r=json.loads(l);s,zr,E=C[r['a'],r['b']]
        if r.get('coded'):nc+=1;assert zr>=6
        else:nb+=1;assert (s,zr)==(r['span'],r['zr'])
assert (nb,nc)==(14987,338)
print('production rows confirmed',len(rows),wrong,nb,nc)
for a,b in [(116,0),(0,82),(118,0),(2,0),(3,1),(0,1)]:print('witness',a,b,C[a,b])
# check class/sign invariance including ties in non-FD reps
for a,b in [(0,1),(0,3),(0,5),(1,0),(116,0),(0,82),(118,0),(3,1)]:
    for t in range(-5,6):
        A,B=mul((a,b),P[t]); assert word(A,B)[0] and len(word(A,B)[0])==C[a,b][0] if (a,b) in C else True
        assert len(word(-A,-B)[0])==len(word(A,B)[0])
# exact arithmetic over archived scalar output, not independent recertification of box inputs.
p=R/'evidence/executions/20261101/lineNgas/N21/logs/f_postC_v2.json';r=json.loads(p.read_text(),parse_float=F)
assert r['coded_pairs_G_le_15']==1350 and r['n_replay_rows']==1560
v=sum(v for k,v in r['dev_by_G'].items() if int(k)<=15)
assert v<F('2.2101666e-6')<F('2.2102e-6')
print('archived per-G box sum',float(v),'recorded',float(r['coded_sum_abs_dev_upper_G_le_15']))
assert F('2.2101666e-6')+F('2.712658e-6')+F('1.0842558e-7')+F('3.1e-13')<F('5.0313e-6')
assert F('7.0944e-6')<F('6.234e-4')/87 and F('7.0944e-6')>F('6.234e-4')/200
print('exact final rate arithmetic')

# Rigorous elementary scalar intervals: logs by atanh after dyadic scaling; exp Taylor and geometric tail.
def log_unit(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    s=2*sum((z**(2*j+1)/(2*j+1) for j in range(40)),F(0))
    err=2*z**81/(81*(1-z*z))
    return s,s+err
ln2=log_unit(F(2))
def log(x):
    assert x>0
    k=0
    while x>=2:x/=2;k+=1
    while x<1:x*=2;k-=1
    l,u=log_unit(x)
    return (l+k*ln2[0],u+k*ln2[1]) if k>=0 else (l+k*ln2[1],u+k*ln2[0])
def trim(lo,hi,D=10**45):
    return F(lo.numerator*D//lo.denominator,D),F(-(-hi.numerator*D//hi.denominator),D)
def exp(x):
    assert 0<=x<10
    t=F(1);s=t
    for n in range(1,90):t=t*x/n;s+=t
    err=t*x/90/(1-x/91)
    return s,s+err
# Euler gamma bound via elementary integral comparison: H_n-log n-1/n < gamma < H_n-log n
n=100000;D=10**45
z=sum(D//i for i in range(1,n+1));Hlo=F(z,D);Hhi=F(z+n,D)
lnnlo,lnnhi=trim(*log(F(n)))
gamlo,gamhi=trim(Hlo-lnnhi-F(1,n),Hhi-lnnlo)
elo,ehi=trim(exp(gamlo)[0],exp(gamhi)[1])
sq=isqrt(2*D*D)
lepslo,lepshi=trim(log(1+F(sq,D))[0],log(1+F(sq+1,D))[1])
R=F('.0006234')
lnRlo,lnRhi=trim(*log(1+R))
def test(p,delta,first=True):
    b0=lnRlo-delta;b1=lnRhi-delta
    xlo,xhi=trim(exp(p*b0)[0],exp(p*b1)[1])
    gl=(2*xlo-1)**2-1
    gu=(2*xhi-1)**2-1
    llo,lhi=trim(log((2*p+1)*lepslo)[0],log((2*p+1)*lepshi)[1])
    roblo=elo*llo+F('.6483')/lhi-1;robhi=ehi*lhi+F('.6483')/llo-1
    assert gl>robhi
    if first:
        # monotonic p≥p*: derivative gas increases and envelope derivative decreases bound
        assert 4*xlo*(2*xlo-1)*b0>2*ehi/(2*p+1)
    return float(gl-robhi)
for d,p in [('3.4962e-4',3305),('1.1691e-4',1726),('7.4115e-6',1402),('7.1864e-6',1402)]:
    print("exact scalar envelope",d,p,"margin lower",test(p,F(d)))

for a,b,s in [(116,0,13),(0,82,11),(118,0,13)]:
    N=abs(a*a-2*b*b)
    nlo,nhi=trim(*log(F(N,2)))
    dlo,dhi=s-nhi/lepslo,s-nlo/lepshi
    if a==116:assert F('2.99966264')<dlo<=dhi<F('2.99966266')
    if b==82:assert F('1.00033739')<dlo<=dhi<F('1.00033741')
    print('rigorous log interval defect',a,b,float(dlo),float(dhi))
for p0,p1 in [(3305,3307),(1726,1733),(1402,1409)]:
    def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    assert prime(p1) and not any(prime(n) for n in range(p0,p1))
