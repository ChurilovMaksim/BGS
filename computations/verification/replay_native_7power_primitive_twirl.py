"""Exact cyclotomic replay for primitive-character splitting."""
from collections import Counter
P=7
SQUARES=(1,2,4)
def req(b):
    if not b:
        raise ArithmeticError
def root2(mod):
    a=3; cur=P
    while cur<mod:
        a=next(a+cur*i for i in range(P) if ((a+cur*i)**2-2)%(cur*P)==0)
        cur*=P
    req(a*a%mod==2)
    return a
def valuation(j):
    v=0
    while j%P==0:
        j//=P
        v+=1
    return v,j
def log_reduced(z,m,h):
    r=0
    for j in range(1,2*h+3):
        v,j0=valuation(j)
        e=j-1-v
        if e>=h: continue
        r+=(-1)**(j-1)*P**e*pow(z,j,m)*pow(j0,-1,m)
    return r%m
def reduce(poly,m):
    r=Counter()
    for a,c in poly.items():
        a%=m
        if a<6*m//7: r[a]+=c
        else:
            d=a%(m//7)
            for i in range(6): r[d+i*(m//7)]-=c
    return {i:c for i,c in r.items() if c}
def modulus_sq(poly,m):
    p=Counter()
    for a,u in poly.items():
        for b,v in poly.items():p[(a-b)%m]+=u*v
    return reduce(p,m)
total=0
for h in (2,3,4):
    m=P**h
    a,b=root2(m),pow(2,-1,m)
    f={x:(b*(x+P*a*pow(2,-1,m))%m,log_reduced(a*pow(x,-1,m),m,h))
       for x in range(m) if x%P}
    low=P**((h+1)//2)
    l=h//2
    for base in range(1,low if h<4 else 16):
        if base%P==0: continue
        for color in (True,False):
            expected=(base*a*pow(b,-1,P))%P in SQUARES
            terms=[(x,u,v) for x,(u,v) in f.items() if (x%P in SQUARES)==color]
            roots=[x for x in range(1,P**l) if ((x%P in SQUARES)==color) and (b*x*(x+P*a)-base*a)%(P**l)==0]
            req(len(roots)==int(expected))
            def evaluate(c):
                return reduce(Counter((u+c*v)%m for x,u,v in terms),m)
            value=evaluate(base)
            req(modulus_sq(value,m)==({0:m} if expected else {}))
            if expected:
                slope=f[roots[0]][1]%(P**l)
                req(slope%P!=0)
            for j in (1,2,P**l-1):
                shifted=evaluate(base+j*low)
                desired=reduce({i+low*j*slope:w for i,w in value.items()},m) if expected else {}
                req(shifted==desired)
                total+=1
print('exact cyclotomic stationary and root-grid comparisons',total)
# Check the arithmetic split, counts and residual variance budget exactly.
from fractions import Fraction as Q
a2=4*Q(9,20)**2*Q(343,9)
req(a2==Q(3087,100))
req(Q(18,49)*a2/2==Q(567,100))
req(Q(1323,200)-Q(567,100)==Q(189,200))
for n in range(3,15):
    N=P**n
    T=3*N//7
    primitive_both=2*3*6*P**(n-2)
    req(primitive_both==36*N//49)
    req(2*T-primitive_both==6*N//49)
    req(N//7-N//49==6*N//49)
    req(primitive_both//2+2*T-primitive_both+N//7-N//49==30*N//49)
print('exact zero, arcsine and residual weights checked')
req(4*Q(216181,12000000)/a2<Q(51,1000)**2)
req(1-Q(27,98)+Q(51,1000)<Q(39,50))
print('exact linearized dephasing threshold checked')
