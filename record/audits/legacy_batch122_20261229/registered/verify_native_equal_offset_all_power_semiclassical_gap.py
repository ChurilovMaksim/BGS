#!/usr/bin/env python3
"""Finite constituent controls for the native all-power semiclassical gap.

Tests direct Weyl aliasing, scaled Moyal generator, a quantized pure-position
kick Egorov sign and cubic error, native first-jet tangent spanning and exact
all-power monitor loss. Tests and Lean guards do not prove the uniform
asymptotic semiclassical argument or numerically resolve the tiny physical kick.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from collections import defaultdict
from itertools import product
from math import floor
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def W(n,a,b):
    js=np.arange(n,dtype=np.int64)
    inv2=pow(2,-1,n)
    out=np.zeros((n,n),dtype=complex)
    out[js,(js+a)%n]=(-1)**(a*b)*np.exp(2j*np.pi*((b*(js+inv2*a))%n)/n)
    return out


def tensor_w(n,k):
    return np.kron(W(n,k[0],k[1]),W(n,k[2],k[3]))


def nhs(x,n):
    return np.linalg.norm(x,'fro')/n


def alias():
    rng=np.random.default_rng(5155); max_defect=0.; cases=0
    for n in (5,9,13):
        for _ in range(10):
            coeff={}
            for _ in range(100):
                k=tuple(int(a) for a in rng.integers(-3*n,3*n+1,size=4))
                coeff[k]=coeff.get(k,0)+complex(*rng.normal(size=2))/(1+sum(x*x for x in k))**1.5
            out=np.zeros((n*n,n*n),complex); ar=defaultdict(complex)
            for k,c in coeff.items():
                out+=c*tensor_w(n,k)
                r=tuple((a+n//2)%n-n//2 for a in k)
                g=tuple((a-b)//n for a,b in zip(k,r))
                parity=sum(g[i]*r[i+1]+g[i+1]*r[i]+g[i]*g[i+1] for i in (0,2))
                ar[r]+=c*((-1)**parity)
            expected=np.sqrt(sum(abs(c)**2 for c in ar.values()))
            l2=np.sqrt(sum(abs(c)**2 for c in coeff.values()))
            h3=np.sqrt(sum((1+sum(x*x for x in k))**3*abs(c)**2 for k,c in coeff.items()))
            defect=abs(nhs(out,n)-expected)
            require(defect<1e-12,'direct finite Weyl alias phase')
            require(abs(nhs(out,n)-l2)<=120*n**-3*h3+1e-12,'dimension-four alias norm inequality')
            max_defect=max(max_defect,defect);cases+=1
    # Number of four-dimensional aliases on the infinity-norm shell of radius m.
    for m in range(1,100):
        require((2*m+1)**4-(2*m-1)**4==64*m**3+16*m<=80*m**3,'alias shell algebra')
    return {'matrix_cases':cases,'max_abs_alias_hs_defect':max_defect}


def moyal():
    rng=np.random.default_rng(5156);max_ratio=0.; count=0
    # Full tensor symplectic multipliers, including both shore signs.
    for n in (1009,100003,1000000007):
        K=floor(n**.65)
        for _ in range(20000):
            k=rng.integers(-250,251,size=4)
            l=rng.integers(-K,K+1,size=4)
            om=int(k[0])*int(l[1])-int(k[1])*int(l[0])+int(k[2])*int(l[3])-int(k[3])*int(l[2])
            if not om:
                continue
            u=np.pi*om/n
            # Stable Taylor check for exceptionally small arguments.
            remainder=abs(u*u*u*(-1/6+u*u/120-u**4/5040)) if abs(u)<1e-3 else abs(np.sin(u)-u)
            ratio=remainder/(abs(u)**3/6)
            require(ratio<=1.00001,'uniform cubic Moyal remainder')
            count+=1; max_ratio=max(max_ratio,float(ratio))
    # Exact first derivatives for the native backward mixed and position jets.
    w=(-4,3);w2=(-24,17);k=(7,-5)
    om=lambda a,b:a[0]*b[1]-a[1]*b[0]
    require(om(w,k)==-1 and om(w2,k)==1 and om(w2,(-4,3))==-4,'native signed jet multipliers')
    return {'cases':count,'maximum_cubic_ratio':max_ratio}


def position_egorov():
    # A pure-position proxy kick has an exact midpoint formula, useful as a
    # finite sign and scaling control separate from the full native proof.
    t=.17;results=[]
    for n in (101,401,1601,6401,25601):
        a=floor(n**.65);j=np.arange(n)
        midpoint=(j+a/2)/n
        h0=np.cos(2*np.pi*j/n);h1=np.cos(2*np.pi*(j+a)/n)
        quantum=np.exp(1j*n*t*(h0-h1))
        hp=-2*np.pi*np.sin(2*np.pi*midpoint)
        classical=np.exp(-1j*t*a*hp)
        err=float(np.linalg.norm(quantum-classical)/np.sqrt(n))
        require(err<=t*(2*np.pi)**3*a**3/(24*n**2)+1e-11,'pure-position cubic Egorov with correct sign')
        wrong=float(np.linalg.norm(quantum-np.exp(1j*t*a*hp))/np.sqrt(n))
        require(wrong>0.5,'opposite phase sign negative control')
        results.append([n,a,err,err*n*n/(a**3)])
    return results


def tangent_span():
    # Literal leading coefficients after the exact direct stripe normalization.
    # Matrix includes real/imag of both grouped H_j and the two isolated modes,
    # together with the relative linear field. The mixed character phases can
    # be removed by rotating each of its real/imag row pairs, so their phase
    # may be set to 1 without altering singular values.
    w=np.array([-4,3]);k=np.array([7,-5])
    J=lambda p:np.array([-p[1],p[0]],float)
    v=J(w);u=J(k);zero=np.zeros(2)
    require(np.array_equal(5*w+3*k,[1,0]) and np.array_equal(7*w+4*k,[0,1]),'exact integral primitive reconstruction')
    phases=np.exp(2j*np.pi*np.arange(121)/121)
    perturb=np.exp(1j*np.linspace(-.01,.01,41))
    x0=np.concatenate((phases,np.array([1+0j])))
    y0=np.concatenate((phases,((99-20j)/101)*perturb))
    mn=10.;count=0
    for x,y in product(x0,y0):
        rows=[np.concatenate((v,-v)),np.concatenate((u,zero)),np.concatenate((zero,-u))]
        for j,r in ((1,(99+20j)/101),(2,-1)):
            a=np.concatenate((x**j*v,-r*y**j*v))
            rows.extend([a.real,a.imag])
        sv=float(np.linalg.svd(np.array(rows),compute_uv=False)[-1])
        require(sv>1e-4,'native normalized ideal fields span full four-dimensional tangent')
        mn=min(mn,sv);count+=1
    # Both first two ratio conditions cannot fail at once; one exceptional
    # phase makes the first field redundant but not the second.
    q=(99-20j)/101
    require(abs(1-(99+20j)*q/101)<1e-14 and abs(1+q*q)>1,'phase detection negative control')
    return {'cases':count,'minimum_singular_value':mn}


def all_power_monitor():
    rng=np.random.default_rng(5157);worst=0.;cases=0
    for n in (3,5):
        d=n*n;j=np.arange(n);offsets=(j[:,None]-j[None,:]).ravel()%n
        mask=offsets[:,None]==offsets[None,:]
        d0=np.diag(np.exp(2j*np.pi*offsets/n))
        for _ in range(20):
            U,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*mask
            X=X/np.linalg.norm(X,'fro')
            V=lambda x:U@x@U.conj().T
            Y=V(X)*mask;Z=V(Y)*mask
            l1=np.linalg.norm(V(X)-Y,'fro');l2=np.linalg.norm(V(Y)-Z,'fro')
            L=1-np.linalg.norm(Z,'fro')**2
            require(abs(L-(l1*l1+l2*l2))<1e-12,'two step projection identity')
            for j in (1,2):
                uj=np.linalg.matrix_power(U,j);D=uj.conj().T@d0@uj
                for m in range(n):
                    Dm=np.linalg.matrix_power(D,m)
                    defect=np.linalg.norm(X@Dm-Dm@X,'fro')
                    require(defect<=2*(l1+l2)+1e-12,'whole subgroup loss bound no m factor')
                    worst=max(worst,float(defect/np.sqrt(L)));cases+=1
    return {'all_power_cases':cases,'maximum_defect_over_sqrt_loss':worst}


if __name__=="__main__":
    print(json.dumps({'alias':alias(),'moyal':moyal(),'pure_position_egorov':position_egorov(),
                      'ideal_tangent_span':tangent_span(),'full_subgroup_monitor':all_power_monitor(),
                      'status':'PASS'},sort_keys=True))
