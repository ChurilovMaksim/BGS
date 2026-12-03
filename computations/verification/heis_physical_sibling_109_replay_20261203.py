"""Physical sign at both neighbors of 3^109; exact arithmetic and normalized original mask.
Uses the original 800-cell rational mask replay in the same directory.
"""
from fractions import Fraction as Q
from math import gcd,isqrt,prod,lcm,factorial
from collections import defaultdict
import runpy
from pathlib import Path
def ok(x,*m):
    if not x:raise ArithmeticError(m)
def up(q,d=10**36):
    q=Q(q);i=isqrt(q.numerator*d*d//q.denominator)
    return Q(i+(i*i*q.denominator!=d*d*q.numerator),d)
def fl(q):return q.numerator//q.denominator
def ce(q):return -fl(-q)
def pw(t,n):
    x,y,a,b=1,0,3,2
    while t:
        if t&1:x,y=(x*a+2*y*b)%n,(x*b+y*a)%n
        a,b=(a*a+2*b*b)%n,(2*a*b)%n;t//=2
    return (x,y)
rows={-2: [(47, {23: 1}), (383, {191: 1}), (1987, {2: 2, 7: 1, 71: 1}), (2868289, {2: 5, 3: 1, 14939: 1}), (127560413764493, {2: 1, 3: 2, 222823: 1, 31804121: 1}), (775145872363305984506519, {7: 1, 179: 1, 619: 1, 5431: 1, 2129797: 1, 43200991: 1})], 2: [(5, {2: 1, 3: 1}), (3673, {2: 2, 3: 2, 17: 1}), (209560811, {2: 2, 3: 1, 1951: 1, 8951: 1}), (79149559273, {2: 2, 3: 1, 7: 2, 47: 1, 1432001: 1}), (33301765653654577837015143923, {2: 2, 3: 1, 11113: 1, 249720789868131751379879: 1})]}
cert={2868289: (13, {2: 6, 3: 1, 14939: 1}), 127560413764493: (2, {2: 2, 41: 1, 777807401003: 1}), 777807401003: (2, {2: 1, 5023: 1, 77424587: 1}), 77424587: (2, {2: 1, 38712293: 1}), 38712293: (2, {2: 2, 9678073: 1}), 9678073: (5, {2: 3, 3: 1, 403253: 1}), 31804121: (3, {2: 3, 5: 1, 795103: 1}), 775145872363305984506519: (11, {2: 1, 7: 1, 179: 1, 619: 1, 5431: 1, 2129797: 1, 43200991: 1}), 2129797: (2, {2: 2, 3: 2, 67: 1, 883: 1}), 43200991: (3, {2: 1, 3: 2, 5: 1, 7: 1, 47: 1, 1459: 1}), 209560811: (2, {2: 1, 5: 1, 20956081: 1}), 20956081: (14, {2: 4, 3: 1, 5: 1, 87317: 1}), 79149559273: (5, {2: 3, 3: 1, 7: 2, 47: 1, 1432001: 1}), 1432001: (3, {2: 6, 5: 3, 179: 1}), 33301765653654577837015143923: (2, {2: 1, 47: 1, 157: 1, 647: 1, 3487670706528445404197: 1}), 3487670706528445404197: (2, {2: 2, 71: 1, 5323: 1, 1394009: 1, 1654988917: 1}), 1394009: (6, {2: 3, 7: 1, 11: 1, 31: 1, 73: 1}), 1654988917: (5, {2: 2, 3: 1, 7: 2, 2814607: 1}), 2814607: (5, {2: 1, 3: 2, 271: 1, 577: 1}), 249720789868131751379879: (7, {2: 1, 29: 1, 151: 1, 28759: 1, 991461782489599: 1}), 991461782489599: (6, {2: 1, 3: 3, 7: 1, 8837: 1, 296810543: 1}), 296810543: (5, {2: 1, 7: 2, 1109: 1, 2731: 1})}

seen=set()
def prime(p):
    if p in seen:return
    if p in cert:
        a,fs=cert[p];ok(p-1==prod(q**v for q,v in fs.items()) and pow(a,p-1,p)==1,p)
        for q in fs:
            prime(q);ok(gcd(pow(a,(p-1)//q,p)-1,p)==1,p,q)
    else:ok(2<=p<10**6 and all(p%q for q in range(2,isqrt(p)+1)),p)
    seen.add(p)
raw={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
labels=[]
for l in (-1,0,1):
    for k in range(-9,10):
        if not l:re=2000*(abs(k)==7)+100*raw.get(k,0)-400*(k==0);im=-5*(raw.get(k-1,0)-raw.get(k+1,0))
        else:re=-3*raw.get(k,0);im=-4*l*raw.get(k,0)
        if re or im: labels.append((l,k,up(Q(re*re+im*im,4000**2))))
ok(len(labels)==32)
m=runpy.run_path(str(Path(__file__).with_name('replay_ternary_post_heisenberg_interval_20261202.py')))
lo,WU,L=(m[k] for k in ('lo','WU','L'))
F=Q(593,500);dims={}
for dt,rs in rows.items():
    N=3**109+dt;ps=[p for p,fs in rs];ok(prod(ps)==N and len(set(ps))==len(ps))
    orders={}
    for p,fs in rs:
        prime(p); r=prod(q**v for q,v in fs.items())
        for q in fs:prime(q)
        ok(pw(r,p)==(1,0) and all(pw(r//q,p)!=(1,0) for q in fs),p,r)
        orders[p]=r
    R=lcm(*orders.values());M=Q(N,R)
    good=[p for p in ps if all((l*l-2*k*k)%p for l,k,a in labels)]
    ok(lcm(*(orders[p] for p in good))==R,'squarefree carrier does not supply order')
    C0=F*F
    if dt==2:
        ok(set(ps)-set(good)=={5} and orders[5]%4==2 and orders[3673]%4==0)
        normmass=defaultdict(list)
        for t in labels:normmass[t[0]*t[0]-2*t[1]*t[1]].append(t)
        for g,ls in normmass.items():
            ok(all((-l,-k,a) in ls for l,k,a in ls))
        C0=sum(sum(a for _,_,a in ls)**2*(Q(1,2) if g%5 else 1) for g,ls in normmass.items())
        ok(C0<Q(413,1000),float(C0))
    z2=Q(N**3,10**160);a=up(C0*z2/M);b=2*F*F*up(3**len(good))*z2/M
    eps=a*a+26*a*b+Q(11,2)*b*b;dims[dt]=N,R,M,eps
    print('EXACT ARITHMETIC',N,R,len(good),float(M),float(eps*M*M))
N,R,M,eps=dims[-2];low=Q(0)
for k in range(fl(M)+1,ce(2*M)):
    val=max(Q(0),1-k*k*eps/2)
    low+=val*val*lo[ce(L*k/M)]/WU
ok(low-1>Q(120574456,100000),'left');print('PASS left signed Q/W lower',float(low-1))
N,R,M,eps=dims[2];V=M*M*eps
ok(V<Q(4617,1000) and M>103708,'right angular cost')
h=[Q(v,1000) for v in (34920,-6110,-15118,-11131,-4551,201,2253,2364,1629,839)]
H=sum(map(abs,h));ok(H<80)
# For x=i/100 and nodes t=1+j/20, tx = n/2000. Certify the complex rotation array:
scale=10**22; y=Q(1,2000)
c=fl(scale*(1-y*y/2+y**4/24-y**6/720))
s=fl(scale*(y-y**3/6+y**5/120-y**7/5040))
ok(scale*y**8/factorial(8)<Q(1,10) and scale*y**9/factorial(9)<Q(1,10))
# component error <1.1/scale, vector <2/scale; forward update error <2/scale.
xx,yy=scale,0;sn=[0]
for n in range(48000):
    xx,yy=(xx*c-yy*s)//scale,(xx*s+yy*c)//scale;sn.append(yy)
# induction error <=6n/scale; all coordinates <=2scale at every step.
emin=Q(100)
for i in range(1601):
    x=Q(i,100)
    if i: val=x*x+sum(h[j]*20*(sn[(21+j)*i]-sn[(20+j)*i])/(scale*x) for j in range(10))
    else:val=sum(h)
    emin=min(emin,val)
ok(emin>Q(523,100),float(emin))
# max antiderivative-node error after division by x/20, times H:
err=2*Q(6*48000,scale)*2000*H
ok(err<Q(1,10**6))
# Continuous interpolation by second derivative, and discrete bin remap by distance <=2/M.
epsCost=Q(16**4,12)/(M*M)
minor=emin-err-(2+H*Q(9,4))/80000-Q(32)*H/M-epsCost
ok(minor>Q(522223,100000),'continuous-to-discrete dual',float(minor))
# Outside |x|<=16, 4 M² sin²(x/(2M))>=4 x²/pi² up to pi M.
ok(4*16**2/Q(22,7)**2-H>minor,'large angles')
# Pay amplitudes by Cauchy with exact lower original mask at the right edge of each bin.
cost=Q(0)
for j in range(10):
    t0,t1=1+Q(j,20),1+Q(j+1,20)
    n=ce(t1*M)-ce(t0*M);ok(n>0 and ce(t0*M)>M)
    i=ce(L*t1)
    cost+=h[j]*h[j]*WU/(n*lo[i])
right=(minor-V)**2/cost-1
ok(right>Q(26239390,10000000),'right lower',float(right))
print('PASS',len(seen),'primes, 1601 angle-grid lower bounds and ten original physical bands; right signed Q/W lower',float(right),'; angular dual',float(minor),'cost',float(cost))
