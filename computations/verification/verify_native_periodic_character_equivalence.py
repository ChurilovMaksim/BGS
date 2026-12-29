if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import json, math, random
import numpy as np
import scipy.linalg as sla


def sig(a,b):return b[0]*a[1]-a[0]*b[1]
def adv(k):return (3*k[0]+2*k[1],4*k[0]+3*k[1])
def add(k,l):return(tuple(a+b for a,b in zip(k,l)))
def sub(k,l):return(tuple(a-b for a,b in zip(k,l)))
def ell(k):return sub(k,adv(k))
def twicej(m,k):return sig(k,adv(k))+sig(m,add(k,adv(k)))

def integer_controls():
    n=0
    for a,b,c,d,e,f in product(range(-2,3),repeat=6):
        m,k,l=(a,b),(c,d),(e,f);j=twicej(m,k);mp=add(m,ell(k));assert j%2==0
        assert j+twicej(mp,l)==twicej(m,add(k,l));assert (mp[0]*mp[1]-m[0]*m[1])%2==0
        assert j==-(sig(k,m)+sig(add(k,m),tuple(-x for x in adv(k))))
        n+=1
    return n

def periods():
    # Genuine periodic toral rational grid, exact integer smooth-character windings plus finite arbitrary transfer phases.
    res=0
    for n in (3,5,7,9,11,13,15,17,19):
        pts={(x,y)for x in range(n)for y in range(n)};orbits=[]
        while pts:
            x=min(pts);cy=[]
            while x in pts:
                cy.append(x);pts.remove(x);x=((3*x[0]+4*x[1])%n,(2*x[0]+3*x[1])%n)
            assert x==cy[0];orbits.append(cy)
        for k in ((0,1),(1,0),(-2,1)):
            for cy in orbits:
                tr=lambda x:F(k[0]*x[0]+k[1]*x[1],n)+F(7*x[0]**2+3*x[1]**3,n*n+7)
                j=sum(tr(x)-tr(cy[(i+1)%len(cy)])for i,x in enumerate(cy));z=sum(ell(k)[0]*x[0]+ell(k)[1]*x[1] for x in cy);assert j==0 and z%n==0;res+=1
    return res

def matrices():
    num=0;worst=0.;nonscalar=0.;maxphase=0.;wrongdet=0
    for n in (11,17,29,43):
        xx=np.arange(n);X,Y=np.meshgrid(xx,xx,indexing='ij');M=np.exp((2j*np.pi/n)*((-pow(8,-1,n)*(3*X*X-2*X*Y+3*Y*Y))%n))/np.sqrt(n)
        def W(a,b):
            T=np.zeros((n,n),dtype=complex);T[xx,(xx+b)%n]=np.exp(1j*np.pi*a*(2*xx+b)/n);return T
        H=.081*(W(1,0)+W(-1,0))+.031j*(W(1,1)-W(-1,-1));B=.061*(W(0,1)+W(0,-1))+.02j*(W(2,-1)-W(-2,1));HF=M@H@M.conj().T
        detM=np.linalg.det(M);assert np.linalg.norm(H-H.conj().T)<1e-10 and np.linalg.norm(B-B.conj().T)<1e-10 and np.linalg.norm(H@B-B@H)>.001
        for m,k in [((0,0),(0,1)),((1,0),(0,1)),((0,1),(1,0)),((1,1),(1,1)),((-1,1),(0,1))]:
            mp=add(m,ell(k));j=twicej(m,k)//2
            if abs(j)>=n/2-.6:continue
            for s in (0.,.35,1.):
                V=W(*m)@sla.expm(1j*s*B)@M;J=W(*k)@sla.expm(1j*s*H);Z=J@V@J.conj().T;Y1=W(*mp)@sla.expm(1j*s*(B+H-HF))@M
                R=Y1@Z.conj().T;ph=np.angle(np.linalg.eigvals(R));assert abs(np.linalg.det(R)-1)<1e-10;err=abs(ph.sum()/(2*np.pi)-j);assert err<2e-11;worst=max(worst,err)
                nonscalar=max(nonscalar,float(np.std(ph)*n));maxphase=max(maxphase,float(np.max(abs(ph))));
                if m[0]*m[1]%2:assert abs(np.linalg.det(W(*m))+1)<1e-10;wrongdet+=1
                num+=1
    assert nonscalar>.15 and wrongdet>0 and maxphase<math.pi
    return num,worst,nonscalar,wrongdet

def local_moments():
    rng=random.Random(43777);ct=0
    for n in range(3,27):
        for _ in range(7):
            c=[rng.randint(0,14)for _ in range(n)];kern=[F(1,3),F(1,6),F(2,5),F(1,10)];assert sum(kern)==1
            for r in range(2,6):
                C=[sum(w*(c[(i+t)%n]**(r-1))for t,w in enumerate(kern))for i in range(n)]
                # Normalized Holder+Young bound, exactly for a positive convolution kernel of mass 1.
                assert sum(cj*z*z for cj,z in zip(c,C))<=sum(x**(2*r-1) for x in c);ct+=1
    return ct

def run():
    a=integer_controls();b=periods();n,w,v,d=matrices();h=local_moments();return dict(exact_scalar_cocycle_and_determinant_parity_tests=a,exact_periodic_holonomies=b,actual_checkerboard_M_noncommuting_amplitude_homotopies=n,largest_determinant_principal_sheet_error=w,largest_unfolded_radian_nonconstant_residual_spread=v,negative_ordinary_Weyl_determinant_examples=d,exact_normalized_conditional_row_moment_controls=h,scope='Finite Weyl and homotopy tests about the genuine bare endpoint of the analytic deformation with arbitrary noncommuting amplitude; not a direct BGS test or a formalization of Livsic/log-time QE.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
