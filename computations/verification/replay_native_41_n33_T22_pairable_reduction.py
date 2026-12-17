"""Exact arithmetic and finite-field receipt for the finite T22 theorem."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial, prod
from fractions import Fraction as F
from math import isqrt
p=41
N=p**33
T=5*p**32
m=14*T
s=F(N,10**80)
a=F(1151,1000)
C=30
scale=10**30
def up(x):
    x=F(x)
    n=isqrt((x.numerator*scale*scale)//x.denominator)
    return F(n+1,scale)
def require(x):
    if not x:
        raise ArithmeticError("guard")
require(21+F(270*23*5,41)+114<900)
Hs={19:534000000000,20:83370000000,21:11600000000,22:286000000,23:2740000}
targets={19:F(24,10**6),20:F(31,10**6),21:F(47,10**6),22:F(23,10**5),23:F(87,10**4)}
for e in Hs:
    L=5*p**(e-1)
    P=p**(33-e)
    H=Hs[e]
    # global pair collision modulus p^27 for b2 only
    require(21+F(270*27*L,p**27)+F(6,p**27)*up(p**27)/L*p**27 <25)
    v=a*s*up(L)
    b=a*s*L
    Q=C*v*v
    b2=v+5*v*v
    depth_terms=F(21,10)*(6*v*Q+9*Q**2+6*b*Q**2+2*up(N)*Q**3)+12*v*Q+3*Q**2
    merge=F(m,L)*depth_terms
    c0=F(2)
    c1=2*(1+F((e-1)*p,5))
    for r in range(34-e,e):
        u=min(r,33-r)
        vv=max(r,33-r)
        c0+=F(p**(2*e-33),L)
        c1+=p**(e-vv)*F(p,5)*(F(p,p-1)+e-1-u)
    diag=m*s*s/40000
    ab=a*a*s*s*(m+H*L)*up(c0+c1*H/P)*(up(F(1,H))+F(4,3)*b2*up(H))
    du=b2*5*a*a*m*s*s
    total=merge+diag+ab+du
    require(total<targets[e])
    print("Coarsening: e =", e, "; window =", H, "; exact guard < ", targets[e])

def native_and_pairable():
    rr = {0:4, 1:2, -1:2, 6:-1, -6:-1, 7:-2, -7:-2, 8:-1, -8:-1}
    def rc(b):
        return rr.get(b, 0)
    marks = []
    for l in range(-1, 2):
        for b in range(-9, 10):
            re = -3*rc(b) if l else 2000*(abs(b)==7)+100*rc(b)-400*(b==0)
            im = -4*l*rc(b) if l else 5*(rc(b+1)-rc(b-1))
            if re or im:
                marks.append((l,b,re,im,l*l-2*b*b,(l+17*b)%41))
    require(len(marks)==32 and all(u[2]**2+u[3]**2<4000000 and u[4]%p and u[5] for u in marks))
    require(sum(u[2]**2+u[3]**2 for u in marks)==6603300)
    h = [pow(37,i,p) for i in range(5)]
    aliases = [[], []]
    for l,b,re,im,n,x in marks:
        for ll,bb,rer,ii,nn,xx in marks:
            if n != nn or not any((x+y*xx)%p==0 for y in h) or (l,b)==(-ll,-bb):
                continue
            lag = 0 if (x+37*xx)%p==0 else 1
            require(lag==0 or (37*x+xx)%p==0)
            require(re*re+im*im==rer*rer+ii*ii==100)
            aliases[lag].append((re*rer-im*ii,re*ii+im*rer))
    require(all(len(z)==2 and sum(x for x,_ in z)==-56 and sum(y for _,y in z)==0 for z in aliases))
    L,P = 5*p**21,p**11
    sig=F(66033,160000)
    kap=s*s*T*(sig-F(7,10**6)*(1-F(1,L)))
    ac=s*s*T*98*(sig+F(1,40000))
    def exp_interval(x, n):
        q=sum((x**j/factorial(j) for j in range(n+1)),F(0))
        return q, q+x**(n+1)/factorial(n+1)/(1-x/F(n+2))
    require(exp_interval(F(373,100),10)[0]>41 and exp_interval(F(164,100),6)[0]>5)
    ap=F(2284,1000)
    require(ac<ap and exp_interval(ap,24)[1]<10)
    g=F(246,5*p**5)
    cross=10*(g*(4*ap**2+ap)+ F(2,5*p**5)*ap**2)
    require(cross<F(98493,10**9))
    edge=s*s*T*F(196,80000*L)
    require(20*edge<F(1,10**36))
    require((14*s)**2*ap*5<F(1,10**49))
    coupl=14*P*s*s*F(14,10**6)
    require(coupl**2<F(15,10**31)**2*kap/P)
    require(35000*kap**2*exp_interval(189*kap,24)[1]/P<F(3,10**15))
    brackets=((11795831305,11795831306),(3844896248,3844896249),
              (-2657831843,-2657831842),(-7597852542,-7597852541))
    for k,(lo,hi) in zip(range(11,15),brackets):
        x=k*kap
        q=sum((comb(k,j+1)*(-x)**j/factorial(j) for j in range(k)),F(0))/k
        b0,b1=[q*sum(((-x/2)**j/factorial(j) for j in range(n+1)),F(0)) for n in (24,25)]
        require(F(lo,10**11)<min(b0,b1)<=max(b0,b1)<F(hi,10**11))
    require(cross+F(1,10**36)+F(1,10**49)+F(15,10**31)+F(3,10**15)<F(1,10000))
    print("Pairable guard < 1/10000; native support 32; inverse aliases 4; all Laguerre intervals certified")

def simplex():
    q,period,g=101,5,95
    require(pow(g,period,q)==1 and g!=1)
    def homogeneous(w,n):
        if n<0:
            return 0
        a=[1]+[0]*n
        for x in w:
            for j in range(1,n+1):
                a[j]=(a[j]+x*a[j-1])%q
        return a[n]
    def residue(w,m):
        out=0
        count=Counter(w)
        for x,c in count.items():
            f=[1]+[0]*(c-1)
            for y,b in count.items():
                if x!=y:
                    h=[(-1)**i*comb(b+i-1,i)*pow((x-y)%q,-b-i,q)%q for i in range(c)]
                    f=[sum(f[i]*h[j-i] for i in range(j+1))%q for j in range(c)]
            out+=sum(comb(m,j)*pow(x,-j,q)*f[c-1-j] for j in range(1,min(c,m+1)))
        return out%q
    tuples=direct=filters=0
    for degree in range(1,5):
        for index,w0 in enumerate(product((pow(g,i,q) for i in range(period)),repeat=degree)):
            w=w0+(1,)
            for k in range(1,6):
                v=homogeneous(w,k*period-degree)
                require(v==residue(w,k*period) and (len(set(w))<len(w) or v==0))
                tuples+=1
            if index<8:
                z=tuple(w[i]*pow(w[i+1],-1,q)%q for i in range(degree))
                pref=prod(pow(x,i,q) for i,x in enumerate(z))%q
                raw=sum(prod(pow(x,y,q) for x,y in zip(z,t)) for t in combinations(range(2*period),degree))%q
                require(raw==pref*homogeneous(w,2*period-degree)%q)
                direct+=1
            if max(Counter(w).values())<=2:
                require((13*residue(w,12*period)-12*residue(w,13*period))%q==0)
                filters+=1
    require((tuples,direct)==(3900,29))
    # Independent modular-label model. Compare a masked chronological sum
    # directly to the inclusion-exclusion + Fourier + confluent simplex.
    matchings=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
    root=lambda h: pow(g,h%period,q)
    z=(1,3,2,4)
    masked=surviving=removed=0
    for v in ((1,4,6,9),(1,24,1,24),(1,2,3,4),(1,2,23,24)):
        if sum(v)%period:
            continue
        for k in (1,2):
            raw=via=0
            for t in combinations(range(k*period),4):
                x=[u*(1+5*a)%25 for u,a in zip(v,t)]
                values=[all((x[i]+x[j])%25==0 for i,j in pairs) for pairs in matchings]
                if sum(x)%25==0:
                    if not any(values):
                        surviving+=1
                        raw+=root(sum(a*b for a,b in zip(z,t)))
                    else:
                        removed+=1
            for ms in range(8):
                edges=set(e for j,pairs in enumerate(matchings) if ms>>j&1 for e in pairs)
                if any((v[i]+v[j])%period for i,j in edges):
                    continue
                equations=[(sum(v)//period,tuple(v))]
                for i,j in sorted(edges):
                    eq=tuple(v[a] if a in (i,j) else 0 for a in range(4))
                    equations.append(((v[i]+v[j])//period,eq))
                subtotal=0
                for xi in product(range(period),repeat=len(equations)):
                    inc=tuple(root(z[i]+sum(h*eq[i] for h,(_,eq) in zip(xi,equations))) for i in range(4))
                    prefix=prod(pow(x,i,q) for i,x in enumerate(inc))%q
                    suffix=tuple(prod(inc[i:])%q for i in range(5))
                    const=root(sum(h*c for h,(c,_) in zip(xi,equations)))
                    subtotal+=const*prefix*residue(suffix,k*period)
                via+=(-1)**ms.bit_count()*subtotal*pow(period,-len(equations),q)
            require((raw-via)%q==0)
            masked+=1
    require(surviving>0 and removed>0)
    print("Simplex guards:",tuples,"residue cases,",direct,"direct comparisons,",filters,"filters,",masked,"masked Fourier-simplex checks")

native_and_pairable()
simplex()
