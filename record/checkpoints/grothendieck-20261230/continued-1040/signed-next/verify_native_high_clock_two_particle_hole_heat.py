#!/usr/bin/env python3
"""Exact finite determinant and exponent-shell checks for high-clock heat.
No physical heat stationarity or trace limit is tested."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json

def det(M):
    M=[list(map(Q,row)) for row in M]
    n=len(M); sign=1; v=Q(1)
    for k in range(n):
        pivot=next((i for i in range(k,n) if M[i][k]),None)
        if pivot is None:return Q(0)
        if pivot!=k:M[k],M[pivot]=M[pivot],M[k];sign=-sign
        a=M[k][k];v*=a
        for i in range(k+1,n):
            c=M[i][k]/a
            for j in range(k+1,n):M[i][j]-=c*M[k][j]
            M[i][k]=0
    return sign*v

def exponents(N,m,j,k):
    q=list(range(N))
    q[j]+=m;q[k]-=m
    return q
def sign_sort(q):
    return (-1)**sum(x>y for i,x in enumerate(q) for y in q[i+1:])
def shell(N,m):
    D={}
    for j in range(N):
        for k in range(N):
            if j==k:continue
            q=exponents(N,m,j,k)
            qsort=tuple(sorted(q))
            assert len(set(q))==N and qsort not in D
            D[qsort]=(sign_sort(q),Q(m*(m+j-k),N))
    return D

det_cases=0; D_cases=0
for N in range(1,7):
    for m in range(N,2*N+3):
        z=[Q(2*i+1,2*i+2) for i in range(N)]
        ground=det([[x**j for j in range(N)] for x in z])
        p=lambda k:sum(x**k for x in z)
        values={}
        for j in range(N):
            for k in range(N):
                if j!=k:
                    q=exponents(N,m,j,k)
                    values[j,k]=det([[x**l for l in q] for x in z])/ground
        assert sum(values.values())==p(m)*p(-m)-N
        D=N*(p(m)*p(-m)-m)+(p(-m)*sum(p(k)*p(m-k) for k in range(1,m))+
            p(m)*sum(p(-k)*p(k-m) for k in range(1,m)))/2
        assert sum((m+j-k)*v for (j,k),v in values.items())==D
        det_cases+=1; D_cases+=1

shell_cases=0; overlap_cases=0
for N in range(1,31):
    data={m:shell(N,m) for m in range(N,3*N+1)}
    for m,A in data.items():
        assert len(A)==N*(N-1)
        for sig,(sign,lam) in A.items():
            assert Q(m*(m-N+1),N)<=lam<=Q(m*(m+N-1),N)
            shell_cases+=1
        for n,B in data.items():
            shared=set(A)&set(B)
            if m==n:
                assert len(shared)==N*(N-1)
            else:
                d=abs(m-n)
                assert len(shared)==max(N-d,0)
                for sig in shared:
                    assert A[sig][0]*B[sig][0]==-1
                    assert A[sig][1]==B[sig][1]==Q(m*n,N)
            overlap_cases+=1
print(json.dumps({
 'exact_determinant_ratio_identities':det_cases,
 'exact_full_Ward_derivative_identities':D_cases,
 'excitation_rate_and_signature_cases':shell_cases,
 'exact_cross_clock_overlap_tables':overlap_cases,
 'scope':'finite algebra and integer signature covariance; actual initial spectrum not evaluated'
},sort_keys=True,indent=2))
