#!/usr/bin/env python3
"""Finite exact joint phase-mesh and weighted cyclic projection controls. No asymptotic numerical claim."""
from collections import defaultdict
from fractions import Fraction as Q
import json, math
import numpy as np
counts=defaultdict(int)
def ck(c,k):
    if not c: raise RuntimeError(k)
    counts[k]+=1
# Integer matrices, exact conjugate Smith determinant.
def matmul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1)); L=((3,-4),(-2,3)); LT=tuple(zip(*L))
a,b=1,0; T=I
for m in range(1,9):
    a,b=a+2*b,a+b; T=matmul(T,LT)
    C=tuple(tuple(T[i][j]-I[i][j] for j in range(2)) for i in range(2)); q=2*(a if m%2 else b)
    det=abs(C[0][0]*C[1][1]-C[0][1]*C[1][0]); nc=1 if m%2 else 2
    ck(det==nc*q*q,'smith_det'); ck(math.gcd(*[abs(x) for row in C for x in row])==q,'smith_first_factor')
    if m>6:continue
    # Represent all solutions with denominator 2q, including even index-two grid coset.
    D=2*q
    cosets=[(x,y) for x in (0,1) for y in (0,1) if all((C[i][0]*x+C[i][1]*y)%D==0 for i in range(2))]
    ck(len(cosets)==nc,'exact_grid_cosets')
    J=[(Q(0),Q(1),Q(0),Q(1)),(Q(1,7),Q(4,5),Q(1,9),Q(8,9)),(Q(0),Q(3,5),Q(1,4),Q(1))]
    for N in (3,5,9,41):
        if m>=6 and N==41:
            # Keep full group, all residues, for strong ~40K finite control.
            pass
        bins=[defaultdict(int) for _ in J]
        for s,t in cosets:
            for i in range(q):
                x=2*i+s
                for j in range(q):
                    y=2*j+t
                    w0=(C[0][0]*x+C[0][1]*y)//D; w1=(C[1][0]*x+C[1][1]*y)//D
                    ck((C[0][0]*x+C[0][1]*y)%D==0 and (C[1][0]*x+C[1][1]*y)%D==0,'actual_integral_displacement')
                    for ji,(x0,x1,y0,y1) in enumerate(J):
                        if x0*D<=x<x1*D and y0*D<=y<y1*D: bins[ji][w0%N,w1%N]+=1
        for ji,(x0,x1,y0,y1) in enumerate(J):
            target=Q(det,N*N)*(x1-x0)*(y1-y0); bound=nc*(Q(2*q,N)+1)
            for rx in range(N):
                for ry in range(N): ck(abs(bins[ji][rx,ry]-target)<=bound,'joint_displacement_rectangle')
            # Actual count by translated small-cell grid, with all lift/w residues exact.
        # If C is divisible modulo N, w as arbitrary lift not a group homomorphism in general.
    ck(sum(1 for _ in cosets)*q*q==det,'exact_group_cardinality')
# Parseval with actual odd Weyl basis, including projective scalar residue clocks.
rng=np.random.default_rng(20270102)
def unitary(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); u,r=np.linalg.qr(z); return u @ np.diag(np.diag(r)/np.maximum(np.abs(np.diag(r)),1e-300))
def tr(x):return np.trace(x)/len(x)
def hs(x):return np.linalg.norm(x,'fro')/math.sqrt(len(x))
max_err=0; omission=0
for N in (3,5,7,9,11):
    uu=np.arange(N); inv2=pow(2,-1,N)
    def W(a,b):
        out=np.zeros((N,N),complex); out[uu,(uu+a)%N]=np.exp(2j*np.pi*b*(uu+inv2*a)/N);return out
    labels=[(a,b) for a in range(N) for b in range(N)]; Wlist=[W(-l,k) for k,l in labels]
    for nrep in range(5):
        K=unitary(N); ck(abs(hs(K)-1)<1e-12,'unitary')
        k=np.array([tr(w.conj().T@K) for w in Wlist]).reshape(N,N); ck(abs(np.sum(np.abs(k)**2)-1)<1e-12,'weyl_mass')
        for T0 in (I,L,matmul(L,L)):
            P=np.zeros((N,N),complex)
            for u,v in labels:
                x=(T0[0][0]*u+T0[0][1]*v)%N;y=(T0[1][0]*u+T0[1][1]*v)%N
                P[u,v]=k[u,v]*k[x,y].conjugate()
            vals=np.fft.fft2(P); est=float(np.mean(np.abs(vals)**2)); ref=float(np.sum(np.abs(P)**2))
            max_err=max(max_err,abs(est-ref)); ck(abs(est-ref)<1e-12,'phase_character_parseval');ck(est<=float(np.max(np.abs(k)**2))+1e-12,'max_weyl_coefficient_bound')
            ck(np.max(np.abs(vals))<=1+1e-12,'virtual_residue_uniform_cap')
            if T0==I and est<.6 and abs(vals[0,0]-1)<1e-10:omission+=1
ck(omission==25,'omit_resonant_phase_negative')
# Same cyclic return and separate adapted per-sheet amplitude, all actual finite Q^j.
max_viol=-1; arb_weight=0
for n in (2,3,5):
    for h in (1,2,3,5):
        for rep in range(8):
            S=[unitary(n) for _ in range(h)]; M=[unitary(n) for _ in range(h)];F=[];B=[]
            for i in range(h):
                f=np.eye(n,dtype=complex);b=f.copy()
                for j in range(h):f=S[(i+j)%h]@f;b=M[(i+j)%h]@b
                F.append(f); B.append(b)
            a=np.array([tr(b.conj().T@f) for b,f in zip(B,F)]); Lm=np.mean(abs(a)**2)
            X=[x*b for x,b in zip(a,B)]
            def Qstep(Y):return [S[(i-1)%h]@Y[(i-1)%h]@S[(i-1)%h].conj().T for i in range(h)]
            def inner(A,B):return np.mean([tr(a.conj().T@b) for a,b in zip(A,B)])
            ck(abs(inner(X,F)-Lm)<1e-10,'adaptive_amplitude')
            ck(max(hs(a-b) for a,b in zip(Qstep(F),F))<1e-10,'stationary_field')
            for R in (2,3,6,9):
                y=X; z=B; avg=[x.copy() for x in X]; major=Lm/R
                for j in range(1,R):
                    y=Qstep(y);z=Qstep(z);avg=[x+w for x,w in zip(avg,y)]
                    cs=np.mean([abs(tr(b.conj().T@c)) for b,c in zip(B,z)])
                    ck(abs(inner(X,y))<=cs+1e-10,'bounded_adapted_weight'); major+=2/R*(1-j/R)*cs
                ar=[x/R for x in avg]; err=Lm*Lm-major;max_viol=max(max_viol,err)
                ck(abs(inner(ar,F)-Lm)<1e-10,'fejer_stationary')
                ck(Lm*Lm<=inner(ar,ar).real+1e-10,'fejer_cauchy');ck(inner(ar,ar).real<=major+1e-10,'fejer_majorant')
                arb_weight+=1
print(json.dumps({'status':'PASS','total':sum(counts.values()),'counts':dict(counts),'max_parseval_error':max_err,'max_fejer_violation':max_viol,'resonant_missing_phase_witnesses':omission,'finite_scope':'integer Pell rectangles, Weyl Parseval, actual cyclic matrix fields; no long-time physical asymptotic proof'},sort_keys=True,indent=2))
