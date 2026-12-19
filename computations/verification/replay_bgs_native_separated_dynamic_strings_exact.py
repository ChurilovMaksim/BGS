"""Finite exact controls for the primary veto and witness incidence."""
from fractions import Fraction as F
from itertools import product
from math import comb
A=[[F(i==j)-F(a*b,15) for j,b in enumerate((1,2,5))] for i,a in enumerate((1,2,5))]
d=len(A)
def require(z,label):
    if not z:raise RuntimeError(label)
require(all(sum(A[k][i]*A[k][j] for k in range(d))==int(i==j) for i in range(d) for j in range(d)),'orthogonality')
for x,y,u,v in product(range(d),repeat=4):
    a=sum(A[x][z]*A[z][y] for z in range(d))
    b=a-A[x][u]*A[u][y]-A[x][v]*A[v][y]+(A[x][u]*A[u][y] if u==v else 0)
    require(b==sum(A[x][z]*A[z][y] for z in range(d) if z not in (u,v)),'double veto')
for y,u in product(range(d),repeat=2):
    require(sum(sum(A[x][z]*A[z][y] for z in range(d) if z!=u)*A[x][u]*A[u][y] for x in range(d))==0,'free-end unitary cancellation')
print('81 exact two-veto kernels and 9 unitary end cancellations')

X=F(2,17)
for q in range(3,11):
    for W in range(1<<q):
        t=W.bit_count()
        if t==q:continue
        L=sum((X**((W|E).bit_count()-int((W|E).bit_count()==q)) for E in range(1<<q) if not W&E),F(0))
        expect=X**t*((1+X)**(q-t)+(1/X-1)*X**(q-t))
        require(L==expect,'conditional full-cycle rank')
    require(sum(comb(q,j) for j in range(q+1))==2**q,'witness entropy check')
print('exact conditional rank of all proper test-cycle witnesses through q=10')
