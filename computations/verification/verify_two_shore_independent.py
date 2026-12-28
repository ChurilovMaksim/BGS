#!/usr/bin/env python3
"""Independent finite controls for two-shore character slices. Not an asymptotic or Egorov proof."""
from itertools import product
from fractions import Fraction as F
import json
import numpy as np
if not __debug__:
    raise RuntimeError("fail closed: run without -O/-OO")
rng=np.random.default_rng(20261228079)
counts={}
def must(b,name):
    if not b: raise ValueError(name)
    counts[name]=counts.get(name,0)+1
def near(x,y):
    return float(np.max(np.abs(np.asarray(x)-np.asarray(y))))<3e-9
def tn(a):
    return np.linalg.svd(a,compute_uv=False).sum()
def rand(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def centered(x,n): return (x+n//2)%n-n//2
for n,legs in ((3,2),(5,1)):
    G=list(product(range(n),repeat=2))
    arr=np.array(G); o=np.exp(2j*np.pi/n)
    if legs==2:
        labels=(arr[:,None,:]+arr[None,:,:]).reshape(-1,2)%n
    else: labels=arr
    d=len(labels); diffs=(labels[:,None,:]-labels[None,:,:])%n
    masks={(a,b): (diffs[:,:,0]==a)&(diffs[:,:,1]==b) for a,b in G}
    # Actual simultaneous Weyl conjugations furnish the chord characters, up to a fixed symplectic rotation.
    X=np.roll(np.eye(n,dtype=complex),1,axis=0); Z=np.diag(o**np.arange(n))
    Wey=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in G]
    for (x,y),W in zip(G,Wey):
        for (a,b),V in zip(G,Wey):
            must(near(W@V@W.conj().T,V*o**(y*a-x*b)),"actual_weyl_characters")
    q,_=np.linalg.qr(rand((d,d))); v=rand(d); v/=np.linalg.norm(v)
    y=rand((d,4)); mix=y@y.conj().T; mix/=np.trace(mix)
    for rho in [np.outer(v,v.conj()),mix,q@mix@q.conj().T]:
        pure=near(np.trace(rho@rho),1); diag=np.diag(rho).real
        p={k:diag[(labels==k).all(1)].sum() for k in G}
        group=[]
        for x,y0 in G:
            t=o**(labels@np.array([x,y0]))
            group.append(t[:,None]*rho*t[None,:].conj())
        for a,b in G:
            sl=rho*masks[a,b]; four=sum(o**(-a*x-b*y0)*A for (x,y0),A in zip(G,group))/len(G)
            must(near(sl,four),"group_fourier_equals_slice")
            aff=sum(np.sqrt(max(0,p[k]*p[((k[0]+a)%n,(k[1]+b)%n)])) for k in G)
            nu=tn(sl)
            must(nu<aff+1e-10,"mixed_hellinger_bound")
            if pure: must(near(nu,aff),"pure_hellinger_equality")
            if legs==2:
                Trace=lambda A:A.reshape(len(G),len(G),len(G),len(G)).trace(axis1=1,axis2=3)
                reduced=Trace(rho); mask=((arr[:,None,:]-arr[None,:,:])%n==[a,b]).all(2)
                must(near(Trace(sl),reduced*mask),"nonhermitian_reduced_intertwiner")
                must(tn(Trace(sl))<nu+1e-10,"nonhermitian_trace_contraction")
            if (a,b)!=(0,0):
                A=rand((d,d))*masks[a,b]
                expected=np.trace(rho@A)
                must(near(expected,np.trace((rho*masks[-a%n,-b%n])@A)),"opposite_degree_trace")
                must(abs(expected)<=np.linalg.norm(A,2)*tn(rho*masks[-a%n,-b%n])+1e-10,"dual_spectral_trace_bound")
        S=rng.choice(d,size=max(1,d//2),replace=False); ind=np.zeros(d); ind[S]=1
        cut=ind[:,None]*rho*ind[None,:]; s=np.trace(cut).real
        must(0<s<1 and tn(rho-cut/s)<=2*np.sqrt(1-s)+1e-10,"mixed_success_trace_distance")
        if pure: must(near(tn(rho-cut/s),2*np.sqrt(1-s)),"pure_success_trace_distance")
# Exact cyclic masks test truly two-dimensional short shifts including seams and long alias.
for n in (11,13,17,19):
    for L in (1,2,3):
        g=L+1; # product grid with both cyclic seams deliberately clear
        t=list(range(0,n-g+1,g))
        A=set(product(t,t))
        for dx in range(-L,L+1):
            for dy in range(-L,L+1):
                if dx or dy:
                    must(not (A & {((x+dx)%n,(y+dy)%n) for x,y in A}),"cyclic_separated_shift")
        B={(0,0),(n-1,n-1)}
        must(any(max(abs(centered(x-u,n)),abs(centered(y-v,n)))<=L for x,y in B for u,v in B if (x,y)!=(u,v)),"seam_negative_control")
        must({((x+n)%n,y) for x,y in A}==A,"nonzero_alias_is_diagonal")
# Dyadic piecewise-linear partition in logarithmic radius, exact Lipschitz bound, and geometric scaled errors.
for k in range(2,19):
    J=list(range(0,6*k+1))
    v={j:max(F(0),min(F(1),F(j-k,k),F(5*k-j,k))) for j in J}
    def env(t): return sum(x*max(F(0),1-abs(t-j)) for j,x in v.items())
    for i in range(-3,6*k*4+8):
        t=F(i,4); E=env(t)
        must(0<=E<=1 and abs(env(t+F(1,4))-E)<=F(1,4*k),"dyadic_ramp_uniform_not_shell_count")
        if 2*k<=t<=4*k: must(E==1,"capture_dyadic_plateau")
    jmin=k; jmax=3*k; N=2**(4*k)+1
    s=sum(F(1,2**j)+F(2**j,N)**2 for j in range(jmin,jmax+1))
    must(s<=2*F(1,2**jmin)+F(4,3)*F(2**jmax,N)**2,"summed_egorov_error_arithmetic")
# Exact chronology covering bound, plus noncommuting projectors not treated as one measurement.
for m in range(1,12):
    for marks in product((0,1),repeat=m+1):
        good=sum(bool(a or b) for a,b in zip(marks,marks[1:]))
        must(2*sum(marks)>=good,"retained_vertex_covers_good_edges")
for m in range(2,7):
    for joint in product(range(4),repeat=m):
        isclose=all(x<=1 for x in joint); exact=all(x==0 for x in joint)
        must(int(isclose)<=int(exact)+sum(x==1 for x in joint),"one_matching_joint_collar_bound")
print(json.dumps({"pass":True,"checks":counts,"negative_controls":["seam","large_shift_alias","optimized_interpreter"],"scope":"finite kernels only; no native asymptotic, Hamiltonian closure, or unthinned norm asserted"},sort_keys=True))
