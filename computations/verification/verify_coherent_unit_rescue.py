"""Finite exact native centered-kick power support and physical unit rescue."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from math import isqrt
from itertools import permutations
import numpy as np
from scipy.linalg import expm


def field(N):
    p=4*N+1
    while p==5 or any(p%d==0 for d in range(2,isqrt(p)+1)):p+=4*N
    def order(x,n):return pow(x,n,p)==1 and all(pow(x,d,p)!=1 for d in range(1,n) if n%d==0)
    return p,next(g for g in range(2,p) if order(g,N)),next(g for g in range(2,p) if order(g,4))


def rank(rows,p):
    A=[list(row) for row in rows];r=0
    for j in range(len(A[0])):
        ix=next((i for i in range(r,len(A)) if A[i][j]),None)
        if ix is None:continue
        A[r],A[ix]=A[ix],A[r]
        A[r]=[t*pow(A[r][j],-1,p)%p for t in A[r]]
        for k in range(r+1,len(A)):
            s=A[k][j];A[k]=[(a-s*b)%p for a,b in zip(A[k],A[r])]
        r+=1
        if r==len(A):return r
    return r


def raw(N,m):
    p,root,ii=field(N);h=pow(2,-1,N);i8=pow(8,-1,N);g=range(N)
    e=lambda k:pow(root,k%N,p)
    q=lambda a,b:a*pow(b,-1,p)%p
    cos=lambda k:q(e(k)+e(-k),2)
    sin=lambda k:q(e(k)-e(-k),2*ii)
    r=lambda k:(1-cos(7*k))*(1+cos(k))%p
    def mat(f):return [[f(i,j)%p for j in g] for i in g]
    def mul(A,B):
        cols=list(zip(*B))
        return [[sum(a*b for a,b in zip(row,col))%p for col in cols] for row in A]
    def kick(i,j):
        if i==j:return cos(7*i)+q(r(i),10)+q(r(i)*sin(i),100)-q(1,10)
        for a in (1,-1):
            if j==(i+a)%N:return q((-3-4*a*ii)*r(i+a*h),1000)
        return 0
    A=mat(kick)
    M=mat(lambda i,j:e(-i8*(3*i*i-2*i*j+3*j*j)))
    Mi=mat(lambda i,j:q(e(i8*(3*i*i-2*i*j+3*j*j)),N))
    I=mat(lambda i,j:int(i==j))
    assert mul(Mi,M)==I
    def coeff(B,a,d):
        return q(sum(e(-d*(i+a*h))*B[i][(i+a)%N] for i in g),N)
    def supp(B):return {(a,d) for a in g for d in g if coeff(B,a,d)}
    def box(j):
        return {(a%N,d%N) for a in range(-j,j+1) for d in range(-9*j,9*j+1)}
    def bare(k):
        a,b=k
        return (3*a-4*b)%N,(-2*a+3*b)%N
    power=I;rows=[]
    for j in range(1,m+1):
        power=mul(power,A);tr=q(sum(power[i][i] for i in g),N)
        H=mat(lambda i,k:power[i][k]-tr*int(i==k))
        X=mul(Mi,mul(H,M))
        assert coeff(H,0,0)==coeff(X,0,0)==0
        assert supp(H)<=box(j)
        assert supp(X)=={bare(k) for k in supp(H)}
        assert mul(A,H)==mul(H,A)
        assert mul(M,mul(X,Mi))==H
        rows.append(sum(H,[]))
    assert rank(rows,p)==m
    print(f"PASS exact native F_{p}: N={N} degrees 1..{m}; all centered power supports, bare inverse image, algebraic commutation and rank.")


def numerical_rescue(N,m):
    x=np.arange(N);half=pow(2,-1,N);i8=pow(8,-1,N)
    e=lambda k:np.exp(2j*np.pi*(k%N)/N)
    r=lambda k:(1-e(7*k).real)*(1+e(k).real)
    A=np.diag(e(7*x).real+r(x)/10+r(x)*e(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*r(x+half)/1000
    A[x,(x+1)%N]=forward;A[(x+1)%N,x]=forward.conjugate()
    M=e(-i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(N)
    U=expm(1j*3.1*A)@M
    H=[];X=[]
    for j in range(1,m+1):
        B=np.linalg.matrix_power(A,j);B-=np.trace(B)/N*np.eye(N)
        H.append(B.ravel());X.append((M.conj().T@B@M).ravel())
    Q,_=np.linalg.qr(np.column_stack(X));V,_=np.linalg.qr(np.column_stack(H))
    out=np.column_stack([(U@q.reshape(N,N)@U.conj().T).ravel() for q in Q.T])
    assert np.max(abs(np.linalg.svd(V.conj().T@out,compute_uv=False)-1))<1e-10
    assert np.max(abs(out-V@(V.conj().T@out)))<1e-10
    print(f"PASS actual unitary N={N}: {m} unit singular directions on finite coherent masks.")


def permutation_trace():
    B=np.diag([2,-3,1]);n=3;r=3
    X=np.kron(np.kron(B,np.eye(n)),np.eye(n))
    ix=np.arange(n**r).reshape((n,)*r)
    for pi in permutations(range(r)):
        P=np.eye(n**r)[ix.transpose(pi).ravel()]
        assert np.trace(X@P)==0
    print("PASS all six explicit r=3 permutation trace pairings.")


if __name__=="__main__":
    for N,m in ((21,2),(35,4),(41,5)):
        raw(N,m);numeric= numerical_rescue(N,m)
    permutation_trace()
    print("Scope: exact one-step coherent obstruction, not a long survival or BGS claim.")
