"""Exact cyclic Green crossing and mixed stationary action in quadratic controls."""
from fractions import Fraction as F

def check(ok):
    if not ok:
        raise ArithmeticError("four-corner crossing control")

def solve(A,b):
    M=[[F(v) for v in x]+[F(y)] for x,y in zip(A,b)]
    n=len(M)
    for i in range(n):
        p=M[i][i]
        M[i]=[x/p for x in M[i]]
        for j in range(n):
            if j!=i:
                f=M[j][i]
                M[j]=[x-f*y for x,y in zip(M[j],M[i])]
    return [r[-1] for r in M]

cnt=0
for m in (13,24,39):
    for eps in (F(0),F(1,1000)):
        B=[[F(3,2)+eps*((3*i+1)%7) if i==j else (-F(1,4) if (i-j)%m in (1,m-1) else F(0))
            for j in range(m)] for i in range(m)]
        e=lambda j:[int(i==j) for i in range(m)]
        G=solve(B,e(0))
        for N in (41,41**2,41**3):
            cutoff=next((d for d in range(1,m//2) if N*G[d]<=F(1,3)),None)
            if cutoff is None:
                continue
            check(F(1,25)<=N*G[cutoff]<=F(1,3))
            f=e(cutoff)
            a=e(0)
            k=[(i%5)-2 for i in range(m)]
            push=lambda x,y:[u+v for u,v in zip(x,y)]
            def action(x):
                return sum(F(u*v,2) for u,v in zip(x,solve(B,x)))
            mix=action(push(push(k,a),f))-action(push(k,a))-action(push(k,f))+action(k)
            check(mix==G[cutoff])
            cnt+=1
check(cnt>=10)
print(f'exact first-crossing and stationary-action four-corner identities: {cnt}')
