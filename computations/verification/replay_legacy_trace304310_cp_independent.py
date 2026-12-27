"""Independent CP reconstruction with exact rational interval scalars and conservative binary64 error budgets.
Input Yc archived, s frozen to stored N12 binary64 values; no proprietary core data.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt, factorial,comb
from pathlib import Path
import numpy as np
import json
root=Path(__file__).resolve().parent
D=495;K=55; NB=9; u=2**-53
S=10**100
# fixed-point rational interval ops in integers
def const(x):
    x=F(x)*S
    return x.numerator//x.denominator,-(-x.numerator//x.denominator)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    v=[a*b for a in x for b in y]
    return min(v)//S,-(-max(v)//S)
def div(x,y):
    assert y[0]>0 or y[1]<0
    v=[F(a*S,b) for a in x for b in y]
    v0,v1=min(v),max(v)
    return v0.numerator//v0.denominator,-(-v1.numerator//v1.denominator)
def sqrtint(n):
    z=isqrt(n*S*S);return z,z+1
def powi(x,n):
    ans=const(1)
    for _ in range(n):ans=mul(ans,x)
    return ans
def mid(x):return float(F(x[0]+x[1],2*S))
def err(x,v):return max(abs(F(v)-F(x[0],S)),abs(F(v)-F(x[1],S)))
sq=sqrtint(2); lam=add(const(3),mul(const(2),sq)); ilam=div(const(1),lam);cc=div(const(1),sub(lam,ilam))
# rigorous Machin formula pi =16 atan(1/5)-4 atan(1/239); 180 terms
def atan_inverse(a):
    ans=const(0)
    for j in range(180):
        ans=add(ans,const(F((-1)**j,(2*j+1)*a**(2*j+1))))
    tail=const(F(1,(361)*a**361))
    return add(ans,(-tail[1],tail[1]))
pi=sub(mul(const(16),atan_inverse(5)),mul(const(4),atan_inverse(239)))
rho=const('1.2')
def sincos(x):
    # turn x reduced to [-1/2,1/2], phase e^(2pi i x).
    j=round(mid(x));x=mul(mul(const(2),pi),sub(x,const(j)))
    assert max(abs(t) for t in x)<4*S
    x2=mul(x,x);co=const(1);si=x;tc=co;ts=si
    for k in range(1,81):
        tc=div(neg(mul(tc,x2)),const((2*k-1)*(2*k)))
        ts=div(neg(mul(ts,x2)),const((2*k)*(2*k+1)))
        co=add(co,tc);si=add(si,ts)
    # 4^162/162! < 10^-100; allow few units fixed point
    assert F(4**162,factorial(162)) < F(1,S)
    return (co[0]-1,co[1]+1),(si[0]-1,si[1]+1)
def J(n):
    n0=abs(n)
    t=const(F(9,10)**n0/factorial(n0)); ans=t
    for j in range(1,61):
        t=div(neg(mul(t,const(F(81,100)))),const(j*(n0+j)))
        ans=add(ans,t)
    tail=div(mul(t,const(F(81,100))),const(61*(n0+61)))
    assert tail[1]>=0
    ans=(ans[0]-tail[1],ans[1]+tail[1])
    return neg(ans) if n<0 and n%2 else ans

def crot(r,i,k):return [(r,i),(neg(i),r),(neg(r),neg(i)),(i,neg(r))][k%4]
js={n:J(n) for n in range(-60,61)}
# s stored in readable input, freeze binary64 exactly
r,i=json.load(open(root/'lineN12/logs/adapted_norm_t0.0_k0.45.json'))['s']
s0=complex(r,i);sr,si=const(F(r)),const(F(i));s2=add(mul(sr,sr),mul(si,si))
def scal(n,c):
    turn=add(mul(cc,const(F(n*n,2)+n*c)),const(F(n,2)))
    a,b=sincos(turn);a,b=crot(mul(a,js[n]),mul(b,js[n]),n)
    a,b=div(add(mul(a,sr),mul(b,si)),s2),div(sub(mul(b,sr),mul(a,si)),s2)
    z=complex(mid(a),mid(b)); er=err(a,z.real)+err(b,z.imag)
    assert er<= F(10,1)*F(u)*F(abs(z)) # generous relative scalar bound
    return z
def param(a):
    z=mid(a)
    assert err(a,z)<=2*F(u)*abs(F(z)) or a==(0,0)
    return z
l=param(ilam)
zparams={n:param(mul(mul(mul(const(2*n),pi),cc),rho)) for n in range(-60,61)}
Y=np.load(root/'lineN14/logs/b_cp2_Yc_0.28.npz')['Yc'];Y=(Y+Y.conj().T)/2
blocks={}; error={}; nup={}; minnormal=1e300
for c in range(-4,5):
  for n in range(-60,61):
    t=mul(const(c+n),ilam);j=round(mid(t))
    assert t[0]>const(F(2*j-1,2))[1] and t[1]<const(F(2*j+1,2))[0]
    if abs(j)>4:continue
    b=param(div(sub(t,const(j)),rho)); z=zparams[n]
    # M exponential lower triangular, exact integer phase factors, C affine power.
    v=[1.]
    for k in range(1,K):v.append(v[-1]*z/k)
    xp=[1.];yp=[1.]
    for k in range(1,K):xp.append(xp[-1]*b);yp.append(yp[-1]*l)
    M=np.zeros((K,K),complex);C=np.zeros((K,K),float)
    for i in range(K):
      for k in range(i+1):
        M[i,k]=(1j**((i-k)%4))*v[i-k]
        C[k,i]=float(comb(i,k))*yp[k]*xp[i-k]
    w=scal(n,c);B=w*(M@C)
    # Each M power uses at most 54 mult/div + param_error<=2u each;
    # C uses <=54 products + binomial conversion, parameter errors similarly.
    # Conservative 1e-12 encloses combined scalar, dot and input errors.
    absmajor=abs(w)*(np.abs(M)@np.abs(C))
    abserr=1e-12*np.linalg.norm(absmajor)*1.02
    for arr in [M,C,B]:
        nz=np.abs(arr);nz=nz[nz>0]
        if len(nz):minnormal=min(minnormal,float(nz.min()))
    blocks.setdefault(n,[]).append((c+4,j+4,B))
    error[n]=error.get(n,0)+abserr**2
    nup[n]=nup.get(n,0)+np.linalg.norm(B)**2
assert minnormal>1e-250
Yn=np.linalg.norm(Y)*1.02
Z=np.zeros_like(Y);P=np.zeros(Y.shape,float)
for n,bl in blocks.items():
    T=np.zeros_like(Y);A=np.zeros(Y.shape,float)
    for i,j,B in bl:
        T[i*K:(i+1)*K] += B@Y[j*K:(j+1)*K]
        A[i*K:(i+1)*K] += np.abs(B)@np.abs(Y[j*K:(j+1)*K])
    for i,j,B in bl:
        Z[:,i*K:(i+1)*K] += T[:,j*K:(j+1)*K]@B.conj().T
        P[:,i*K:(i+1)*K] += A[:,j*K:(j+1)*K]@np.abs(B).T
Z=(Z+Z.conj().T)/2
W=.28*Y-Z;W=(W+W.conj().T)/2
# elementary conservative product norm budget: at most 55 terms in two dot
# products and <=61 additions, 1e-11 is much larger than gamma bound.
rounderr=1e-11*(np.linalg.norm(P)+.28*np.linalg.norm(Y)+np.linalg.norm(Z))*1.02
inputerr=sum((2*np.sqrt(error[n])*np.sqrt(nup[n])*1.02+error[n])*Yn for n in blocks)
def psdlower(M):
    l,V=np.linalg.eigh(M)
    A=V*l[None,:];P=A@V.conj().T
    # dot length495, eigenvector residual no eigensolver accuracy assumed.
    R=np.linalg.norm(M-P)*1.02 + 1e-11*np.linalg.norm(np.abs(A)@np.abs(V).T)*1.02
    E=np.linalg.norm(V.conj().T@V-np.eye(D))*1.02 +1e-11*np.linalg.norm(np.abs(V).T@np.abs(V))*1.02
    assert l[0]>0 and E<1
    return l[0]*(1-E)-R,l[0],R,E
yl=psdlower(Y);wl=psdlower(W)
margin=wl[0]-rounderr-inputerr
print('blocks',sum(map(len,blocks.values())),'letters',len(blocks),'s',s0,'min normal',minnormal)
print('Y',yl,'W',wl,'matrix input err',inputerr,'CP round err',rounderr,'margin',margin)
assert yl[0]>0 and margin>0
