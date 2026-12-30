#!/usr/bin/env python3
"""Actual coherent word, nonnormal invariant Schur volume, split pressure and midpoint-sign controls."""
import itertools, math, os, json
from collections import Counter
import numpy as np
import scipy.linalg as la
import mpmath as mp
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('signed occupation entropy control failed')
C=Counter();rng=np.random.default_rng(4132117)
# High-precision raw modular generator from a separate 23-by-5 Fourier collocation of the literal symbol.
mp.mp.dps=112; I=mp.j; tw=2*mp.pi
def rot(x):return mp.exp(1j*tw*x)
def sym(q,p):
    q=tw*q;p=tw*p;r=(1-mp.cos(7*q))*(1+mp.cos(q))
    return mp.cos(7*q)+r/10+r*mp.sin(q)/100+r*(-3*mp.cos(p)+4*mp.sin(p))/500-mp.mpf('.1')
sites=[(mp.mpf(j)/23,mp.mpf(k)/5) for j in range(23) for k in range(5)]
val=[sym(q,p) for q,p in sites]
co={(k,l):sum(z*rot(-k*q-l*p) for (q,p),z in zip(sites,val))/len(sites) for k in range(-9,10) for l in range(-1,2)}
for n in (3,5):
    A=mp.matrix(n);M=mp.matrix(n);iv2=pow(2,-1,n);iv8=pow(8,-1,n)
    for x in range(n):
        for (k,l),c in co.items(): A[x,(x+l)%n]+=c*rot(mp.mpf((k*(x+iv2*l))%n)/n)
        for y in range(n):M[x,y]=rot(mp.mpf((-iv8*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n)
    check(mp.norm(A-A.H)<mp.mpf('1e-105') and mp.norm(M.H*M-mp.eye(n))<mp.mpf('1e-106'))
    a,V=mp.eighe(A);bare=V.H*M*V;kick=mp.diag([mp.exp(I*n*mp.mpf('1e-80')*av) for av in a]);U=kick*bare
    check(mp.mpf('1e-83')<mp.norm(U-bare)<mp.mpf('1e-78'))
    for m in ((2,3) if n==3 else (2,)):
        words=list(itertools.product(range(n),repeat=m))
        def amp(B,x):return mp.fprod(B[x[(j+1)%m],x[j]] for j in range(m))
        amplit=[amp(U,x) for x in words]
        for x,av in zip(words,amplit):
            check(abs(amp(bare,x)*mp.exp(I*n*mp.mpf('1e-80')*sum(a[v] for v in x))-av)<mp.mpf('1e-105'))
            C['literal_tau_exact_scale_word_phases']+=1
        z1=mp.mpc('.54','.32');z2=mp.mpc('-.39','.68');B=mp.matrix(n*n)
        for i,j,x,y in itertools.product(range(n),repeat=4):
            B[n*i+j,n*x+y]=mp.exp((z1*(a[i]-a[j])+z2*a[i]*a[j])/m)*U[i,x]*mp.conj(U[j,y])
        direct=0
        for x,vx in zip(words,amplit):
            for y,vy in zip(words,amplit):
                ch=sum(a[u]-a[v] for u,v in zip(x,y))/m
                corr=sum(a[u]*a[v] for u,v in zip(x,y))/m
                direct+=vx*mp.conj(vy)*mp.exp(z1*ch+z2*corr)
                C['direct_true_unrestricted_two_shore_word_pairs']+=1
        bm=B**m
        check(abs(direct-sum(bm[j,j] for j in range(n*n)))<mp.mpf('1e-96'))
# Nonnormal signed-volume and entropy-eligible flag invariance, with dimension-independent constants.
for n in (3,5,8,11):
    for rep in range(6):
        Q=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        h=rng.uniform(-1,1,n);f=rng.uniform(-1,1,n)
        for theta in (.002,.011,.036):
            W=np.diag(np.exp(theta*h+1j*.7*theta*f))@Q
            eig=la.eigvals(W);score=np.log(abs(eig))/theta
            eps=la.norm(W-Q,2)
            for rank in range(1,n):
                st=np.sort(score)[::-1];ct=(st[rank-1]+st[rank])/2
                T,V,sel=la.schur(W,output='complex',sort=lambda x: np.log(abs(x))/theta>ct)
                check(sel==rank);E=V[:,:rank];P=E@E.conj().T;J=np.eye(n);rho=P/rank
                check(la.norm((J-P)@W@P,2)<1e-11)
                leak=(J-P)@Q@P
                check(abs(la.norm(Q@P@Q.conj().T-P,'fro')**2-2*la.norm(leak,'fro')**2)<1e-10)
                check(la.norm(Q@rho@Q.conj().T-rho,'nuc')<=2*eps+1e-10)
                K=E.conj().T@Q.conj().T@np.diag(np.exp(2*theta*h))@Q@E
                avg=np.log(abs(la.det(E.conj().T@W@E)))/(rank*theta)
                check(abs(avg-np.linalg.slogdet(K)[1]/(2*theta*rank))<1e-10)
                tr0=(np.trace(rho@np.diag(h))).real
                check(abs(avg-tr0)<5*theta+2*eps+1e-10 and avg>=ct-1e-10)
                C['nonnormal_ordered_Schur_flag_leakage_and_singular_volumes']+=1
# Exact constructed defective Jordan: eigenspace rank would undercount; ordered Schur still exact.
for n in (2,3,5,8):
    J=np.eye(n,dtype=float)*1.013;J+=np.diag([.019]*(n-1),1)
    Q,Pos=la.polar(J,side='left');check(la.norm(Pos@Q-J,2)<1e-12)
    check(np.linalg.matrix_rank(J-1.013*np.eye(n))==n-1)
    for r in range(1,n+1):
        E=np.eye(n)[:,:r];vol=np.linalg.slogdet(E.T@Q.T@Pos@Pos@Q@E)[1]
        check(abs(vol-2*r*np.log(1.013))<1e-11)
        C['defective_Jordan_algebraic_rank_controls']+=1
# Fixed-kick tensor Fourier tilt is not a positive substitution: exact finite reader using DFT.
for q in (13,19,29):
    energy=np.arange(-(q//2),q//2+1);v=rng.normal(size=q)+1j*rng.normal(size=q)
    for ell in (-.6,.2,.7):
        mask=(abs(energy-2)<=2)*np.cos(energy)
        for u in (-.71,.123,.93):
            ang=np.exp(1j*u*energy);reader=np.exp(2j*np.pi*np.arange(q)[:,None]*energy/q)
            vals=reader@(np.exp(ell*energy)*ang*v)
            ghat=reader.conj()@(mask*np.exp(-ell*energy))
            check(abs(ghat@vals/q-(mask*ang)@v)<2e-8)
            C['exact_DFT_fixed_clock_source_readers']+=q
# Literal ordinary semiclassical symbol and reciprocal cat, including both size-two periodic points.
for q in np.arange(160)/160:
    u=1+np.cos(14*np.pi*q);v=1-np.cos(2*np.pi*q)
    for p in np.arange(61)/61:
        cs=(-3*np.cos(2*np.pi*p)+4*np.sin(2*np.pi*p))/5
        g=.9-(2-u)*(1-(2-v)*(.1+.01*np.sin(2*np.pi*q)))+.01*u*v*cs
        lower=.98*u+.09*(2-u)*(2-v);check(g+1.1>=lower-1e-13)
        check((abs(g+1.1)<1e-10)==(q==.5));C['ordinary_symbol_true_minimizer_grid']+=1
for d in (4,8,28,44,164):
    for e in (-1,1):
        keep=[]
        for j in range(d):
            qp=(3*(d//2)+e*4*j)%d
            if qp==d//2: keep+= [j];check((e*2*(d//2)+3*j)%d==(3*j)%d)
        check(keep==[0,d//4,d//2,3*d//4]);C['periodic_minimizer_preimages']+=d
print(json.dumps(dict(**C,status='PASS',scope='Finite kernels, actual tiny-kick words, nonnormal and defective controls; no numerical test of the entropy asymptotic'),indent=2,sort_keys=True))
