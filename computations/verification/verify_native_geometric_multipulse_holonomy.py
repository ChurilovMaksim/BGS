"""Finite actual fractional-chart holonomy products, exact compatible codes, conditional channel controls."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product
from random import Random
from math import pi,log
import json
import numpy as np
from scipy.linalg import expm
getcontext().prec=140
C=Counter();rng=Random(625);rg=np.random.default_rng(625)
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def mv(A,v):return tuple(sum(x*y for x,y in zip(row,v)) for row in A)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def neg(a):return tuple(-x for x in a)
def scale(a,t):return tuple(t*x for x in a)
def ident():return ((1,0),(0,1))
B=((3,2),(4,3));Bi=((3,-2),(-4,3))
lam=D(3)+2*D(2).sqrt();rho=1/lam
def ps(k):k=tuple(map(D,k));v=mv(B,k);return tuple((lam*k[j]-v[j])/(lam-rho) for j in range(2))
def powB(j):
    A=ident();M=B if j>=0 else Bi
    while j:
        if j%2:A=mul(M,A)
        j=abs(j)//2;M=mul(M,M)
    return A
def op(x):return np.linalg.norm(x,2)
def ep(x):return np.exp(2j*pi*float(x%D(1))) if isinstance(x,D) else np.exp(2j*pi*float(x%1))
def ordinary(n,a,b):
    # integer labels including very large ordinary-half shifts, not raw modulo N
    x=np.arange(n);W=np.zeros((n,n),complex)
    phase=np.exp(2j*pi*np.array([(a*(2*int(j)+b))%(2*n) for j in x])/(2*n))
    W[x,(x+b%n)%n]=phase
    return W
r=defaultdict(F)
for a,aa in [(0,F(1)),(-7,F(-1,2)),(7,F(-1,2))]:
 for b,bb in [(0,F(1)),(-1,F(1,2)),(1,F(1,2))]:r[a+b]+=aa*bb
c=defaultdict(complex)
for k in (-7,7):c[k,0]+=.5
c[0,0]-=.1
for k,a in r.items():
    c[k,0]+=a/10;c[k-1,0]+=1j*a/200;c[k+1,0]-=1j*a/200
    for b in (-1,1):c[k,b]+=complex(-3,-4*b)*float(a)*((-1)**k)/1000
c={w:z for w,z in c.items() if z}
class Native:
    def __init__(self,n,tau):
        self.n=n;self.tau=tau;self.freq=list(c);self.sy=np.array([c[v]*ordinary(n,*v) for v in self.freq])
        x=np.arange(n);i,j=x[:,None],x[None,:]
        self.M=np.exp(2j*pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
        self.zero=(D(0),D(0));self.U=self.step(self.zero)
        for k in ((1,0),(-2,3),(0,1),(-7,1)):
            ck(op(self.M@ordinary(n,*k)@self.M.conj().T-ordinary(n,*mv(B,k)))<6e-13,'true_ordinary_bare_covariance')
    def step(self,y):
        yy=mv(B,y);n=self.n
        phases=np.array([ep(det(v,yy)/n) for v in self.freq]);A=np.einsum('s,sab->ab',phases,self.sy)
        ck(op(A-A.conj().T)<2e-13,'actual_unwrapped_shifted_hermitian_kick')
        return expm(1j*n*self.tau*A)@self.M
    def prod(self,y,J):
        out=np.eye(self.n,dtype=complex)
        for _ in range(abs(J)):
            if J>=0:
                out=self.step(y)@out;y=mv(B,y)
            else:
                y=mv(Bi,y);out=self.step(y).conj().T@out
        return out
    def W(self,k,x=None,J=22,s=None,J2=None):
        if x is None:x=self.zero
        if s is None:s=ps(k)
        u=sub(s,tuple(map(D,k)));J2=J if J2 is None else J2
        R=self.prod(add(x,s),J).conj().T@self.prod(x,J)
        U=self.prod(add(x,u),-J2).conj().T@self.prod(x,-J2)
        scalar=ep((det(s,u)/2-det(x,k))/self.n)
        return scalar*R.conj().T@ordinary(self.n,*k)@U
    def ret(self,x,J):
        y=mv(powB(J),x);h=sub(y,x)
        k=tuple(int(a.to_integral_value()) for a in h)
        ck(max(abs(a-D(b)) for a,b in zip(h,k))<D('1e-70'),'actual_middle_twist_closes_exact_integer')
        return ep(det(x,y)/(2*self.n))*ordinary(self.n,*neg(k))@self.prod(x,J)
# Exact same-unitary gauges, both clock parities, including large integer
# winding shifts relative to the small finite dimension.
for n in (3,5,7):
 N=Native(n,.037)
 for m in (8,9,13):
  j=m//2;E=tuple(tuple(a-b for a,b in zip(row,Irow)) for row,Irow in zip(powB(m),ident()))
  A,Bb=E;da=det(A,Bb)
  for l in ((1,0),(-1,2),(13,-9)):
    w=mv(((Bb[1],-A[1]),(-Bb[0],A[0])),l);s=tuple(-D(a)/da for a in w);x=mv(powB(j),s)
    W=N.W(l,J=j,J2=m-j,s=s);P=np.linalg.matrix_power(N.U,j);U=np.linalg.matrix_power(N.U,m)
    expected=P@W@U@P.conj().T;actual=N.ret(x,m)
    ck(op(actual-expected)<3e-11,'finite_physical_midpoint_identity_all_scalar_phases_even_odd')
 for k in ((1,1),(-2,1),(3,-1)):
    W=N.W(k,J=23)
    ck(op(W.conj().T@W-np.eye(n))<3e-12,'actual_holonomy_unitarity')
    for e in ('1e-2','1e-5','1e-8'):
        x=scale(ps((1,0)),D(e));z=N.W(k,x,J=25);q=float(abs(x[0])+abs(x[1]));bound=q*(1+sum(abs(a) for a in k))*(1+log(2/q))
        ck(op(z-W)<50*bound+2e-12,'stable_line_true_mixed_base_modulus_finite')
# Actual geometric loops on far unwrapped integer labels: compare orientation
# and verify that separating the pulses really reduces the operator error.
N=Native(3,.035)
for ks in (((1,0),(0,1),(-1,1)),((1,1),(-1,0),(0,-1)),((2,-1),(1,2),(-1,0))):
 base=[N.W(k,J=25) for k in ks];prev=1e9
 for g in (4,7,10):
    dates=tuple(i*g for i in range(len(ks)))
    l=(0,0);boost=[]
    for k,W,t in zip(ks,base,dates):
        l=add(l,mv(powB(t),k));P=np.linalg.matrix_power(N.U,t);boost.append(P@W@P.conj().T)
    Y=np.eye(N.n,dtype=complex)
    for W in boost:Y=Y@W
    actual=N.W(l,J=dates[-1]+25)
    err=op(actual-Y);bound=100*len(ks)*9*(1+g)*float(lam**(-g))
    ck(err<bound+3e-10,'actual_single_geometric_winding_vs_ordered_boosted_pulses')
    Ybad=np.eye(N.n,dtype=complex)
    for W in boost[::-1]:Ybad=Ybad@W
    if g>=7:ck(op(actual-Ybad)>max(1e-3,err*2),'wrong_reversed_noncommuting_pulse_order_rejected')
    if g==10:ck(err<prev+.00001,'large_spacing_actual_error_decreases')
    prev=err
# Complete exact integer-code injection (including odd m) and true period
# annihilator: no finite-twist duplication in these stress codes.
for R,g,m in ((1,4,19),(1,5,24),(2,5,27),(2,6,30)):
  s=3;dates=(0,g,2*g);Es=sub(powB(m)[0],ident()[0]),sub(powB(m)[1],ident()[1]);a,b=Es[0];c0,d=Es[1];dm=a*d-b*c0
  labels=list(product(range(-R,R+1),repeat=2));codes=set();twists=set()
  for ks in product(labels,repeat=s):
    l=(0,0)
    for k,t in zip(ks,dates):l=add(l,mv(powB(t-g),k))
    codes.add(l);u=mv(((d,-b),(-c0,a)),l);twists.add(tuple((-z)%abs(dm) for z in u))
  ck(len(codes)==len(twists)==len(labels)**s,'full_compatible_code_injective_actual_annihilator')
# Conditional mean with explicitly HISTORY-dependent noncommuting corrections.
# Last-to-first independent choices exact, not averaged norm of vectors.
n=2;W=[np.array([[1,0],[0,1]],complex),np.array([[0,1],[1,0]],complex),np.diag([1,-1]),np.array([[0,-1j],[1j,0]],complex)]
H=[np.diag([.8,-.8]),np.array([[0,.7],[.7,0]]),np.array([[0,.3j],[-.3j,0]]),np.diag([-.6,.6])]
X=np.array([[.2,1.3j],[-.2j,-.2]],complex);X/=np.linalg.norm(X);e=.01;rho0=0.;delta=2*e
for s in (1,2,3,4,5):
    mean=np.zeros_like(X);last_norms=[]
    for ks in product(range(4),repeat=s):
        Y=X.copy();hist=0
        for k in ks[::-1]:
            V=expm(1j*e*H[(hist+k)%4])@W[k];Y=V@Y@V.conj().T;hist=(2*hist+k+1)%7
        mean+=Y;last_norms.append(np.linalg.norm(Y))
    mean/=4**s
    ck(max(abs(np.array(last_norms)-1))<2e-13,'conditional_realizations_norm_one_not_mean_norm')
    ck(np.linalg.norm(mean)<=rho0**s+delta/(1-rho0)+1e-13,'conditional_history_error_not_accumulating')
print(json.dumps({'scope':'Finite true native mixed fractional charts, geometric unwrapped windings, exact code injection and conditional channel; no fixed-pin limit asserted.','checks':C},sort_keys=True,indent=2))
