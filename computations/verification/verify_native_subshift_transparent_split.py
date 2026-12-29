#!/usr/bin/env python3
"""Independent algebraic and genuine small-N physical checks of fb1e1efd.
Manufactured rational packet blocks are not the true infinite-dimensional
corrected packet, and no finite simulation proves the FUP."""
import sys
if sys.flags.optimize or not __debug__:
    raise RuntimeError("Run ordinary Python without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from math import gcd
import json
rng=Random(202612292208)
def need(x,msg):
    if not x: raise ArithmeticError(msg)
def plus(A,B):return tuple(tuple(u+v for u,v in zip(a,b))for a,b in zip(A,B))
def mul(A,B):return tuple(tuple(sum(u*v for u,v in zip(a,b))for b in zip(*B))for a in A)
def neg(A):return tuple(tuple(-u for u in a)for a in A)
def inv(A):
    a,b=A[0];c,d=A[1];t=F(1,a*d-b*c)
    return ((d*t,-b*t),(-c*t,a*t))
def four(a,b,c,d):return tuple(tuple(x)+tuple(y)for x,y in tuple(zip(a,b))+tuple(zip(c,d)))
def split(A):return tuple(tuple(tuple(row[j:j+2])for row in A[i:i+2])for i,j in [(0,0),(0,2),(2,0),(2,2)])
def inf(A):return max(sum(abs(v) for v in row)for row in A)
def I(n):return tuple(tuple(F(int(i==j))for j in range(n))for i in range(n))
Z=((F(0),F(0)),(F(0),F(0)));E=I(2)
def ranmat(k):return tuple(tuple(F(rng.choice([-1,0,1]),k)for i in range(2))for j in range(2))
def shears(T,X):
    L=four(E,Z,T,E);U=four(E,X,Z,E)
    return mul(L,U),mul(four(E,neg(X),Z,E),four(E,Z,neg(T),E))
def blocks():
    ctrl=ret=periods=wrongs=noncomm=0;worst=F(0)
    Vs=[E,((0,-1),(1,0)),((0,1),(1,0)),((1,0),(0,-1)),((F(3,5),F(-4,5)),(F(4,5),F(3,5)))]
    for k in (21,51,101):
        N=k*k
        for d in (3,5,8,11):
            T=[ranmat(50*k)for _ in range(d)];X=[ranmat(50*k)for _ in range(d)]
            pair=[shears(t,x)for t,x in zip(T,X)]
            V=[rng.choice(Vs)for _ in range(d)];D=[plus(v,ranmat(10*N))for v in V]
            S=[ranmat(10)for _ in range(d)]
            A=[];C=[];H=[];L=[];P=I(4);PE=I(2);PS=I(2)
            for j in range(d):
                a=mul(pair[j][0],mul(four(D[j],Z,Z,S[j]),pair[j-1][1]));A.append(a)
                b,c,l,h=split(a);C.append(c);L.append(l);H.append(h)
                need(inf(c)<F(1,100) and inf(l)<F(1,100) and inf(h)<F(4,10),"native-type offdiagonal margins")
                need(plus(b,mul(c,T[j-1]))==D[j],"forward effective matrix")
                need(mul(plus(l,mul(h,T[j-1])),inv(D[j]))==T[j],"forward graph with noncommuting inverse right")
                need(plus(h,neg(mul(T[j],c)))==S[j],"stable compression")
                need(plus(neg(mul(inv(D[j]),c)),mul(inv(D[j]),mul(X[j],S[j])))==X[j-1],"future stable graph")
                if mul(inv(D[j]),plus(l,mul(h,T[j-1])))!=T[j]:wrongs+=1
                P=mul(a,P);PE=mul(D[j],PE);PS=mul(S[j],PS);ctrl+=5
            need(P==mul(pair[-1][0],mul(four(PE,Z,Z,PS),pair[-1][1])),"exact same endpoint periodic similarity")
            for j in range(d):
                head=C[j];ds=E;reverse=E;res=Z
                for span in range(1,8):
                    i=(j-span)%d
                    ds=mul(inv(D[i]),ds);reverse=mul(reverse,inv(D[i]))
                    conn=mul(head,L[i]);worst=max(worst,F(N)*inf(conn))
                    need(inf(conn)<=F(1,N)*(span+1)**2*F(2,5)**max(span-3,0),"return majorant")
                    res=plus(res,mul(conn,ds));head=mul(head,H[i])
                    need(plus(res,mul(head,mul(T[(i-1)%d],ds)))==mul(C[j],T[(j-1)%d]),"ordered finite-tail Volterra")
                    if ds!=reverse:noncomm+=1
                    ret+=2
            periods+=1
    need(wrongs>20 and noncomm>20,"negative controls not separating rates")
    return dict(periods=periods,graph_and_shear_checks=ctrl,connected_majorants_and_tail_identities=ret,relative_return_ceiling=str(worst),wrong_side_witnesses=wrongs,wrong_inverse_order_witnesses=noncomm)
def schedules():
    nvalid=dates=blocks=rows=0
    for m in range(2,13):
        for bits in product(range(2),repeat=m):
            for d in range(1,min(5,m)+1):
                sums=[sum(bits[(i+j)%m] for j in range(d))for i in range(m)]
                if min(sums,default=0)<=0:continue
                nvalid+=1
                for st in range(m):
                    stop=next(k for k in range(d)if bits[(st+k)%m])
                    need(0<=stop<d,"specified future eligible time")
                    back=next(k for k in range(d)if bits[(st-k)%m])
                    need(0<=back<d,"actual inverse chronological time")
                    dates+=2
                for length in (m-1,m,m+1,2*m+1):
                    need(sum(bits[j%m] for j in range(length))>=length//d,"true packing lower")
                    blocks+=1
    for q in range(2,48):
        for r in range(q):
            row=[j*(r*q+1)%(q*q)for j in range(q)]
            need(len(set(row))==q and gcd(r*q+1,q*q)==1,"full shifted DFT row separation")
            for j,k in combinations(range(q),2):
                diff=(row[k]-row[j])%(q*q)
                need(min(diff,q*q-diff)>=1 and (diff%q)==k-j,"pair changes may be arbitrary")
                rows+=1
    return dict(legal_cyclic_schedules=nvalid,forward_and_adjoint_eligible_date_checks=dates,packing_checks=blocks,all_pair_shifted_row_checks=rows)
def genuine_guiding():
    import mpmath as mp
    mp.mp.dps=111
    one=mp.mpf(1);ii=mp.j
    def add(a,b):
        out=a.copy()
        for k,v in b.items():out[k]=out.get(k,0)+v
        return out
    def times(a,r):return {k:r*v for k,v in a.items()}
    def conv(a,b):
        out={}
        for (u,v),x in a.items():
            for (p,q),y in b.items():
                k=(u+p,v+q);out[k]=out.get(k,0)+x*y
        return out
    name=lambda a,b,c:{(a,b):c}
    ident=name(0,0,one)
    cos=lambda a,b:add(name(a,b,one/2),name(-a,-b,one/2))
    sin=lambda a,b:add(name(a,b,-ii/2),name(-a,-b,ii/2))
    phase=(-3+4j)/mp.mpf(5)
    r=conv(add(ident,times(cos(7,0),-1)),add(ident,cos(1,0)))
    shifted=add(name(0,1,mp.conj(phase)/2),name(0,-1,phase/2))
    coeff=add(add(cos(7,0),times(ident,-one/10)),conv(r,add(add(times(ident,one/10),times(sin(1,0),one/100)),times(shifted,one/100))))
    mn=mp.inf;mx=mp.mpf(0);count=negc=levels=0
    for N in (3,5,7,9,11):
        z=[mp.exp(2*mp.pi*ii*j/N)for j in range(N)]
        inv2=pow(2,-1,N);inv8=pow(8,-1,N)
        def T(a,b):
            out=mp.matrix(N)
            for x in range(N):out[x,(x+a)%N]=z[(b*(x+inv2*a))%N]
            return out
        gen=mp.matrix(N)
        for (k,l),v in coeff.items():gen+=v*T(l,k)
        eye=mp.eye(N);M=mp.matrix(N)
        norm=lambda x:max(abs(v)for v in x)
        need(norm(gen-gen.H)<mp.mpf('1e-108'),"literal Hermitian generator")
        for x,y in product(range(N),repeat=2):M[x,y]=z[(-inv8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
        tau=mp.mpf('1e-80');kick=ii*tau*N*gen
        U=(eye+kick+kick*kick/2)*M
        need(mp.mnorm(kick,'inf')**3<mp.mpf('1e-230'),"cubic omitted Taylor error")
        dist=norm(U-M);need(dist>mp.mpf('1e-82'),"literal nonzero quantum kick not rounded away")
        mn=min(mn,dist);need(norm(U.H*U-eye)<mp.mpf('1e-107'),"true guiding unitarity at precision")
        P=eye.copy();neutral=eye.copy();scalar=one;previous=None
        for j in range(12):
            a,b=(j*j+1)%N,(2*j+1)%N
            V=(((-1)**(a*b))*T(a,b))*U
            k=mp.mpf(3)/4 if j%3==2 else one;scalar*=k
            P=(k*V)*P;neutral=V*neutral
            err=norm(P.H*P-(scalar**2)*eye);mx=max(mx,err)
            need(err<mp.mpf('1e-105') and norm(P-scalar*neutral)<mp.mpf('1e-106'),"literal quantum transparent and syndetic constant losses")
            if previous is not None and norm(previous*V-V*previous)>mp.mpf('1e-3'):negc+=1
            previous=V;count+=1
        levels+=1
    need(negc>30,"physical chronological order matters")
    return dict(odd_physical_levels=levels,physical_chronological_checks=count,noncommuting_genuine_witnesses=negc,smallest_nonbare_kick=mp.nstr(mn,8),worst_Gram_error=mp.nstr(mx,8),decimal_precision=mp.mp.dps)
print(json.dumps(dict(source_sha256='fb1e1efd0c7f6b9e4548ed592e82ceade76c5cc7e72e981eefd198f0b5e0f138',packet_finite_exact=blocks(),schedules_and_fourier=schedules(),native_physical=genuine_guiding(),boundary="Manufactured rational transfer not a computation of the true infinite corrected packet; physical probes use the literal fixed kick and actual odd-N Weyl signs.",status="PASS"),indent=2))
