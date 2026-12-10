#!/usr/bin/env python3
"""Independent reference for the joint leading covariance. Expand the two
physical *finite* arms, multiply full Fourier polynomials, then sum native
Fourier coincidences explicitly at positive/negative lags. This test never
uses a dual-orbit representative or the separation-d closed formula."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import hashlib,json
import replay_edge_sine_variance as sine
import replay_edge_entire_covariance as orbit

coeff, atan_bounds, need, fixed = sine.coeff, sine.atan_bounds, sine.need, orbit.fixed

def T(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def Ti(v):return (3*v[0]-2*v[1],-4*v[0]+3*v[1])
def add_to(s,k,w):
    if k not in s:s[k]=list(w)
    else:
        z=s[k]
        for j in range(len(w)):z[j]+=w[j]
def qmul(x,y,z,w):return (x*z+2*y*w,x*w+y*z)
def cprod(x,y,z,w,a,b,c,d):
    return (x*a+2*y*b-z*c-2*w*d,x*b+y*a-z*d-w*c,x*c+2*y*d+z*a+2*w*b,x*d+y*c+z*b+w*a)
def cdot(p,q):
    x,y,z,w=p;a,b,c,d=q
    return (x*a+2*y*b+z*c+2*w*d,x*b+y*a+z*d+w*c)

def exact_finite(R):
    nm={(k,l):coeff(k,l) for k in range(-9,10) for l in (-1,0,1) if coeff(k,l)!=(0,0)}
    rou={0:(1,0)}
    for j in range(1,R+1):rou[j]=qmul(*rou[j-1],3,-2)
    B={}
    for (k,l),(u,v) in nm.items():
        p=(k,l)
        for j in range(R):
            a,b=qmul(2*k,-l,*rou[j]);add_to(B,p,(-v*a,-v*b,u*a,u*b));p=T(p)
        p=Ti((k,l))
        for j in range(1,R+1):
            a,b=qmul(-2*k,-l,*rou[j]);add_to(B,p,(-v*a,-v*b,u*a,u*b));p=Ti(p)
    B={m:z for m,z in B.items() if any(z)}
    # B/pi has denominator 8000, C=-B²/2 with zero mode dropped.
    A={}
    mm=list(B.items())
    for i,((k,l),w) in enumerate(mm):
        for j in range(i,len(mm)):
            (p,s),z=mm[j]
            n=(k+p,l+s)
            if n!=(0,0):
                fg=cprod(*w,*z);m=-1 if i==j else -2
                add_to(A,n,tuple(m*q for q in fg))
    A={m:z for m,z in A.items() if any(z)}
    maxM=max(max(abs(x),abs(y)) for x,y in set(A)|set(B))
    J=0
    while 5**J<=9*maxM**2:J+=1
    # |sqrt(2)k +/- l| <3M, and their product is a nonzero integer.
    # Therefore no match between nonzero supports of radius M at j>=J.
    v11=[0,0];v12=[0,0];v22=[0,0]
    ops=0
    for target,source,v,symmetric in [(A,A,v11,True),(B,B,v22,True),(A,B,v12,False)]:
        for n,w in source.items():
            npos=n;nneg=n
            for j in range(J):
                if z:=target.get(npos):
                    a,b=cdot(w,z);mult=2 if symmetric and j>0 else 1
                    v[0]+=mult*a;v[1]+=mult*b;ops+=1
                if not symmetric and j and (z:=target.get(nneg)):
                    a,b=cdot(w,z);v[0]+=a;v[1]+=b;ops+=1
                npos=T(npos)
                if not symmetric:nneg=Ti(nneg)
    denom=2*8000*8000
    rat=lambda v,d:tuple(Q(x,d) for x in v)
    return dict(R=R,phase_labels=len(B),square_labels=len(A),native_lag_bound=J,
                matching_terms=ops,raw=(rat(v11,denom**2),rat(v12,denom*8000),rat(v22,8000**2)))

def main():
    D=10**140;s=isqrt(2*D*D);lo,hi=Q(s,D),Q(s+1,D)
    a,b=atan_bounds(Q(1,5),75);d,e=atan_bounds(Q(1,239),25)
    p0,p1=16*a-4*e,16*b-4*d
    def val(v,pw):
        x,y=v;z=[(x+y*t)*p**pw for t in (lo,hi) for p in (p0,p1)]
        return min(z),max(z)
    rows=[]
    # These coarse rational brackets lie inside the estimates from the
    # separately evaluated separation-d orbit method.
    refs=[(Q(59250734616876,10**10),Q(59250734616877,10**10)),
          (Q(-198491925168,10**13),Q(-198491925167,10**13)),
          (Q(19718155702290,10**11),Q(19718155702291,10**11))]
    for R in (6,11):
        ans=exact_finite(R);raw=ans.pop('raw')
        values=[val(v,pw) for v,pw in zip(raw,(4,3,2))]
        r=Q(5,29)
        err=[810000*p1**4*r**R,40500*p1**3*r**R,1800*p1*p1*r**R]
        for (u,w),E,(x,y) in zip(values,err,refs):
            need(x>=u-E and y<=w+E,'independent direct reference tail')
        if R==11:need(values[1][1]+err[1]<0,'independent direct cross-sign certificate')
        ans['direct_finite_intervals']=[[fixed(u,13),fixed(w,13,True)] for u,w in values]
        ans['proved_absolute_tail_bounds']=[fixed(g,9,True) for g in err]
        rows.append(ans)
    print(json.dumps(dict(status='PASS',scope='independent native finite-displacement covariance; no orbit representatives',
                          rows=rows,self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))
if __name__=='__main__':main()
