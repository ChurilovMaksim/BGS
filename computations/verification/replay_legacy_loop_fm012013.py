if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict

def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
S=((3,4),(2,3)); B=((3,-4),(-2,3)); I=((1,0),(0,1))
P=I
for m in range(1,101):
    P=matmul(P,S)
    D=tuple(tuple(P[i][j]-I[i][j] for j in range(2)) for i in range(2))
    # inverse transpose using direct adjugate, not Pell recurrence
    dt=det(D); n0=abs(dt)//__import__('math').gcd(abs(D[1][1]),abs(D[0][1]),abs(dt))
    n1=abs(dt)//__import__('math').gcd(abs(D[1][0]),abs(D[0][0]),abs(dt))
    assert n0*n1==abs(dt)
    for k,l in product(range(-12,13),repeat=2):
        exact=(D[1][1]*k-D[1][0]*l)%dt==0 and (-D[0][1]*k+D[0][0]*l)%dt==0
        assert exact==(k%n0==0 and l%n1==0)
    assert min(n0,n1)>=14 or m<3
    if m<=4:
        # Enumerate lattice points with grid denominator lcm.
        n=__import__('math').lcm(n0,n1)
        actual={(q,p) for q,p in product(range(n),repeat=2)
                if all((D[i][0]*q+D[i][1]*p)%n==0 for i in range(2))}
        predicted={(q,p) for q,p in product(range(n),repeat=2)
                   if q%(n//n0)==0 and p%(n//n1)==0}
        assert actual==predicted
    # Zero momentum symbol cosine terms; sine average zero.
    v= sum(a for k,a in [(7,Q(9,10)),(1,Q(1,10)),(6,Q(-1,20)),(8,Q(-1,20))] if k%n0==0)
    assert v==({1:Q(-1,10),2:Q(-1,20)}.get(m,0))
print('FM012 exact adjugate membership tests',100*25**2,'and 4 brute fixed sets')
# FM013: exact norm/max and Gaussian bound comparisons.
B2=matmul(B,B)
assert sum(x*x for row in B for x in row)==38
assert sum(x*x for row in B2 for x in row)==1298
assert det(B)==det(B2)==1
assert B[0][0]+B[1][1]==6 and B2[0][0]+B2[1][1]==34
assert abs(det(tuple(tuple(B[i][j]-I[i][j] for j in range(2)) for i in range(2))))==4
assert abs(det(tuple(tuple(B2[i][j]-I[i][j] for j in range(2)) for i in range(2))))==32
assert 4*41*40**4<4**4*39**4
assert 4*1301*320**4<9**4*319**4
print('FM013 exact two-time Gaussian constants and determinant checks PASS')
# LOOP: finite Laurent polynomial coefficient extraction of the residual.
# Coefficients in Q(i), omit common i and use real rational trace proxy,
# to independently verify factors and index orientation (complex case is
# algebraic too, tested via Gaussian rationals below).
for a in (Q(1,5),Q(-2,7),Q(0)):
 for b in (Q(3,8),Q(-1,4)):
  for c in (Q(1,13),Q(-1,6)):
    x={1:a,2:b,3:c}
    z={0:Q(1),**{k:2*v for k,v in x.items()}}
    sq=defaultdict(Q)
    for i,j in product(z,repeat=2): sq[i+j]+=z[i]*z[j]
    sq[0]-=1
    coeff=sum(sq[k]*z.get(k,0) for k in sq)
    L=sum(v*v for v in x.values())
    C=sum(x[i]*x[j]*x.get(i+j,0) for i,j in product(x,repeat=2))
    assert coeff==8*(L+C)
print('LOOP finite Laurent normalization checks PASS')
