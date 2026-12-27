#!/usr/bin/env python3
"""Read-only replay of finite algebra guards for galois-all-twists.md.
Python standard library suffices. --numerical adds an optional independent
dense-matrix check at N=41 for the derivative at s=0; it is not an
evaluation of the fixed physical statistic or an asymptotic test."""
from collections import defaultdict
from fractions import Fraction as Q
import argparse

P = 41
WIT = [(3,3,1),(4,5,7),(5,3,19),(6,1,9),(7,5,9),(8,45,1),
       (9,1,1),(10,25,5),(11,5,11),(12,1,15),(13,5,5),
       (14,3,7),(15,9,1),(16,5,5),(17,1,1),(18,5,11),
       (19,3,5),(20,1,189),(21,35,15)]
E = {2:100,72:-50,98:900,128:-50,71:3,97:6,127:3}

def guards():
    assert pow(6,40,P)==1 and pow(6,20,P)!=1 and pow(6,8,P)!=1
    assert [n for n,_,_ in WIT] == list(range(3,22))
    for n,g4,g5 in WIT:
        N=P**n
        omega=pow(6,N//P,N)
        for d,g in [(4,g4),(5,g5)]:
            z=pow(omega,40//d,N)
            assert pow(z,d,N)==1 and all(pow(z,j,N)!=1 for j in range(1,d))
            r=7*g*z%N
            assert g%2 and g%P and 1000*g<N and N<3*r<2*N
    K=10**7
    assert 5*(14*K)**4<P**21 and P**4<=K<P**5
    assert 14*K<2**28 and 15*K*(14*K)**28<P**147
    assert Q(1,12000)-Q(2*2006,9*K)>Q(1,40000)
    N=P**3
    assert Q(9,10)-1250*(Q(2,1000)+Q(1,2*N))**2>Q(8949,10000)
    assert Q(3798,1000)-102*(Q(3,2000)+Q(1,2*N))>Q(364,100)
    assert Q(8949,10000)+Q(4,5)*Q(364,10000)>Q(924,1000)
    assert -Q(11,10)+Q(28,N)<-Q(109959,100000)
    assert Q(924,1000)+Q(109959,100000)>Q(2023,1000)

def coefficient_replay():
    # Aggregate the REAL parts of the literal generator Fourier table.
    # The imaginary diagonal terms pair to zero at equal b^2. The two
    # hopping directions have mutually conjugate coefficients.
    r={0:Q(1)}
    for j,c in [(1,Q(1,2)),(7,-Q(1,2)),(6,-Q(1,4)),(8,-Q(1,4))]:
        r[j]=r[-j]=c
    agg=defaultdict(Q)
    for b in range(-9,10):
        rb=r.get(b,Q(0))
        agg[2*b*b]+=Q(int(abs(b)==7),2)+rb/10-Q(int(b==0),10)
        for a in [-1,1]:
            agg[2*b*b-a*a]+=rb*Q(-3,1000)
    anti={k:int(1000*(agg[k]-agg[-k])) for k in range(1,163) if agg[k]!=agg[-k]}
    assert anti==E and all(j%P for j in E)
    assert E[98] > sum(abs(d) for j,d in E.items() if j!=98)
    assert len({k%P for j in E for k in [j,-j]})==14
    assert 2*len(E)*2 < P

def root2(n):
    r,N=17,41
    for _ in range(1,n):
        r=next(r+t*N for t in range(P) if ((r+t*N)**2-2)%(N*P)==0)
        N*=P
    return r

def exact_fold(n):
    N=P**n; T=5*(N//P); T0=T//P; r=root2(n); lam=(3+2*r)%N
    assert pow(lam,T,N)==1 and pow(lam,T//P,N)!=1 and pow(lam,T//5,N)!=1
    kap={}
    for a in range(T):
        if a%5:
            v=pow(lam,a,N)
            kap[a]=(v+1)*pow(4*r*(v-1),-1,N)%N
    assert len(set(kap.values()))==4*(N//P)
    assert all(kap[-a%T]==-k%N for a,k in kap.items())
    # Omit the common scalar 16/N^2 in the filter.
    W=[0]*T
    for m in range(5*N//4,7*N//4+1):
        W[m%T]+=m*max(0,N-abs(4*m-6*N))**2
    fiber=[1+j*T0 for j in range(4)]
    assert len({kap[a]%(N//P) for a in fiber})==1
    read=[W[a]-W[-a%T] for a in fiber]
    assert read[3]-3*read[2]+3*read[1]-read[0]!=0
    coeff=defaultdict(int)
    for a,k in kap.items():
        val=W[a]-W[-a%T]
        for j,d in E.items():
            coeff[j*k%N]+=d*val
    L=N//P
    assert any(coeff[k]!=coeff[k+L] for k in range(N-L) if k%P)
    return read

def direct_dense():
    import numpy as np
    # Exhaust all 40 twist labels at this finite size. By design this
    # test uses literal Jacobi and metaplectic entries, not the proof's
    # Fourier-support evaluation, on the left side.
    N=P; h=pow(2,-1,N); inv8=pow(8,-1,N)
    x=np.arange(N,dtype=np.int64); X=x[:,None]; Y=x[None,:]
    ker=-inv8*(3*X*X-2*X*Y+3*Y*Y)
    worst=0.
    for u in range(1,41):
        q=(u*x%N)/N
        c=np.cos(14*np.pi*q)
        diag=c-.1+(1-c)*(1+np.cos(2*np.pi*q))*(.1+np.sin(2*np.pi*q)/100)
        mid=(u*(x+h)%N)/N
        rr=(1-np.cos(14*np.pi*mid))*(1+np.cos(2*np.pi*mid))
        A=np.diag(diag.astype(complex)); A[x,(x+1)%N]=(-3-4j)*rr/1000
        A[(x+1)%N,x]=(-3+4j)*rr/1000
        M=np.exp(2j*np.pi*((u*ker)%N)/N)/np.sqrt(N)
        V=np.eye(N,dtype=complex)
        for m in range(1,12):
            V=V@M
            actual=-2*m*np.imag(np.trace(A@V)*np.conj(np.trace(V)))
            if m%5:
                z=pow(37,m,41); k=(z+1)*pow(4*17*(z-1),-1,41)%41
                pred=-2*m*sum(d/1000*np.sin(2*np.pi*((u*k*j)%N)/N) for j,d in E.items())
            else:
                pred=0.
            worst=max(worst,abs(actual-pred))
    assert worst<2.e-10, worst
    return worst

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--numerical",action="store_true")
    args=ap.parse_args()
    guards(); coefficient_replay()
    print("19 two-order witness rows; packet, height and Fourier guards; exact native derivative coefficients: PASS")
    for n in (2,3):
        print(f"N=41^{n}, four odd-fold integer values:",exact_fold(n))
    if args.numerical:
        print("Dense N=41, all twists, m=1..11: max absolute derivative residual",direct_dense())
