#!/usr/bin/env python3
"""Independent prefix-only exact suffix, conditional channel/Choi, and finite spacing/coding guards."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from fractions import Fraction as F
import math
import numpy as np
from scipy.linalg import expm
def ck(v,s):
    if not v:raise ArithmeticError(s)
def herm(rng,n):a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (a+a.conj().T)/2
def basis(n):
    x=np.arange(n);Z=np.exp(2j*np.pi*x/n);out=[]
    for a,b in product(range(n),repeat=2):
        W=np.zeros((n,n),complex);W[x,(x+a)%n]=Z**b;out.append(W)
    return out
def run():
    rng=np.random.default_rng(411655);ct=0
    for n in (2,3):
        W=basis(n);d=n*n;I=np.eye(n).ravel(order='F')/np.sqrt(n);P=np.outer(I,I.conj())
        V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        for k in (1,2,3):
          for eps in (.003,.01):
            H=[herm(rng,n) for _ in range(k+2)];H=[x/max(1,np.linalg.norm(x,2)) for x in H]
            for a,b in ((0,1),(len(W)-1,0),(2%len(W),3%len(W))):
                later=(a,b)
                U=[expm(1j*(.4*np.sin((i+1)*sum(later[i-k:])))*H[i])@W[later[i-k]] for i in range(k,k+2)]
                suffix=U[0]@U[1]  # strongly perturbed, intentionally not approximated by fresh design
                mean=np.zeros((d,d),complex);gram=np.zeros((d,d),complex)
                for pre in product(range(len(W)),repeat=k):
                    labels=pre+later;Y=np.eye(n,dtype=complex)
                    for i in range(k):
                        Vj=np.linalg.matrix_power(V,i+1);base=Vj@W[pre[i]]@Vj.conj().T
                        T=expm(1j*eps*np.sin(sum((j+2)*x for j,x in enumerate(labels[i:])))*H[i])@base
                        Y=Y@T
                    # Final chart correction sees ALL labels, small uniformly.
                    Y=expm(1j*eps*np.cos(sum(labels))*H[-1])@Y@suffix
                    mean+=np.kron(Y.conj(),Y);v=np.array([np.trace(w@Y) for w in W]);gram+=np.outer(v,v.conj())
                mean/=len(W)**k;gram/=len(W)**k
                op=np.linalg.norm(mean-P,2)
                ck(op<=2*(k+1)*eps+2e-12,'conditional precise prefix only, later perturbations arbitrary')
                ck(np.linalg.norm(gram-np.eye(d),2)<=n*n*op+2e-12,'actual trace Gram amplification after conditioning')
                ct+=1
    # Extra widened gaps do not consume a macroscopic fraction even with huge constants: exact integer lengths.
    for n in (41**10,41**20,41**40):
        H=math.log(3+2*math.sqrt(2));R=n*13;D=8;m=n;k=math.ceil((D+6)*math.log(n)/math.log(8))
        g=math.ceil((2*math.log(R)+10*math.log(math.log(2*n)))/H+3)
        gs=math.ceil((2*math.log(R)+(2*D+18)*math.log(2*n))/H+3);G=gs+7
        s=1+(m-G-k*(gs-g))//g;span=(s-1)*g+k*(gs-g)
        ck(s>k and span<=m-G<span+g,'exact maximal critical chronology with prefix cost')
        ck(k*(gs-g)<1000*(math.log(n))**2,'extra widened O(log² N) finite tariff');ct+=1
    return ct
if __name__=='__main__':print('PASS: independent actual-shaped conditional full design with exact rough suffix and finite widened-prefix guards',run())
