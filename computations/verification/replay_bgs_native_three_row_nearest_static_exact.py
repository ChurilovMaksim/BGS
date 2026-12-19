"""Finite exact skip-cap and stationary-chart root controls."""
from itertools import product, combinations
from math import comb

def require(test, text):
    if not test:
        raise RuntimeError(text)
A=((2,-1,3),(4,5,-2),(0,7,1))
d=len(A)
n=0
for x,y,a,b,c in product(range(d),repeat=5):
    u=sum(A[x][p]*A[p][q]*A[q][r]*A[r][y] for p,q,r in product(range(d),repeat=3) if p!=a and q!=b and r!=c)
    v=0
    for bit in product((0,1),repeat=3):
        m=[range(d) if not j else [z] for j,z in zip(bit,(a,b,c))]
        v+=(-1)**sum(bit)*sum(A[x][p]*A[p][q]*A[q][r]*A[r][y] for p,q,r in product(*m))
    require(u==v,'protected skipped block')
    n+=1
print(f'{n} exact three-site skip caps')
for q in range(2,15,2):
    k=q//2;count={}
    for S in combinations(range(q),k):
        a=[int(j in S) for j in range(q)]
        b=sum(a[j]<a[(j+1)%q] for j in range(q))
        count[b]=count.get(b,0)+1
        for sign in (-1,1):
            f=[(j+sign*a[j])%q for j in range(q)]
            skips=[j for j in range(q) if j not in f]
            require(len(skips)==b,'skip count')
            require(all((j+1)%q not in skips for j in skips),'isolated physical skip')
    require(all(b*c==q*comb(k-1,b-1)**2 for b,c in count.items()),'balanced rooted count')
print('balanced nearest masks through 14 positions')
