#!/usr/bin/env python3
"""Finite algebraic and numerical checks of bare-register weak-Hardy transfer.
No extrapolation to a limiting spectral statistic. Actual native odd N=3,5
computed at 125 decimal digits with literal nonzero tau, not a random matrix.
"""
import sys
if sys.flags.optimize: raise SystemExit("refusing optimized Python")
import itertools as it, json, math
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
from scipy.optimize import minimize_scalar

def ok(p,m):
    if not p:raise RuntimeError(m)

def cone():
    cnt=0
    for a,q in it.product([Q(0),Q(1,11),Q(1,3),Q(9,8),Q(3)],[Q(2,7),Q(1),Q(3),Q(22,7),Q(13,2)]):
        c=1+(q*a)**2;cand=q*q*a/c
        for num in range(0,61):
            y=Q(num,19)
            value=y*y+q*q*max(0,1-a*y)**2
            ok(c*value>=q*q,"cone lower bound incl inner-to-outer face")
            if a*y<=1:
                ok(c*value-q*q==(c*y-q*q*a)**2,"cleared cone square")
            cnt+=1
        ok(c*(cand**2+q*q*max(0,1-a*cand)**2)==q*q,"minimum attained")
    return cnt
def vector_controls():
    # Multiple poles and a canceling duplicate; true max vector and predicted
    # endpoint asymptotic. Optimize radial scale in a shrinking cone; use
    # both angular faces and the direct ray, with exact finite complex kernel.
    loc=np.array([.037,.283,.693,.037,.811,.811])
    vals=np.array([[1.,-2.,.25],[.5,.75,-.3],[-.7,.1,.4],[.2,.3,.1],[4.,-1.,2.],[-4.,1.,-2.]])
    effective={x:vals[loc==x].sum(0) for x in np.unique(loc)}
    lam=np.exp(2j*np.pi*loc);checks=0;worst=0.
    for x,v in effective.items():
        if np.linalg.norm(v)==0:continue
        for a in [0.,.071, .35,1.3]:
            target=np.sqrt(1+(2*np.pi*a)**2)*np.linalg.norm(v)
            for sg in (-1,1):
                for d in [1.01e-5,1.01e-6]:
                    origin=x+sg*d
                    def score(y,dirn):
                        delta=y*d;r=1-delta
                        w=r*np.exp(2j*np.pi*(origin+dirn*a*delta))
                        z=(1j*np.pi*((lam+w)/(lam-w)))@vals
                        return d*np.linalg.norm(z)
                    vals0=[score(0,0)]
                    for dirn in [-1,0,1]:
                        res=minimize_scalar(lambda y:-score(y,dirn),bounds=(0.,12.),method="bounded")
                        vals0.append(-res.fun)
                    vactual=max(vals0);rel=abs(vactual-target)/target
                    ok(rel<50*d+1e-8,"combined-residue cone tail including turns")
                    worst=max(worst,rel);checks+=1
    # Cesaro orthogonality at period four: no H^-1/2 for a genuine atom.
    parseval=0
    for cs in it.product([-2,-1,0,1,3],repeat=4):
        for m in [1,3]:
            lhs=0
            for k in range(1,4*m+1):
                re=sum(c*(1,0,-1,0)[(k*i)%4] for i,c in enumerate(cs))
                im=sum(c*(0,1,0,-1)[(k*i)%4] for i,c in enumerate(cs))
                lhs+=re**2+im**2
            ok(lhs==4*m*sum(c*c for c in cs),"exact periodic Parseval")
            parseval+=1
    return dict(cone_local_tail=checks,max_relative_error="%.5g"%worst,atomic_Cesaro=parseval)
def native(n):
    # Independent finite Fourier analysis of the FULL trigonometric symbol on
    # a no-alias grid. q frequencies -9..9, p frequencies -1,0,1.
    C=mp.j;pi=mp.pi;M=mp.zeros(n);A=mp.zeros(n)
    e=lambda x:mp.exp(2*C*pi*x)
    samples={}
    for i,j in it.product(range(19),range(3)):
        q=2*pi*i/19;p=2*pi*j/3
        r=(1-mp.cos(7*q))*(1+mp.cos(q))
        c=(-3*mp.cos(p)+4*mp.sin(p))/5
        samples[i,j]=mp.cos(7*q)+r/10+r*mp.sin(q)/100+r*c/100-mp.mpf('.1')
    for k,l in it.product(range(-9,10),range(-1,2)):
        cf=sum(v*e(-mp.mpf(k*i)/19-mp.mpf(l*j)/3) for (i,j),v in samples.items())/57
        for x in range(n):
            A[x,(x+l)%n]+=cf*e(mp.mpf((k*(x+pow(2,-1,n)*l))%n)/n)
    for x,y in it.product(range(n),repeat=2):
        M[x,y]=e(mp.mpf((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n)
    U=mp.expm(C*n*mp.mpf('1e-80')*A)*M
    ok(mp.norm(A-A.H)<mp.mpf('1e-110'),"Fourier symbol Hermiticity")
    ok(mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-110') and mp.norm(U-M)>mp.mpf('1e-83'),"literal nonzero unitary")
    return U,M

def kr(A,B):return mp.matrix([[A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols] for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])
def tr(D):return sum(D[i,i] for i in range(D.rows))/D.rows
def native_tests():
    mp.mp.dps=125;pi=mp.pi;out=[]
    for n in [3,5]:
        U,M=native(n)
        for tag,S,B in [('one',U,M),('two',kr(U,U.conjugate()),kr(M,M.conjugate()))]:
            e=S.rows;I=mp.eye(e);count=0;maxerr=mp.mpf(0)
            for m in [0,1,2,3]:
                if tag=='two':ok(abs(tr(S**m)-abs(tr(U**m))**2)<mp.mpf('1e-110'),"full two-copy Fourier")
            for z in [mp.mpf(3)/17,mp.mpf(6)/19,mp.mpc('.32','.021')]:
                w=mp.exp(2*pi*mp.j*z)
                if z.imag and z.imag>0:
                    H=(S+w*I)*(S-w*I)**(-1)
                    # Positive real part independently via Poisson identity.
                    resol=(S-w*I)**(-1)
                    err=mp.norm((H+H.H)/2-(1-abs(w)**2)*resol.H*resol)
                    ok(err<mp.mpf('1e-106'),"matrix real part/positive")
                    maxerr=max(maxerr,err)
                bare=(B+w*I)*(B-w*I)**(-1);f0=pi*mp.j*tr(bare)
                left=pi*mp.j*tr(B*bare);err=abs(left-(w*f0+pi*mp.j*(w+tr(B))))
                ok(err<mp.mpf('1e-106'),"bare division before all phase crossings")
                if not mp.im(z):ok(abs(mp.im(f0))<mp.mpf('1e-106') and abs(left)+mp.mpf('1e-105')>=pi*(1-abs(tr(B))),"uniform real bare gap")
                maxerr=max(maxerr,err);count+=1
            out.append(dict(N=n,channel=tag,bare_and_cayley_spots=count, largest_err=mp.nstr(maxerr,5)))
    return out
if __name__=="__main__":
    print(json.dumps({"scope":"finite controls only; no BGS or maximal asymptotic from numerics","exact_cone":cone(),
                      "finite":vector_controls(),"literal_125_decimal":native_tests()},sort_keys=True,indent=2))
