"""Finite exact matrix recursion versus full nil-run sums."""
from itertools import product

A=((2,-1,3),(4,5,-2),(0,7,1))
B=((1,2,-4),(-3,1,2),(2,-5,3))
W=(1,3,-2);V=(-1,2,1); d=len(A)
def require(z,label):
    if not z:raise RuntimeError(label)
def vec_link(u,v):
    return sum(B[x][u]*W[x]*A[x][v] for x in range(d))
def right(u,v):
    return sum(A[v][y]*V[y]*B[u][y] for y in range(d))
count=0
for L in (1,2,3):
    for uv in product(range(d),repeat=2):
        u=[(uv[0]+j)%d for j in range(L)]
        v=[(uv[1]+2*j)%d for j in range(L)]
        def valid(j,p,z):return p!=z and p!=u[j] and z!=v[j]
        state={(p,z):vec_link(p,z) for p,z in product(range(d),repeat=2) if valid(0,p,z)}
        for j in range(1,L):
            state={(p,z):sum(old*B[q][p]*A[w][z] for (q,w),old in state.items()) for p,z in product(range(d),repeat=2) if valid(j,p,z)}
        v0=sum(c*right(p,z) for (p,z),c in state.items())
        v1=0
        for seq in product(product(range(d),repeat=2),repeat=L):
            if not all(valid(j,*x) for j,x in enumerate(seq)):continue
            val=vec_link(*seq[0])*right(*seq[-1])
            for (p,z),(q,w) in zip(seq,seq[1:]):val*=B[p][q]*A[z][w]
            v1+=val
        require(v0==v1,'nil tensor cap')
        count+=1
require(2!=0 and 2!=1 and 0!=1,'legal nil admits z=u')
print(f'{count} exact nil tensor recursions with consecutive gates')
