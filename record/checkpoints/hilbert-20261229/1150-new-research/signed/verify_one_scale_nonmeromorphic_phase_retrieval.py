"""One-scale monodromy, exact essential Laurent inverse, all-correlated multiplicity and bad stability."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial
import json
import mpmath as mp
C=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    C[s]+=1
def inv(a):
    n=len(a)
    A=[[Q(v) for v in row]+[Q(j==i) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next(k for k in range(j,n) if A[k][j])
        A[k],A[j]=A[j],A[k];q=A[j][j];A[j]=[x/q for x in A[j]]
        for k in range(n):
            if k!=j:
                q=A[k][j];A[k]=[x-q*y for x,y in zip(A[k],A[j])]
    return [row[n:] for row in A]
def mv(A,v):return [sum(a*b for a,b in zip(row,v)) for row in A]
# Any finite Taylor polynomial in the analytic multiplier of s^-2 exp(1/s)
# can be read from sufficiently many NEGATIVE coefficients even when the multiplier vanishes at the singular point.
for j in range(1,8):
 for start in range(6):
    mat=[[Q(1,factorial(start+k+l)) for l in range(j)] for k in range(j)]
    back=inv(mat)
    for k in range(j):
        a=[Q(l+1) if l>=k else Q(0) for l in range(j)]
        c=mv(mat,a)
        ck(mv(back,c)==a and all(x>0 for x in c),'finite-essential-germ-recovery-after-arbitrary-zero-order')
def pr(xs):
 z=1
 for x in xs:z*=x
 return z
# Tensor Stieltjes transforms, unknown fully dependent multiplicity and arbitrary finite joint laws.
for n,k in ((2,2),(2,3),(3,2),(2,4),(4,2)):
 ix=list(product(range(1,n+1),repeat=k));m=[[pr(Q(1,1+s*t) for s,t in zip(a,b)) for b in ix] for a in ix];im=inv(m)
 for seed in range(5):
    mass=[Q((i*i+seed*i+2)%7) for i in range(len(ix))];mass=[p/sum(mass) for p in mass]
    ck(mv(im,mv(m,mass))==mass,'joint-entire-correlated-multiset-exactly-recovered')
 for i in range(len(ix)):
    x=[Q(j==i) for j in range(len(ix))];ck(mv(im,mv(m,x))==x,'tensor-Cauchy-every-support-atom')
for t,u in product(range(1,9),repeat=2):
 A=Q(1,2*(1+t)*(1+u))+Q(1,2*(1+2*t)*(1+2*u))
 B=Q(1,2*(1+t)*(1+2*u))+Q(1,2*(1+2*t)*(1+u))
 ck(A>B,'same-all-margins-unequal-correlated-Stieltjes')
mp.mp.dps=58
a=mp.mpf('1.125')
def ker(z,alpha):
 s=a+1j*z
 if alpha is None:return s**-2*mp.exp(1/s)
 return s**(-alpha)
# Analytic continuation of the actual configuration via fine loop and continuous arguments, never by injecting a prescribed target phase.
for A in ('1.5','2.3','2.5','3.25'):
 alpha=mp.mpf(A)
 for n in (1,2,4):
  xs=[mp.mpf(j*j+2*j)/3 for j in range(n)]
  marks=[mp.mpc(j+1,j*j+2) for j in range(n)]
  def field(z,ws):return sum(u*ker(z-x,alpha) for u,x in zip(ws,xs))
  for j,x0 in enumerate(xs):
   for r in (mp.mpf('.04'),mp.mpf('.19')):
    traj=[x0+1j*a-1j*r*mp.exp(2j*mp.pi*k/48) for k in range(49)]
    slist=[[a+1j*(z-x) for z in traj] for x in xs];vals=[]
    for seq in slist:
       arg=mp.arg(seq[0])+sum(mp.arg(seq[k+1]/seq[k]) for k in range(48))
       vals.append(mp.exp(-alpha*(mp.log(abs(seq[-1]))+1j*arg)))
    start=field(traj[0],marks);end=sum(w*v for w,v in zip(marks,vals))
    refl=mp.conj(field(mp.conj(traj[0]),marks))
    jump=(end-start)*refl
    expected=(mp.exp(-2j*mp.pi*alpha)-1)*ker(traj[0]-x0,alpha)*marks[j]*refl
    ck(abs(jump-expected)<mp.mpf('1e-49')*(1+abs(expected)),'native-halfplane-local-loop-removes-all-regular-background')
    if n>=2 and j==0:
       ws=[mp.mpc(0)]*n;ws[0]=1;ws[1]=-ker(-1j*a,alpha)/ker(x0-1j*a-xs[1],alpha)
       fopp=field(x0-1j*a,ws);near=field(mp.conj(traj[0]),ws)
       ck(abs(fopp)<mp.mpf('1e-50') and abs(near)>mp.mpf('1e-10'),'opposite-reflected-zero-does-not-erase-nonmeromorphic-germ')
for alpha in (mp.mpf('1.5'),mp.mpf('2.25'),None):
 for w in (mp.mpf('-.34'),mp.mpf('0'),mp.mpf('.73')):
    def freq(x):
      if x==0:return 0
      if alpha is None:
       u=2*mp.pi*x
       return 4*mp.pi**2*x*mp.exp(-a*u)*mp.besseli(1,2*mp.sqrt(u))/mp.sqrt(u)
      return (2*mp.pi)**alpha/mp.gamma(alpha)*x**(alpha-1)*mp.exp(-2*mp.pi*a*x)
    val=mp.quad(lambda x:freq(x)*mp.exp(-2j*mp.pi*x*w),[0,1,4,mp.inf])
    ck(abs(val-ker(w,alpha))<mp.mpf('1e-48'),'positive-forward-Fourier-template-independent-quadrature')
    for R in (10,30,100):
       t=mp.mpf('.25');f1=ker(t,alpha);f2=ker(t-R,alpha);p=2 if alpha is None else alpha
       ck(abs(abs(f1+f2)**2-abs(f1-f2)**2)<=mp.mpf('12')*R**(-p),'strong-phase-inverse-not-uniformly-stable')
print(json.dumps(dict(sorted(C.items())),indent=2))
