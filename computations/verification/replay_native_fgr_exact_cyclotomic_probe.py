#!/usr/bin/env python3
"""All-integer direct coordinate Schur quadratic form for an explicit punctured two-site input."""
from collections import defaultdict,Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd,factorial
from itertools import product
from decimal import Decimal,localcontext
from pathlib import Path
import sympy as sp,json
HERE=Path(__file__).parent
def ck(x,s):
    if not x:raise ArithmeticError(s)
def dec(q):
    with localcontext() as c:c.prec=33;return str(Decimal(q.numerator)/Decimal(q.denominator))
def T(v):a,b=v;return 3*a+2*b,4*a+3*b
def scores():
    r4=lambda k:{0:4,1:2,7:-2,6:-1,8:-1}.get(abs(k),0);out={}
    for k in range(-9,10):
        for c in [-1,0,1]:
            s=1 if k%2==0 else -1
            q=(2000*(abs(k)==7)+100*r4(k)-400*(k==0),5*(r4(k+1)-r4(k-1))) if not c else (-3*s*r4(k),-4*c*s*r4(k))
            if q!=(0,0):out[k,c]=q
    ck(len(out)==32 and out[1,0]==(200,-20) and out[0,1]==(-12,-16),'physical score exact coordinates');return out
# real Cauchy/Taylor certificate for reduced cyclotomic polynomials, with rational circle roots.
def outward(lo,hi):
    S=10**46;L=lo.numerator*S//lo.denominator;H=-((-hi.numerator*S)//hi.denominator)
    def fixed(n):
        a,b=divmod(n,S);return str(a)+'.'+str(b).zfill(46)
    return [fixed(L),fixed(H)]
def atan(n):
    v=sum(Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(52))
    return v,v+Q(1,105*n**105)
def pi():
    a,b=atan(5);c,d=atan(239);return 16*a-4*d,16*b-4*c
@lru_cache(None)
def cosq(k,L):
    A,B=pi();q=min(k%L,L-(k%L));m=Q(2*q,L);x=m*(A+B)/2
    v=Q(1);t=v
    for j in range(1,59):
        t=-t*x*x/((2*j-1)*(2*j));v+=t
    err=Q(4**118,factorial(118))+m*(B-A)/2
    return v-err,v+err
def runN(n,C):
    L=4*n;modN=pow(8,-1,n);sel=[((0,(n-1)//2),1),((1,(n-1)//2-1),-1)]
    def mp(x,j):return -4*modN*(3*x*x-2*x*j+3*j*j)%L
    @lru_cache(None)
    def mon(v,adv=False):
        k,c=v;g=[2*k*(2*i+c)%L for i in range(n)]
        if not adv:return c%n,g
        # Direct M W M* node sum: a scalar Fourier character in j; kill precisely nonzero slopes by geometric identity.
        new=[];cs=[]
        for x in range(n):
            entries=[]
            for y in range(n):
                e=[(mp(x,j)+g[j]-mp(y,(j+c)%n))%L for j in range(n)]
                d=(e[1]-e[0])%L
                ck(all((e[j]-e[0]-j*d)%L==0 for j in range(n)) and n*d%L==0,'native Gaussian sandwich = genuine finite geometric sum')
                if not d:entries.append((y,e[0]))
            ck(len(entries)==1,'every row has one exact surviving matrix entry');y,e=entries[0];cs.append((y-x)%n);new.append(e)
        ck(len(set(cs))==1,'one remapped cyclic diagonal');return cs[0],new
    def mul(g,h):c,A=g;d,B=h;return (c+d)%n,[(x+B[(j+c)%n])%L for j,x in enumerate(A)]
    def vec(u,adv):
        w=mon(u,adv);D=defaultdict(Counter)
        for v,sg in sel:
            b=mon(v,adv);c=mon(tuple(-x for x in v),adv)
            for coef,A,B in [(sg,mul(w,b),c),(-sg,mul(b,w),c),(sg,b,mul(w,c)),(-sg,b,mul(c,w))]:
                a,X=A;d,Y=B
                for i,j in product(range(n),repeat=2):D[(i,j,(i+a)%n,(j+d)%n)][(X[i]+Y[j])%L]+=coef
        return D
    def inner(A,B):
        F=[0]*L
        for key in A.keys()&B.keys():
            for i,a in A[key].items():
                for j,b in B[key].items():F[(j-i)%L]+=a*b
        return F
    F0=[0]*L;F1=[0]*L;V={u:vec(u,False) for u in C}
    for u,(x,y) in C.items():
        P=inner(V[u],V[u]);F0=[a+(x*x+y*y)*b for a,b in zip(F0,P)]
        h=T(u)
        if h in C:
            X,Y=C[h];P=inner(V[h],vec(u,True));rr=X*x+Y*y;ii=X*y-Y*x
            F1=[a+rr*b+ii*P[(j-n)%L] for j,(a,b) in enumerate(zip(F1,P))]
    X=sp.symbols('x');phi=[int(x) for x in reversed(sp.Poly(sp.cyclotomic_poly(L,X),X).all_coeffs())]
    def reduced(F,den):
        p=F[:]
        for j in range(len(p)-1,len(phi)-2,-1):
            t=p[j]
            for i,a in enumerate(phi):p[j+1-len(phi)+i]-=t*a
        p=p[:len(phi)-1];d=den
        for x in p:d=gcd(d,x)
        p=[x//d for x in p];den//=d
        # Need the real part only for z=±1; this chosen real probe has exactly vanishing imaginary field component.
        inv=[0]*L
        for i,v in enumerate(p):inv[i]+=v;inv[-i%L]-=v
        for j in range(len(inv)-1,len(phi)-2,-1):
            t=inv[j]
            for i,a in enumerate(phi):inv[j+1-len(phi)+i]-=t*a
        ck(not any(inv),'exactly real cyclotomic quadratic form')
        lo=sum((a*(cosq(j,L)[0] if a>=0 else cosq(j,L)[1]) for j,a in enumerate(p)),Q(0))/den;hi=sum((a*(cosq(j,L)[1] if a>=0 else cosq(j,L)[0]) for j,a in enumerate(p)),Q(0))/den
        ck(hi-lo<Q(1,10**40),'rational angular Taylor enclosure');return p,den,lo,hi
    G=reduced(F0,4*n*n*4000**2);H=reduced(F1,2*n*n*4000**2)
    ck(G[2]>H[3]>H[2]>Q(1,10**5),'definite zero lag and genuine positive lag; radial loss remains for both phases')
    row=dict(N=n,probe=[list(v) for v,_ in sel],root_order=L)
    for name,val in [('half_0_lag',G),('positive_1_lag',H)]:row[name]=dict(power_basis_integer_numerators=val[0],denominator=val[1],outward_rational_interval_decimals=outward(val[2],val[3]))
    row['damping_intervals_at_z_plus_minus_one']=[outward(G[2]+H[2],G[3]+H[3]),outward(G[2]-H[3],G[3]-H[2])]
    return row
def run():
    receipt=HERE.parents[1]/'evidence'/'executions'/'20261211'/'native-hyperbolic-fgr'/'native_fgr_coordinate_audit.json'
    with receipt.open() as stream:
        cmpl=json.load(stream)
    C=scores();l=[runN(n,C) for n in [3,5,7,9,15]]
    for a,b in zip(l,cmpl['fgr']):
        if a['N']<=9:
            t=b['independent_base_cubature'];ck(abs(float(a['half_0_lag']['outward_rational_interval_decimals'][0])-float(t['probe_half_zero_lag']))<8e-12 and abs(float(a['positive_1_lag']['outward_rational_interval_decimals'][0])-float(t['probe_one_lag_real']))<1e-14,'independent cubature vs rigorously evaluated cyclotomic coefficient')
    return dict(convention='Normalized two-site probe (B_(0,b)-B_(1,b-1))/sqrt(2), b=(N-1)/2; exact in Z[zeta_(4N)] with the printed rational denominator; loss -Re<g,S(z)g>.',checks=l)
if __name__=='__main__':print(json.dumps(run(),indent=2))
