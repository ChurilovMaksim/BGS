#!/usr/bin/env python3
"""Independent finite matrix/path tests. No asymptotic native gap or unrestricted trace is evaluated."""
if not __debug__:
    raise RuntimeError('Scientific verification requires Python without -O')
import os
# Tiny matrices; deliberately avoid platform-dependent multithread startup costs.
os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
from itertools import product
from collections import Counter
from math import gcd
import json
import numpy as np


def check(x,name):
    if not x: raise AssertionError(name)

def unitar(rng,n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); q,r=np.linalg.qr(x); return q@(np.diag(np.diag(r)/np.abs(np.diag(r))))

def norm(A): return np.linalg.norm(A,2)

def routing_norms(rng):
    largest=0.; cases=0
    for a0,b0 in (([1,2],[3,1]),([2,1,3],[2,2,2]),([1,1,2,1],[2,1,1,2])):
        for mem in (1,2,4):
            X=unitar(rng,sum(a0)+1); Y=unitar(rng,sum(b0)+1); pieces=[]; coeff=[]; a=b=0
            for i,(dx,dy) in enumerate(zip(a0,b0)):
                C=rng.normal(size=(dy,dx))+1j*rng.normal(size=(dy,dx)); C*=((i+1)/(i+2))/norm(C)
                E=Y[:,b:b+dy]@C@(X[:,a:a+dx].conj().T)
                M=unitar(rng,mem)@np.diag(np.linspace(.2,.8,mem)); pieces.append(E); coeff.append(M); a+=dx; b+=dy
            S=sum(np.kron(E,M) for E,M in zip(pieces,coeff)); ideal=max(norm(E)*norm(M) for E,M in zip(pieces,coeff)); err=abs(norm(S)-ideal)
            check(err<1e-11,'two-sided direct sum with noncommuting memory'); largest=max(largest,err); cases+=1
    p=np.array([[1.,0.],[0.,0.]]); q=np.array([[0.,1.],[0.,0.]])
    check(abs(norm(p+q)-2**.5)<1e-12 and max(norm(p),norm(q))==1,'input-only guard')
    check(abs(norm(p.T+q.T)-2**.5)<1e-12,'output-only guard')
    return cases,largest

def traceless_ad(N,rng):
    bs=[]; labels=[]
    for i in range(N):
        for j in range(N):
            if i==j: continue
            e=np.zeros((N,N),complex); e[i,j]=1; bs.append(e); labels.append((i-j)%N)
    for k in range(1,N):
        diag=np.zeros(N); diag[:k]=1; diag[k]=-k; diag/=np.sqrt(k*(k+1)); bs.append(np.diag(diag).astype(complex)); labels.append(0)
    U=unitar(rng,N); Q=np.array([[np.vdot(a,U@b@U.conj().T) for b in bs] for a in bs]); check(norm(Q.conj().T@Q-np.eye(len(bs)))<1e-11,'actual traceless adjoint unitary')
    return Q,np.array(labels)

def physical_replay(rng):
    # Genuine r=2 chronological trace algebra for a finite non-native unitary and unequal seams.
    N=3; d=5; Q,b=traceless_ad(N,rng); D=len(b); V=np.kron(Q,Q)
    labels=np.array(list(product(b,b))); a,b2=labels.T; s=(2*a-b2)%N
    rec=list(product(range(N),repeat=d)); phase=[]
    P=[np.diag(b==j) for j in range(N)]
    for w in rec:
        X=np.eye(D,dtype=complex)
        for j in w: X=P[j]@Q@X
        phase.append(X)
    XX=np.stack(phase); Q0=Q; Q1=np.linalg.matrix_power(Q,3)
    # Trace of physical swap after two chronological seam factors.
    raw=np.einsum('aij,bji->ab',Q0@XX,Q1@XX,optimize=True)
    swap=np.eye(D*D).reshape(D,D,D,D).swapaxes(0,1).reshape(D*D,D*D); B=swap@np.kron(Q0,Q1)
    f=lambda i:(i*i+1)%N; g=lambda i:(i+2)%N; zs=[0.+0j,.29+.23j]
    direct=np.zeros((len(zs),N),complex); good=0
    for i,w in enumerate(rec):
        if not any(w): continue
        for j,v in enumerate(rec):
            if not any(v) or w==v or all((a0+b0)%N==0 for a0,b0 in zip(w,v)): continue
            t=[(2*a0-b0)%N for a0,b0 in zip(w,v)]; branch=t[1]
            if t[3]!=g(branch): continue
            defect=t[2]!=f(branch); out=(t[0]+branch+t[4])%N
            for zi,z in enumerate(zs): direct[zi,out]+=(z if defect else 1)*raw[i,j]
            good+=1
    events=[a==0,b2==0,(a-b2)%N==0,(a+b2)%N==0]; folded=np.zeros_like(direct); gapdiag=0.
    for mask in range(1<<len(events)):
        hard=np.ones(len(s),bool)
        for m,e in enumerate(events):
            if mask & (1<<m): hard &= e
        free=[((hard&(s==i))[:,None])*V for i in range(N)]
        for zi,z in enumerate(zs):
            branches=[]
            for i in range(N):
                mid=((hard*np.where(s==f(i),1,z))[:,None])*V
                branches.append(free[g(i)]@mid@free[i])
            # Both actual supports survive IE and soft interior, hence max not sum.
            gapdiag=max(gapdiag,abs(norm(sum(branches))-max(norm(A) for A in branches)))
            # Matrix coefficient of memory in regular representation C_3, not ancillary trace.
            middle=[sum(branches[i]@free[(y-i)%N] for i in range(N)) for y in range(N)]
            for y in range(N):
                final=sum(free[i]@middle[(y-i)%N] for i in range(N)); folded[zi,y]+=(-1)**mask.bit_count()*np.einsum('ij,ji->',B,final)
    err=float(np.max(np.abs(folded-direct))); check(err<2e-10 and gapdiag<2e-11,'physical full IE / orthogonal routes / exact checksum / unequal seam')
    check(np.max(np.abs(direct))>1e-7,'nontrivial complex signed readout')
    return len(rec)**2,good,err,gapdiag

def calendar_counts():
    tested=0
    for M in (3,5,6,9):
        for ell,q in ((1,0),(1,2),(2,0),(2,1)):
            count=Counter(); words=set()
            for x in product(range(M),repeat=ell+q):
                routed=tuple(y for i,s in enumerate(x[:ell]) for y in (s,(s*s+i)%M,(s+i+1)%M))+x[ell:]
                check(routed not in words,'endpoint injectivity'); words.add(routed); count[sum(x)%M]+=1
            check(set(count)==set(range(M)) and set(count.values())=={M**(ell+q-1)},'exact checksum cardinality')
            tested+=1
    # Nonunit original lift with h*gK/gN < h: every feasible class of a routed triple.
    N=135; K=15; a=9; h=N//K; gn=gcd(N,a); gk=gcd(K,a); HK=[gk*i for i in range(K//gk)]
    M=len(HK); hist=Counter(); hn=range(0,N,gn)
    for x in product(hn,repeat=3):
        t=[(j%K)//gk for j in x]; s=t[0]
        if t==[s,(s*s+1)%M,(s+1)%M]: hist[s]+=1
    check(set(hist.values())=={(h*gk//gn)**3} and len(hist)==M,'routed exact nonunit lifts')
    # Ordered left regular readout need not be abelian and the order cannot be reversed.
    a=(1,0,2); b=(0,2,1); e=(0,1,2); comp=lambda p,q:tuple(p[q[j]] for j in range(3))
    W=e
    for v in (a,b): W=comp(v,W)
    check(W==comp(b,a) and W!=comp(a,b),'ordered nonabelian readout')
    return tested,len(hist),next(iter(hist.values()))

def main():
    rng=np.random.default_rng(719359); n,e=routing_norms(rng); total,active,pe,ge=physical_replay(rng); cc,im,fiber=calendar_counts()
    print(json.dumps({'scope':'finite algebra and path tests on model unitary; no asymptotic native gap or unrestricted raw claim','two_sided_routing_systems':n,'max_norm_error':round(float(max(e,ge)),14),'one_sided_counterexample_norm':'sqrt(2) versus 1','full_record_arrays':total,'routed_arrays_after_full_sign_IE':active,'max_direct_vs_lifted_trace_error':round(pe,14),'routed_checksum_families':cc,'composite_reduced_classes':im,'full_calendars_per_class':fiber,'status':'PASS'},sort_keys=True))

if __name__=='__main__': main()
