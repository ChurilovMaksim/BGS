#!/usr/bin/env python3
"""Independent exact arithmetic, DFT first-jet and literal high-precision spot checks.
Not an analytic proof, no 3-generator/no BGS norm outcome. No file/network I/O."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
from itertools import product
import cmath
import json
import math
import mpmath as mp

def cross(x,y):return x[0]*y[1]-x[1]*y[0]
def J(x):return (-x[1],x[0])
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
P,w=(3,-2),(-4,3)
P2,w2=(17,-12),(-24,17)
v0=(0,1)

def exact():
    assert cross(P,w)==cross(P2,w2)==1
    assert tuple(4*a+3*b for a,b in zip(P2,w2))==w
    assert dot(w,J(v0))==4 and dot(w,J(w2))==-4
    assert dot(P,J(v0))==-3 and dot(P,J(w))==-1
    odd=set(range(1,14,2))
    assert all({(r+8*m)%14 for r in odd}==odd for m in range(7))
    orbit={((-3*a-b)%7,(4*a)%7) for a,b in product(range(7),repeat=2)}
    assert len(orbit)==49
    for a,b in product(range(-1,2),range(-9,10)):
        l=(a*P2[0]+b*w2[0],a*P2[1]+b*w2[1])
        assert dot(l,J(w))==4*b-3*a and dot(w,J(l))==3*a-4*b and dot(l,J(w2))==-a
    assert [(a,b) for a,b in product((-1,1),range(-9,10)) if 4*b-3*a==-3]==[(1,0)]
    assert Fraction(12,1400)-Fraction(5000*10**48,10**80)>Fraction(1,200)
    for i in range(-120,121):
        assert cross(v0,(7*i*w[0],7*i*w[1]))%7==0
    return len(orbit)

def dft():
    alpha=math.atan2(4.,-3.)
    def normal(p,q):
        angle=math.tau*q;phase=math.tau*p-alpha
        D=(1+math.cos(7*angle))*(1-math.cos(angle))/100
        Dth=(-7*math.sin(7*angle)*(1-math.cos(angle))+(1+math.cos(7*angle))*math.sin(angle))/100
        # The omitted measure-independent -4 A_q/(2pi) cancels from the difference.
        return -3*D*math.sin(phase)-4*Dth*math.cos(phase)
    M=257;s=1/7
    want=3/200*abs(cmath.exp(2j*math.pi*s)-1);err=0.
    for j in range(7):
        p0=(2*j+1)/56
        values=[]
        for k in range(M):
            t=k/M;p=p0-3*t;q=4*t
            values.append(normal(p-s,q)-normal(p,q))
        coeff=sum(x*cmath.exp(+6j*math.pi*k/M) for k,x in enumerate(values))/M
        err=max(err,abs(abs(coeff)-want))
    assert err<1e-11
    return M,float(want),err

def literal():
    # A numerical spot check of the actual conjugations at tau=1e-80.
    # RK4 is high-accuracy here (single-step omitted terms are O(tau^5));
    # 210-digit arithmetic avoids subtractive loss at the literal coupling.
    mp.mp.dps=210
    tau=mp.mpf("1e-80");s=mp.mpf(1)/7
    two=2*mp.pi; alpha=mp.atan2(4,-3)
    def plus(z,y,h=1):return tuple(z[i]+h*y[i] for i in range(2))
    def B(z,i):
        p=dot((P,P2)[i],z);q=dot((w,w2)[i],z);t=two*q;u=two*p-alpha
        co,si=mp.cos(t),mp.sin(t);c7,s7=mp.cos(7*t),mp.sin(7*t)
        r=(1-c7)*(1+co);dr=7*s7*(1+co)-(1-c7)*si
        D=(1+c7)*(1-co)/100;Dp=(-7*s7*(1-co)+(1+c7)*si)/100
        Ap=-7*s7+dr/10+(dr*si+r*co)/100
        ap=-D*mp.sin(u);aq=Ap+Dp*mp.cos(u)
        return J(plus(tuple(ap*x for x in (P,P2)[i]),(w,w2)[i],aq))
    def kick(z,i,h):
        k1=B(z,i);k2=B(plus(z,k1,h/2),i);k3=B(plus(z,k2,h/2),i);k4=B(plus(z,k3,h),i)
        return plus(z,tuple((a+2*b+2*c+d)/6 for a,b,c,d in zip(k1,k2,k3,k4)),h)
    def trans(z,d):return plus(z,J(d),s)
    max_one=mp.mpf(0);max_three=mp.mpf(0);max_jet=mp.mpf(0);ct=0
    for j,k in product(range(7),(1,3,7)):
        # p=P.z=0 on the indicated circle, then translate along Jw.
        q=mp.mpf(2*j+1)/14
        # inverse of rows (3,-2),(-4,3) on (0,q) is (2q,3q)
        z=plus((2*q,3*q),J(w),mp.mpf(k)/43)
        g1=kick(trans(kick(z,0,+tau),w),0,-tau);b1=trans(z,w)
        max_one=max(max_one,*(abs(x-y)/tau for x,y in zip(g1,b1)))
        zi=kick(kick(z,0,+tau),1,+tau);g2=kick(kick(trans(zi,w2),1,-tau),0,-tau)
        t2=trans(z,w2)
        observed=dot(w,tuple((x-y)/tau for x,y in zip(g2,t2)))
        predicted=-(dot(w,B(t2,1))-dot(w,B(z,1)))
        max_jet=max(max_jet,abs(observed-predicted));max_three=max(max_three,abs(observed));ct+=1
    assert max_one<mp.mpf("1e-100") and max_jet<mp.mpf("1e-68") and max_three>mp.mpf("0.005")
    return ct,mp.nstr(max_one,5),mp.nstr(max_three,6),mp.nstr(max_jet,5)
if __name__=="__main__":
    n=exact();m,coef,err=dft();ct,g1,g2,jet=literal()
    print(json.dumps({"orbit_size":n,"normalized_df_grid_per_circle":m,"circles":7,
        "escaped_normal_stripe_modulus_over_tau":coef,"max_dft_error":err,
        "actual_tau_RK4_spots":ct,"max_G1_bare_defect_over_tau":g1,
        "max_G2_normal_defect_over_tau":g2,"max_G2_normal_scaled_first_jet_error":jet,
        "status":"PASS"},sort_keys=True))
    print("PASS: numerical/finitely exact restricted checks; full three-generator gap is not inferred.")
