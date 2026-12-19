"""Finite exact short-shift fibers and two exterior skip contractions."""
from math import gcd
from itertools import product

def require(v,label):
    if not v:raise RuntimeError(label)
def vecmul(a,A):
    return [sum(x*row[j] for x,row in zip(a,A)) for j in range(len(A[0]))]
def mask(a,forbidden):
    return [0 if i in forbidden else x for i,x in enumerate(a)]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def distance(x,k):
    r=x%k
    return min(r,k-r)

# Count the exact residue fibers contributing to the exceptional-lag union.
for k,R,L in product(range(7,101),range(1,7),range(1,9)):
    S=set()
    for j in range(1,L+1):
        v={l for l in range(k) if distance(j*l,k)<=R}
        require(len(v)<=2*R+gcd(j,k),'short fibre count')
        S|=v
    require(len(S)<=2*R*L+L*(L+1)//2,'exception union count')
print('4512 exact short-fibre and exceptional-lag enumerations')

A=((2,-1,3), (4,5,-2),(0,7,1))
B=((1,2,-4),(-3,1,2),(2,-5,3))
D=(3,-2,7)
E=(6,2,-1)
normals=tuple(tuple(A[x][y]*B[x][y] for y in range(3)) for x in range(3))
count=0
for u,v,ex1,ex2 in product(range(3),repeat=4):
    left=mask(D,{u,ex1}); right=mask(E,{v,ex2})
    for g in (1,2,3,4):
        direct=0
        for seq in product(range(3),repeat=g+1):
            xs=seq[1:-1]
            val=left[seq[0]]*right[seq[-1]]
            if g==1:val*=A[seq[0]][seq[-1]]*B[u][v]
            else:
                val*=A[seq[0]][xs[0]]*B[u][xs[0]]*A[xs[-1]][seq[-1]]*B[xs[-1]][v]
                for x,y in zip(xs,xs[1:]):val*=normals[x][y]
            direct+=val
        if g==1:fast=dot(vecmul(left,A),right)*B[u][v]
        else:
            a=[x*B[u][j] for j,x in enumerate(vecmul(left,A))]
            for i in range(g-2):a=vecmul(a,normals)
            a=[x*B[j][v] for j,x in enumerate(a)]
            fast=dot(vecmul(a,A),right)
        require(fast==direct,'exterior compression')
        count+=1
print(f'{count} exact adjacent and separated exterior cap products')
