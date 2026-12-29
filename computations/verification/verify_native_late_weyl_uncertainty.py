#!/usr/bin/env python3
"""Independent finite checks of the temporal HS-frame lemma and sharp bare example.
All matrix experiments are diagnostics, not proofs of a large-N forward estimate.
A visible nonlinear stress-kick is included in addition to the bare chronology.
"""
if not __debug__: raise RuntimeError("Run without -O/-OO")
import collections
import json
import math
import numpy as np
rng=np.random.default_rng(4119029)
counts=collections.Counter(); worst=0.
def check(ok, label):
    if not ok: raise ArithmeticError(label)
    counts[label]+=1
def err(x,y):
    global worst
    z=float(np.max(np.abs(x-y)));worst=max(worst,z)
    return z<3.e-9
def native(N):
    root=np.exp(2j*np.pi*np.arange(N)/N)
    i=np.arange(N); x,y=np.meshgrid(i,i,indexing='ij')
    M=root[(-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N]/math.sqrt(N)
    ref=np.zeros((N,N,N,N),complex); d=pow(2,-1,N)
    for a in range(N):
        for b in range(N):ref[a,b,i,(i+a)%N]=root[(b*(i+d*a))%N]
    return M,ref
def kick(W,N):
    A=np.zeros((N,N),complex); r={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
    for a in (-1,0,1):
        for k in range(-9,10):
            z=((-3-4j*a)*r.get(k,0) if a else
              100*r.get(k,0)+2000*(abs(k)==7)-400*(k==0)
                  +5j*(r.get(k+1,0)-r.get(k-1,0)))
            if z:A+=z/4000*W[a%N,k%N]
    check(err(A,A.conj().T),"native_stress_kick_hermitian")
    lam,V=np.linalg.eigh(A)
    return (V*np.exp(1j*.013*N*lam))@V.conj().T
def coeffs(W,X,N):return np.einsum('abij,ij->ab',W.conj(),X)/N
for N in (5,7,9,11,13,17):
    I=np.eye(N);M,W=native(N)
    ks=kick(W,N)
    for U in (M,ks@M):
        dat=[I]; seg=[]
        for t in range(118):
            a=int(rng.integers(N));b=int(rng.integers(N))
            seg.append(W[a,b]@U);dat.append(seg[-1]@dat[-1])
        ground=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
        ground*=math.sqrt(N)/np.linalg.norm(ground)
        for start in (0,12,31,76,108):
            T=range(start,start+4);delta=0.;Y=[dat[t] for t in T]
            for t in T:
                prod=I
                for s in range(t+1,max(T)+1):
                    prod=seg[s-1]@prod
                    check(err(prod,dat[s]@dat[t].conj().T),"chronological_segment")
                    delta=max(delta,float(np.max(abs(coeffs(W,prod,N)))))
                    for j in range(4):
                        a,b,c,d=map(int,rng.integers(N,size=4))
                        z1=W[a,b].conj().T@dat[t]; z2=W[c,d].conj().T@dat[s]
                        z3=W[(a-c)%N,(b-d)%N]
                        check(err(abs(np.vdot(z1,z2))/N,abs(np.trace(z3@prod))/N),"two_date_raw_overlap")
            for mix in ((1.,I),(1.,ground),(.38,ground)):
                theta,B=mix; h1=[coeffs(W,y@B.conj().T,N) for y in Y]
                h0=[coeffs(W,y,N) for y in Y]
                p=[theta*abs(a)**2+(1-theta)*abs(b)**2 for a,b in zip(h1,h0)]
                for v in p:check(err(v.sum(),1),"mixed_density_parseval")
                for k in (1,2,4):
                    labels=[np.argsort(v.ravel())[-k:] for v in p]
                    J=np.array([(W[label//N,label%N].conj().T@y).reshape(-1)/math.sqrt(N)
                                  for w,y in zip(labels,Y) for label in w]).T
                    G=J.conj().T@J; ev,P=np.linalg.eigh(G); K=4*k; aa=(K-1)*delta
                    mass=sum(test.flat[l] for w,test in zip(labels,p) for l in w)
                    check(max(abs(ev-1))<aa+2e-9 and mass<=ev[-1]+2e-9,"adaptive_full_gram")
                    if aa<.99999:
                        polar=(J@P/np.sqrt(ev))@P.conj().T
                        cost=aa/(1+math.sqrt(1-aa)); actual=np.linalg.norm(J-polar,2)
                        check(actual<=cost+2.e-9 and err(polar.conj().T@polar,np.eye(K)),"polar_register")
                        check(max(1-abs(np.diag(polar.conj().T@J))**2)<=actual**2+2.e-9,"one_measurement_error")
r=17
for n in range(1,21):
    N=41**n
    if n>1:
        small=N//41
        c=((2-r*r)//small*pow(2*r,-1,41))%41;r+=c*small
    check((r*r-2)%N==0 and math.gcd(2*r+3,N)==1,"exact_lift")
    for j in (0,1,2,-1,3,41,N//3,N//5,2*N-1):
        check((3*r*j+4*j-(2*r+3)*r*j)%N==0,"exact_cat_line")
        for l in (0,1,2,-1,41,N//5):
            check(((r*j)*l-j*(r*l))%N==0,"exact_raw_cocycle")
for N in (3,5,7,9,11,13,15,17,19,21):
    C=(1,0,0,1)
    for j in range(1,13):
        a,b,c,d=C; C=3*a+4*c,3*b+4*d,2*a+3*c,2*b+3*d
        a,b,c,d=C; det=(a-1)*(d-1)-b*c
        kernel=sum(( (a-1)*x+b*y )%N==0 and ( c*x+(d-1)*y )%N==0
                   for x in range(N) for y in range(N))
        check(abs(det)%kernel==0,"exact_bare_fixed_kernel")
N=41;M,W=native(N);r=17
P=sum(W[(r*j)%N,j] for j in range(N))/N
check(err(np.trace(P),1) and err(P@P,P) and err(P.conj().T,P),"bare_stabilizer_projection")
check(err(M@P@M.conj().T,P),"bare_stabilizer_invariant")
target=np.zeros((N,N));q=np.arange(N);target[(r*q)%N,q]=1./N
for t in (0,1,2,7,11,29,53,123):
    observed=abs(coeffs(W,np.linalg.matrix_power(M,t)@(math.sqrt(N)*P),N))**2
    for a in range(N):
        check(err(observed[a],target[a]),"sharp_detector_exact_profile")
print(json.dumps({"status":"PASS","checks":dict(sorted(counts.items())),"largest_numerical_equality_error":float(f"{worst:.2e}")},sort_keys=True))
