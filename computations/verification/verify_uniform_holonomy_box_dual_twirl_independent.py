#!/usr/bin/env python3
"""Independent finite normalized dual-twirl and centered-lattice/near-central controls."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
import itertools
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
import math
import numpy as np
getcontext().prec=85
def ck(v,s):
    if not v:raise ArithmeticError(s)
def weyl(n,a,b):
    x=np.arange(n);W=np.zeros((n,n),complex)
    W[x,(x+a)%n]=np.exp(2j*np.pi*(b*(x+a*pow(2,-1,n))%n)/n)
    return W
def unitary(rng,n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def norm1(x):return np.linalg.svd(x,compute_uv=False).sum()/len(x)
def test_twirl():
    rng=np.random.default_rng(411621);cnt=0
    for n in (3,5,9,13):
        V=np.array([weyl(n,a,b) for a,b in itertools.product(range(n),repeat=2)]);nt=n*n
        A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A/=np.linalg.norm(A,2)
        D0=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));D0/=np.linalg.norm(D0,2)
        for family in (V,V@unitary(rng,n),np.array([np.eye(n),unitary(rng,n)]),np.array([unitary(rng,n) for _ in range(7)])):
            deltas=[]
            for W in family:
                M2=np.einsum('ij,sjk,kl->sil',A.conj().T,V,D0.conj().T)
                c=np.trace(V@W,axis1=-2,axis2=-1);d=np.trace(M2@W,axis1=-2,axis2=-1)
                target=np.trace(W@A@W.conj().T@D0)/n
                ck(abs(np.dot(c,d.conj())/nt-target)<3e-13,'normalized dual Parseval two contractions, non-Hermitian')
                main=np.mean(np.trace(V@D0@V.conj().transpose(0,2,1)@A,axis1=-2,axis2=-1))/n
                ck(abs(main-np.trace(A)*np.trace(D0)/nt)<3e-13,'exact ordinary Weyl main twirl')
                deltas.append(target-main);cnt+=2
            phi=np.mean(family@A@family.conj().transpose(0,2,1),axis=0)-np.trace(A)/n*np.eye(n)
            S,s,T=np.linalg.svd(phi);dual=T.conj().T@S.conj().T
            ck(abs(np.trace(phi@dual)/n-norm1(phi))<3e-13,'S∞→normalized S1 duality actual phase choice');cnt+=1
            if len(family)==nt:
                ck(norm1(phi)<2e-13,'complete unitary one-design')
            else:
                ck(norm1(phi)>.01,'incomplete small family counterexample to automatic depolarizer')
            cnt+=1
            Z=unitary(rng,n);lhs=np.mean([np.linalg.norm(W@Z-Z@W)**2/n for W in family]);rhs=2-2*np.real(np.mean([np.trace(W@Z@W.conj().T@Z.conj().T)/n for W in family]))
            ck(abs(lhs-rhs)<2e-13,'no extra N in commutator duality');cnt+=1
            for s0 in (0.,.04,.25,.71,2.1):
                P=np.array([[abs(np.vdot(a,W)/n)**2 for a in V] for W in family]);coords=np.array(list(itertools.product(range(n),repeat=2)));delta=4*(np.sin(np.pi*coords[:,0]/n)**2+np.sin(np.pi*coords[:,1]/n)**2)
                for W,row in zip(family,P):
                    c=sum(np.linalg.norm(W@t-t@W)**2/n for t in (weyl(n,1,0),weyl(n,0,1)))
                    ck(abs(np.dot(row,delta)-c)<4e-13,'anchor energy frequencies')
                    if c<=s0*s0+3e-14:ck(np.sum(row[delta<=4*s0*s0+1e-14])>=.75-1e-12,'two-anchor Markov mass');cnt+=1
    return cnt
def matmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def powmat(a,k):
    b=[[1,0],[0,1]]
    for _ in range(k):b=matmul(b,a)
    return b
def matvec(a,x):return [sum(a[i][j]*x[j] for j in range(2)) for i in range(2)]
def lattice():
    count=0;B=[[3,2],[4,3]];lam=3+2*D(2).sqrt();v=1/lam
    S=[[(D(lam if i==j else 0)-D(B[i][j]))/(lam-v) for j in range(2)] for i in range(2)];G=[[2*S[i][j]-(i==j) for j in range(2)] for i in range(2)]
    for m in (8,12,20,34,52):
        Bm=powmat(B,m);Bm[0][0]-=1;Bm[1][1]-=1
        a,b=Bm[0];c,d=Bm[1];det=a*d-b*c;inv=[[F(d,det),F(-b,det)],[F(-c,det),F(a,det)]]
        val=lam**(-m//2)/(1-lam**(-m));mid=powmat(B,m//2)
        ck(abs(val**(-2)-D(abs(det)))<D('1e-38'),'reciprocal determinant of actual skew packet')
        seen=set()
        for l in itertools.product(range(-3,4),repeat=2):
            x=matvec(mid,matvec(inv,[-z for z in l]))
            z=[D(t.numerator)/D(t.denominator) for t in x];expected=[val*t for t in matvec(G,l)]
            ck(max(abs(t-s) for t,s in zip(z,expected))<D('1e-57'),'actual balanced finite shift sign and both adapted coordinates');count+=1
            k=tuple(t%1 for t in x);ck(k not in seen,'complete injective local lattice')
            seen.add(k);ck(all(v.denominator==1 for v in matvec(Bm,x)),'compatible true finite group integer');count+=1
    return count
def fractional():
    count=0;rng=np.random.default_rng(411622)
    for n in (9,25,41,83):
        k=np.arange(-(n//2),n//2+1);j=np.arange(n);X=np.exp(2j*np.pi*k[:,None]*j/n)
        for t in (0.,1.,.017,.371,.999):
            d=(X.conj().T@np.exp(2j*np.pi*k*t/n))/n
            ck(np.max(np.abs(X@d-np.exp(2j*np.pi*k*t/n)))<4e-13,'same finite fractional multiplier, both-grid exact identity')
            ck(np.abs(d).sum()<8*math.log(2*n),'Lebesgue Fourier multiplier l1 logarithmic');count+=1
    return count
if __name__=='__main__':print('PASS: independent complex dual-twirl and near-central frequency guards',test_twirl(),'; balanced true finite shift and grid reciprocity',lattice(),'; fractional diagonal corridor norm checks',fractional(),'; no scalar-pin inference')
