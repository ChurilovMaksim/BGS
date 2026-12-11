#!/usr/bin/env python3
"""Exact first derivative of the unwrapped principal channel by integer forced paths.
Uses native trigonometric Fourier coefficients and cyclotomic rational arithmetic only."""
from fractions import Fraction as F
from math import lcm
from collections import defaultdict
from itertools import product
import json
from replay_dirichlet_bare_seams import seq,ck

def coeff():
    z=defaultdict(lambda:[F(0),F(0)]);r={0:F(1),1:F(1,2),-1:F(1,2),7:-F(1,2),-7:-F(1,2)}
    for i in [6,8,-6,-8]:r[i]=-F(1,4)
    z[7,0][0]+=F(1,2);z[-7,0][0]+=F(1,2);z[0,0][0]-=F(1,10)
    for k,v in r.items():
        z[k,0][0]+=v/10
        for h in [-1,1]:z[k+h,0][1]+=-h*v/200
        w=(-1 if k%2 else 1)*v/1000;z[k,1][0]+=-3*w;z[k,1][1]+=-4*w;z[-k,-1][0]+=-3*w;z[-k,-1][1]+=4*w
    return {k:v for k,v in z.items() if any(v)}
def red(poly,Q):
    mod={12:[1,0,-1,0,1],20:[1,0,-1,0,1,0,-1,0,1]}[Q];p=list(poly);h=len(mod)-1
    for i in reversed(range(h,Q)):
        t=p[i]
        for j,g in enumerate(mod):p[i-h+j]-=t*g
    return tuple(p[:h])
def derivative(N,l,end,which=None):
    xl,yl,x0,y0=end;A=x0-y0;B=xl-yl;u=seq(l);Q=lcm(4,2*N);ww=coeff();p=[F(0)]*Q;res=0;iv8=pow(8,-1,N)
    for ed in (range(1,l+1) if which is None else [which]):
        for sig in [1,-1]:
            for (k,v),(ar,ai) in ww.items():
                H=[0]*(l+1)
                if ed<l:H[ed]+=sig*(4*k-3*v)
                if ed>1:H[ed-1]+=sig*v
                z=u[l-1]*A+B+sum(u[l-i]*H[i] for i in range(1,l))
                if z%u[l]:continue
                ds=[A,z//u[l]]
                while len(ds)<=l:
                    j=len(ds)-1;ds.append(6*ds[-1]-ds[-2]-H[j])
                ck(ds[-1]==B,'raw integer forced lift endpoint');res+=1;neg=[y0]+[0]*(l-1)+[yl];pos=[a+b for a,b in zip(neg,ds)]
                def ph(x,s):
                    result=0
                    for j in range(1,l+1):
                        b=x[j]+(v if j==ed and s==sig else 0);a=x[j-1];result-=2*iv8*(3*b*b-2*a*b+3*a*a)
                        if j==ed and s==sig:result+=2*k*x[j]+k*v
                    return result
                ex=(ph(pos,1)-ph(neg,-1))*(Q//(2*N))
                # i*coef in +, -i*conj(coef) in -, so the real part is always -ai.
                p[ex%Q]-=ai;p[(ex+Q//4)%Q]+=sig*ar
    return red(p,Q),res
def target(t):
    p=[F(0)]*12;p[1]=p[-1]=F(t);return red(p,12)
def s(v):return [str(x) for x in v]
if __name__=='__main__':
    e=(1,2,1,2);rows=[];short={3:F(-903,1000),4:F(-9,20)}
    nchecked=0
    for l in range(2,30):
        v,rr=derivative(3,l,e)
        if l in short:ck(v==target(short[l]),'exact native response at sharp bare cutoff')
        split=[derivative(3,l,e,j)[0] for j in range(1,l+1)]
        ck(tuple(map(sum,zip(*split)))==v,'arbitrary edge derivative adds to homogeneous response')
        rows.append(dict(ell=l,value_cyclotomic=s(v),resonant_insertions=rr,nonzero_edge_derivatives=sum(any(t) for t in split)));nchecked+=len(split)
    cf,n=derivative(5,3,(0,4,0,4));ck(any(cf),'independent second nonzero dimension')
    print(json.dumps(dict(scope='exact physical first Taylor derivative of the principal random-unitary channel; small finite obstruction, not a long-clock fixed-pin lower bound',field='N=3: Q[z]/(z^4-z^2+1), z=e(1/12); sqrt(3)=z+z^-1',
        signed_exact={'N3_l3':'-903 sqrt(3)/1000','N3_l4':'-9 sqrt(3)/20'},separate_site_derivatives=nchecked,rows=rows,N5_l3=dict(field='z=e(1/20), Phi20',value_cyclotomic=s(cf),resonant_insertions=n)),indent=2))
