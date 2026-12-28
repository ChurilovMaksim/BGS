#!/usr/bin/env python3
"""Independent finite TRACE1035 two-kick cusp bottleneck check.
Approximate NumPy trial centers are seeds only. Explicit Gaussian-rational
Fourier polynomial and fixed-point outward interval decisions independently
verify rank root residual, cusp residual and pairwise image separation.
Analytic chart, derivative/contraction and mixed phase error claims retained.
"""
from fractions import Fraction as F
from math import factorial,isqrt
from functools import lru_cache
import json,argparse
S=10**26

def check(ok,msg):
    if not ok:raise ArithmeticError(msg)

def ceil(a,b):return -((-a)//b)
class I:
    __slots__=('l','u')
    def __init__(self,x=0,y=None,raw=False):
        if raw:self.l,self.u=x,y
        else:
            a=F(x);b=F(x if y is None else y);self.l=a.numerator*S//a.denominator;self.u=ceil(b.numerator*S,b.denominator)
        check(self.l<=self.u,'ordered interval')
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I(a.l+b.l,a.u+b.u,True)
    __radd__=__add__
    def __neg__(a):return I(-a.u,-a.l,True)
    def __sub__(a,b):return a+(-b if isinstance(b,I) else I(-b))
    def __mul__(a,b):
        if not isinstance(b,I):
            q=F(b);v=[a.l*q.numerator,a.u*q.numerator]
            return I(min(v)//q.denominator,ceil(max(v),q.denominator),True)
        p=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(p)//S,ceil(max(p),S),True)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,I):
            q=F(b);check(q>0,'strict positive rational divisor');return a*(1/q)
        check(b.l>0,'strict positive divisor interval')
        xs=[(S*x,y) for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(x//y for x,y in xs),max(ceil(x,y) for x,y in xs),True)
    def sqrt(a):
        check(a.l>=0,'nonnegative sqrt interval')
        l=isqrt(a.l*S);u=isqrt(a.u*S)
        return I(l,u+(u*u<a.u*S),True)
    def text(a):return [str(F(a.l,S)),str(F(a.u,S))]
    def inside(a,l,u):return F(a.l,S)>l and F(a.u,S)<u

def atan_inv(b,n):return sum(F((-1)**j,(2*j+1)*b**(2*j+1)) for j in range(n))
# Alternating exact rational bounds for Machin identity.
pi_lo=16*atan_inv(5,40)-4*atan_inv(239,21)
pi_hi=16*atan_inv(5,41)-4*atan_inv(239,20)
check(F(3)<pi_lo<pi_hi<F(4),'Machin bounds')
pi=I(pi_lo,pi_hi)

from collections import defaultdict

def addc(a,b):return a[0]+b[0],a[1]+b[1]
def mulc(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,b):return a[0]*b,a[1]*b
def cj(a):return a[0],-a[1]
def ipow(k):return [(1,0),(0,1),(-1,0),(0,-1)][k%4]
def add(poly,key,z):poly[key]=addc(poly.get(key,(F(0),F(0))),z)

# Frequencies in quarter-angle units. Independently expand cosine/sine coefficients.
V_COEFF={1:(F(1,10),F(1,100)),2:(0,F(1,200)),5:(0,F(1,400)),6:(-F(1,20),F(1,200)),7:(F(9,10),0),8:(-F(1,20),-F(1,200)),9:(0,-F(1,400))}
a={0:F(1,100),1:-F(1,200),-1:-F(1,200),6:-F(1,400),-6:-F(1,400),7:F(1,200),-7:F(1,200),8:-F(1,400),-8:-F(1,400)}

def poly(m):
    P={}
    for n,(co,si) in V_COEFF.items():
        z=(F(co,2),-F(si,2))
        for key in ((4*n,0),(0,4*n)):
            add(P,key,z);add(P,tuple(-x for x in key),cj(z))
    for h in (0,1):
        phase=mulc((-F(3,10),-F(2,5)),ipow(m*(1 if h==0 else 3)))
        u,v=(-3,1) if h==0 else (-1,3)
        for k,z in a.items():
            x,y=(4*k,0) if h==0 else (0,4*k)
            add(P,(x+u,y+v),scale(phase,z));add(P,(x-u,y-v),scale(cj(phase),z))
    check(all(P[-u,-v]==cj(z) for (u,v),z in P.items()),'Hermitian Fourier polynomial')
    return {k:v for k,v in P.items() if v!=(0,0)}

spec=((2,0),(0,2),(1,1),(3,0),(2,1),(1,2),(0,3),(1,0),(0,1))
def derivative_coeff(z,u,v,k,l):return scale(mulc(z,ipow(k+l)),F(u**k*v**l,4**(k+l)))

# Approximate seeds only. Exact decisions independently follow below.
def seed_points(m,P):
    import numpy as np  # seed generation only; exact replay can bypass NumPy
    keys=list(P);uv=np.array(keys,dtype=float)/4
    B=np.array([[complex(*derivative_coeff(P[key],*key,k,l)) for key in keys] for k,l in spec],dtype=complex)
    def vals(u,v):return np.real(B@np.exp(1j*(uv[:,0]*u+uv[:,1]*v)))
    def cubic_r(U,R,T,V):
        r=-np.sign(U)*np.sign(V)
        for i in range(8):r-=(U*r**3+3*R*r*r+3*T*r+V)/(3*U*r*r+6*R*r+3*T)
        return r
    center=[(2*i+1)*np.pi/14 for i in range(14)];pts=[]
    for i,p in enumerate(center):
        for j,q in enumerate(center):
            Di=308.7*(-1)**i;Dj=308.7*(-1)**j;u,v=p,q
            for _ in range(17):
                X,Y,C,*_=vals(u,v);u-=X/Di;v-=Y/Dj
            rank=(F(format(u,'.16f')),F(format(v,'.16f')))
            u,v=p,q
            for _ in range(17):
                X,Y,C,U,R,T,V,*_=vals(u,v);r=cubic_r(U,R,T,V);u-=(X+C/r)/Di;v-=(Y+C*r)/Dj
            X,Y,C,U,R,T,V,*_=vals(u,v);r=cubic_r(U,R,T,V)
            cusp=(F(format(u,'.16f')),F(format(v,'.16f')),F(format(r,'.16f')))
            pts.append((m,i,j,rank,cusp))
    return pts

pi_center=(pi_lo+pi_hi)/2
@lru_cache(maxsize=20000)
def trig(x):
    y=x/(2*pi_center)+F(1,2);q=y.numerator//y.denominator
    z=I(x)-pi*(2*q);check(max(abs(z.l),abs(z.u))<4*S,'range reduction below 4')
    zz=z*z;s=I(0);c=I(0);ps=z;pc=I(1)
    for j in range(28):
        s+=ps*F((-1)**j,factorial(2*j+1));c+=pc*F((-1)**j,factorial(2*j))
        ps=ps*zz;pc=pc*zz
    rs=I(F(4**56,factorial(56))).u;rc=I(F(4**55,factorial(55))).u
    return c+I(-rc,rc,True),s+I(-rs,rs,True)

def exact_table(P):
    # Half of the symmetric Fourier support; real-valued function contributions doubled.
    return [(u,v,[scale(derivative_coeff(z,u,v,k,l),2) for k,l in spec]) for (u,v),z in P.items() if u>0 or (u==0 and v>0)]
def exact_vals(u,v,table):
    out=[I(0) for _ in spec]
    for a,b,cs in table:
        c,s=trig((a*u+b*v)/4)
        for i,(x,y) in enumerate(cs):
            if x:out[i]+=c*x
            if y:out[i]-=s*y
    return out

def sup(a):return F(max(abs(a.l),abs(a.u)),S)
def infabs(a):return F(0) if a.l<=0<=a.u else F(min(abs(a.l),abs(a.u)),S)
def sign(a):return 1 if a.l>0 else -1 if a.u<0 else 0
def divides_signed(a,b):return (-a)/(-b) if b.u<0 else a/b

def polynomial(U,R,T,V,r):return ((U*r+R*3)*r+T*3)*r+V

def gap(a,b):return max(F(0),F(a.l-b.u,S),F(b.l-a.u,S))

ap=argparse.ArgumentParser();ap.add_argument('--negative-control',action='store_true');ap.add_argument('--output-seeds',type=str);ap.add_argument('--input-seeds',type=str);args=ap.parse_args();import pathlib
seed_input=None
if args.input_seeds:
    raw=json.loads(pathlib.Path(args.input_seeds).read_text())['seeds'];seed_input=[(*x['label'],tuple(map(F,x['rank'])),tuple(map(F,x['cusp']))) for x in raw]
    check(len(seed_input)==784 and {tuple(x[:3]) for x in seed_input}=={(m,i,j) for m in range(4) for i in range(14) for j in range(14)},'exact seed coverage')
rank_worst=F(0);rank_C=None;cusp_worst=F(0);images=[];seeds=[];roots=[]
for m in range(4):
    P=poly(m);table=exact_table(P);pts=seed_points(m,P) if seed_input is None else [x for x in seed_input if x[0]==m];check(len(pts)==196,'all sheet seeds')
    for m,i,j,rank,cusp in pts:
        u,v=rank;X,Y,C,*_=exact_vals(u,v,table);err=max(sup(X),sup(Y));low=infabs(C)
        check(err<F(1,10**9) and low>F(77,10**8),('rank residual and C',m,i,j,str(err),str(low)))
        rankerr=err;rank_worst=max(rank_worst,err);rank_C=low if rank_C is None else min(rank_C,low)
        u,v,r=cusp;X,Y,C,U,R,T,V,B,E=exact_vals(u,v,table);delta=F(1,10**9);rl,rh=r-delta,r+delta;rr=I(rl,rh)
        check((rr.l>0 or rr.u<0) and infabs(rr)>F(4,5) and sup(rr)<F(13,10),'ratio bracket in stated sign range')
        check(sign(polynomial(U,R,T,V,I(rl)))==-sign(U) and sign(polynomial(U,R,T,V,I(rh)))==sign(U),('root ratio endpoint signs',m,i,j,str(r)))
        err=max(sup(X+divides_signed(C,rr)),sup(Y+C*rr))
        check(err<F(1,10**8),('cusp residual',m,i,j,str(err)));cusp_worst=max(cusp_worst,err)
        # Check actual trial centers within the analytic .03/.035 contraction boxes.
        pi_center_u=pi*F(2*i+1,14);pi_center_v=pi*F(2*j+1,14)
        check(sup(I(rank[0])-pi_center_u)<F(3,100) and sup(I(rank[1])-pi_center_v)<F(3,100),'rank seed in contraction box')
        check(sup(I(u)-pi_center_u)<F(35,1000) and sup(I(v)-pi_center_v)<F(35,1000),'cusp seed in contraction box')
        images.append((B+I(-F(1,10**8),F(1,10**8)),E+I(-F(1,10**8),F(1,10**8)),(m,i,j)))
        seeds.append({'label':[m,i,j],'rank':[str(x) for x in rank],'cusp':[str(x) for x in cusp],'rank_residual':str(rankerr),'rank_C_abs_lower':str(low),'cusp_residual':str(err)})
        roots.append({'label':[m,i,j],'ratio_bound':rr.text(),'image_u':images[-1][0].text(),'image_v':images[-1][1].text()})
    print('sheet',m,'PASS',len(images),file=__import__('sys').stderr,flush=True)
check(len(images)==784,'complete 784 sheet/cusp image count');best=None;witness=None
for i,(a,b,k) in enumerate(images):
    for c,d,l in images[:i]:
        g=max(gap(a,c),gap(b,d))
        if best is None or g<best:best=g;witness=(k,l)
check(best>F(13 if args.negative_control else 10,100000),('pairwise separation',str(best),witness))
if args.output_seeds:
    from pathlib import Path
    Path(args.output_seeds).write_text(json.dumps({'seeds':seeds,'certified_images':roots},indent=2)+'\n')
print(json.dumps({'status':'PASS','scale':S,'rank_roots':len(images),'cusp_roots':len(images),'rank_residual_max':str(rank_worst),'rank_C_min':str(rank_C),'cusp_residual_max':str(cusp_worst),'image_gap_lower':str(best),'closest_labels':witness,'finite_pairwise_comparisons':len(images)*(len(images)-1)//2,'scope':'independent exact outward finite rank/nonfold/image numerical checks; analytic global contractions and phase error retained; no nuclear/asymptotic claim'},indent=2))
