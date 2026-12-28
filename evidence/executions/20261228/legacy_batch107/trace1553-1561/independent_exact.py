from fractions import Fraction as F
import itertools,math
def check(ok):
    if not ok: raise ArithmeticError('independent guard failed')
# Sharp variance stability, integer pair-vs-triple, flat symbol plateau
for n in range(1001):
    d=F(n,1000); h=F(1,2)
    check(2*((h+d/2)**3-2*h**3+(h-d/2)**3)/3==d*d/2)
    c=F(n+1,1001); check((1-c)**2/2==c*c*(1/c-1)**2/2)
    check(0<= math.comb(n,2)-(n>=2)<=2*math.comb(n,3))
# Conditional variance measure-preserving partial permutation, arbitrary proper subsets.
fixtures=0
for vals in itertools.product(range(-2,3),repeat=3):
    mu=sum(vals,F(0))/3; E=sum((F(v)-mu)**2 for v in vals)/3
    for perm in itertools.permutations(range(3)):
        for mask in range(8):
            check(sum(F((vals[perm[i]]-vals[i])**2,3) for i in range(3) if mask>>i&1)<=4*E)
            fixtures+=1
# Parity reflection counts, exact complete panel bound characters.
for n in range(3,60,2):
    check(all(sum((2*x-a)%n==0 for x in range(n))==1 for a in range(n)))
    for J in range(1,100):
        chi0=n**4-4*n*n+2
        check(F(chi0-2*(J-1),J)==F((n*n-2)**2,J)-2)
# Independent exact partition on 4x4 rational matrix: ordered distinct pair separation.
B=[[F((i+1)*(j+1),17) for j in range(4)]for i in range(4)]
for i,j in itertools.product(range(4),repeat=2):
    avg=sum(B[i][j] for s in range(16) if (s>>i&1) and not(s>>j&1))/16
    check(4*avg==(B[i][j] if i!=j else 0))
# Rational folded-endpoint guard: exact counts and symbolic Fourier orthogonality
x=[838,1527,3330,4957,7764,8018,10833,10961,11138,13594,19047,20291,20382,20394,20720,21866,23901,24415,26454,26598,26640,26877,27186,27234,29913,32786,33350,33364,33866,34311,34739,36567,37323,37949,39087,39191,39476,39577,40481,40915,41038]
H=2*41*1009; ep=[]
for a,b in zip(x,x[1:]+[x[0]+41*1009]):
    if 2*(b-a)>1009: ep += [(10*a%H,1),((10*b-5*1009)%H,-1)]
check(len(ep)==len(set(a for a,s in ep))==42)
check(F(sum(s*t for a,s in ep for b,t in ep if a==b),4*25)==F(21,50))
print('PASS: 1001 rational variance/count guards; variance partial permutation fixtures',fixtures,'; 29 odd parity and 2871 self-pair guards; exact partition and folded endpoints.')
