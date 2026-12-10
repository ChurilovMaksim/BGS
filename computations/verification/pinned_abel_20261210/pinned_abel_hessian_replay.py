#!/usr/bin/env python3
"""Exact finite window plus independent binary64 Hessian-vs-resolvent replay.

Windows use integer/rational arithmetic. The independent small-N Hessians
are diagnostics, not interval eigenvalue certificates. Environment: numpy,
OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1.
"""
from fractions import Fraction as Q
from math import gcd
import json
import numpy as np

def ck(p,msg):
    if not p:
        raise ArithmeticError(msg)

def pell(r):
    h,v=1,0
    for _ in range(r):
        h,v=h+2*v,h+v
    return h,v

def exact_checks():
    peak=0
    tail=0
    R4={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
    R=lambda k:R4.get(k,0)
    for l in (-1,0,1):
        for k in range(-9,10):
            x=(2000*(abs(k)==7)+100*(R(k)-4*(k==0))) if l==0 else -3*R(k)
            y=(-5*(R(k-1)-R(k+1))) if l==0 else -4*l*R(k)
            if l==0 and abs(k)==7:
                peak+=abs(x)+abs(y)
            else:
                tail+=abs(x)+abs(y)
    ck((Q(peak,4000),Q(tail,4000),Q(peak+tail,4000))==(Q(9,10),Q(143,500),Q(593,500)),"raw coefficient budgets")
    ck(Q(9,20)-Q(tail,4000)>Q(4,25) and 9*Q(peak+tail,4000)<11,"velocity constants")
    ck(Q(8,625)*256**2-121>=Q(256**2,100),"velocity lower bound at threshold")
    rows=[]
    tests=0
    for r in range(3,202,2):
        N,v=pell(r)
        ck(N*N-2*v*v==-1 and N%2 and gcd(N,v)==1,"Pell parametrization")
        # Powers of the actual 2x2 cat modulo N: separate integer verification
        # of every kernel size, not enumeration at these gigantic dimensions.
        a,b,c,d=1,0,0,1
        for j in range(1,r+1):
            a,b,c,d=(3*a+4*c)%N,(3*b+4*d)%N,(2*a+3*c)%N,(2*b+3*d)%N
            f=gcd(1-a,b,c,1-d)
            if f:
                k=abs((1-a)*(1-d)-b*c)//f
                size=gcd(N,f)*gcd(N,k)
            else:
                size=N*N
            gd=pell(gcd(r,j))[0]
            ck(size==gd*gd and (j==r or 4*gd**3<=N),"nonreturn multiplicity")
            tests+=1
        ok=(N>=256*r and N**2>=8*r**3 and N**3>=57600*r**5 and
            N**7>=115200*r**5*10**80 and 819200*N*N*r*r<=10**80)
        if ok:
            bnd=Q(N**5,6400*r*r*10**160)
            # Output a directed rational lower bound rounded down to six places.
            rows.append((r,N,(10**6*bnd).__floor__()))
    ck([r for r,n,b in rows]==list(range(37,92,2)),"physical window on tested index range")
    ck(rows[-1][2]>85_807*10**6 and rows[-2][2]>13_330_000,"absolute decreases")
    return {'odd_Pell_indices_checked':'3..201','integer_kernel_checks':tests,
            'window':{'first_index':37,'last_index':91,'count':len(rows)},
            'last_two_rows_[r,N,guaranteed_decrease_in_micro_units_floor]':rows[-2:]}

def model(n):
    j=np.arange(n)
    z=np.exp(2j*np.pi*j/n)
    c7=np.cos(14*np.pi*j/n)
    rr=(1-c7)*(1+np.cos(2*np.pi*j/n))
    A=np.diag(c7+rr/10+rr*np.sin(2*np.pi*j/n)/100-0.1).astype(complex)
    inv2,inv8=pow(2,-1,n),pow(8,-1,n)
    for l in (-1,1):
        A[j,(j+l)%n]=rr[(j+inv2*l)%n]*(-3-4j*l)/1000
    x=j[:,None];y=j[None,:]
    M=z[(-inv8*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n)
    return A,M

def dense_check(n,r):
    A,M=model(n)
    I=np.eye(n)
    q=np.exp(-2/n)
    # First route: differentiate a finite Hilbert--Schmidt resolvent twice.
    P=np.kron(M,M.conj())
    C=1j*n*(np.kron(A,I)-np.kron(I,A.T))
    R=np.linalg.inv(np.eye(n*n)-q*P)
    Y=q*C@P
    dd=(np.trace(R@(C@Y)@R)+2*np.trace(R@Y@R@Y@R)).real/(n*n)
    # Independent route: eigenspace projectors from the r-clock, then the
    # Abel sine/cosine sums on its level pairs. Do not select unstable
    # eigenvectors inside a repeated level of M before diagonalizing its block A.
    phase=np.angle(np.trace(np.linalg.matrix_power(M,r))/n)
    M=M*np.exp(-1j*phase/r)
    powers=[np.linalg.matrix_power(M,k) for k in range(r)]
    Qs=[];mu=[];ind=[]
    for l in range(r):
        project=sum(np.exp(-2j*np.pi*l*k/r)*p for k,p in enumerate(powers))/r
        s,U=np.linalg.eigh((project+project.conj().T)/2)
        U=U[:,s>0.5]
        if U.shape[1]==0:
            continue
        v,V=np.linalg.eigh(U.conj().T@A@U)
        Qs.append(U@V);mu.extend(v);ind.extend([l]*len(v))
    V=np.column_stack(Qs);mu=np.array(mu);ind=np.array(ind)
    ck(len(mu)==n and np.max(np.abs(V.conj().T@V-I))<1e-12,"blocks")
    w=np.exp(2j*np.pi*ind/r)
    x=w[:,None]*w[None,:].conj()
    z=q*x
    H=np.real(z*(1+z)/(1-z)**3)
    J=np.imag(z/(1-z)**2)
    beta=np.zeros(n)
    Aeb=V.conj().T@A@V
    for a in range(n):
        b=ind!=ind[a]
        beta[a]=np.imag(np.sum(np.abs(Aeb[a,b])**2*(w[a]+w[b])/(w[a]-w[b])))
    split=np.sum(-(mu[:,None]-mu[None,:])**2*H)+2*np.sum(beta*J.sum(axis=1))
    # Finite-pinned independently measured half-Hessians are recorded by
    # pinned_abel_replay.py at 200 decimal digits; N=7 is analytically scalar.
    checks={3:0.5675026771418643,5:1.8094890300716624,7:0.,9:7.945415181268705,
            13:23.504475150483918,15:-136.01006466316541,21:95.61676032018797}
    ck(abs(dd-split)<max(1e-8,abs(dd)*2e-10),"Hessian routes disagree")
    ck(abs(dd/2-checks[n])<max(1e-8,abs(dd)*2e-10),"high-precision cross-check")
    return {'N':n,'clock_period':r,'resolvent_half_Hessian':dd/2,
            'abs_Hessian_disagreement':abs(dd-split)}

if __name__=='__main__':
    print(json.dumps(exact_checks()),flush=True)
    for n,r in ((3,4),(5,6),(7,3),(9,12),(13,14),(15,12),(21,12)):
        print(json.dumps(dense_check(n,r)),flush=True)
