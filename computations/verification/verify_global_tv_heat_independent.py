"""Independent finite tests of polynomial SDE and class Casimir/clock identities.
Not a simulation of the asymptotic TV theorem or its martingale CLT."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError('assertions required')
import json, random, math
from fractions import Fraction as F
import numpy as np
from sympy import QQ_I
rng=random.Random(27451)
I=QQ_I.imag_unit
count={'rational_paired_trace_drifts':0,'rational_brackets':0,
       'integer_casimir_decompositions':0,'clock_residue_fourier_determinants':0,
       'independent_radial_casimir_generator':0,'rational_radial_moment_mismatch':0}
def q(a,b=0):return QQ_I(a,b)
def conj(w):return QQ_I(w.x,-w.y)
for N in range(2,13):
    for trial in range(16):
        ts=rng.sample(range(-24,25),N)
        z=[(q(7)+I*q(t))/(q(7)-I*q(t)) for t in ts]
        assert len(set(z))==N and all(w*conj(w)==q(1) for w in z)
        def T(k):return sum((a**k for a in z),q(0))
        for k in range(1,6):
            # drift divided by 2π²/N: from direct angular generator.
            direct=-k*k*T(k)-k*sum((z[i]**k*(z[i]+z[j])/(z[i]-z[j]) for i in range(N) for j in range(N) if i!=j),q(0))
            expected=-k*N*T(k)-k*sum((T(l)*T(k-l) for l in range(1,k)),q(0))
            assert direct==expected
            count['rational_paired_trace_drifts']+=1
            for l in range(1,5):
                a=[I*k*w**k for w in z]
                b=[I*l*w**l for w in z]
                assert sum((x*conj(y) for x,y in zip(a,b)),q(0))==k*l*T(k-l)
                assert sum((x*y for x,y in zip(a,b)),q(0))==-k*l*T(k+l)
                count['rational_brackets']+=2

def cas(lam):
    n=len(lam)
    return sum(a*a+(n+1-2*j)*a for j,a in enumerate(lam,1))
for n in range(1,35):
    for i in range(120):
        lam=sorted((rng.randrange(-40,41) for j in range(n)),reverse=True)
        k=[a-b for a,b in zip(lam,lam[1:])];m=lam[-1];c=cas(lam)
        linear=sum(j*(n-j)*x for j,x in enumerate(k,1))
        assert c==sum(a*a for a in lam)+linear
        assert F(c,n)>=(m+F(sum(j*x for j,x in enumerate(k,1)),n))**2+F(sum(min(j,n-j)*x for j,x in enumerate(k,1)),2)
        assert 4*c==sum((2*a+n+1-2*j)**2-(n+1-2*j)**2 for j,a in enumerate(lam,1))
        if any(lam):assert c>=n and (sum(lam)!=0 or c>=2*n)
        count['integer_casimir_decompositions']+=1

# Denominator and numerator evaluated directly at roots, versus residues.
for n in range(2,17):
    th=2*np.pi*np.arange(n)/n
    base=np.array([n-j for j in range(1,n+1)])
    D=np.exp(1j*base[:,None]*th); den=np.linalg.det(D)
    for i in range(120):
        if i%3==0:
            residues=rng.sample(range(n),n)
            lam=sorted((a+n*rng.randrange(-4,5) for a in residues),reverse=True)-np.arange(n-1,-1,-1)
            assert all(lam[j]>=lam[j+1] for j in range(n-1))
        else:
            lam=np.array(sorted((rng.randrange(-3*n,3*n+1) for j in range(n)),reverse=True))
        a=lam+base
        ratio=np.linalg.det(np.exp(1j*a[:,None]*th))/den
        residues=[int(x%n) for x in a]
        if len(set(residues))<n:expected=0
        else:expected=(-1)**sum(residues[j]<residues[k] for j in range(n) for k in range(j+1,n))
        assert abs(ratio-expected)<1e-10
        count['clock_residue_fourier_determinants']+=1

# Independent angular generator on the ratio of two alternants (nonuniform
# distinct angles and both integer and half-integer filled sea).
def derivatives(freq,theta):
    n=len(freq);X=np.exp(1j*freq[:,None]*theta)
    f=np.linalg.det(X); d=[];dd=[]
    for j in range(n):
        Xj=X.copy();Xj[:,j]*=1j*freq; d.append(np.linalg.det(Xj))
        Xjj=X.copy();Xjj[:,j]*=-freq**2;dd.append(np.linalg.det(Xjj))
    return f,np.array(d),np.array(dd)
for n in range(2,10):
    sea=(n+1)/2-np.arange(1,n+1)
    for i in range(35):
        lam=np.array(sorted((rng.randrange(-n,n+1) for _ in range(n)),reverse=True))
        th=2*np.pi*np.arange(n)/n+np.array([rng.uniform(-0.2,0.2)/n for _ in range(n)])
        f,df,ddf=derivatives(sea+lam,th);h,dh,ddh=derivatives(sea,th)
        ratio=f/h
        dr=df/h-f*dh/h**2
        ddr=ddf/h-2*df*dh/h**2-f*ddh/h**2+2*f*dh**2/h**3
        v=np.array([sum(1/math.tan((th[j]-th[k])/2) for k in range(n) if k!=j) for j in range(n)])
        gen=ddr.sum()+np.dot(v,dr)
        expected=-cas(lam)*ratio
        assert abs(gen-expected)<2e-8*(1+abs(expected))
        count['independent_radial_casimir_generator']+=1
for d in range(1,201):
    for i in {0,d//3,d//2,d-1}:
        v=F(i,d);b=1-v
        second=b+v; fourth=sum(F(math.comb(2,j)**2)*b**(2-j)*v**j*math.factorial(j) for j in range(3))
        assert second==1 and fourth==2-b*b<2
        count['rational_radial_moment_mismatch']+=1
print(json.dumps({'scope':'finite identities; no proof of diffusion, uniform asymptotic CLT or TV','status':'PASS',**count},indent=2))
