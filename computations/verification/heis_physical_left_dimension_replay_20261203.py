"""Left adjacent sign: pure integers/rationals; pass public 800-cell ternary replay path."""
from fractions import Fraction as Q
from math import gcd,isqrt,prod
import runpy
from pathlib import Path
def ok(x,*m):
    if not x: raise ArithmeticError(m)
def up(q,d=10**36):
    q=Q(q);i=isqrt(q.numerator*d*d//q.denominator)
    return Q(i,d) if i*i*q.denominator==d*d*q.numerator else Q(i+1,d)
N=3**108-2;p0=601;p1=52631;p2=106900421090874596152461517302068995360899089
P=[p0,p1,p2];R=111042812408145986753369401097524168931133927660
B=6681276318179662259528844831379312210056193
chain={p2:[B],B:[148391529049,25742252321],25742252321:[641,503],148391529049:[42061091]}
seen=set()
def prime(p):
    if p in seen:return
    if p in chain:
        f=prod(chain[p]);ok((p-1)%f==0 and f*f>p and pow(2,p-1,p)==1,p)
        for q in chain[p]:
            prime(q);ok(gcd(pow(2,(p-1)//q,p)-1,p)==1,'certificate',p,q)
    else:ok(2<=p<10**8 and all(p%k for k in range(2,isqrt(p)+1)),p)
    seen.add(p)
rfs={2:2,3:1,5:1,277:1,B:1}
for p in (*P,*rfs):prime(p)
ok(prod(P)==N and prod(p**e for p,e in rfs.items())==R)
def pw(t):
    x,y,a,b=1,0,3,2
    while t:
        if t&1:x,y=(x*a+2*y*b)%N,(x*b+y*a)%N
        a,b=(a*a+2*b*b)%N,(2*a*b)%N;t//=2
    return (x,y)
ok(pw(R)==(1,0) and all(pw(R//q)!=(1,0) for q in rfs),'order')
raw={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
labels=[]
for p_ in (-1,0,1):
    for q_ in range(-9,10):
        if p_==0:re=2000*(abs(q_)==7)+100*raw.get(q_,0)-400*(q_==0);im=-5*(raw.get(q_-1,0)-raw.get(q_+1,0))
        else: re=-3*raw.get(q_,0);im=-4*p_*raw.get(q_,0)
        if re or im:labels.append((p_,q_))
ok(len(labels)==32)
for l,k in labels:
    ok(gcd(N,l*l-2*k*k)==1)
    for L,K in labels:
        D=gcd(l*K-k*L,l*L-2*k*K);ok(1<=D<=163 and gcd(D,N)==1,(l,k,L,K,D))
z2=Q(N**3,10**160);F=Q(593,500);K=prod(Q(p+1,p) for p in P)
a=F*up(z2*Q(R,N)); b=F*F*z2*up(Q(14,3)*8*K*Q(R,N)*8)
eps=a*a+26*a*b+Q(11,2)*b*b
ok(eps<Q(3675,10**13),'eps',float(eps))
w=runpy.run_path(str(Path(__file__).with_name('replay_ternary_post_heisenberg_interval_20261202.py')));L=w['L']
first=N//R+1;last=(2*N-1)//R; ok((first,last)==(30452,60902))
# Sum before dividing by common denominators to keep the 30451 evaluations small.
h=2*eps.denominator; E=eps.numerator
integer=0
for k in range(first,last+1):
    i=(L*k*R+N-1)//N; amp=h-k*k*E;ok(amp>0)
    integer+=amp*amp*w['lo'][i]
low=Q(integer,h*h)/w['WU']-1
ok(low>18488,'physical lower',float(low))
print('PASS',len(seen),'prime certificates;',len(labels)**2,'unit-content pairs;',last-first+1,'physical returns; Q/W lower',float(low))
