"""Finite exact distinct paired clocks and integer dual-lattice alias controls."""
from itertools import product
def need(test):
    if not test: raise ArithmeticError("paired-clock alias control")
def mul(A,B):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in (0,1))
                 for i in (0,1) for j in (0,1))
def vec(A,v):return (A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
E=(1,0,0,1);L=(3,-2,-4,3)
freq=list(product((-1,0,1),repeat=2))
cnt=zeros=0
for m in (59,60,61):
    P=[E]
    for _ in range(m):P.append(mul(P[-1],L))
    A=tuple(x-y for x,y in zip(P[m],E))
    det=A[0]*A[3]-A[1]*A[2]
    invadj=(A[3],-A[1],-A[2],A[0])
    def dist(a,b):return min((a-b)%m,(b-a)%m)
    for d in range(1,m):
        def compatible(a,b):
            if min(d,m-d)<6: return dist(a,b)>=18
            return all(dist(x,y)>=6 for x,y in product((a,(a+d)%m),(b,(b+d)%m)))
        ts=next((0,a,b) for a in range(1,m) for b in range(a+1,m)
                if compatible(0,a) and compatible(0,b) and compatible(a,b))
        D=tuple(x-y for x,y in zip(P[d],E))
        Ls=[[vec(P[t],k) for k in freq] for t in ts]
        for i,j,k in product(range(9),repeat=3):
            u,v,w=Ls[0][i],Ls[1][j],Ls[2][k]
            z=vec(invadj,vec(D,(u[0]+v[0]+w[0],u[1]+v[1]+w[1])))
            zero=all(x%abs(det)==0 for x in z)
            need(zero==(freq[i]==freq[j]==freq[k]==(0,0)))
            cnt+=1;zeros+=zero
print(f'exact paired-clock lattice tests: {cnt}; all-zero aliases: {zeros}')
