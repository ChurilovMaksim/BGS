"""Finite integrity of the one-clock, one-return identification mechanism. LW is not proved by numerics."""
from collections import Counter
import json, math, hashlib
from pathlib import Path
from fractions import Fraction as Fr
from sympy.polys.domains import QQ_I as Z, QQ
import mpmath as mp
C=Counter()
SOURCE_SHA='ed7307bc9ad1f626f099ec4b3ccf4e6d6e9e8363d51dca769f53da21d1a6ec55'
source=Path(__file__).with_name('single_bunched_return_native_hamiltonian_identification.md')
if hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE_SHA:raise ArithmeticError('source pin mismatch')
def ck(key,x):
    if not x: raise ArithmeticError(key)
    C[key]+=1
def z(a,b=0): return Z(QQ(a),QQ(b))
zero=z(0);one=z(1);ii=z(0,1)
def conj(a):return Z(a.x,-a.y)
def mat(n,fn):return tuple(tuple(fn(i,j) for j in range(n)) for i in range(n))
def mm(a,b):return mat(len(a),lambda i,j:sum((a[i][k]*b[k][j] for k in range(len(a))),zero))
def adj(a):return mat(len(a),lambda i,j:conj(a[j][i]))
def add(a,b):return mat(len(a),lambda i,j:a[i][j]+b[i][j])
def I(n):return mat(n,lambda i,j:one if i==j else zero)
def dz(k):return (one,ii,-one,-ii)[k%4]
def plain(x):return complex(float(x.x),float(x.y))
def tpower(a,m):
    if m<0:a={-w:adj(v) for w,v in a.items()};m=-m
    n=len(next(iter(a.values())));d={0:I(n)}
    for _ in range(m):
        e={}
        for w,M in d.items():
            for v,H in a.items():
                p=mm(M,H)
                e[w+v]=add(e[w+v],p) if w+v in e else p
        d=e
    return d
def peval(f,u):
    n=len(next(iter(f.values())))
    return mat(n,lambda i,j:sum((v[i][j]*u**w for w,v in f.items()),zero))
def rotor(n,i,j,q=0):
    a=z(Fr(3,5));b=z(Fr(4,5))*dz(q)
    return mat(n,lambda k,l: a if k==l and k in (i,j) else b if (k,l)==(i,j) else -conj(b) if (k,l)==(j,i) else one if k==l else zero)
for n in (2,3,4):
    R=I(n)
    for k in range(n-1):R=mm(R,rotor(n,k,k+1,k))
    M=mat(n,lambda i,j:dz(i+1) if i==j else zero)
    freq=list(range(-2,-2+n))
    U={w:mm(mat(n,lambda i,j:R[i][l]*conj(R[j][l])),M) for l,w in enumerate(freq)}
    ck('noncommuting_generator',any(v[i][j]!=zero for v in U.values() for i in range(n) for j in range(n) if i!=j))
    for m in (-3,-1,1,2,4,5):
        d=tpower(U,m);w=2*abs(m);L=2*w+1;D=(2*n)**2+1
        s=[L*(D*l+l*l) for l in range(2*n)]
        y=[one]+[zero]*(n-1)
        cc=[z(2) if k%2==0 else y[k//2]-z(2) for k in range(2*n)]
        q={}
        for l,v in d.items():
            for r in range(2*n):
                for b in range(2*n):
                    j=s[b]-s[r]+l
                    q[j]=q.get(j,zero)+conj(cc[r])*cc[b]*v[r//2][b//2]
        for i in range(n):
            for j in range(n):
                b=s[2*j+1]-s[2*i]
                f=conj(cc[2*i])*cc[2*j+1]
                for l in range(-w,w+1):
                    expect=d[l][i][j] if l in d else zero
                    ck('exact_all_bands_with_duplicates_grouped',q.get(b+l,zero)/f==expect)
        ck('bare_anchoring',sum(q.values(),zero)==dz(m))
        # Direct evaluation on formal unit root i avoids gigantic rational exponents and independently
        # validates which side is conjugated and which normalizing power is taken.
        for u in (one,ii,-one,-ii):
            matU=peval(d,u)
            x=[cc[2*j]*u**s[2*j]+cc[2*j+1]*u**s[2*j+1] for j in range(n)]
            obs=sum((conj(x[i])*matU[i][j]*x[j] for i in range(n) for j in range(n)),zero)
            data=sum((v*u**w for w,v in q.items()),zero)
            ck('bunched_signal_direct_vs_series',obs==data and obs**2==data**2 and obs**3==data**3)
        ck('one_carrier_diagonal_collision',len({s[2*i]-s[2*i] for i in range(n)})==1)
        # Reversed signs in the frequency readout must actually be detectable on this source.
        off=[(i,j,l) for i in range(n) for j in range(n) if i!=j for l in d]
        ck('reversed_bra_rejected',any(q.get(s[2*i]-s[2*j+1]+l,zero)!=conj(cc[2*i])*cc[2*j+1]*d[l][i][j] for i,j,l in off))
for n in range(2,31):
    D=(2*n)**2+1
    s=[D*j+j*j for j in range(2*n)]
    centers={b-a for a in s for b in s if b!=a}
    ck('global_tag_uniqueness',len(centers)==2*n*(2*n-1))
    for b in range(2*n):
        for a in range(b):
            diff=s[b]-s[a];sep,rem=divmod(diff,D)
            ck('exact_quotient_remainder',sep==b-a and rem==sep*(a+b))
    ck('equally_spaced_bad_tags',len({b-a for a in range(2*n) for b in range(2*n) if a!=b})<len(centers))
# Actual small odd native BGS matrices with ORIGINAL modular midpoint, alpha and literal pin.
mp.mp.dps=145
ex=lambda x:mp.exp(1j*x)
def asp(a):return a.conjugate().transpose()
def dot(v,H,w):return (asp(v)*H*w)[0]
def norm(v):return mp.sqrt(mp.re((asp(v)*v)[0]))
def actual(n):
    tau=2*mp.pi;hh=pow(2,-1,n);inv8=pow(8,-1,n)
    def rft(x):return (1-mp.cos(7*tau*x/n))*(1+mp.cos(tau*x/n))
    A=mp.matrix(n);M=mp.matrix(n)
    al=(-3+4j)/mp.mpf(5)
    for i in range(n):
        xx=tau*i/n
        A[i,i]=mp.cos(7*xx)+rft(i)*(mp.mpf(1)/10+mp.sin(xx)/100)-mp.mpf(1)/10
        for ell in (-1,1):A[i,(i+ell)%n]+=rft((i+hh*ell)%n)*(al**(-ell))/200
        for j in range(n):
            M[i,j]=ex(tau*((-inv8*(3*i*i-2*i*j+3*j*j))%n)/n)/mp.sqrt(n)
    ck('literal_model_unitarity',mp.norm(asp(M)*M-mp.eye(n))<mp.mpf('1e-136') and mp.norm(A-asp(A))<mp.mpf('1e-136'))
    ck('literal_model_norm_bound',max(sum(abs(A[i,j]) for j in range(n)) for i in range(n))<2)
    return A,M
for n in (3,5,7,9):
    A,M=actual(n);t=mp.mpf(n)/mp.mpf(10)**80
    U=mp.expm(1j*t*A)*M; d1=mp.norm(U-M)
    ck('literal_nonrounded_perturbation',mp.mpf('1e-83')<d1<mp.mpf('1e-74'))
    for m in (1,3*n//2,3*n//2+1):
        pow0=M**m;p1=U**m
        # Every nonzero operator has some nonzero quadratic observation from these spanning reference rays.
        rays=[]
        for i in range(n):
            v=mp.matrix(n,1);v[i]=1;rays.append(v)
        for i in range(n):
            for j in range(i):
                for e in (1,1j):
                    v=mp.matrix(n,1);v[i]=2/mp.sqrt(5);v[j]=e/mp.sqrt(5);rays.append(v)
        y=max(rays,key=lambda v:abs(dot(v,pow0,v)))
        ck('bare_anchor_nonzero',abs(dot(y,pow0,y))>mp.mpf('.01'))
        L=4*m+1;D=(2*n)**2+1;s=[L*(D*j+j*j) for j in range(2*n)]
        X=mp.matrix([2*ex(t*s[2*j])+(y[j]-2)*ex(t*s[2*j+1]) for j in range(n)])
        v=X/norm(X);Q=dot(v,p1,v)
        ck('normalized_phase_probe',abs(dot(X,p1,X)**2/norm(X)**4-Q**2)<mp.mpf('1e-135'))
        # Independent tensor indices, no permanent routine.
        direct=sum(mp.conj(v[i]*v[j])*(p1*v)[i]*(p1*v)[j] for i in range(n) for j in range(n))
        ck('literal_boson_tensor_return',abs(direct-Q**2)<mp.mpf('1e-134'))
        ck('nonzero_actual_phase',abs(Q)>mp.mpf('.006'))
# One simple-power assumption is material. Matrix involution destroys off-diagonal kick in every even date.
for angle in (mp.mpf('.02'),mp.mpf('.3'),mp.mpf('1.7')):
    A=mp.matrix([[0,1],[1,0]]);M=mp.diag([1,-1]);U=mp.expm(1j*angle*A)*M
    ck('noncommuting_root_clock_counterexample',mp.norm(U-M)>.01 and mp.norm(U**2-mp.eye(2))<mp.mpf('1e-137'))
# Algebraic arbitrarily-close phase aliases in bounded class for t*=8.
for h in (2,3,5):
    for digit in (6,12,24,40):
        t=mp.mpf(8);c=mp.floor(2*mp.pi*10**digit/(t*h))/(10**digit)
        ck('bounded_alias_kick',0<c<1)
        for m in (1,2,7,19):
            ck('complex_signal_unstable_bound',abs(ex(t*c*h*m)-1)<10*h*m*mp.mpf(10)**(-digit) and abs(ex(t*c)-1)>.8)
for n in range(2,106):
    for ss in (Fr(1,7),Fr(n-1),Fr(n),Fr(n*4,3)):
        sq=1-2/ss+n/ss**2
        ck('relative_frobenius_rankone_obstruction',sq>=1-Fr(1,n) and ((sq==1-Fr(1,n))==(ss==n)))
print(json.dumps({'source_sha256':SOURCE_SHA,'controls':dict(sorted(C.items())),'total':sum(C.values()),'native_model':'4 odd dimensions with literal 10^-80 coupling at 145 decimal digits; finite diagnostics, not LW or universality certification'},sort_keys=True))
