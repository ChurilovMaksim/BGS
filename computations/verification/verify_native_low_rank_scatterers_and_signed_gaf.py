#!/usr/bin/env python3
"""Actual degree-one adjoint recovered up to scalar, closed subgroup chronologies, coherent word coefficients, support blocks and excursion counting. Finite tests only."""
if not __debug__:raise RuntimeError('Optimized verification forbidden.')
import itertools,math,json
import numpy as np
import mpmath as mp
from fractions import Fraction as F
from collections import Counter
from verify_native_closed_history_sparse_date import actual
def ck(t,m):
    if not t:raise ValueError(m)
def reconstructed(tau):
    n=3
    Q,_=actual(n,tau);R=np.eye(n*n,dtype=complex);R[1:,1:]=Q
    basis=[]
    for a,b in itertools.product(range(n),repeat=2):
        W=np.zeros((n,n),complex)
        for x in range(n):W[x,(x+b)%n]=np.exp(2j*np.pi*((a*(x+pow(2,-1,n)*b))%n)/n)
        basis.append(W)
    def lift(A):
        c=np.array([np.vdot(W,A)/n for W in basis]);return sum(x*W for x,W in zip(R@c,basis))
    E=np.eye(n);C=np.block([[lift(np.outer(E[i],E[j])) for j in range(n)] for i in range(n)])
    vals,vec=np.linalg.eigh(C);U=vec[:,-1].reshape(n,n).T*np.sqrt(vals[-1])
    ck(np.linalg.norm(U.conj().T@U-E)<1e-13 and np.max(abs(vals[:-1]))<1e-13,'true Choi rank')
    for i,W in enumerate(basis):
        ck(np.linalg.norm(lift(W)-U@W@U.conj().T)<1e-13,'reconstructed adjoint')
    return U
def physical(U,m):
    n=len(U);O=np.exp(2j*np.pi*np.arange(n)/n)
    words=list(itertools.product(range(n),repeat=m));mode=lambda v:tuple((-6*v[j]+v[j-1]+v[(j+1)%m])%n for j in range(m))
    marks=sorted({mode(v) for v in words});ker=[h for h in words if all(x==0 for x in mode(h))]
    ck(len(ker)*len(marks)==n**m,'closed gauge image')
    sites=[(j%n,(2*j+1)%n) for j in range(m)]
    # disjoint at a given date; discard the second site if it collides with first
    sig=lambda j,x:1 if x==sites[j][0] else 2 if x==sites[j][1] else 0
    zlist=[(0,0),(1,1),(.4+.3j,-.7+1.1j),(1.2j,.5j)]; checked=0;vals={}
    V=[[np.diag([1 if (c:=sig(j,x))==0 else zs[c-1] for x in range(n)]) for j in range(m)] for zs in zlist]
    for s in marks:
        cf=Counter()
        for x in words:
            amp=np.prod([U[x[j],x[j-1]]*O[(s[j]*x[j])%n] for j in range(m)])
            tags=[sig(j,x[j]) for j in range(m)];v=(tags.count(1),tags.count(2));cf[v]+=amp
        for a,zs in enumerate(zlist):
            Y=np.eye(n,dtype=complex)
            for j in range(m):Y=np.diag(O[(np.arange(n)*s[j])%n])@V[a][j]@U@Y
            z0=sum(y*zs[0]**k[0]*zs[1]**k[1] for k,y in cf.items())
            ck(abs(z0-np.trace(Y))<1e-12,'true signed coefficient vs matrix word');vals[s,a]=z0;checked+=1
    trans=0
    for pos,neg in [([1],[2]),([2],[3]),([0,2],[3]),([0,3],[2,1])]:
        p,q=len(pos),len(neg);k=p+q;tup=np.array(list(itertools.product(range(n),repeat=k)));charge=(tup[:,:p].sum(1)-tup[:,p:].sum(1))%n
        direct=sum(np.prod([vals[s,a] for a in pos])*np.conj(np.prod([vals[s,a] for a in neg])) for s in marks)/len(marks)
        steps=[]
        for j in range(m):
            A=np.array([[1]],complex)
            for a in pos:A=np.kron(A,V[a][j]@U)
            for a in neg:A=np.kron(A,(V[a][j]@U).conj())
            steps.append(A)
        result=0j
        for h in ker:
            X=np.eye(len(tup),dtype=complex)
            for j in range(m):X=(steps[j]*(charge==(-h[j])%n)[:,None])@X
            result+=np.trace(X)
        ck(abs(direct-result)<8e-12,'whole subgroup Wick expansion balanced/unbalanced');trans+=1
    return checked,trans,len(marks),len(ker)
def excursions():
    count=0;a,b,rho=F(1,8),F(1,9),F(1,3)
    for m in range(2,13):
        val=F(0);used=set()
        for bits in itertools.product(range(2),repeat=m):
            if min(bits)==max(bits):continue
            R=[];wt=F(1)
            for j in range(m):
                x,y=bits[j],bits[(j+1)%m]
                if (x,y)==(0,1):
                    l=0
                    while bits[(j+l+2)%m]:l+=1
                    R.append((j,l));wt*=a
                if (x,y)==(1,0):wt*=b
                if (x,y)==(1,1):wt*=rho
            key=tuple(R);ck(key not in used,'cyclic excursion particle representation');used.add(key)
            ck(wt==(a*b)**len(R)*rho**sum(l for j,l in R),'true cyclic factor');val+=wt;count+=1
        ck(val<=(1+a*b/(1-rho))**m-1,'excursion bound')
    return count
def support(k=2):
    rng=np.random.default_rng(116903);checks=0
    for n in [3,5,7]:
        X=np.arange(n);D=np.exp(2j*np.pi*X[:,None]*X/n)/np.sqrt(n);U=np.diag(np.exp(1j*rng.normal(size=n)))@D
        xs=np.array(list(itertools.product(range(n),repeat=k)));ch=(xs[:,0]-xs[:,1])%n;r=np.kron(U,U.conj())
        pi=np.eye(n).reshape(-1)/np.sqrt(n)
        for phi in [np.eye(n)[:,0],D[:,0],(np.eye(n)[:,0]+D[:,0])/np.linalg.norm(np.eye(n)[:,0]+D[:,0])]:
            E=np.outer(phi,phi.conj());a=np.kron(E,np.eye(n));B=np.kron(np.eye(n)+(1j-1)*E,np.eye(n))-np.eye(n**2)
            mp_=max(np.diag(E).real);mm=max(np.diag(U.conj().T@E@U).real);rk=1/n
            for c,d in itertools.product(range(n),repeat=2):
                block=(B@r)[np.ix_(ch==c,ch==d)]
                ck(np.linalg.norm(block,2)<=2*np.sqrt(mp_*mm)+3e-13,'two-sided support');checks+=1
            L=B@r
            ck(np.linalg.norm((L@pi)[ch==0])<=2*np.sqrt(rk*mp_)+1e-12 and np.linalg.norm((pi.conj()@L)[ch==0])<=2*np.sqrt(rk*mm)+1e-12,'distinct slow couplings');checks+=2
    return checks
def main():
    mp.mp.dps=120;d={}
    for t in [mp.mpf('1e-80'),mp.mpf('.157')]:
        u=reconstructed(t);d[str(t)]={m:physical(u,m) for m in [3,4,5]}
    print(json.dumps(dict(status='PASS',actual_native_adjoints_reconstructed_up_to_common_phase_and_declared_stress=d,two_sided_support_bounds=support(),exact_cyclic_excursion_words=excursions(),scope='Finite identities; no numerical test of any asymptotic GAF or of BGS.'),indent=2,sort_keys=True))
if __name__=='__main__':main()
