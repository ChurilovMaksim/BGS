"""Actual primitive two-energy trace certificate at the pinned finite level."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

def check(ok,label):
    if not ok:
        raise ArithmeticError(label)

p=41
N=p**33
T=5*p**32
rho=17
mod=p
for _ in range(32):
    rho+=mod*(((2-rho*rho)//mod)*pow(2*rho,-1,p)%p); mod*=p
lam=(3+2*rho)%N
def log_principal(x):
    delta=(x-1)%N
    power=1; total=0
    for j in range(1,33):
        power=power*delta%N
        total+=(-1)**(j+1)*power*pow(j,-1,N)
    return total%N
eta=log_principal(pow(lam,5,N))//p
ieta=pow(eta,-1,p**32)
def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
raw=[]
for l in (-1,0,1):
    for b in range(-9,10):
        if l==0:
            c=2000*(abs(b)==7)+100*rr(b)-400*(b==0)
            d=5*(rr(b+1)-rr(b-1))
        else:
            c=-3*rr(b); d=-4*l*rr(b)
        if c or d: raw.append(((-l-rho*b)%N,((l-rho*b)*pow(-2*rho%N,-1,N))%N,c,d))
P32=p**32
orbit={}
for x in range(1,p):
    if x in orbit: continue
    idx=len(orbit)//5
    for j in range(5): orbit[x*pow(lam,j,p)%p]=(idx,x,j)
orbden={(c,j):pow(c*pow(lam,j,N),-1,N) for i,c,j in orbit.values()}
def orb(x):
    i,c,j=orbit[x%p]
    l=j+5*(log_principal(x*orbden[c,j]%N)//p)*ieta
    return i,l%T

r0=6775356705292806499869780210424537186478004583724803
j0=4
m0=p**16
inv2=pow(2,-1,N)
phase_mod=5*N
check(rho*rho%N==2 and eta%p==2 and len(raw)==32,'split and native support')
check(len(orbit)==40 and pow(lam,T,N)==1 and pow(lam,T//p,N)!=1,'Cartan order')
def anchors(a,b,c):
    rs=[x for x in range(p) if ((a*x+b)*x+c)%p==0]
    m=p
    while m<m0:
        nxt=[]
        for x in rs:
            dx=(2*a*x+b)%p
            q=(-((a*x+b)*x+c)//m)%p
            if dx:
                nxt.append(x+m*(q*pow(dx,-1,p)%p))
            elif not q:
                nxt.extend(x+m*h for h in range(p))
        m*=p
        rs=nxt
    check(all(((a*x+b)*x+c)%m0==0 for x in rs),'stationary anchors')
    return rs

@lru_cache(maxsize=None)
def orb_lift(x):
    idx,l=orb(x)
    _,c,_=orbit[x%p]
    check(pow(lam,l,N)*c%N==x,'exact orbital exponent')
    return idx,l

def exact_oracle(rr,j):
    rp=rr+j
    check(rr%p and rp%p,'primitive sources and targets')
    out=defaultdict(list)
    for u,v,c,d in raw:
        aa=v%m0
        bb=(v*u+j*ieta)%m0
        cc=(-rr*u*ieta)%m0
        for y0 in anchors(aa,bb,cc):
            if y0%p==0 or (y0+u)%p==0:
                continue
            for h in range(p):
                x=y0+h*m0
                y=(x+u)%N
                a,il=orb_lift(x); b,jl=orb_lift(y)
                ex=(5*v*(x+u*inv2)+p*(rp*jl-rr*il))%phase_mod
                out[b,a].append((ex,c,d))
    print('exact retained anchor monomials',rr,j,sum(map(len,out.values())))
    return out
S=10**44
def atan(inv,n):
    x=F(1,inv)
    a=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    b=a+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(a,b),max(a,b)
p0,p1=atan(5,50);q0,q1=atan(239,25)
pi0=16*p0-4*q1;pi1=16*p1-4*q0
check(pi1-pi0<F(1,S),'pi error')
def phase(ex):
    t=ex if ex<=phase_mod//2 else ex-phase_mod
    z=int((2*pi0*t*S)//phase_mod)
    rs,ss=S,0
    a,b=S,0
    for j in range(1,81):
        a,b=(-b*z)//(S*j),(a*z)//(S*j)
        rs+=a;ss+=b
    return rs,ss
check(F(4**81,factorial(81))<F(1,S),'phase Taylor')
# Each recurrence term has additive per-coordinate roundoff <= 1/S.
# Combined with |angle|<4, exp(4)<55, the two phase coordinates have error <10000/S.
def mat(terms):
    out=[[(0,0) for _ in range(8)] for _ in range(8)]
    for (row,col),items in terms.items():
        check(len(items)<=10000,'term-count guard')
        ar,ai=0,0
        for e,c,d in items:
            a,b=phase(e)
            w=F(N*p**16,4000*10**80)
            ar+=int((w*(c*a-d*b))//1)
            ai+=int((w*(c*b+d*a))//1)
        out[row][col]=(ar,ai)
    return out
def hsym(M):
    for i in range(len(M)):
      M[i][i]=(M[i][i][0],0)
      for j in range(i):
        a,b=M[i][j]
        M[j][i]=(a,-b)
    return M
def lift(M,shift):
    O=[row[:] for row in M]
    for i in range(len(O)):
        a,b=O[i][i]
        O[i][i]=(a+int(2*pi0*shift*S),0)
    return O
def join(A,B,C,shift):
    Z=lift(C,shift)
    return [A[i][:]+[(B[j][i][0],-B[j][i][1]) for j in range(8)] for i in range(8)]+[B[i][:]+Z[i][:] for i in range(8)]
def mul(A,B,den):
    n=len(A);ans=[]
    for i in range(n):
        row=[]
        for j in range(n):
            ar=0;ai=0
            for k in range(n):
                u,v=A[i][k];x,y=B[k][j]
                ar+=u*x-v*y;ai+=u*y+v*x
            row.append((ar//den,ai//den))
        ans.append(row)
    return ans
def exp_trace(H):
    n=len(H)
    scl=2048
    Z=[[(-13*b//scl, 13*a//scl) for a,b in row] for row in H]
    check(4*max(sum(abs(a)+abs(b) for a,b in row) for row in Z)<S,'scaled op guard')
    check(4*max(sum(abs(Z[i][j][0])+abs(Z[i][j][1]) for i in range(n)) for j in range(n))<S,'scaled op adjoint guard')
    X=[[(S if i==j else 0,0) for j in range(n)] for i in range(n)]
    term=[row[:] for row in X]
    for k in range(1,27):
        term=mul(term,Z,k*S)
        X=[[(a+x,b+y) for (a,b),(x,y) in zip(row1,row2)] for row1,row2 in zip(X,term)]
    for _ in range(11):X=mul(X,X,S)
    # Relative to exp(i13H) of the exact native Hermitian block.
    # Initial matrix assembly and midpoint scaling entry error <10^10/S.
    # Taylor remainder <=(1/4)^27/(27!)*(1-1/112)^(-1), and fixed-point
    # multiply error (each coordinate <1/S) propagates with norm<=1/4.
    # Repeated squaring amplification at most 3^11, final trace ≤16 norm.
    Q=F(4,1)**(-27)/factorial(27)/(1-F(1,112))
    err=16*(F(10**12,S)+Q)*(3**11)
    check(err<F(1,10**20),'fixed-point certified error')
    return F(sum(X[i][i][0] for i in range(n)),S),F(sum(X[i][i][1] for i in range(n)),S),err

def check_hermitian(terms):
    def hist(items, adj=False):
        d=defaultdict(lambda:(0,0))
        for e,c,g in items:
            if adj: e,c,g=(-e)%phase_mod,c,-g
            a,b=d[e]
            d[e]=a+c,b+g
        return {e:z for e,z in d.items() if z!=(0,0)}
    for a in range(8):
        for b in range(8):
            check(hist(terms.get((a,b),()))==hist(terms.get((b,a),()),True),'symbolic onsite Hermiticity')

at=exact_oracle(r0,0); bt=exact_oracle(r0,j0); ct=exact_oracle(r0+j0,0)
check_hermitian(at); check_hermitian(ct)
A=hsym(mat(at)); B=mat(bt); C=hsym(mat(ct))
O=[[(0,0) for _ in range(8)] for _ in range(8)]
F0=join(A,B,C,j0);S0=join(O,B,O,j0)
check(max(sum(abs(a)+abs(b) for a,b in row) for row in F0)<30*S,'pair op guard')
check(max(sum(abs(a)+abs(b) for a,b in row) for row in S0)<30*S,'switching pair op guard')
# Error divided by physical period T, after kT steps, correct common bare phase.
# At most rank 16 times 13*2*pi*j0/T*||sT A_pair||; ||sT A_pair||<60.
lie_err=16*13*2*pi1*j0*60/T
check(lie_err<F(1,10**44),'physical comparison at m13T')
u,v,e=exp_trace(F0);x,y,f=exp_trace(A);z,w,g=exp_trace(C)
re=u-x-z; im=v-y-w; radius=e+f+g+lie_err
sw,si,h=exp_trace(S0);sw-=16
check(F(146900,10**6)<re-radius and re+radius<F(146902,10**6),'positive true Möbius')
check(F(-340552,10**6)<im-radius and im+radius<F(-340550,10**6),'imag Möbius')
check(F(-19808,10**6)<sw-h-lie_err and sw+h+lie_err<F(-19807,10**6),'negative true switching')
print('native r,j',r0,j0,'phase mods',r0%p,(r0+j0)%p)
print('direct full pair minus singletons',float(re),float(im),'total enclosure radius',float(radius))
print('pure switching',float(sw),float(si),'Lie guard',float(lie_err))
