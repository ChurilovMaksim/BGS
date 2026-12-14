"""Finite phase diagnostic for (3)--(4) of the nonlocal BGS draft.
Not interval arithmetic, and not a test of the asymptotic theorem.
The literal tau is tested first; .023 is a sensitivity control only.
Requires Python 3 and mpmath. The guard checks remain active under -OO.
"""
from fractions import Fraction as Q
import mpmath as mp
mp.mp.dps = 147
j=mp.j; pi=mp.pi
def num(t):
    return mp.mpf(t.numerator)/t.denominator if isinstance(t,Q) else mp.mpf(t)
def e(t): return mp.exp(2*pi*j*num(t))
def T(t): return (3*t[0]+2*t[1],4*t[0]+3*t[1])
def sumv(x,y): return (x[0]+y[0],x[1]+y[1])
def diff(x,y):return(x[0]-y[0],x[1]-y[1])
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def tr(A):return sum(A[i,i] for i in range(A.rows))
def centered(x):return x-(x+Q(1,2))//1
def r(x):return (1-mp.cos(14*pi*x))*(1+mp.cos(2*pi*x))
def Weyl(a,b):
    A=mp.zeros(N)
    for l in range(N):A[l,(l+b)%N]=e(Q(a*(2*l+b),2*N))
    return A
def K(t, tau):
    G=mp.zeros(N); qp=num(t[1])/N; pp=-num(t[0])/N
    for l in range(N):
        x=num(Q(l,N))+qp
        G[l,l]=mp.cos(14*pi*x)+r(x)*(mp.mpf('.1')+mp.sin(2*pi*x)/100)-mp.mpf('.1')
        for d in (-1,1):
            G[l,(l+d)%N]=r(x+num(Q(d,2*N))+mp.mpf('.5'))*e(d*pp)*(-3-4*d*j)/1000
    if not mp.norm(G-G.H)<mp.mpf('1e-130'): raise ArithmeticError('kick not Hermitian')
    return mp.expm(j*tau*N*G)
for N,m in [(3,4),(3,5),(5,7),(7,9)]:
    k=m+1
    M=mp.matrix([[e(Q(-pow(8,-1,N)*(3*l*l-2*l*i+3*i*i),N))/mp.sqrt(N) for i in range(N)] for l in range(N)])
    T1,T2=(1,0),(0,1)
    for _ in range(k):T1,T2=T(T1),T(T2)
    c1,c2=diff(T1,(1,0)),diff(T2,(0,1))
    b=(8,-5); orig=(Q(det(b,c2),det(c1,c2)),Q(det(c1,b),det(c1,c2)))
    th=[]
    for _ in range(k+1):
        th.append(tuple(centered(x) for x in orig));orig=T(orig)
    if th[-1]!=th[0]: raise ArithmeticError('not a compatible return')
    shifts=[((3*i+1)%7-3,(i*i+3*i+6)%9-4) for i in range(k)]
    shifts.append(shifts[0])
    th2=[sumv(t,d) for t,d in zip(th,shifts)]
    for tau in [mp.mpf('1e-80'),mp.mpf('.023')]:
        U=K((0,0),tau)*M
        A=U.H-tr(U.H)/N*mp.eye(N)
        cent=range(-(N//2),N//2+1)
        coeff={(a,b):tr(Weyl(a,b).H*A)/N for a in cent for b in cent if (a,b)!=(0,0)}
        def calc(theta, phase=True):
            mat=mp.zeros(N)
            for (a,b),c in coeff.items():
                mat+=Weyl(a,b)*(c*e((theta[0][1]*a-theta[0][0]*b)/N))
            for t0,t in zip(theta,theta[1:]):
                v=diff(t,T(t0))
                if not v[0].denominator==v[1].denominator==1: raise ArithmeticError('nonintegral seam')
                mat=K(t,tau)*Weyl(int(v[0]),int(v[1]))*M*mat
                if phase: mat*=e(det(t,T(t0))/(2*N))
            return tr(mat)
        full=abs(calc(th)-calc(th2))
        bad=abs(calc(th,False)-calc(th2,False))
        adj=abs(calc([(Q(0),Q(0))]*(k+1))-(tr(U**m)-mp.conj(tr(U))/N*tr(U**k)))
        print('N,m',N,m,'tau',mp.nstr(tau,4),'gauge residual',mp.nstr(full,7),'adj residual',mp.nstr(adj,7),'no seam',mp.nstr(bad,7))
        if not (full<mp.mpf('1e-127') and adj<mp.mpf('1e-127') and bad>mp.mpf('.01')): raise ArithmeticError('phase diagnostic failed')
