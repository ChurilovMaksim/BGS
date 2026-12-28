#!/usr/bin/env python3
"""Independent finite guards for exact source 1d143f1f...; not a full asymptotic proof."""
import os,sys
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product
from math import pi, log, ceil
import numpy as np
from scipy.linalg import expm
import json

def ck(p,msg):
    if not p: raise RuntimeError(msg)
B=((3,2),(4,3)); I=((1,0),(0,1))
def mm(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(a,v):return tuple(sum(a[i][k]*v[k] for k in range(2)) for i in range(2))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def det(a): return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def adj(a):return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def minus(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
def power(k):
    b=B if k>=0 else adj(B); k=abs(k); a=I
    while k:
        if k&1:a=mm(a,b)
        b=mm(b,b); k//=2
    return a
def qkey(m,v):
    a=minus(power(m),I); d=abs(det(a)); return tuple(int(x)%d for x in mv(adj(a),v))
def exact_codes():
    total=0; cases=[]
    # Enumerate ordinary small boxes, both signed/positive dates, even/odd m.
    for R,ts,ms in [(1,(-4,1,7),(27,28)),(2,(-7,1),(24,25)),(2,(0,7,15),(35,36)),(3,(-9,0),(29,30))]:
        a=list(product(range(-R,R+1),repeat=2))
        j=(ts[0]+ts[-1])//2
        words=[]
        for ks in product(a,repeat=len(ts)):
            l=(0,0)
            for t,k in zip(ts,ks): l=add(l,mv(power(t-j),k))
            words.append(l)
            ck((2*l[0]*l[0]-l[1]*l[1])!=0 or l==(0,0),"Pell nonzero norm")
        ck(len(set(words))==len(words) and words.count((0,0))==1,"integer injection")
        for m in ms:
            keys=[qkey(m,l) for l in words]
            ck(len(set(keys))==len(words),"finite quotient injection")
            # Middle permutation computed in exact finite quotient.
            mid=[qkey(m,mv(power(m//2),l)) for l in words]
            ck(len(set(mid))==len(words),"odd/even middle group permutation")
            total+=len(words)
            cases.append(dict(R=R,s=len(ts),m=m,words=len(words)))
    # Deliberately too-short separation: two nonzero tuples alias already in Z².
    a=list(product(range(-4,5),repeat=2))
    words=[add(x,mv(B,y)) for x,y in product(a,repeat=2)]
    ck(len(set(words))<len(words),"short gap negative control")
    a=minus(power(9),I)
    ck(qkey(9,mv(a,(1,0)))==qkey(9,(0,0)),"physical lattice alias negative control")
    return total,cases

# Q(sqrt(2)) exact scalar arithmetic (not floating-point evaluation).
class Q2:
    def __init__(self,a=0,b=0): self.a=F(a); self.b=F(b)
    def __add__(self,x):
        if not isinstance(x,Q2):x=Q2(x)
        return Q2(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return Q2(-self.a,-self.b)
    def __sub__(self,x): return self+-x if isinstance(x,Q2) else self+Q2(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        if not isinstance(x,Q2):x=Q2(x)
        return Q2(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __eq__(self,x):
        if not isinstance(x,Q2):x=Q2(x)
        return self.a==x.a and self.b==x.b
    def __truediv__(self,x):
        if not isinstance(x,Q2):x=Q2(x)
        d=x.a*x.a-2*x.b*x.b
        return self*Q2(x.a/d,-x.b/d)
def w(a,b):return a[0]*b[1]-a[1]*b[0]
def neg(a):return tuple(-x for x in a)
def frac(v,d):return tuple(Q2(x)/d for x in v)
def Ps(k):
    # Eigenvectors (1,+/-sqrt2); stable projection.
    x,y=k
    return (Q2(F(x,2),-F(y,4)),Q2(F(y,2),-F(x,2)))
def seam_checks():
    n=0
    for m in range(1,21):
        a=minus(power(m),I); d=det(a)
        for k in product(range(-3,4),repeat=2):
            s=Ps(k);u=sub(s,k);v=frac(mv(adj(a),neg(k)),d);delta=sub(v,s)
            j=m//2
            ck(mv(power(j),v)==mv(power(-(m-j)),sub(v,k)),"odd/even exact middle seam")
            # Restored two maps have equal net shifts and phase difference omega(delta,k).
            ck(sub(v,s)==sub(sub(v,k),u),"target-chart shifts")
            ck(w(sub(v,k),neg(u))-w(v,neg(s))==w(delta,k),"restored Weyl scalar ratio")
            # Pair cancellation of initial and transported triple exact in Q(sqrt2).
            x=(Q2(F(7,11),F(2,9)), Q2(F(-3,8),F(4,7)))
            for t in (j,-j,0):
                bx=mv(power(t),x);bs=mv(power(t),s)
                ck(w(neg(x),neg(s))+w(neg(add(bx,bs)),bs)==0,"triple Weyl phase")
                n+=1
            r=Ps((k[1],-k[0]))
            ck(w(s,r)==0,"stable collinear no phase")
    return n

# Literal Fourier kick, ordinary odd modular midpoint. Stress nonzero coupling for visible finite checks.
def native_chart(n,tau,y):
    # a(y) = translation by D B y / N of the kick (fixed sign convention),
    # followed by the physical bare metaplectic. All derivative comparisons use same chart.
    x=np.arange(n);i,j=np.meshgrid(x,x,indexing='ij')
    P=(3*i*i-2*i*j+3*j*j)%n
    M=np.exp(2j*pi*((-pow(8,-1,n)*P)%n)/n)/np.sqrt(n)
    v=np.asarray(B,dtype=float)@np.asarray(y,dtype=float); dq=v[1]/n;dp=-v[0]/n
    q=x/n+dq
    rr=lambda q:(1-np.cos(14*pi*q))*(1+np.cos(2*pi*q))
    V=np.cos(14*pi*q)+rr(q)*(.1+np.sin(2*pi*q)/100)-.1
    A=np.diag(V.astype(complex)); a=(-3-4j)/1000*rr(q+(1+1/n)/2)*np.exp(2j*pi*dp)
    A[x,(x+1)%n]+=a; A[(x+1)%n,x]+=a.conjugate()
    return expm(1j*n*tau*A)@M
def invchart(n,tau,y):
    return native_chart(n,tau,np.array(adj(B),float)@y).conj().T
def num_norm(a):return np.linalg.norm(a,2)
def relative_matrix_checks():
    lam=3+2*np.sqrt(2.);es=np.array([1.,-np.sqrt(2.)]);eu=np.array([1.,np.sqrt(2.)])
    maxmixed=0.;maxtel=0.;count=0
    # Compare exact finite products and explicit right-append recursion at real stable-line x.
    for n in (5,9):
      for tau in (.014,.003):
       for a0,b0 in ((.002,.7),(.0007,1.3),(.003,.35)):
        x=a0*es;u=b0*eu
        P=np.eye(n,dtype=complex);D=P.copy();Pz=P.copy()
        Rel=P.copy();Relz=P.copy();Dz=P.copy()
        for j in range(7):
            y=(lam**j)*x;d=(lam**(-j))*u
            ax=invchart(n,tau,y);adu=invchart(n,tau,y+d)
            az=invchart(n,tau,np.zeros(2));adz=invchart(n,tau,d)
            gx=adu.conj().T@ax;gz=adz.conj().T@az
            mmix=num_norm(gx-gz)/((tau*tau+tau/n)*np.linalg.norm(x)*np.linalg.norm(u))
            maxmixed=max(maxmixed,mmix)
            ck(mmix<2e5,"mixed derivative finite stress")
            ex=P.conj().T@gx@P;ez=Pz.conj().T@gz@Pz
            Rel=Rel@ex;Relz=Relz@ez;P=ax@P;D=adu@D;Pz=az@Pz;Dz=adz@Dz
            err=max(num_norm(Rel-D.conj().T@P),num_norm(Relz-Dz.conj().T@Pz))
            ck(err<1e-10,"right-append chronological unstable relative product")
            maxtel=max(maxtel,err);count+=1
    return count,maxmixed,maxtel

def weyl(n,a,b):
    x=np.arange(n);Z=np.exp(2j*pi*b*x/n);W=np.zeros((n,n),complex)
    W[x,(x+a)%n]=Z
    return W
def channel(U):return np.kron(U.conj(),U)
def noisy_channel_checks():
    # Exhaustive history-dependent conditional channel, not independent matrices.
    n=3;d=n*n;v=np.eye(n).reshape(d,order='F')/np.sqrt(n);Pi=np.outer(v,v.conj())
    A=[weyl(n,a,b) for a,b in product(range(n),repeat=2)]
    W=np.array([[1,1,1],[1,np.exp(2j*pi/3),np.exp(4j*pi/3)],[1,np.exp(4j*pi/3),np.exp(8j*pi/3)]])/np.sqrt(n)
    H=np.array([[.3,.15+.1j,-.2j],[.15-.1j,-.2,.1], [.2j,.1,.4]],complex)
    H=H/max(1,num_norm(H));rho=0.;records=[]
    for k in (2,3):
      for eps in (.007,.031):
        mean=np.zeros((d,d),complex);worst=0.
        for tup in product(range(n*n),repeat=k):
            Y=np.eye(n,dtype=complex)
            for i in reversed(range(k)):
                later=sum((j+2)*tup[j] for j in range(i+1,k))
                # deliberately depends on later choices and current digit
                # (not merely conjugated independent ideal variables)
                ang=eps*np.sin(1.7*(1+tup[i])+0.7*later+i)
                ideal=np.linalg.matrix_power(W,i)@A[tup[i]]@np.linalg.matrix_power(W.conj().T,i)
                Y=expm(1j*ang*H)@ideal@Y
            mean+=channel(Y)/(n*n)**k
        err=num_norm(mean-Pi)
        ck(err<=2*eps+1e-11,"nonaccumulating conditional channel recursion")
        ck(err>1e-9,"negative independent-factorization control")
        records.append(dict(k=k,eps=eps,words=(n*n)**k,defect=err))
    return records

def main():
    cc,cases=exact_codes(); s=seam_checks();n,m,t=relative_matrix_checks(); c=noisy_channel_checks()
    return dict(status="PASS",source_sha256="1d143f1f149823af39a39b68b18d1be70621e918ec65875c641c0127bfd50ceb",scope="exact Pell/quotient/phase guards; stress-coupling native chart mixed derivatives and ordered recursion, abstract history-dependent depolarizer countercontrol; not high tensor gap or pin",exact_code_words=cc,code_cases=cases,exact_seam_triples=s,finite_native_relative_steps=n,max_scaled_mixed_defect=m,max_ordered_product_error=t,conditional_channel_controls=c)
if __name__=="__main__": print(json.dumps(main(),indent=2,sort_keys=True))
