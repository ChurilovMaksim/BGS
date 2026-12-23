"""Finite exact algebra checks for additive offset transfer and resolvent curvature."""
from itertools import product
from fractions import Fraction as Q
def ck(x,msg):
    if not x:raise ArithmeticError(msg)

# Weyl algebra in a field containing a primitive third root of unity.
# Test the coefficient selection on a translation (identity metaplectic) factor.
N=3;P=7;omega=2
G=list(product(range(N),repeat=2))
def add(a,b):return tuple((x+y)%N for x,y in zip(a,b))
def neg(a):return (-a[0]%N,-a[1]%N)
def sigma(a,b):return (a[0]*b[1]-a[1]*b[0])%N
def phase(a,b):return pow(omega,(sigma(a,b)*pow(2,-1,N))%N,P)
kap={a:(1+2*a[0]+3*a[1])%P for a in G}
count=0
for v in G:
    full={}
    for a,b in product(G,repeat=2):
        u=add(add(a,v),neg(b));c=kap[a]*kap[b]*phase(a,v)*phase(add(a,v),neg(b))
        full[u]=(full.get(u,0)+c)%P
    for d in G:
        want=0
        for a in G:
            b=add(a,d);want+=kap[a]*kap[b]*phase(a,v)*phase(add(a,v),neg(b))
        ck(full.get(add(v,neg(d)),0)==want%P,'offset-selected physical coefficient');count+=1
print('PASS: exact Weyl offset selection',count)

# Gaussian-rational arithmetic, 2x2 unitary diagonal, arbitrary Hermitian A.
Z=(Q(0),Q(0));O=(Q(1),Q(0));I=(Q(0),Q(1))
def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def gm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a):return (a[0],-a[1])
def gs(a,t):return (a[0]*t,a[1]*t)
def gnorm(a):return a[0]**2+a[1]**2
def gi(a):return gs(gc(a),1/gnorm(a))
def gsum(xs):
    a=Z
    for x in xs:a=ga(a,x)
    return a
def mm(A,B):
    return tuple(gsum(gm(A[i*2+k],B[k*2+j]) for k in range(2)) for i in range(2) for j in range(2))
def ma(A,B):return tuple(ga(a,b) for a,b in zip(A,B))
def ms(A,s):return tuple(gs(a,s) for a in A)
def left(c,A):return tuple(gm(c,a) for a in A)
def diag(a,b):return (a,Z,Z,b)
u=((Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13)));U=diag(*u)
A=((Q(2),Q(0)),(Q(1),Q(3)),(Q(1),Q(-3)),(Q(-1),Q(0)))
Up=left(gs(I,Q(1,2)),mm(A,U));Upp=ms(mm(mm(A,A),U),Q(-1,4))
for x in ((Q(1,3),Q(0)),(Q(1,4),Q(1,3)),(Q(-2,5),Q(0))):
    Dv=tuple(gi(ga(O,gs(gm(x,z),-1))) for z in u);D=diag(*Dv)
    # D''=D x U'' D +2 D x U' D x U' D
    dd=ma(mm(mm(D,left(x,Upp)),D),ms(mm(mm(mm(mm(D,left(x,Up)),D),left(x,Up)),D),2))
    for a in (0,1):
        row=gs(O,0)
        for b in (0,1):
            f=gm(ga(O,gm(x,u[b])),Dv[b])
            row=ga(row,gs(f,gnorm(A[2*a+b])))
        want=gs(gm(gm(gm(x,u[a]),gm(Dv[a],Dv[a])),row),Q(-1,4))
        ck(dd[3*a]==want,'actual formal second resolvent curvature')
print('PASS: exact two-hop resolvent curvature')
