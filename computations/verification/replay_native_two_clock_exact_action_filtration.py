#!/usr/bin/env python3
"""Independent exact real Q(sqrt(2)) Hamiltonian ODE, harmonic jets and closure.
No modular Lie differentiation, numerical rounding, inversion of measured matrices or precomputed jets.
"""
from fractions import Fraction
from math import gcd,lcm,factorial,comb,prod
from itertools import combinations_with_replacement
from collections import Counter
from hashlib import sha256
import json
class K:
    __slots__=('a','b','c')
    def __init__(self,a,b=0,c=1):
        if isinstance(a,Fraction):a,c=a.numerator,a.denominator*c
        g=gcd(gcd(a,b),c);self.a=a//g;self.b=b//g;self.c=c//g
    def __bool__(x):return bool(x.a or x.b)
    def __add__(x,y):
        if not isinstance(y,K): y=K(y)
        if not x:return y
        if not y:return x
        return K(x.a*y.c+y.a*x.c,x.b*y.c+y.b*x.c,x.c*y.c)
    __radd__=__add__
    def __neg__(x):return K(-x.a,-x.b,x.c)
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):
        if not isinstance(y,K): y=K(y)
        if not x or not y:return O
        return K(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a,x.c*y.c)
    __rmul__=__mul__
    def __truediv__(x,y):return K(x.a,x.b,x.c*y)
    def tup(x):return [x.a,x.b,x.c]
O=K(0);E=K(1);sq=K(0,1,2)
C8=[E,sq,O,-sq,-E,-sq,O,sq]
ORBS=[(1,0),(1,4),(1,2),(1,6),(1,1),(1,3),(3,1),(3,3)]
def assert_(v,s):
    if not v:raise ArithmeticError(s)
def potential(i,j,D):
    def add(x,y):
        z=dict(x)
        for k,v in y.items():z[k]=z.get(k,O)+v
        return {k:v for k,v in z.items() if v}
    def scale(x,s):return {k:s*v for k,v in x.items()}
    def mul(x,y):
        z={}
        for (u,v),a in x.items():
            for (p,q),b in y.items():
                k=(u+p,v+q)
                if sum(k)<=D:z[k]=z.get(k,O)+a*b
        return {k:v for k,v in z.items() if v}
    def trig(k,angle,is_p=False,sine=False):
        return {((0,h) if is_p else (h,0)):C8[(k*angle+2*h-2*int(sine))%8]*K(k**h,0,factorial(h)) for h in range(D+1)}
    a=trig(7,2*i);c=trig(1,2*i);s=trig(1,2*i,sine=True);w={(0,0):E};R=mul(add(w,scale(a,-1)),add(w,c));H=mul(add(w,a),add(w,scale(c,-1)));d=add(scale(trig(1,j,True),-3),scale(trig(1,j,True,True),4))
    f=add(add(add(add(a,scale(R,K(1,0,10))),scale(mul(R,s),K(1,0,100))),{(0,0):K(-1,0,10)}),scale(mul(H,d),K(1,0,500)))
    return f,({(p,q-1):(-q)*v for (p,q),v in f.items() if q},{(p-1,q):p*v for (p,q),v in f.items() if p})
def basis_integral(n,up):
    out=[]
    for i in range(n):
        # antiderivative of cardinal polynomial of 0,...,n-1.
        z=[Fraction(1)]
        for j in range(n):
            if i==j:continue
            v=[Fraction(0)]*(len(z)+1)
            for a,x in enumerate(z):v[a]-=j*x/(i-j);v[a+1]+=x/(i-j)
            z=v
        out.append(K(sum(x*up**(j+1)/(j+1) for j,x in enumerate(z))))
    return out
def pair(w,n):
    def pw(x):
        z=[[E]+[O]*n]
        for i in range(1,n+1):
            prior=z[-1];z.append([sum((x[k]*prior[j-k] for k in range(1,j-i+2) if x[k] and prior[j-k]),O) for j in range(n+1)])
        return z
    q,p=[pw(v) for v in w];return {(i,j):sum((q[i][k]*p[j][n-k] for k in range(i,n-j+1) if q[i][k] and p[j][n-k]),O) for i in range(n+1) for j in range(n+1-i)}
def comp(G,W):return sum((a*W[i] for i,a in G.items() if i in W and W[i]),O)
def LL(w):x,y=w;return [3*x-4*y,(-2)*x+3*y]
def roots(R):
    nv=max(R,2);J=[None]+[[basis_integral(n,w) for w in range(nv)] for n in range(1,R+1)];out=[]
    for i,j in ORBS:
        coords=[(i,j),((3*i-2*j)%4,(-4*i+3*j)%8)];G=[potential(*z,R+1) for z in coords];w=[[[[O] for _ in range(2)] for v in range(nv)] for h in (0,1)];end=[[[O] for i in (0,1)] for h in (0,1)]
        for n in range(1,R+1):
            inc=[]
            for k in (0,1):
                Vs=[]
                for v in range(n):
                    Z=pair(w[k][v],n-1);Vs.append([comp(g,Z) for g in G[k][1]])
                inc.append([[sum((a*Vs[j][c] for j,a in enumerate(l) if a),O) for c in (0,1)] for l in J[n]])
            for k in (0,1):
                a,b=[t+v for t,v in zip(LL(inc[1-k][1]),inc[k][1])];end[k][0].append((2*a+3*b)/4);end[k][1].append((3*a+4*b)/8)
            for k in (0,1):
                base=LL([x[-1] for x in end[1-k]])
                for v in range(nv):
                    for c in (0,1):w[k][v][c].append(base[c]+inc[k][v][c])
                assert_(all(w[k][1][c][-1].tup()==end[k][c][-1].tup() for c in (0,1)),'period-two Hamiltonian jet closure at both marked sites')
        out.append([sum((comp(G[k][0],pair(end[k],n)) for k in (0,1)),O) for n in range(R+1)])
    return [[K(1,0,5) if n==0 else O]+[a[n] for a in out] for n in range(R+1)]
def rational_rows(J):
    H=[]
    for r in J:
        D=lcm(*(x.c for x in r));H.extend([[x.a*(D//x.c) for x in r],[x.b*(D//x.c) for x in r]])
    return H
def spaces(H):
    from sympy import Matrix
    ranks=[Matrix(H[:2*n]).rank() for n in range(1,len(H)//2+1)]
    return ranks

def moments(rows,dmax):
    from collections import defaultdict
    # Injection of actual degree-d sums from protected exponents 9,-11,-1 and eight one-hot moving phases.
    # Row integral denominators may differ across orders but are common across coordinates.
    H=rational_rows(rows[:2]);A=list(zip(*H));pk=[9,-11,-1];base=[((q,)+(0,)*8,tuple(q*x for x in A[0])) for q in pk]+[(tuple(int(t==k) for t in range(9)),A[k]) for k in range(1,9)];S={(0,)*9:(0,)*4};report=[]
    for d in range(1,dmax+1):
        T={}
        for u,v in S.items():
            for e,h in base:
                x=tuple(a+b for a,b in zip(u,e));
                if x not in T:T[x]=tuple(a+b for a,b in zip(v,h))
        M=defaultdict(list)
        for x,y in T.items():M[y].append(x)
        bad=[r for r in M.values() if len(r)>1];h=sha256()
        for x in sorted(T):h.update((','.join(map(str,x+T[x]))+'\n').encode())
        report.append(dict(degree=d,distinct_native_characters=len(T),distinct_through_two_action_jets=len(M),collisions=len(bad),sha256_sorted_characters_and_first_two_embedded_jets=h.hexdigest(),first_collision=bad[0][:2] if bad else None))
        if bad:break
        S=T
    assert_(len(report)==dmax and all(not r['collisions'] and r['distinct_native_characters']==sum(comb(u+7,7)*(2*(r['degree']-u)+1) for u in range(r['degree']+1)) for r in report),'all degree ≤10 characters covered and separated by first two exact jets')
    return report

def terminal_moments(dmax):
    # Constant term of |sum w_j Z_j|^{2d} for 8 ordinary and 2 sqrt(2)-weighted walkers.
    coef=[Fraction(1)]+[Fraction(0)]*dmax
    for w2 in [1]*8+[2]*2:
        h=[Fraction(w2**n,factorial(n)**2) for n in range(dmax+1)]
        coef=[sum(coef[k]*h[n-k] for k in range(n+1)) for n in range(dmax+1)]
    moments=[q*Fraction(factorial(n)**2,8**n) for n,q in enumerate(coef)]
    assert_(moments[1]==Fraction(3,2) and moments[2]==Fraction(17,4) and moments[2]-moments[1]**2==2,'flat terminal physical trace and walk moments')
    return list(map(str,moments))

def run():
    import replay_native_two_clock_action_modular_jets as L
    J=roots(6);H=rational_rows(J);R=spaces(H);assert_(R==[2,4,5,6,7,8,9],'strict stage ranks')
    assert_(all(all((v.b==0 if i<=4 else True) for i,v in enumerate(r)) for r in J),'rational subfamily');assert_(all(all(r[a].a==r[b].a and r[a].c==r[b].c and r[a].b==-r[b].b for a,b in ((5,6),(7,8))) for r in J),'actual Galois conjugate branch pairs at all computed orders')
    mod=[]
    for p in (65537,998244353):
        g=next(x for x in range(2,100) if pow(pow(x,(p-1)//8,p),4,p)==p-1);z=pow(g,(p-1)//8,p);y=L.modp(p,6,z);sqrt2=(z+pow(z,-1,p))%p
        for (o,b),r in zip(y['pivot_order_embeddings'],y['pivot_matrix']):
            true=[(x.a+(sqrt2 if b==1 else -sqrt2)*x.b)*pow(x.c,-1,p)%p for x in J[o-1]];assert_(true==r,'independent ODE in real Q(sqrt2) vs modular complex Lie derivation')
        mod.append(dict(prime=p,rank=y['rank_after_each_order'],determinant=y['det_mod_p'],selected_orders_and_embeddings=y['pivot_order_embeddings']))
    return dict(convention='d_j of a(z0(s))+a(z1(s)), s=2*pi*tau; coefficient of tau^(j+1) in native angular action is (2*pi)^j*d_j/(j+1). K triple [u,v,w] is (u+v*sqrt(2))/w.',orbits=ORBS,exact_action_derivative_jets=[[x.tup() for x in r] for r in J],rational_stage_ranks=R,second_independent_modular_calculations=mod,certified_low_degree_characters=moments(J,10),flat_terminal_moments_through_degree_ten=terminal_moments(10))
if __name__=='__main__':print(json.dumps(run(),indent=2))
