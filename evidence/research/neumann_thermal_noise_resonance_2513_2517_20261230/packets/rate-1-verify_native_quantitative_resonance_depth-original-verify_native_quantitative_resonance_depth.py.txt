#!/usr/bin/env python3
"""Independent product/log inequalities, finite near-return Jacobians, genuine bare depth cycles."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from fractions import Fraction as F
import math,json
rng=np.random.default_rng(11623)
def req(b,t):
    if not b:raise RuntimeError(t)
def hs(A):return float(np.linalg.norm(A))
def hermfunc(A,f):
    w,V=np.linalg.eigh((A+A.conj().T)/2);return (V*f(w))@V.conj().T
def run():
    ranks=[3,5,7,9];counts=dict(positive_product=0,raw_log=0,majorization=0,wrong_commuting=0,torus_return=0,all_clock_negative=0,jackson=0)
    worst=0.;I2=np.eye(2,dtype=object);S=np.array([[3,2],[4,3]],dtype=object)
    for n in ranks:
        for scale in (.035,.17,.55):
            I=np.eye(n);Fsum=I*0.;prodMat=I;hsbudget=0.;mats=[]
            for m in range(1,7):
                Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=Z@Z.conj().T;A*=scale/np.linalg.norm(A,2)
                hsbudget+=sum(hs(A@B-B@A)/2 for B in mats);mats.append(A);Fsum=Fsum+A
                prodMat=expm(-A)@prodMat;ideal=expm(-Fsum)
                delta=hs(prodMat-ideal);req(delta<=hsbudget+1e-12,"true time-ordered positive contractions")
                counts['positive_product']+=1;counts['wrong_commuting']+=int(delta>1e-4)
                Y=prodMat.conj().T@prodMat;D2=hs(Y-ideal@ideal);mn=min(np.linalg.eigvalsh(Y).min(),np.linalg.eigvalsh(ideal@ideal).min())
                logdiff=hs(hermfunc(Y,np.log)+2*Fsum);req(logdiff<=D2/mn+1e-12,"resolvent Hilbert norm logarithm")
                counts['raw_log']+=1
                U=np.linalg.qr(Z)[0];X=U@prodMat;zz=np.linalg.eigvals(X);ss=np.linalg.svd(X,compute_uv=False)
                vv=np.log(abs(zz));need=ss
                req(np.max(np.cumsum(np.sort(vv)[::-1])-np.cumsum(np.log(need)))<1e-11 and sum(vv*vv)<=sum(np.log(ss)**2)+1e-10,"nonnormal radial squares")
                counts['majorization']+=1
    # Finite grids on which g^k-id is an actual bijection. Do not silently include noninvertible grids.
    for p in (13,19,29,53,83,127):
        d=np.indices((p,p)).reshape(2,-1)
        for k in range(1,11):
            A=np.linalg.matrix_power(S,k)-I2;det=int(A[0,0]*A[1,1]-A[0,1]*A[1,0])
            if math.gcd(det,p)!=1:continue
            u=(np.array(A%p,dtype=int)@d)%p;s=np.max(np.minimum(u,p-u),axis=0)
            for w in (0,1,2,4):
                req(int(np.count_nonzero(s<=w))==(2*w+1)**2,"near-return volume exact on torus bijection")
                counts['torus_return']+=1
    fixtures=[]
    for n in (15,41,95,123,271,527):
        qx,qy=np.indices((n,n)); x=np.where(qx<=n//2,qx,qx-n);y=np.where(qy<=n//2,qy,qy-n)
        t=((3*qx+2*qy)%n*n+(4*qx+3*qy)%n).ravel()
        req(len(np.unique(t))==n*n,"ordinary unimodular bare action")
        # Ordinary half-Weyl signed phase on wrap; product around each full cycle is +1 for this S≡I(mod 2).
        xu=3*x+2*y;yu=4*x+3*y;xx=x.ravel()[t].reshape(n,n);yy=y.ravel()[t].reshape(n,n);p0=(xu-xx)//n;p1=(yu-yy)//n
        wrap=(xx*p1+yy*p0+n*p0*p1)%2
        req(np.array_equal(wrap,(x*y-xx*yy)%2),"true bare half-phase telescopes")
        seen=np.zeros(n*n,bool);cycles=[]
        for i in range(n*n):
            if seen[i]:continue
            j=i;orb=[]
            while not seen[j]:orb.append(j);seen[j]=1;j=t[j]
            req(j==i and sum(int(wrap.ravel()[h]) for h in orb)%2==0,"complete physical orbit")
            cycles.append(np.array(orb))
        for power in (.39,.5,.61):
            R=n**power;zz=np.exp(-np.pi*(1.3*x*x+.72*y*y)/R**2);ell=.58*zz.ravel();b=1-np.exp(-ell);alpha=np.mean(b)
            dep=np.array([np.mean(ell[o]) for o in cycles]);length=np.array([len(o) for o in cycles])
            norm2=np.dot(length,dep*dep)/R**2;mass=np.dot(length,dep)/R**2
            req(abs(mass-sum(ell)/R**2)<1e-10,"exact all-resonance depth mass")
            lc=-np.log1p(alpha-b);sc=np.array([np.mean(lc[o]) for o in cycles])
            req(abs(np.dot(sc,length)-sum(lc))<1e-8,"actual signed-centered determinant")
            perm=np.arange(n*n)
            for j in range(1,9):
                perm=t[perm];V=ell[perm]
                if j==1:E=V.copy()
                else:E+=V
                req(j*j*norm2<=(E@E)/R**2+1e-9,"finite raw m-dynamics norm vs resonance depths")
                counts['majorization']+=1
            L=math.lcm(*[int(s) for s in length]);req(all(L%len(o)==0 for o in cycles),"eventual exact bare recurrence")
            counts['all_clock_negative']+=int((ell@ell)/R**2>.1 and L>3)
            fixtures.append(dict(n=n,power=power,mass=mass,depth_square_per_R2=norm2,centered_mass=np.dot(sc,length)/R**2,bare_period=L))
    for H in (8,12,22,44,74):
        t=np.linspace(-np.pi,np.pi,8193)[1:];m=max(1,H//2)
        fk=np.sinc(m*t/(2*np.pi))**2/np.sinc(t/(2*np.pi))**2*m
        J=fk*fk;J/=np.mean(J);need=float(np.mean(abs(t)*J));req(need*H<10,"Jackson first moment at full reciprocal resolution")
        coeff=np.abs(np.fft.fft(J)/len(t));req(max(coeff[H+1:len(t)-H])<1e-10,"finite Fourier support")
        counts['jackson']+=1
    req(counts['wrong_commuting']>=45 and counts['all_clock_negative']>=15,"adverse cases truly fail")
    return dict(status='PASS',scope='True odd bare modular transport and selected nonliteral finite PSD products; no claim to simulate literal nonzero-tau rates in small dimensions. Genuine estimates proved analytically.',counts=counts,fixtures=fixtures)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
