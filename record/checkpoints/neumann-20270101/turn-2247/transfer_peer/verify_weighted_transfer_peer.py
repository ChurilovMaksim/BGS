#!/usr/bin/env python3
"""Independent exact Gaussian-rational functional calculus; randomized generative Gram and critical-scale controls."""
import hashlib,json,collections,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from sympy.polys.domains import QQ_I as Z, QQ
C=collections.Counter()
def check(n,p):
    if not p:raise RuntimeError('failed '+n)
    C[n]+=1
def g(x,y=0):return Z(QQ(x),QQ(y))
def star(z):return Z(z.x,-z.y)
i=g(0,1);z=g(0);o=g(1);I=(o,z,z,o)
add=lambda a,b:tuple(x+y for x,y in zip(a,b))
dif=lambda a,b:tuple(x-y for x,y in zip(a,b))
sc=lambda s,a:tuple(s*x for x in a)
adj=lambda a:(star(a[0]),star(a[2]),star(a[1]),star(a[3]))
def mm(a,b):return tuple(a[2*r]*b[c]+a[2*r+1]*b[2+c] for r in range(2) for c in range(2))
def prod(*args):
    v=I
    for a in args:v=mm(v,a)
    return v
det=lambda a:a[0]*a[3]-a[1]*a[2]
inv=lambda a:sc(o/det(a),(a[3],-a[1],-a[2],a[0]))
pd=lambda a:(adj(a)==a and a[0].x>0 and det(a).x>0)
def get(B,R,c,r):
    A=sc(o/g(2),prod(R,add(I,sc(i,B)),R));S=add(A,adj(A));L=mm(inv(R),adj(A));H=mm(adj(L),L);raw=dif(I,A)
    check('contraction',pd(dif(I,mm(adj(raw),raw))))
    check('metric',H==prod(A,inv(S),adj(A)) and S==mm(R,R))
    check('L_order',L==sc(o/g(2),mm(dif(I,sc(i,B)),R)))
    t=sc(-o,mm(inv(adj(A)),A))
    v=sc(-o,mm(add(I,sc(i,B)),inv(dif(I,sc(i,B)))))
    check('similarity_order',t==prod(inv(R),v,R))
    s=(o-r)**2/((o-c)*(o-star(c)))
    # independent computation in raw nonunitary T coordinates of Dirac, no diagonalization
    ft=sc((o-r)**2,inv(mm(dif(I,sc(c,t)),dif(I,sc(star(c),inv(t))))))
    old=add(sc(s,I),mm(H,dif(ft,sc(s,I))))
    P=dif(sc(o+c,I),sc(i*(o-c),B));K=sc(o-r,mm(dif(I,sc(i,B)),inv(P)));KL=mm(K,L)
    alt=add(sc(s,dif(I,H)),mm(adj(KL),KL))
    check('whitened_gram_exact',alt==old and old==adj(old))
    if c==r:
        alpha=(o-r)**2/r;hpar=inv(add(inv(H),sc(alpha,inv(S))))
        check('centered_parallel_exact',dif(I,old)==hpar)
        # independent completing-square form for Hermitian (possibly noncommuting) H,S
        q=sc(o/alpha,S);hvar=dif(H,prod(H,inv(add(H,q)),H))
        check('ordered_variational',hvar==hpar)
    if mm(H,ft)!=mm(ft,H):
        check('wrong_order_exposed',old!=add(sc(s,I),mm(dif(ft,sc(s,I)),H)))
    return (P,K,L,old)
for e in range(1,11):
    R=(o/g(3+e%3),z,z,o/g(8+e));B=(g(F(e,9)),g(F(1,5),F(1+e%4,7)),g(F(1,5),-F(1+e%4,7)),g(-F(1,6)))
    Bp=add(B,(g(F(-1,4)),g(F(1,3),F(-1,9)),g(F(1,3),F(1,9)),g(F(e,11))))
    E=dif(Bp,B)
    for r0 in [F(1,2),F(11,13),F(100,101)]:
        r=g(r0)
        for unit in [o,g(F(3,5),F(4,5)),g(F(3,5),F(-4,5))]:
            c=r*unit
            P,K,L,G=get(B,R,c,r);Pp,Kp,Lp,Gp=get(Bp,R,c,r)
            f=-g(2)*i*c*(o-r)
            delta=mm(dif(Kp,K),L);check('ordered_weighted_resolvent',delta==sc(f,prod(inv(Pp),E,inv(P),L)))
            check('relative_order',delta==sc(f/(o-r),prod(inv(Pp),E,inv(dif(I,sc(i,B))),K,L)))
            if delta!=sc(f,prod(E,inv(Pp),inv(P),L)):
                C['swapped_E_rejected']+=1
# Entirely different comparison route: generate contractions as finite known spectral dilations.
rng=np.random.default_rng(14010921); NORM=lambda v: np.linalg.norm(v,'fro');OP=lambda v:np.linalg.norm(v,2)
TR=lambda v:np.linalg.svd(v,compute_uv=False).sum()
def hermroot(M):
    s,v=np.linalg.eigh((M+M.conj().T)/2)
    if min(s)<-2e-8: raise RuntimeError('negative')
    return (v*np.sqrt(np.maximum(s,0)))@v.conj().T
def unit(d):
    u,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));return u
def gener(d,fix,r,c):
    # Analytic stationary dilation: on moving complement from arbitrary positive known H and unitary V;
    # then include independently oriented fixed subspace and auxiliary-codomain alignment.
    b=d-fix; idb=np.eye(b,dtype=complex); idd=np.eye(d,dtype=complex)
    u=unit(b); hs=(u*rng.uniform(.25,.95,b))@u.conj().T
    v=unit(b); ph=rng.uniform(.25,6,b); V=(v*np.exp(1j*ph))@v.conj().T
    A=hs@(idb-V)@hs;S=A+A.conj().T;R=hermroot(S);Ri=np.linalg.inv(R);B=Ri@((A-A.conj().T)/1j)@Ri;L=Ri@A.conj().T
    s=(1-r)**2/abs(1-c)**2; ft=(v*((1-r)**2/abs(1-c*np.exp(1j*ph))**2))@v.conj().T
    target=s*(idb-hs@hs)+hs@ft@hs
    U=unit(d);J=unit(d)
    def both(M,scalar): # include fixed physical subspace
        x=scalar*idd.copy();x[:b,:b]=M;return U@x@U.conj().T
    target=both(target,s);d0=both(hermroot(idb-hs@hs),1);L=J@both(L,0);B=J@both(B,891.)@J.conj().T
    P=(1+c)*idd-1j*(1-c)*B;pi=np.linalg.inv(P);K=(1-r)*(idd-1j*B)@pi
    y=np.vstack((np.sqrt(s)*d0,K@L))
    check('mixed_fixed_and_alignment',NORM(target-y.conj().T@y)<3e-8*(1+NORM(target)))
    return target,B,L,d0,pi,K,s
for n in [2,3,4]:
    d=n*n
    for k in range(18):
        r=1-1/(23+k);c=r*np.exp(1j*((k%5)-2)*(1-r));a=gener(d,k%3,r,c);b=gener(d,(k+1)%3,r,c);G,B,L,D,Pi,K,s=a;Gp,Bp,Lp,Dp,Pip,Kp,_=b;E=Bp-B
        weighted=2*r*(1-r)*OP(Pip)*NORM(E@Pi@L)
        rel=2*r*abs(1-c)/((1+r)*(1-r))*OP(E@np.linalg.inv(np.eye(d)-1j*B))*NORM(K@L)
        check('relative_and_weighted',NORM((Kp-K)@L)<=min(weighted,rel)+1e-8)
        err=np.sqrt(s)*NORM(D-Dp)+NORM(L-Lp)+weighted
        check('benchmark_gram_bound',TR(Gp-G)<=(2*np.sqrt(float(G.trace().real))+err)*err+1e-8)
        pt=lambda Q:np.trace(Q.reshape(n,n,n,n),axis1=1,axis2=3)
        check('trace_preserving_partial_trace',TR(pt(Gp-G))<=TR(Gp-G)+1e-8)
        I0=np.eye(n);aa=.73;mm0=lambda Q:np.linalg.inv(I0+aa*pt(Q));v=mm0(G);vp=mm0(Gp)
        check('reciprocal',TR(v-vp)<=aa*TR(G-Gp)+1e-8)
        # Interleaved chronological powers with a different sensor, normalized trace cannot cost extra N.
        j=unit(n);y=j@v@j.conj().T;yp=j@vp@j.conj().T
        check('normalized_sensor_product',abs(np.trace(v@y@v-vp@yp@vp))/n<=3*aa*TR(G-Gp)/n+1e-9)
# Exact scalar adverse arrays. Use N square for rational sqrtN phases.
ad=[]
for m in [3,5,11,47,131,401]:
    N=m*m;r=F(N-1,N);fc=lambda b:(1-r)**2*(1+b*b)/((1+r)**2+(1-r)**2*b*b)
    f0=fc(0); f1=fc(m);f2=fc(2*m)
    check('no_benchmark',1-f0>F(99,100))
    check('phase_threshold',0 < N*f1<1 and 0<N*f2<2 and F(1,2)<N*(f2-f1)<1)
    check('defect_threshold',F(29,10)<3*(1-f0)<3)
    check('orientation_threshold',F(3,10)<2*(fc(N)-f0)<F(1,2))
    ad.append({"N":N,"no_benchmark":float(1-f0),"E_boundary":float(N*(f2-f1)),"D_boundary":float(3*(1-f0)),"orientation":float(2*(fc(N)-f0))})
print(json.dumps({"source_sha256":"72e1e9843080b229212f58d16612e12897914228975a24557f482ab3e775f548","controls":dict(sorted(C.items())),"total":sum(C.values()),"adverse":ad},sort_keys=True,indent=2))
