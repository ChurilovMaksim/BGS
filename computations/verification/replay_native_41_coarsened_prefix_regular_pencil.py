"""Exact independent finite-characteristic replay for sewn Gaussian defect layers."""
from math import isqrt
def ck(b,msg):
    if not b: raise ArithmeticError(msg)
def prime(x):return x>1 and all(x%d for d in range(2,isqrt(x)+1))
mod=next(900*k+1 for k in range(1,100) if prime(900*k+1))
def root(n):
    pp=[r for r in range(2,n+1) if n%r==0 and prime(r)]
    return next(t for t in range(2,mod) if pow(t,n,mod)==1 and all(pow(t,n//r,mod)!=1 for r in pp))
def inv(x):return pow(x,-1,mod)
I=root(4)
cs=3*inv(5)%mod;sn=4*inv(5)%mod
def tr(A):return [list(col) for col in zip(*A)]
def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col))%mod for col in zip(*B)] for row in A]
def ident(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def det(M):
    M=[a[:] for a in M];d=1;n=len(M)
    for i in range(n):
        k=next((k for k in range(i,n) if M[k][i]),None)
        if k is None:return 0
        if k!=i:M[k],M[i]=M[i],M[k];d=-d
        u=M[i][i];d=d*u%mod;w=inv(u)
        for k in range(i+1,n):
            v=M[k][i]*w%mod
            if v:
                M[k][i]=0
                for j in range(i+1,n):M[k][j]=(M[k][j]-v*M[i][j])%mod
    return d%mod
checkpoints=0
for p in (3,5):
    L=p*p;a=p;P=a*L;zeta=root(L)
    F=[[pow(zeta,i*j%L,mod)*inv(p)%mod for j in range(L)] for i in range(L)]
    Fstar=[[pow(zeta,-i*j%L,mod)*inv(p)%mod for j in range(L)] for i in range(L)]
    ck(mm(F,Fstar)==ident(L),'finite Fourier unitary')
    for A,B,K,hshift in ((1,1,1,0),(2,1,2,1),(1,2,2,L-1)):
        k=pow(2*K,-1,L)
        W=[[pow(zeta,-k*(A*i-B*j)**2%L,mod)*inv(p)%mod for j in range(L)] for i in range(L)]
        Ws=[[pow(zeta,k*(A*i-B*j)**2%L,mod)*inv(p)%mod for i in range(L)] for j in range(L)]
        V0=mm(Fstar,mm(W,F));Vs0=mm(Fstar,mm(Ws,F))
        for j in range(L):
            ck([i for i in range(L) if V0[i][j]]==[A*pow(B,-1,L)*j%L],'exact literal chirp frequency transfer')
        V=[V0[(i-hshift)%L] for i in range(L)]
        Vs=[[Vs0[i][(j-hshift)%L] for j in range(L)] for i in range(L)]
        ck(mm(V,Vs)==ident(L),'literal Gaussian/permutation unitary')
        for d in (1,a-1):
            C=[[int(i==(j+1)%L) for j in range(L)] for i in range(L)]
            VC=mm(V,C)
            D=ident(P)
            low=[a*j for j in range(L)];high=[a*j+d for j in range(L)]
            for i in range(L):
                D[low[i]][low[i]]=D[high[i]][high[i]]=cs
                for j in range(L):
                    D[high[i]][low[j]]=I*sn*V[i][j]%mod
                    D[low[i]][high[j]]=I*sn*Vs[i][j]%mod
            U=[[D[i][(j+1)%P] for j in range(P)] for i in range(P)]
            for z in (0,1,7,23):
                Z=[[((i==j)-z*U[i][j])%mod for j in range(P)] for i in range(P)]
                Y=[[((i==j)-I*sn*pow(z,d,mod)*Vs[i][j]-I*sn*pow(z,a-d,mod)*VC[i][j]-pow(z,a,mod)*C[i][j])%mod for j in range(L)] for i in range(L)]
                ck(det(Z)==det(Y),'full sparse matrix vs exact sewn determinant')
                checkpoints+=1
print('exact Gaussian monomial plus full matrix vs sewn determinant checks',checkpoints,'field',mod)
