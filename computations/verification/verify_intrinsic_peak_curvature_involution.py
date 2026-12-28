#!/usr/bin/env python3
"""Finite exact and adversarial checks for intrinsic peak-curvature reciprocity.
This does not simulate or certify an infinite sine limit or the literal native spectrum.
Assertions are explicit checks and remain active under Python -OO.
"""
import json, math, random
from fractions import Fraction as R
import numpy as np
from scipy.linalg import schur
from scipy.optimize import brentq
from sympy import QQ_I as G


def require(ok, label):
    if not ok: raise ArithmeticError(label)


def solve(A,b):
    # Independent Gaussian-rational elimination, no rank-one update shortcut.
    a=[row[:]+[bi] for row,bi in zip(A,b)]; n=len(b)
    for i in range(n):
        p=next(j for j in range(i,n) if a[j][i]);a[i],a[p]=a[p],a[i]
        d=a[i][i];a[i]=[x/d for x in a[i]]
        for k in range(n):
            if k!=i:
                c=a[k][i];a[k]=[u-c*v for u,v in zip(a[k],a[i])]
    return [row[-1] for row in a]


def exact_fields():
    rand=random.Random(434146); count=0
    for n in range(2,9):
      for rep in range(3):
        p=[R(k,7) for k in rand.sample(range(-26,27),n)]
        z=[G((1-u*u)/(1+u*u),2*u/(1+u*u)) for u in p]
        for a,b in [(R(1,3),R(2,7)),(R(-4,7),R(1,13)),(R(0),R(-11,13))]:
          B=G(a,b);one=G.one
          # U_phi = (I-2 vv*) diag(z), v_i=1/sqrt n; U_phi* = diag(z)^* (I-2 vv*).
          M=[[(one if i==j else G.zero)-B/z[i]*((one if i==j else G.zero)-G(R(2,n))) for j in range(n)] for i in range(n)]
          h=2*sum(solve(M,[one]*n),G.zero)/n-one
          f=sum(((one+B/zz)/(one-B/zz) for zz in z),G.zero)/n
          require(h*f==one,'independent exact Gaussian-rational matrix inverse');count+=1
    return count


def fields(x,w,z,N):
    return 1j*np.sum(w/np.tan(np.pi*(z-x)/N))/N


def numerical_circle():
    rng=np.random.default_rng(998781); peaks=comp=weak=0;worst=0.; min_guard=10.
    for n in (3,4,5,7,9,12,17,26):
      for k in range(4):
        Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        angles=np.sort((np.angle(np.linalg.eigvals(Q))%(2*np.pi))*n/(2*np.pi))
        if k==1: angles=np.sort(np.r_[angles[1:],angles[1]+.0007])
        if k==2: angles=np.arange(n)+.31
        x=angles; circle=np.exp(2j*np.pi*x/n)
        V=(np.eye(n)-2*np.ones((n,n))/n)@np.diag(circle)
        T,S=schur(V,output='complex'); y=(np.angle(np.diag(T))%(2*np.pi))*n/(2*np.pi)
        # Unfolded masses from actual eigenvectors, not by imposed derivative.
        W=np.abs(np.sum(S,axis=0))**2
        for i in range(n):
          a=x[i]; b=x[(i+1)%n]+(n if i==n-1 else 0)
          def cot(t): return np.mean(1/np.tan(np.pi*(t-x)/n))
          off=min(1e-10,(b-a)*1e-8)
          v=brentq(cot,a+off,b-off,xtol=2e-14,rtol=1.5e-15)
          d=np.abs((y-v+n/2)%n-n/2);j=int(np.argmin(d));require(d[j]<1.e-10,'actual reflected spectrum')
          actual=n*n/np.sum(np.sin(np.pi*(v-x)/n)**(-2))
          err=abs(actual-W[j]);worst=max(worst,err);require(err<1e-10,'curvature weights vs actual unitary eigenvectors')
          require(actual<=np.pi**2*(b-a)**2/8*(1+1e-10),'unfolded finite two-neighbor gap cap');peaks+=1
        require(abs(sum(W)-n)<1e-10,'total unfolded curvature mass')
        for z0 in (.0+.007j,-1.7+.05j,8.113+.431j,1.71+3.12j,2+1j*n):
          require(abs(fields(x,np.ones(n),z0,n)*fields(y,W,z0,n)-1)<1e-9,'numerical complex field involution');comp+=1
        # Midpoint quadrature of the actual weak-Hilbert guard with discrete origins;
        # weak thresholds leave a factor four safety margin beyond quadrature error.
        t=(np.arange(4096)+.5)*n/4096
        for R0 in (0.25,1.1,2.2):
          f=1j*np.mean(1/np.tan(np.pi*(t[:,None]+1j*R0-x)/n),axis=1); L=float(np.mean(abs(f.real-1)))
          for B in (.2,.55,.95):
            prob=float(np.mean(abs(f.imag)>B));require(prob*B<=8*L+2/4096,'sampled circle tail threshold');weak+=1
    return peaks,comp,weak,worst


def exceptional():
    rng=np.random.default_rng(267124);blocks=sectors=0; largest=0.
    for n in (41,101,241,601,1201,2401,5201):
      m=(n-1)//2;M=n/(3*math.sqrt(math.log(n)));a=(n/2-M)/m
      u0=np.sort(rng.uniform(0,m,m));u=None
      for s in np.linspace(0,m,37,endpoint=False):
          uu=(u0+s)%m
          if np.sum((M+a*uu)**-2)<=2/(a*M):u=uu;break
      require(u is not None,'constructive rotation of adversarial finite block')
      p=M+a*u;x=np.r_[p,-p,n/2];W=n*n/np.sum(np.sin(np.pi*x/n)**-2)
      require(abs(np.mean(1/np.tan(-np.pi*x/n)))<1e-14,'symmetric gap is at true secular peak')
      require(1/W<=1/n**2+.5*np.sum((M+a*u)**-2)+1e-13,'inverse mark large-hole deterministic bound')
      require(W>=1/(1/n**2+1/(a*M))-1e-10,'attained central peak mass')
      largest=max(largest,W);blocks+=1
      for r in (3,7,41):
          N=n*r; xx=np.concatenate([x+j*n for j in range(r)])
          ww=N*N/np.sum(np.sin(np.pi*xx/N)**-2)
          require(abs(ww/W-1)<1.e-11,'unfolded mark unchanged under exact block replication')
          for k in range(1,r): require(abs(np.mean(np.exp(2j*np.pi*k*xx/N)))<1e-13,'root-of-unity zero prefix');sectors+=1
    return blocks,sectors,largest


def exact_scalar():
   count=0
   for j in range(0,12):
    for k in range(1,16):
     for ell in range(1,10):
       t=R(j,7);b=R(k,11);v=b+R(ell,13)
       den=(t+b)**2+v*v;num=t*(t+b)+v*v
       require(4*num>=den,'exact weak-Hilbert level quarter')
       d=R(k,11);e=R(ell,13)
       require((d+e)**2*(d*d+e*e)-8*(d*e)**2==(d-e)**2*(d*d+4*d*e+e*e),'exact sharp two-neighbor bound');count+=1
   # Countercontrols: missing pi scale and bare arithmetic random weights fail away from clocks.
   x=np.array([.1,.4,1.3,1.9,3.8]); n=len(x); y=brentq(lambda t: float(np.mean(1/np.tan(np.pi*(t-x)/n))),.1001,.3999)
   w=n*n/np.sum(np.sin(np.pi*(y-x)/n)**-2)
   require(abs(1-w)>.1,'nonconstant flat-output marks negative control')
   return count

if __name__=='__main__':
    p,c,h,e=numerical_circle();b,r,w=exceptional()
    print(json.dumps({'exact_genuine_reflection_resolvents':exact_fields(),'two_sided_gap_and_threshold_rational_controls':exact_scalar(),'genuine_eigenvector_peaks':p,'complex_forward_reverse_fixtures':c,'sampled_Hilbert_tail_checks':h,'worst_eigenvector_mass_abs_error':e,'asymmetric_base_to_symmetric_holes':b,'replication_trace_checks':r,'largest_actual_unfolded_exceptional_weight':w,'scope':'finite exact and floating checks only'},sort_keys=True))
