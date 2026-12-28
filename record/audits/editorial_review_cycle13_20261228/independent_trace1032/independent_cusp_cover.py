#!/usr/bin/env python3
"""Independent fixed-point interval mixed cusp certificate, TRACE1032.
Exact rational chart coordinates, interval automatic differentiation in theta,c,
independent exhaustive box cover seeded by archived Newton rectangle metadata.
Analytic normalization and E-perturbation bound retained as proof inputs.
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

import ast,hashlib,pathlib,time,sys,collections

def sq(a):
    lo=0 if a.l<=0<=a.u else min(a.l*a.l,a.u*a.u);hi=max(a.l*a.l,a.u*a.u)
    return I(lo//S,ceil(hi,S),True)
def infabs(a):return F(0) if a.l<=0<=a.u else F(min(abs(a.l),abs(a.u)),S)
def supabs(a):return F(max(abs(a.l),abs(a.u)),S)
def exactmid(a):return F(a.l+a.u,2*S)
def pad(a):return a+I(-F(1,10**18),F(1,10**18))
def isum(xs):return sum(xs,I(0))
def join(x,y):return I(min(x.l,y.l),max(x.u,y.u),True)

# Rational chart: cos=(1-t²)/(1+t²), sin=2t/(1+t²), common negative for chart pi.
# No trigonometric library. Horner complex multiplication using interval bounds.
Vcoeff={1:(10,1),2:(0,F(1,2)),5:(0,F(1,4)),6:(-5,F(1,2)),7:(90,0),8:(-5,-F(1,2)),9:(0,-F(1,4))}
vc={4:(0,1),3:(0,-1)}

@lru_cache(maxsize=100000)
def trig_derivs(chart,a,b):
    # Direct rational interval enclosure (not author's midpoint angular Taylor method).
    t=I(a,b);den=I(1)+sq(t);co=(I(1)-sq(t))/den;si=2*t/den
    if chart:co,si=-co,-si
    # True sine/cosine individually in [-1,1]; intersect to prevent interval growth.
    def clamp(x):return I(max(-S,x.l),min(S,x.u),True)
    co,si=clamp(co),clamp(si);C=[I(1),co];T=[I(0),si]
    for n in range(2,10):
        x,y=C[-1],T[-1];C.append(clamp(x*co-y*si));T.append(clamp(x*si+y*co))
    def diff(coeff,k):
        out=I(0)
        for n,(x,y) in coeff.items():
            for _ in range(k):x,y=y,-x
            out+=(C[n]*x+T[n]*y)*n**k
        return out
    return tuple(diff(vc,k) for k in range(5)),tuple(diff(Vcoeff,k) for k in range(1,5))

# Generic second-derivative product rule (unscaled actual derivatives), not hardcoded j/Jxx formulas.
class J:
    __slots__=('v','a','b','aa','ab','bb')
    def __init__(self,v,a=0,b=0,aa=0,ab=0,bb=0):
        self.v,self.a,self.b,self.aa,self.ab,self.bb=[z if isinstance(z,I) else I(z) for z in (v,a,b,aa,ab,bb)]
    def __add__(x,y):
        if not isinstance(y,J):y=J(y)
        return J(*(getattr(x,k)+getattr(y,k) for k in J.__slots__))
    __radd__=__add__
    def __neg__(x):return J(*(-getattr(x,k) for k in J.__slots__))
    def __sub__(x,y):return x+(-y if isinstance(y,J) else J(-y))
    def __mul__(x,y):
        if not isinstance(y,J):y=J(y)
        return J(x.v*y.v,x.a*y.v+x.v*y.a,x.b*y.v+x.v*y.b,
                 x.aa*y.v+2*x.a*y.a+x.v*y.aa,
                 x.ab*y.v+x.a*y.b+x.b*y.a+x.v*y.ab,
                 x.bb*y.v+2*x.b*y.b+x.v*y.bb)
    __rmul__=__mul__

def values(chart,x0,x1,y0,y1):
    vs,Vs=trig_derivs(chart,x0,x1);c=J(I(y0,y1),b=1)
    v=J(vs[0],a=vs[1],aa=vs[2]);v1=J(vs[1],a=vs[2],aa=vs[3]);v2=J(vs[2],a=vs[3],aa=vs[4]);w2=J(Vs[1],a=Vs[2],aa=Vs[3]);m=J(1)-c*c
    H=w2+2*(v1*v1+v*v2)*c
    j=-c*H-4*v1*v1*m
    kx=-v*c;ky=-2*v1*m
    K=kx.v*j.a+ky.v*j.b
    Ka=kx.a*j.a+kx.v*j.aa+ky.a*j.b+ky.v*j.ab
    Kb=kx.b*j.a+kx.v*j.ab+ky.b*j.b+ky.v*j.bb
    L=2*v.v*v1.v*j.a-H.v*j.b
    KK=kx.v*Ka+ky.v*Kb
    dtheta=I(2)/(I(1)+sq(I(x0,x1)))
    return j.v,K,L,m.v,KK,j.a,j.b,((j.a*dtheta,j.b),(Ka*dtheta,Kb)),vs,Vs


def qualifies(q,eps):
    j,K,L,m,KK,ja,jb,*_=q
    return infabs(j)>eps or infabs(K)>eps or (F(m.l,S)>eps and infabs(L)>eps) or (infabs(KK)>eps and (infabs(ja)>eps or (F(m.l,S)>eps and infabs(jb)>eps)))
def excludes(q,eps):
    j,K,L,m,*_=q
    return infabs(j)>eps or infabs(K)>eps or (F(m.l,S)>eps and infabs(L)>eps)
def contains(big,small):return all((big[i]<=small[i] if i%2==0 else big[i]>=small[i]) for i in range(4))

def boxes_from_log(path):
    raw=path.read_bytes();expected='0a0c0f08a2615892278477a83143919c4f8d4b38d8e4973e8ff2ee841d1db505';check(hashlib.sha256(raw).hexdigest()==expected,'exact archived seed metadata hash')
    result={0:[],1:[]};chart=None
    for line in raw.decode().splitlines():
        if line.startswith('groups '):chart=int(line.split()[1]);continue
        if line.startswith('(') and chart is not None:
            # The second parenthesized tuple contains exact fractions (not diagnostic floats).
            a=line.index(') (');z=ast.literal_eval(line[a+2:]);g=tuple(F(x) for x in z)
            x0,x1,y0,y1=g;xm=(x0+x1)/2;ym=(y0+y1)/2;xr=max(4*(x1-x0),F(1,2**23));yr=max(4*(y1-y0),F(1,2**21))
            result[chart].append((xm-xr,xm+xr,ym-yr,ym+yr))
    check([len(result[i]) for i in (0,1)]==[8,6],'14 exact seed rectangles')
    return result

def local(chart,box):
    x0,x1,y0,y1=box;xm=(x0+x1)/2;ym=(y0+y1)/2;radius=((x1-x0)/2,(y1-y0)/2)
    check(F(-1)<x0<x1<1 and F(-1,3)<y0<y1<F(1,3) and infabs(I(y0,y1))>F(1,100),'strict interior and off-zero c')
    center=values(chart,xm,xm,ym,ym);region=values(chart,*box)
    B=[[exactmid(t) for t in row] for row in center[7]];a,b=B[0];c,d=B[1];det=a*d-b*c;check(det!=0,'exact rational preconditioner invertible');U=((d/det,-b/det),(-c/det,a/det))
    # Actual F error retained from source, <= 10^-18 in normalized equations and their Jacobian.
    contract=F(0);shift=F(0)
    for i in range(2):
        row=F(0)
        for j in range(2):
            E=I(int(i==j))-isum(pad(region[7][k][j])*U[i][k] for k in range(2))
            row+=supabs(E)*radius[j]/radius[i]
        contract=max(contract,row)
        shift=max(shift,supabs(isum(pad(center[k])*U[i][k] for k in range(2)))/radius[i])
    check(contract<F(1,4) and shift<F(1,2),('Newton contraction',chart,box,float(contract),float(shift)))
    vs,Vs=region[8],region[9];Y=I(y0,y1);m=I(1)-sq(Y)
    Ftheta=pad(Vs[0]+2*vs[0]*vs[1]*Y);Fphi=sq(vs[0])*m.sqrt();pos=pad(Fphi);neg=pad(-Fphi)
    check(pos.l>0 and F(pos.l,S)>F(25,1000),'offrail gradient lower')
    return {'chart':chart,'box':list(map(str,box)),'contraction_upper':str(contract),'center_shift_upper':str(shift),'images':[[Ftheta.text(),pos.text()],[Ftheta.text(),neg.text()]]},[(Ftheta,pos),(Ftheta,neg)]

def gap(a,b):return max(F(0),F(a.l-b.u,S),F(b.l-a.u,S))

def global_cover(chart,rectangles,max_nodes):
    st=[(F(-1),F(1),F(-1),F(1),0)];counts=collections.Counter();deep=0;nodes=0;start=time.monotonic()
    while st:
        x0,x1,y0,y1,d=st.pop();q=values(chart,x0,x1,y0,y1);nodes+=1;deep=max(deep,d);b=(x0,x1,y0,y1)
        if qualifies(q,F(1,10**8)):
            if excludes(q,F(1,10**18)):
                counts['excluded_joint_zero']+=1;continue
            if any(contains(r,b) for r in rectangles):
                counts['inside_Newton_rectangle']+=1;continue
        check(nodes<max_nodes and d<70,('global cover budget unresolved',chart,nodes,d,list(map(str,b))))
        if (x1-x0)*8>=y1-y0:
            t=(x0+x1)/2;st.extend(((x0,t,y0,y1,d+1),(t,x1,y0,y1,d+1)))
        else:
            t=(y0+y1)/2;st.extend(((x0,x1,y0,t,d+1),(x0,x1,t,y1,d+1)))
        if nodes%5000==0:print('progress',chart,nodes,dict(counts),len(st),round(time.monotonic()-start,2),file=sys.stderr,flush=True)
    return {'chart':chart,'nodes':nodes,'max_depth':deep,'leaves':dict(counts)}

ap=argparse.ArgumentParser();ap.add_argument('--archive-log',type=pathlib.Path,required=True);ap.add_argument('--local-only',action='store_true');ap.add_argument('--negative-control',action='store_true');ap.add_argument('--max-nodes',type=int,default=200000);args=ap.parse_args();rects=boxes_from_log(args.archive_log)
allrows=[];images=[]
for chart in (0,1):
    for box in rects[chart]:
        row,pair=local(chart,box);allrows.append(row);images.extend(pair)
check(len(images)==28,'28 lifted cusp image rectangles')
sep=min(max(gap(a[0],b[0]),gap(a[1],b[1])) for i,a in enumerate(images) for b in images[:i]);check(sep>F(51 if args.negative_control else 50,1000),('strict separation',str(sep)))
print('LOCAL_PASS',float(sep),'worst contract',max(float(F(x['contraction_upper'])) for x in allrows),file=sys.stderr,flush=True)
globalrows=[]
if not args.local_only:
    for chart in (0,1):globalrows.append(global_cover(chart,rects[chart],args.max_nodes))
print(json.dumps({'status':'PASS','scope':'local Newton/gradient bounds only' if args.local_only else 'independent full chart cover and local Newton/image bounds; retained analytic E perturbation hypotheses','scale':S,'seed_boxes':14,'local':allrows,'image_gap_lower':str(sep),'global':globalrows},indent=2))
