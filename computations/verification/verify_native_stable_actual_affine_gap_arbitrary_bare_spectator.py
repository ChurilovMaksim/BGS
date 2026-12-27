#!/usr/bin/env python3
"""Finite recentered spectral, scalar commutator, spectator block and calendar algebra controls.
No fixed-time Egorov, classical pair gap, or semiclassical norm bound is simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import math,json,random

def center(x,n):return (x+n//2)%n-n//2

def spectral():
    rng=np.random.default_rng(815);ct=bad=blocks=0;worst=0.
    for n in (3,5,9,15,21,31,41):
        freqs=list(range(-n//2+1,n//2+1));assert len(freqs)==n
        for c,b in product(freqs,repeat=2):
            a=center(c-b,n);lift=c-a;assert (lift-b)%n==0 and c-lift==a
            if c-b!=a:bad+=1
            for u in (-n//2+1,-1,0,1,n//2,a):
                assert ((u+b-c)%n==0)==(u==a);ct+=1
        for _ in range(25):
            k=int(rng.integers(1,70));c=int(rng.choice(freqs));b=rng.choice(freqs,size=k);F=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k));a=np.array([center(c-int(t),n) for t in b]);lift=c-a
            exact=np.array([(np.asarray(freqs)[:,None]+b[None,:]-c)%n==0])[0]*F
            continuous=(np.asarray(freqs)[:,None]+lift[None,:]-c==0)*F
            assert np.array_equal(exact,continuous)
            # Actually sum grid phases after lifting. Orthogonal spectral blocks use square norms.
            m=np.arange(n);gr=np.mean(np.exp(2j*np.pi*(np.asarray(freqs)[:,None,None]+b[None,:,None]-c)*m[None,None,:]/n),axis=2)*F
            e=np.linalg.norm(gr-continuous);assert e<1e-10;worst=max(worst,e)
            est=sum(np.linalg.norm(continuous[:,b==bb])**2 for bb in set(b));assert abs(est-np.linalg.norm(continuous)**2)<1e-9;blocks+=1
    return ct,bad,blocks,worst

def unitary(n,rng):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(A);p=np.diag(r);return q*(p/abs(p)).conj()
def Weyl(n):
    D=np.diag(np.exp(2j*np.pi*np.arange(n)/n));S=np.roll(np.eye(n,dtype=complex),1,axis=0);return D,S

def scalar_commutator():
    rng=np.random.default_rng(826);ct=0;worst=0.
    for n in (3,5,9):
        D,S=Weyl(n)
        for _ in range(25):
            m,l=(int(t) for t in rng.integers(-2*n,2*n,size=2));Dt=np.linalg.matrix_power(D,m);St=np.linalg.matrix_power(S,l);B=Dt@St@Dt.conj().T@St.conj().T;scalar=np.trace(B)/n;assert np.linalg.norm(B-scalar*np.eye(n))<1e-10
            k=int(rng.integers(1,4));DB=np.kron(D,np.eye(k));FB=np.kron(B,np.eye(k));DA=D;FA=unitary(n,rng);X=FA.conj().T@DA@FA-DA;A=np.kron(FA,FB);C=np.kron(DA,DB);v=rng.normal(size=n*n*k)+1j*rng.normal(size=n*n*k);v/=np.linalg.norm(v)
            actual=np.linalg.norm((A.conj().T@C@A-C)@v);desired=np.linalg.norm(np.kron(X,np.eye(n*k))@v);e=abs(actual-desired);assert e<1e-10;worst=max(worst,e);ct+=1
            c=int(rng.integers(0,n));sel=(np.arange(n)[:,None]+np.arange(n)[None,:]).ravel()%n==c;v*=np.repeat(sel,k);v/=np.linalg.norm(v);phase=np.exp(1j*rng.uniform());assert np.linalg.norm((A.conj().T@C@A-C)@v)<=2*np.linalg.norm(A@v-phase*v)+1e-10;ct+=1
    return ct,worst

def calendar():
    rng=np.random.default_rng(844);ct=0;worst=0.
    for n in (3,5,9):
        D,S=Weyl(n);B=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/math.sqrt(n)
        for _ in range(18):
            m=int(rng.integers(1,4));D_A=np.diag(np.r_[np.ones(m),np.diag(D)]);V_A=np.zeros((m+n,m+n),complex);V_A[:m,:m]=np.eye(m);V_A[m:,m:]=unitary(n,rng);P=np.diag(np.r_[np.ones(m),np.zeros(n)]);Pfull=np.kron(P,np.eye(n));actual_labels=np.r_[np.zeros(m,dtype=int),np.arange(n)];labels=(actual_labels[:,None]+np.arange(n)[None,:]).ravel()%n;V=np.kron(V_A,B)
            d=int(rng.integers(2,7));C=np.eye(len(labels),dtype=complex);M=np.eye(n,dtype=complex)
            for c in rng.integers(0,n,size=d):C=(labels==c)[:,None]*(V@C);M=(np.arange(n)==c)[:,None]*(B@M)
            delta=C-np.kron(P,M);e=max(np.linalg.norm(delta@Pfull),np.linalg.norm(Pfull@delta),np.linalg.norm(Pfull@C-np.kron(P,M)));assert e<1e-10;worst=max(worst,e);ct+=1
    return ct,worst
if __name__=='__main__':
    a,b,c,d=spectral();e,f=scalar_commutator();g,h=calendar();print(json.dumps({'exact_recentered_twist_checks':a,'naive_lift_wrong_cases':b,'operator_spectral_block_cases':c,'max_grid_defect':d,'scalar_commutator_and_projective_checks':e,'max_actual_only_norm_defect':f,'affine_calendar_subtraction_cases':g,'max_calendar_defect':h,'status':'PASS'},sort_keys=True));print('PASS: narrow finite algebra only; no native spectral-gap simulation.')
