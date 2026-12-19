"""Finite exact short coverage, degree and elimination controls."""
from itertools import combinations
from fractions import Fraction as F
def need(test):
    if not test: raise ArithmeticError("short interval elimination control")
count=0
for m,ell in ((11,4),(12,5),(13,6)):
    for r in range(2,m+1):
        for S in combinations(range(m),r):
            rows=[{(x+j)%m for j in S} for x in range(ell)]
            y=set().union(*rows)
            dy={i:sum(i in row for row in rows) for i in y}
            need(sum(dy.values())==r*ell)
            gaps=sum((i in y) and ((i+1)%m not in y) for i in range(m))
            need(gaps*ell<=m)
            # Tiny finite cases permit k=1; check the same bin-deletion law separately.
            for k in (1,2):
                bad=sum(v<k for v in dy.values())
                if bad:
                    bound=((2*m+ell-1)//ell+1)*k
                    need(all(sum(dy[i]<k for i in row)<=bound for row in rows))
            count+=1
# Exact scalar Hölder in degree 1 and 2, using squared Gaussian-style rational weights.
a=[F(1,1+j) for j in range(7)]
for t in range(7):
    need(sum(a[j]*a[(j+t)%7] for j in range(7))<=sum(x*x for x in a))
print(f'exact short interval coverage and degree controls: {count}; scalar cyclic Hölder passed')
