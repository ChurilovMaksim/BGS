"""Finite exact discrete action impulse, winding and geometric phase control."""
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ArithmeticError("critical impulse control")

def solve(A,y):
    C=[[F(v) for v in x]+[F(z)] for x,z in zip(A,y)]
    for i in range(len(C)):
        j=next(j for j in range(i,len(C)) if C[j][i])
        C[i],C[j]=C[j],C[i]
        p=C[i][i]
        C[i]=[x/p for x in C[i]]
        for j in range(len(C)):
            if j != i:
                a=C[j][i]
                C[j]=[x-a*y for x,y in zip(C[j],C[i])]
    return [x[-1] for x in C]

def aux(m,r,k):
    a=b=0
    for j in range(m):
        a,b=3*a-4*b,-2*a+3*b+k[(j+1)%m]
    return a+r,b

cnt=0
for m in range(3,15):
    H=[[(-F(3,2) if i==j else F(1,4) if (i-j)%m in (1,m-1) else F(0))
        for j in range(m)] for i in range(m)]
    e=[1]+[0]*(m-1)
    Green=solve(H,e)
    for r in range(4):
        ell=[-F(3*r,4)]+[F(0)]*(m-2)+[F(r,4)]
        k=[(3*j+2)%7-3 for j in range(m)]
        v=[x+y for x,y in zip(k,e)]
        q=solve(H,[x-y for x,y in zip(k,ell)])
        w=solve(H,[x-y for x,y in zip(v,ell)])
        def act(roots,labels):
            return sum(F(1,2)*H[i][j]*roots[i]*roots[j] for i in range(m) for j in range(m))+sum((ell[i]-labels[i])*roots[i] for i in range(m))
        need(act(w,v)-act(q,k)==-q[0]-Green[0]/2)
        a,b=aux(m,r,k)
        z,t=aux(m,r,v)
        need(z==a and t==b+1)
        cnt+=1
print(f'exact unit-action envelope and winding controls: {cnt}')
