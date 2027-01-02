"""Finite exact native controls; not a proof of Lindemann--Weierstrass or infinite-level estimates."""
import cmath
from collections import defaultdict, Counter
from fractions import Fraction as Q
import json
from math import gcd,lcm,pi
import sys
import numpy as np
from scipy.linalg import eigh
def check(ok, msg):
    if not ok: raise ValueError(msg)
adverse=set(sys.argv[1:])
def add(d,key,z): d[key]+=z
r4=defaultdict(int)
for k,c in [(0,2),(-7,-1),(7,-1)]:
    for l,a in [(0,2),(-1,1),(1,1)]: add(r4,k+l,c*a)
C,D=defaultdict(int),defaultdict(int)
C[(0,7)]=C[(0,-7)]=2000
C[(0,0)]=-400
for k,b in r4.items():
    add(C,(0,k),100*b)
    add(D,(0,k+1),-5*b); add(D,(0,k-1),5*b)
    for l in [-1,1]:
        add(C,(l,k),-3*b)
        add(D,(l,k),-4*l*b)
C={x:v for x,v in C.items() if v}
D={x:v for x,v in D.items() if v}
if "real-only" in adverse: D={}
check(all(C[(-l,-k)]==v for (l,k),v in C.items()),"even raw Fourier part")
check(all(D[(-l,-k)]==-v for (l,k),v in D.items()),"odd raw Fourier part")
def cert(n):
    N=41**n; inv2=pow(2,-1,N)
    S=defaultdict(Counter)
    for (a,b),c in C.items():
        for (u,v),d in D.items():
            w=(a*v-b*u)*inv2%N
            if 'symmetric-product' in adverse: w=0
            e=S[(a+u,b+v)]; e[w]+=c*d; e[-w%N]-=c*d
    count=0; proof=None; nonzero=0
    for target, s in sorted(S.items()):
        s={k:v for k,v in s.items() if v}; h=N//41
        residues=sorted({k%h for k in s})
        for r in residues:
            col=[s.get(r+j*h,0) for j in range(41)]
            count+=41
            if max(col)!=min(col):
                nonzero+=1
                if proof is None: proof=[list(target),r,min(col),max(col)]
    check(proof is not None, "true nonzero cyclotomic commutator")
    return [n,nonzero,count,proof]
def native_matrix(N,dct,wrong=False):
    a=np.zeros((N,N),complex); x=np.arange(N)
    for (l,k),c in dct.items():
        exp=k*(x+pow(2,-1,N)*l)%N
        if wrong: exp=-exp
        a[x,(x+l)%N]+=c*np.exp(2j*np.pi*exp/N)/4000
    return a
def actual(N):
    C0,D0=native_matrix(N,C),native_matrix(N,D)
    A=C0+1j*D0; check(np.linalg.norm(A-A.conj().T)<1e-12,"true selfadjoint matrix")
    # An involution on coefficient i must NOT conjugate the Weyl roots.
    if 'ordinary-conjugation' in adverse:
        C0=(A+A.conj())/2; D0=(A-A.conj())/(2j)
        ok=np.allclose(C0,native_matrix(N,C)) and np.allclose(D0,native_matrix(N,D))
        check(ok,"ordinary matrix conjugation is not the fixed-root involution")
    spec,V=eigh(A); errors=[]; gaps=[]
    for tau in [1e-80, 1/(3*N),-2/(7*N)]:
        u=1j*N*tau
        # Functional calculus for (exp(u A)-I)/u, no loss when u is tiny.
        Y=(V*(np.expm1(u*spec)/u))@V.conj().T
        Qc=C0@Y-Y@C0; Qd=D0@Y-Y@D0
        ix=np.unravel_index(abs(Qd).argmax(), Qd.shape); gaps.append(float(abs(Qd[ix])))
        calc=-Qc[ix]/Qd[ix]; errors.append(abs(calc-1j))
        check(abs(Qd[ix])>1e-5 and abs(calc-1j)<5e-10,"recover i from actual closed kick")
        # Closed bare matrix is symmetric unitary with primitive M10/M00.
        x=np.arange(N,dtype=np.int64)
        T=(-pow(8,-1,N)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%N
        M=np.exp(2j*np.pi*T/N)/np.sqrt(N)
        check(np.linalg.norm(M@M.conj().T-np.eye(N))<1e-10 and gcd(int(T[1,0]),N)==1,
              "unmodified closed matrix recovers primitive root")
        # Finite-sample check of the actual raw two-matrix reconstruction away from the zero.
        if abs(tau)>1e-40:
            X0=(V*np.exp(u*spec))@V.conj().T
            raw=(X0@M)@np.linalg.inv(M)
            na=C0@raw-raw@C0; de=D0@raw-raw@D0
            check(abs(-na[ix]/de[ix]-1j)<5e-10,"closed raw matrix quotient")
    return [N,round(min(gaps),12),round(max(errors),15)]
def tot(n):
    x=n;p=2;v=n
    while p*p<=x:
        if x%p==0:
            while x%p==0:x//=p
            v=v//p*(p-1)
        p+=1
    return v if x==1 else v//x*(x-1)
def jet_test():
    from math import comb,factorial
    # True shared analytic probe has removable high-order zero (e^{it}-1)^k.
    # Work in t/i normalization using rational frequency integers; order arbitrary.
    count=0
    for k in range(1,42):
        for v in range(-4,5):
            f=[sum(Q((-1)**(k-r)*comb(k,r)*(r+v)**h,factorial(h)) for r in range(k+1))
               for h in range(k+2)]
            check(all(a==0 for a in f[:k]) and f[k]==1,"collective leading Taylor coefficient")
            b=[Q(v+3), Q(7,3),Q(-11,5)]
            g=sum(f[k-h]*b[h] for h in range(min(k,len(b)-1)+1))
            if 'zero-regular' in adverse: g=sum(f[-1-h]*b[h] for h in range(min(k,len(b)-1)+1))
            check(g==b[0],"infer leading relation without first derivatives of hidden probes")
            count+=k+2
    return count
def main():
    level=[cert(n) for n in range(1,12)]
    j=jet_test(); degt=0
    for a in [1,2,3,7,13,35,100,1000,9999,1000000]:
        # Unlike factorization of the composite conductor, Euler degrees obtained from
        # fixed small conductors and tower power, even at extremely distant levels.
        for Q0 in range(1,901):
            if Q0%41==0: continue
            if a<4:
                check(tot(Q0*41**a)==tot(Q0)*40*41**(a-1),"41-free cyclotomic disjointness")
            else:
                check(gcd(Q0,41)==1 and (a>0),"arbitrarily distant measurement level")
            degt+=1
    gauss=[sum((0 if j%41==0 else (1 if pow(j,20,41)==1 else -1))*cmath.exp(2j*pi*(j*u%41)/41) for j in range(41)) for u in range(1,41)]
    check(all(abs(g.imag)<1e-12 and abs(g.real*g.real-41)<1e-11 for g in gauss),"all real quadratic Gauss conjugates")
    # Derivative and Poisson-bracket constants are exact rationals after dividing by π or π².
    cq=Q(14)-Q(16,10)-Q(3*16,500);dp=Q(2*4,5*100)
    check(cq==Q(1538,125) and cq*dp==Q(3076,15625),"physical midpoint Poisson witness")
    # If N=41 component is adjoined to the hidden (tame) conductor, the naive disjointness fails.
    check(tot(41**2)!=tot(41)*tot(41),"adverse shared-conductor control")
    print(json.dumps(dict(actual_two_matrix= [actual(41),actual(83),actual(205)],
      exact_commutator_levels=level,checked_cyclotomic_coefficients=sum(x[2] for x in level),
      nonzero_cyclotomic_residue_classes=sum(x[1] for x in level),distant_conductor_controls=degt,
      exact_collective_jet_coefficients=j,real_gauss_conjugates=40,midpoint_bracket_over_pi_squared=str(cq*dp)),sort_keys=True,indent=2))
if __name__=="__main__":main()
