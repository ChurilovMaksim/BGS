#!/usr/bin/env python3
"""Finite independent noncommuting multi-direction mixed tensor and Fourier gauge checks.
Not a simulation of the actual native Egorov/gap limit.
"""
import sys
if not __debug__:raise SystemExit('optimized mode refused')
import itertools as it
import numpy as np
import scipy.linalg as la


def need(c,m):
    if not c:raise RuntimeError(m)
def block(ms,I):
    B=np.ones((len(I),len(I)),complex)
    for i,A in enumerate(ms):B*=A[I[:,i,None],I[None,:,i]]
    return B

def bilinear_gamma(U,D):
    n=len(U);C=abs(U)**2;h=np.diag(U@D@U.conj().T);x=la.solve(np.eye(n)-C+np.ones((n,n))/n,h)
    return np.trace(D@D)/(2*n)+np.dot(np.diag(D),x)/n

def mixed_generator():
    rng=np.random.default_rng(20261228);tot=0;maxerr=0.
    for n in (3,5,7):
        U=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        Ds=[]
        for _ in range(2):
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));D=(X+X.conj().T)/2;D-=np.trace(D)/n*np.eye(n);D/=la.norm(D,2);Ds.append(D)
        need(la.norm(Ds[0]@Ds[1]-Ds[1]@Ds[0])>1e-3,'directions genuinely noncommuting')
        for k in (1,2):
            I=np.array(list(it.product(range(n),repeat=2*k)));I=I[(I[:,:k].sum(1)-I[:,k:].sum(1))%n==0]
            perms=list(it.permutations(range(k)));E=np.column_stack([np.all(I[:,k:]==I[:,list(p)],axis=1)*n**(-k/2) for p in perms]);G=E.conj().T@E;Pi=E@la.solve(G,E.conj().T);J=np.eye(len(I))-Pi
            R=[U]*k+[U.conj()]*k;B0=block(R,I);fac=la.lu_factor(np.eye(len(I))-B0+Pi)
            for _ in range(12):
                zs=rng.normal(size=(k,2))+1j*rng.normal(size=(k,2));ws=rng.normal(size=(k,2))+1j*rng.normal(size=(k,2));pos=[sum(c*D for c,D in zip(z,Ds)) for z in zs];neg=[sum(c*D for c,D in zip(w,Ds)) for w in ws]
                du=[1j*U@D for D in pos]+[(1j*U@D).conj() for D in neg];d2=[-U@D@D/2 for D in pos]+[(-U@D@D/2).conj() for D in neg]
                B1=np.zeros_like(B0); B2=np.zeros_like(B0)
                for i in range(2*k):
                    a=R.copy();a[i]=du[i];B1+=block(a,I);a=R.copy();a[i]=d2[i];B2+=block(a,I)
                for i,j in it.combinations(range(2*k),2):
                    a=R.copy();a[i]=du[i];a[j]=du[j];B2+=block(a,I)
                Y=la.lu_solve(fac,J@B1@E);H=E.conj().T@(B2@E+B1@Y)
                target=[-sum(bilinear_gamma(U,pos[i]-neg[j].conj().T) for j,i in enumerate(p)) for p in perms]
                er=np.max(abs(np.diag(H)-target));maxerr=max(maxerr,er);need(er<=2e-10,'bilinear cross directions, noncommuting');tot+=1
    return tot,maxerr

# Rational Fourier gauge identity at the bare cat: C_cl=0 on the mean-zero coordinate,
# d=h∘L−h and x=h for a gauge direction. Test no-frequency-axis overlap separately.
def fourier_gauge():
    L=np.array([[3,-4],[-2,3]],dtype=int);S=np.array([[3,4],[2,3]],dtype=int)
    count=0
    for k in range(1,151):
        e=np.array([k,0]);need((L.T@e)[1]!=0 and (S.T@e)[1]!=0,'bare conditional mean zero');need(np.array_equal(S.T@L.T@e,e),'inverse label');count+=1
        # b=h−Qh, d=h∘F−h. P b=h, so d+x=h∘F and Q(d+x)=h.
        for coeff in (-3,-1,1,7):
            d={tuple(L.T@e):coeff,tuple(e):-coeff};d[tuple(e)]+=coeff;d={key:v for key,v in d.items() if v}
            output={tuple(S.T@np.array(k)):v for k,v in d.items()};need(output=={tuple(e):coeff},'classical gauge exact Fourier cancellation');count+=1
    return count

if __name__=='__main__':
    cases,err=mixed_generator();r=fourier_gauge();print(f'PASS {cases} noncommuting complex mixed tensor generators, {r} exact bare Fourier gauge guards; max exact pairing-diagonal error={err:.3g}')
