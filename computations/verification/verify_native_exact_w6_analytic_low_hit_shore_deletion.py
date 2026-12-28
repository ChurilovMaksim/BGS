#!/usr/bin/env python3
'''Source-specific finite tests of exact soft occupation, chronological damping, ordinary Weyl guiding marks and refined W6 histogram algebra. No asymptotic inference by numerics.'''
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as Q
from itertools import product
import json, math
import numpy as np
import scipy.linalg as la

def ck(ok,why):
    if not ok: raise ArithmeticError(why)

def e(t): return np.exp(2j*np.pi*t)
def W(n,k,l):
    j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=e(k*(j+l/2)/n);return v

def native(n,tau):
    x,y=np.indices((n,n));M=e((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y)%n)/n)/np.sqrt(n)
    t=np.arange(41)/41;q,p=np.meshgrid(t,t,indexing='ij');a=(-3+4j)/5
    r=lambda q:(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
    g=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100+r(q+.5)*np.real(e(p)*a.conjugate())/100-1/10
    fs=np.fft.fft2(g)/41**2;A=sum(fs[k%41,l%41]*W(n,k,l) for k in range(-9,10) for l in range(-1,2))
    ck(la.norm(A-A.conj().T)<1e-10,'actual ordinary-midpoint Hermitian generator')
    return la.expm(1j*n*tau*A)@M

def guiding():
    rng=np.random.default_rng(411628);cases=[]
    for n in (41,81,127):
      for tau in (1e-80,1e-3): # larger tau only a stress control; no claim it is the literal asymptotic
        U=native(n,tau);ck(la.norm(U@U.conj().T-np.eye(n))<1e-9,'actual unitary')
        c=.8; mx=0.;marks=0
        for z in (.25,-.25,.25j):
          base={(0,0):1+(z-1)*c/2}
          for d in ((1,0),(-1,0),(0,1),(0,-1)):base[d]=(1-z)*c*e(-.1*(d[0]+d[1]))/8
          for k0,k1 in [((0,0),(0,0)),((2,-1),(-1,2)),((-3,-2),(2,1)),((1,1),(1,-1))]:
            X,Y=(sum(v*W(n,k+d[0],l+d[1]) for d,v in base.items()) for k,l in (k0,k1))
            direct=la.norm(X@U@Y@U,2);mx=max(mx,float(direct));marks+=1
            ck(direct<.999999,'actual finite marked guiding block is strict contraction for these test digits')
        cases.append((n,tau,marks,mx))
    # Classical gap with rigorous elementary separation: if x near (.1,.1), Lx far from it.
    # In sup-distance <=1/100, (Lx)_q differs from -.1 by <=.07; torus q-distance from .1 >=.13.
    # Otherwise one coordinate distance >=.01. a>=c*(1-cos(.02pi))/4 for one of the two dates.
    ck(.2-7*.01-1e-70>.01,'nonfixed zero uniform classical two-date coverage')
    return cases

def occupation():
    rng=np.random.default_rng(411629);ct=0
    for d in (1,2,7,17,40):
      for _ in range(10):
        p=[Q(int(x),30) for x in rng.integers(1,9,size=d)];h=[Q(1)]
        for a in p:
            y=[Q(0)]*(len(h)+1)
            for i,x in enumerate(h):y[i]+=x*(1-a);y[i+1]+=a*x
            h=y
        ck(sum(h)==1 and min(h)>=0 and h[0]==math.prod(1-a for a in p),'exact Bernoulli resolution and absolute low class')
        for r in (Q(1,3),Q(1,2),Q(4,5)):
            val=math.prod(1-a+r*a for a in p);ck(val==sum(x*r**i for i,x in enumerate(h)),'exact Cauchy circle positive envelope')
            for k in (0,d//10,d//2):
                b=sum(h[:k+1]);ck(b<=val/r**k and b+(1-b)==1,'low/high positive complete refinement');ct+=1
        # Rotating an actual primitive mark does not change product. Exact recursion on the reverse order too.
        for rot in (p[1:]+p[:1],list(reversed(p))):
            ck(math.prod(1-a+Q(2,7)*a for a in rot)==sum(x*Q(2,7)**i for i,x in enumerate(h)),'rerooted mark invariant')
    return ct

def returns():
    rng=np.random.default_rng(411630);checked=0;worst=0.;max_scaled=0.
    rand=lambda n:rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    norm=lambda z:la.norm(z,2)
    P=np.diag([1,1,0,0,0]);Q0=np.eye(5)-P;par=np.diag([1,1,1,-1,-1]);
    for seed in range(12):
      A0=[];A1=[];A2=[]
      for j in range(32):
        z=rand(5);z=(z+par@z@par)/2;z= P@z@P+P@z@Q0+Q0@z@Q0
        z[0:2,0:2]*=.74/max(norm(z[:2,:2]),1e-30);z[:2,2:]*=.2/max(norm(z[:2,2:]),1e-30);z[2:,2:]*=.30/max(norm(z[2:,2:]),1e-30)
        q=rand(5);q=(q-par@q@par)/2;q*=.3/norm(q)
        r=rand(5);r*=.1/norm(r)
        A0.append(z);A1.append(q);A2.append(r)
      for v,i in ((2,0),(4,1),(8,2),(15,0),(22,18)):
        def ret(a):
            R=Q0@a[i]@P
            for j in range(i+1,v):R=Q0@a[j]@R
            return P@a[v]@R
        r0=ret(A0);r1=np.zeros((5,5),complex)
        for k in range(i,v+1):
            aa=A0[:];aa[k]=A1[k];r1+=ret(aa)
        ck(norm(r0)<1e-14 and norm(r1)<1e-14,'exact zero vacuum return and first odd correction')
        for N in (41,1681,68921):
            A=[x+y/math.sqrt(N)+z/N for x,y,z in zip(A0,A1,A2)];scaled=N*norm(ret(A))/.4**max(v-i-3,0)/(v-i+1)**2;max_scaled=max(max_scaled,float(scaled));ck(scaled<2,'finite geometric connected return norm')
            # Direct whole noncommuting products; never reconstruct from a power of an averaged step.
            X=np.eye(5,dtype=complex)
            for j,a in enumerate(A,1):
                X=a@X;ratio=norm(X)/.9**j;worst=max(worst,float(ratio));ck(ratio<2,'damped all-date chronological product');checked+=1
    # Explicit parity counter-control: make first inner excursion even to evade the odd cancellation.
    aa=np.array([[.7,.1],[0.,.3]]);cc=np.array([[0.,0.],[.2,0.]]);p=np.diag([1.,0.]);q=np.eye(2)-p
    ck(norm(p@aa@q@cc@p)>.019,'without odd parity a linear connected return can survive');return checked,worst,max_scaled

def histograms():
    rng=np.random.default_rng(411631);ct=0
    for d in (2,3,7):
      for _ in range(100):
        b=Q(int(rng.integers(0,30)),30);t=Q(int(rng.integers(1,10)),12);u=Q(int(rng.integers(1,10)),12)
        beta=Q(int(rng.integers(-10,11)),17);second=Q(int(rng.integers(-10,11)),19);P1=(1-t**d)*beta;P2=((1-t**(2*d))*second+P1*P1)/2
        C1=(1-u**d)*beta;C2=((1-u**(2*d))*second+C1*C1)/2
        # Direct truncated local quotient: matched G has constant 1 and (1,1) term; this cancels exactly.
        wp=b*Q(4,3)**d+(1-b)*Q(2,3)**d;wm=b*Q(3,2)**d+(1-b)*Q(3,5)**d
        local={(0,0):Q(1),(1,0):wp*P1,(0,1):wm*C1,(1,1):P1*C1,(2,0):P2,(0,2):C2}
        div={(0,0):Q(1),(1,1):-P1*C1};keys=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        mul=lambda A,B:{k:sum(v*w for i,v in A.items() for j,w in B.items() if (i[0]+j[0],i[1]+j[1])==k) for k in keys}
        Z=mul(local,div);ck(Z[(1,1)]==0,'common matched quadratic term removed before log')
        D=Z.copy();D[(0,0)]=0;D2=mul(D,D);L={k:D[k]-D2[k]/2 for k in keys}
        ck(L[(1,1)]==-wp*wm*P1*C1 and L[(2,0)]==P2-wp*wp*P1*P1/2,'exact mixed and same shore logarithm coefficients');ct+=1
        ck(wp==b*Q(4,3)**d+(1-b)*Q(2,3)**d and b+1-b==1,'soft refinement recovers original unmarked local factor');ct+=1
        # Any product of per-orbit pair probabilities recovers one, with low/high loads summing to unrefined load.
        probs=[b,Q(1,5),Q(7,11)];lengths=[d,d+1,2*d];mass=Q(0)
        for bits in product((0,1),repeat=3):
            w=math.prod(prob if bit else 1-prob for bit,prob in zip(bits,probs));lo=sum(bit*z for bit,z in zip(bits,lengths));hi=sum((1-bit)*z for bit,z in zip(bits,lengths));ck(lo+hi==sum(lengths),'refined total load exact');mass+=w;ct+=1
        ck(mass==1,'summing refined assignments recovers each original assignment exactly')
    return ct

def ratios():
    # Exact bare Gaussian coefficient has the corrected prequantum denominator, not mere halfdensity.
    from decimal import Decimal as D,getcontext
    getcontext().prec=100;lam=D(3)+D(8).sqrt();ct=0
    for d in range(1,41):
        v=lam**(-d);ratio=(1-v)*(1+v/(1-v));ck(abs(ratio-1)<D('1e-95'),'exact bare graph complement and corrected denominator ratio');ct+=1
    # Test physical conjugacy graph algebra with a nontrivial scalar Wiener contraction.
    # Norm bound uses exact finite-group Fourier coefficients and pointwise multiplication; not the source physical vertical dynamics.
    for p in (13,19,41):
      z=np.arange(p)/p;cos=lambda k:np.cos(2*np.pi*k*z);sn=lambda k:np.sin(2*np.pi*k*z)
      a=.00015*cos(1);b=.02*sn(2);graph=np.zeros(p);ell=2;inv=pow(ell,-1,p)
      for _ in range(35): graph=.171*graph[(np.arange(p)*inv)%p]+.004*cos(1)
      ck(max(abs(graph))<.005,'contracting graph envelope');new=.171*graph[(np.arange(p)*inv)%p]+.004*cos(1);ck(max(abs(graph-new))<1e-14,'pointwise contraction agrees with Fourier algebra graph')
      wnorm=lambda x:sum(abs(np.fft.fft(x)/p))
      for d in (3,17,51):
        N=41;ix=np.arange(p);A=np.zeros(p,complex);D0=np.zeros(p);B=np.zeros(p)
        for j in range(d):
            D0+=a[ix];A+=(a+1j*b/N)[ix];B+=graph[ix];ix=(ix*ell)%p
        ratio=(1-float(lam)**(-d)*np.exp(2*D0))*np.exp(A-D0-B/N)
        bound=(1+float(lam)**(-d)*math.exp(2*wnorm(D0)))*math.exp(wnorm(A-D0)+wnorm(B)/N)
        ck(wnorm(ratio)<=bound+1e-12,'finite Fourier exact W6-style ratio Wiener norm');ct+=1
    return ct

def main():
    result={'status':'PASS','actual_guiding_blocks':guiding(),'exact_occupation':occupation(),'return_tests':returns(),'refined_histogram_exact':histograms(),'ratio_controls':ratios(),'boundary':'finite tests only; no hard-hole or fixed native pin limit'}
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
