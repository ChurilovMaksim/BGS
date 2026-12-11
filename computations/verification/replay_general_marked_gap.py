#!/usr/bin/env python3
"""Finite dense verification of the optimized marked-gap formula."""
from math import gcd
import json
import numpy as np
from scipy.linalg import expm

T=((2,1,1,1),(3,2,4,3),(3,-4,-2,3),(1,1,3,4),(3,1,5,2))
G={(1,0):.35,(-1,0):.35,(0,1):.13+.04j,(0,-1):.13-.04j,
   (1,-1):.06+.025j,(-1,1):.06-.025j}

def ck(x,m):
    if not x: raise ArithmeticError(m)
def run(t,n):
    a,b,c,d=t;z=c;r=a+d-2
    k1,k2=1-d,a-1;ck((a*k1+b*z,c*k1+d*z)==(k2,z),'exact one-flight carrier')
    M=n//gcd(n,r);pred=1/(M*np.sin(np.pi/(2*M)))**2
    js=np.arange(n);X,Y=np.meshgrid(js,js,indexing='ij')
    bare=np.exp(2j*np.pi*((pow(2*c,-1,n)*(-a*X*X+2*X*Y-d*Y*Y))%n)/n)/np.sqrt(n)
    v=(js+z/2)/n
    bs=np.sign(np.cos(np.pi*r*js/n))*np.exp(1j*np.pi*(k1+k2)*v)
    B=np.zeros((n,n),dtype=complex);B[js,(js+z)%n]=bs
    a0=abs(np.trace(B.conj().T@bare.conj().T@B@bare)/n)
    ck(abs(a0-pred)<2e-13,'bare finite optimum')
    rng=np.random.default_rng(515)
    for i in range(13):
        vtest=np.zeros((n,n),dtype=complex)
        vtest[js,(js+z)%n]=np.exp(2j*np.pi*rng.random(n))
        ck(abs(np.trace(vtest.conj().T@bare.conj().T@vtest@bare)/n)<=pred+2e-13,'random mask finite bound')
    A=np.zeros((n,n),dtype=complex)
    for (p,q),value in G.items():
        w=np.zeros((n,n),dtype=complex);w[js,(js+q)%n]=np.exp(2j*np.pi*p*(js+q/2)/n)
        A+=value*w
    comm=float(np.linalg.svd(A@B-B@A,compute_uv=False).sum())
    tau=1e-5;U=expm(1j*n*tau*A)@bare
    aa=abs(np.trace(B.conj().T@U.conj().T@B@U)/n)
    ck(abs(aa-a0)<=tau*comm+3e-13,'actual Duhamel bound')
    return dict(T=t,N=n,distinct_fourier_grid=M,bare=a0,exact_formula=float(pred),kicked=aa,trace_norm_commutator=comm)

if __name__=='__main__':
    cs=[run(t,n) for t in T for n in (3,5,7,9,13,15,17) if gcd(n,t[2])==1]
    print(json.dumps(dict(scope='exact algebraic branch test and independent binary64 finite matrix calculations; no asymptotic inference',cases=cs),indent=2))
