"""Outward intervals for uniform protected-class conditional unit cotangent means."""
from collections import defaultdict
import mpmath as mp
from native_7power_twirl_curvature import G, splitclass
iv=mp.iv
iv.dps=35
def req(b):
    if not b:
        raise ArithmeticError
def rq(q):
    return iv.mpf(q.numerator)/q.denominator
def sq(c):
    return rq(c[0]**2+c[1]**2)
# All entries needed by the count profiles are determined modulo 343.
m=7**4
d=next(r for r in range(3,m,7) if r*r%m==2)
u=(3+2*d)%m
w=(pow(u,3,m)-1)//7
p=0
for j in range(1,11):
    t,k=0,j
    while k%7==0:t+=1;k//=7
    if j-1-t<3:
        p+=(-1)**(j-1)*7**(j-1-t)*pow(w,j,343)*pow(k,-1,343)
req(p%343==100)
groups={}
for (a,b),c in G.items():
    label=splitclass(a,b); v=label[0]
    mod=49*v
    A=(a+d*b)%mod; B=((d*b-a)*pow(2*d,-1,mod))%mod
    if label not in groups: groups[label]=(A,B,[])
    groups[label][2].append(c)
SQUARES=(1,2,4)
for c0 in (25,32,39,46):
    for C in (False,True):
        D0=iv.mpf(0); radius=iv.mpf(0)
        for key,(a,b,cs) in groups.items():
            v=key[0]; M=49*v
            ss=sum(map(sq,cs))
            ww=sum((iv.sqrt(sq(c)*sq(d)) for i,c in enumerate(cs) for j,d in enumerate(cs) if i!=j),iv.mpf(0))
            for r in range(1,M):
                if r%49==0:continue
                ds=r*pow(p,-1,343)%343
                if ds%v:continue
                k=sum(1 for x in range(49) if x%7 and (x+a)%7
                      and ((x+a)%7 in SQUARES)==C
                      and ((b//v)*x*(x+a)-(ds//v)*(x+a)-c0*(a//v))%49==0)
                if not k:continue
                phase=iv.pi*r/M
                sn=iv.sin(phase)
                req(sn>0)
                D0+=ss*k*iv.cos(phase)/sn/21
                # Uniform bound, even allowing the l0=0 term for off-diagonal lags.
                radius+=ww*k*(1/sn+1)/21
        by_depth=[]
        for t in (1,2):
            diag=iv.mpf(0); rad=iv.mpf(0)
            for key,(a,b,cs) in groups.items():
                if key[0]!=1 or (a%7 in SQUARES)!=C:continue
                ss=sum(map(sq,cs))
                ww=sum((iv.sqrt(sq(c)*sq(d)) for i,c in enumerate(cs) for j,d in enumerate(cs) if i!=j),iv.mpf(0))
                for r in range(1,49):
                    ds=r*pow(p,-1,343)%49
                    if t==1:
                        if (c0+ds)%7: continue
                        k=sum(1 for y in range(49) if y%7 and
                              (b*7*y*(7*y+a)-ds*(7*y+a)-c0*a)%49==0)
                        denom=147
                    else:
                        if (c0+ds)%49:continue
                        k=1; denom=21
                    if not k:continue
                    phase=iv.pi*r/49
                    sn=iv.sin(phase)
                    req(sn>0)
                    diag+=ss*k*iv.cos(phase)/sn/denom
                    rad+=ww*k*(1/sn+1)/denom
            by_depth.append((diag,rad))
        total=D0+by_depth[0][0]+by_depth[1][0]
        error=radius+by_depth[0][1]+by_depth[1][1]
        print(c0,C,D0.mid,by_depth[0][0].mid,by_depth[1][0].mid,total,error)
        lo,hi={25:(-35,-34),32:(604,605),39:(-39,-37),46:(-181,-178)}[c0]
        req(total-error>iv.mpf(lo)/1000 and total+error<iv.mpf(hi)/1000)
print('all protected source colors have uniformly certified full finite-alphabet signs, before o(1) tails')
