from fractions import Fraction as F
from itertools import product
from math import isqrt

p = 41
tau = F(1, 10**80)
sigma = F(66037, 160000)
wiener = F(1151, 1000)
Lambda, J, Q, k = 10**18, 16, 1, 14

def require(test, detail):
    if not test:
        raise ArithmeticError(detail)

def sqrt_up(value):
    v = F(value)
    scale = 10**100
    return F(isqrt((v.numerator*scale**2)//v.denominator)+1,scale)

def cat(v):
    x,y = v
    return 3*x+2*y,4*x+3*y

# Physical raw Fourier polynomial, with a Gaussian integer numerator.
R = {0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2}
marks = {}
for x,y in product(range(-9,10),(-1,0,1)):
    if y == 0:
        u = 2000*(abs(x)==7)+100*R.get(x,0)-400*(x==0)
        v = 5*(R.get(x+1,0)-R.get(x-1,0))
    else:
        u,v = -3*R.get(x,0),-4*y*R.get(x,0)
    if (u,v) != (0,0):
        marks[x,y] = (u,v)
require(len(marks)==32 and sum(u*u+v*v for u,v in marks.values())==6603300,
        "raw mark diagonal")
require(sum(abs(u)+abs(v) for u,v in marks.values())==4744, "Wiener majorant")
require(sum(sqrt_up(u*u+v*v) for u,v in marks.values())/4000 < wiener, "sharp Wiener majorant")
SqrtNorm = {}
for x,y in marks:
    key = y*y-2*x*x
    require(key%p!=0, "primitive mark")
    SqrtNorm[key%p] = key
    v = (x,y)
    orbit = []
    for _ in range(5):
        orbit.append((v[0]%p,v[1]%p))
        v = cat(v)
    require(len(set(orbit))==5 and (v[0]%p,v[1]%p)==(x%p,y%p), "residue orbit")
require(len(SqrtNorm)==len({y*y-2*x*x for x,y in marks}), "distinct raw norms mod p")
buckets = {}
for x,y in marks:
    v = (x,y); orbit = []
    for _ in range(5):
        orbit.append((v[0]%p,v[1]%p)); v=cat(v)
    key = y*y-2*x*x,tuple(sorted(orbit))
    buckets.setdefault(key,[]).append((x,y))
require(sorted(sorted(a) for a in buckets.values() if len(a)>1)
        == [[(-1,-1),(-1,1)],[(1,-1),(1,1)]], "bare-mode rails")
pairs = [(v,cat(v)) for v in marks if cat(v) in marks]
re, im = 0, 0
for v,w in pairs:
    a,b=marks[v]; c,d=marks[w]
    re += a*c+b*d; im += b*c-a*d
require(len(pairs)==2 and (re,im)==(-56,0), "bare ±1 lag")
require(F(6603300+400,4000**2)==sigma, "alias mass ceiling")
# n=1 needs an exact modular lookup, because distinct raw norms can alias.
for j in range(5):
    u,vv = 0,0
    for v,(a,b) in marks.items():
        w=v
        for _ in range(j): w=cat(w)
        w=tuple((x+20)%41-20 for x in w)
        if w in marks:
            c,d=marks[w]
            u+=a*c+b*d; vv+=b*c-a*d
    require((u,vv)==({0:6603300,1:-56,4:-56}.get(j,0),0), "N=41 lag")
root=58
lam=3+2*root
require(root**2%(p*p)==2 and [pow(lam,d,p) for d in range(1,6)]==[37,16,18,10,1]
        and (pow(lam,5,p*p)-1)%(p*p)==2*p, "split LTE base")

def survival(n,N,T,s):
    L=min((1/(4*s)).numerator//(1/(4*s)).denominator,
          N//(128*(1+8*n)),T)
    require(s<=F(1,100) and s*L<=F(1,4) and L<=T, "Abel cutoff")
    # 1/sqrt(2)<5/7 and s*sqrt(d)<=1/20 when s<=1/100 and sd<=1/4.
    require((1+F(6,5)*F(1,4))*F(5,7)+F(18,25)*F(1,20)<1,"short HS coefficient")
    E=F(2*(1+8*n)*L,N)+s*s*L*(L+1)
    require(E<F(1,4),"survival positivity")
    return (1+F(L,2)*(1-4*E))/N

def gauge_loss(n,N,T,s):
    require(4*Lambda<T and T<10**52,"open interval and inherited log bound")
    B=F(T,Lambda)
    dreg=n//2
    require(4*p**dreg<B and 14**2*p**dreg<F(T,J), "nearest bounds")
    H=F(9,8)+128*(n-1)
    C=F(9,8)+32*(n-1)
    S=F(19,18)+F(8*8*14,6)*(n-1)
    Sl=F(19,18)+F(16,15)*(n-1)
    require(wiener*wiener*(sqrt_up(2*H)+sqrt_up(2*C)*(1+6/B))<180,"dynamic mode cap")
    require(2*wiener*wiener*sqrt_up(2*S)<250
            and 2*wiener*wiener*sqrt_up(2*Sl)<22, "static mode caps")
    h=s*sqrt_up(F(sigma*T,8*Lambda))
    b=150*s
    h2=180*s*s*T/(F(14,5)*Lambda)
    y=180*s*s/10**9
    d2=2*b*h+b*s
    c=s+d2
    dynamic=k*T*(2*b**3+2*b*h*h+4*b*b*h+2*h2*c+c*d2)
    discard_y=k*T*y*sqrt_up(2*Lambda+1)
    bridge=42*Lambda*s*sqrt_up(F(sigma*(2*Lambda+1),T))
    v=s*sqrt_up(sigma*T*(2*Lambda+1))
    vlow=s*sqrt_up(sigma*T*(2*J+1))
    first_skew=s*sqrt_up(F(sigma*T,18*J))
    b_v=s*(Lambda+1); b_k=2*s
    z=136*s*s*T/4; big=250*s*s*T/4
    b_z=z*5*Lambda*10**9/T
    nested=first_skew*big*sqrt_up(4*Lambda+1)
    seam=2*(first_skew*b_v+v*b_k)+b_z
    second_skew=z/4
    ztotal=z*sqrt_up(4*Lambda+1); zlow=z*sqrt_up(2*Q+1)
    static=k*(nested+seam+zlow+second_skew*(2*vlow+3*ztotal))
    final=F(k*k,2)*vlow**2
    return dynamic+discard_y+bridge+static+final

for n in range(1,31):
    N=p**n; T=5*N//p; s=tau*N
    deficit=survival(n,N,T,s)
    if n<=26:
        u=s*N
        D=u*k/4+F(6,5)*u*u*F(5*k,41)*(F(k+1,4)+F(3,5)*sqrt_up(F(1,N)))
        error=D*D/(2*N)
    else:
        error=gauge_loss(n,N,T,s)
    if n<=29:
        require(error<deficit,"negative flux at n="+str(n))
    else:
        require(error>deficit,"method does not certify n=30")
    if n>=25:
        print(n,"deficit %.8e trace-loss %.8e margin %.8e" %
              (float(deficit),float(error),float(deficit-error)))
    if n==28: require(deficit-error>F(45,10**13),"n=28 printed margin")
    if n==29: require(deficit-error>F(26,10**16),"n=29 printed margin")
print("exact guards: strict sign at all n=1..29 and k=1..14; no n=30 sign")
