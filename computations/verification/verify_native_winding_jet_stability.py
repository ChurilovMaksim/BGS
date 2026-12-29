if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, pi
import json
import mpmath as mp
import numpy as np


def native_modes():
    c=defaultdict(lambda:[0,0])
    for u,a in ((-7,-1),(0,2),(7,-1)):
        for v,b in ((-1,1),(0,2),(1,1)):
            for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
                x=c[k+u+v,l];x[0]+=a*b*r;x[1]+=a*b*i
    c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
    a={(k,l):tuple((-1 if k*l%2 else 1)*z for z in v)for(k,l),v in c.items()if v!=[0,0]}
    assert len(a)==32 and (0,0) not in a;return a


def phase_checks():
    count=0
    for a,b in product(range(-7,8),repeat=2):
        c,d=3*a+2*b,4*a+3*b
        assert c*b-a*d==2*(b*b-2*a*a);assert (a-c)%2==(b-d)%2==0
        assert (b*b!=2*a*a)==bool(a or b)
        X,Y=(a-c)//2,(b-d)//2
        assert a==X-Y and b==Y-2*X
        for x,y in product(range(-3,4),repeat=2):
            sig=lambda w,z:z[0]*w[1]-w[0]*z[1]
            assert sig((a,b),(-c,-d))+sig((a-c,b-d),(x,y))==sig((-c,-d),(x,y))+sig((a,b),(x-c,y-d))
            count+=1
    return count


def actual():
    mp.mp.dps=116;j=mp.j;p=mp.pi;t=mp.mpf('1e-80');co=native_modes();tot=0;worst=mp.mpf(0);wrong=mp.mpf(0)
    for n in (3,5,9):
        I=mp.eye(n); R=lambda q:(1-mp.cos(14*p*q))*(1+mp.cos(2*p*q));A=mp.matrix(n);M=mp.matrix(n)
        for x in range(n):
            q=mp.mpf(x)/n;A[x,x]=mp.cos(14*p*q)+R(q)*(mp.mpf(1)/10+mp.sin(2*p*q)/100)-mp.mpf(1)/10
            l=(x+1)%n;z=mp.mpc(-3,-4)*R(q+(1+mp.mpf(1)/n)/2)/1000;A[x,l]+=z;A[l,x]+=z.conjugate()
            for y in range(n):M[x,y]=mp.exp((2*p*j/n)*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n))/mp.sqrt(n)
        def W(a,b):
            T=mp.matrix(n)
            for x in range(n):T[x,(x+b)%n]=mp.exp(p*j*a*(2*x+b)/n)
            return T
        a2=mp.matrix(n)
        for (u,l),(rr,ii) in co.items():a2+=mp.mpc(rr,ii)*W(u,l)/4000
        assert mp.norm(a2-A)<mp.mpf('1e-107');K=mp.expm(j*n*t*A);U=K*M
        for a,b in ((0,1),(1,0),(1,1),(-1,2)):
            c,d=3*a+2*b,4*a+3*b;nu=b*b-2*a*a;rot=mp.exp(2*p*j*nu/n)
            v=W(c,d);wk=W(a,b);ell=W(a-c,b-d);X=v*U*wk.H*U.H
            assert mp.norm(M*wk.H*M.H-v.H)<mp.mpf('1e-106')
            assert mp.norm(ell*M-rot*wk*M*wk.H)<mp.mpf('1e-106')
            wrong=max(wrong,mp.norm(ell*M-rot.conjugate()*wk*M*wk.H))
            assert mp.norm(X-v*K*v.H*K.H)<mp.mpf('1e-106')
            D=n*(v*A*v.H-A);E=(X-I)/(j*t);worst=max(worst,mp.norm(E-D));assert mp.norm(E-D)<mp.mpf('1e-32')
            ds=mp.matrix(n);h=mp.matrix(n);bound=mp.mpf(0)
            for (u,l),(rr,ii) in co.items():
                sig=u*d-c*l;z=mp.mpc(rr,ii)/4000;B=W(u,l);alpha=p*sig/n
                ds+=2*j*n*mp.sin(alpha)*mp.exp(j*alpha)*z*B;h+=2*p*j*sig*mp.exp(j*alpha)*z*B
                bound+=abs(z)*mp.sqrt(n)*n*abs(alpha)**3/3
            assert mp.norm(ds-D)<mp.mpf('1e-105') and mp.norm(ds-h)<=bound+mp.mpf('1e-100');tot+=1
    assert wrong>1;return tot,float(worst),float(wrong)


def shear():
    t=.14;tot=0;errs=[]
    def g(x,r):return (2*pi)**r*np.cos(2*pi*x+r*pi/2)+.07*(6*pi)**r*np.sin(6*pi*x+r*pi/2)
    for n in [23,45,91,183]:
        x=np.arange(n)/n;l=3;m=x+l/(2*n);exact=n*t*(g(x+l/n,0)-g(x,0));e=[]
        approx=0.
        for s in range(3):
            powr=2*s+1;approx=approx+t*l**powr*g(m,powr)/(2**(2*s)*factorial(powr)*n**(2*s));E=float(np.max(abs(np.exp(1j*exact)-np.exp(1j*approx))))
            r=powr+2;bound=t*l**r*((2*pi)**r+.07*(6*pi)**r)/(2**(r-1)*factorial(r)*n**(r-1));assert E<=bound+2e-13;e.append(E);tot+=1
        errs.append(e)
    for s in range(3):
        for i in range(1,len(errs)):
            expected=2**(2*s+2);assert expected*.7<errs[i-1][s]/errs[i][s]<expected*1.3
    return tot,errs


def cluster():
    # Genuine Schwartz band-limited profile: |inverse Fourier transform of a C-infinity bump|^2.
    t,w=np.polynomial.legendre.leggauss(120);weight=w*np.exp(-1/(1-t*t));y=np.linspace(-12,12,2401)
    def b(x):
        phase=2*pi*np.outer(x,t);f=np.cos(phase)@weight;fp=-np.sin(phase)@(2*pi*t*weight);return f*f/4,f*fp/2
    d=.51;B,_=b(y);C,Cp=b(y-d);D=-Cp;tot=0;ratios=[]
    integrate=getattr(np,'trapezoid',None) or getattr(np,'trapz')
    for r in range(2,7):
        lim=integrate(r*((B+C)/2)**(r-1)*D/2,y);assert lim<0
        for H in (41**2,41**3,41**4):
            h=H//2; k=H-h;der=0.
            for z in range(r):
                coef=Q(factorial(r)*comb(h,z)*comb(k,r-z)*(r-z),H**r)
                der+=float(coef)*integrate(B**z*C**(r-z-1)*D,y)
            ratio=der/lim;assert abs(ratio-1)<35/H;tot+=1
            if H==41**4:ratios.append(float(ratio))
    return tot,ratios


def run():
    num=phase_checks();aa,ee,wrong=actual();ns,ers=shear();nc,ratios=cluster()
    return dict(exact_arithmetic_weyl_and_lattice_cases=num,actual_literal_operator_gauges=aa,actual_dimensions=[3,5,9],mp_decimal_digits=116,literal_coupling='1e-80',largest_recovered_native_tau_derivative_error=ee,reversed_winding_sign_operator_frobenius_control=wrong,explicit_nonnative_shear_midpoint_orders=ns,shear_L2_L4_L6_errors=ers,nonnative_bandlimited_factorial_cluster_checks=nc,approximate_order_2_to_6_derivative_ratios_at_H_41pow4=ratios,scope='Finite sign, alias, true native tau-linear, even-midpoint shear and nonnative sharpness controls; not a BGS-limit verification.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
