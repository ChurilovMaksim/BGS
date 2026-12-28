from fractions import Fraction as F
from itertools import permutations,product
from math import factorial
def check(a):
    if not a: raise ArithmeticError('guard failed')
# TRACE1588 coefficient positivity and first six values
S={(0,0):1}
for j in range(1,13):
    for k in range(1,j+1):
        S[j,k]=k*S.get((j-1,k),0)+S.get((j-1,k-1),0)
c=[sum(F(factorial(k)*factorial(k-1)*S[j,k]**2,factorial(j)**2) for k in range(1,j+1)) for j in range(1,13)]
check(c[:6]==[F(1),F(3,4),F(31,36),F(75,64),F(25231,14400),F(480641,172800)])
for j in range(2,13):
    for z1,z2 in [(F(1,11),F(1,5)),(F(1,9),F(1,3))]:
        check(z1**(2*j-2)*(z2*z2-z1*z1)<=z1*z1*(z2**(2*j-2)-z1**(2*j-2)))
# TRACE1589 hard color exact count and upper envelope
counts=[0,0,0]
for a,b in product(list(permutations(range(5),3)),repeat=2):
    d=(a[2]-a[1])*b[0]+(a[0]-a[2])*b[1]+(a[1]-a[0])*b[2]
    check(abs(d)<=16); counts[d%3]+=1
check(counts==[1008,1296,1296]); check(counts[0]-F(counts[1]+counts[2],2)==-288)
x=F(167,500)
ratio=F(7,16)*F(6,260)*F(2500**3,100**4)*x/(1-F(7,400)*x)
check(ratio==F(3653125,6892808) and ratio<F(11,20))
# Exact all-assignment Gaussian-rational dense product
# (represented by Python complex integer pairs, integer arithmetic on real/imag)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
a=[(3,-1),(2,4),(-5,1),(3,2),(-2,-3),(4,1),(1,-4)]
D=300; total=(0,0); H=(1,0)
for v in a:H=mul(H,add((D,0),v))
for xs in product((0,1,-1),repeat=len(a)):
    if 1 in xs and -1 in xs:continue
    p=(1,0)
    for s,v in zip(xs,a): p=mul(p,v if s==1 else conj(v) if s==-1 else (D,0))
    total=add(total,p)
check(total==add(add(H,conj(H)),(-D**len(a),0)))
# TRACE1590 correct scaled homogeneity n<=50
for n in range(1,51):
    check(F(1,2)+F(n-1,4)+F(n*(n-1),4)==F(n*n+1,4))
    check(F(n-1+n*(n-1),4)==F(n*n-1,4))
print('PASS: 12 exact Stirling coefficients, 22 fugacity guards, 3600 color cases, rational tail ratio',ratio,'; 2187 dense assignment fixtures; 100 homogeneity guards')
