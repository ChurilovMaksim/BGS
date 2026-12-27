"""Exploratory exact mod-41 continuant coefficient computation for q-half
native Jacobi tile, not a proof of higher gluing."""
import numpy as np
import sympy as sp
p=41;K=23;R=K+2
x=sp.Symbol('x')
inv=lambda a:pow(int(a)%p,-1,p)
fact=[1]
for j in range(1,R):fact.append(fact[-1]*j%p)
def conv(a,b):return np.convolve(a,b)[:R]%p
def series(t,k,odd=False,der=False):
 c=np.zeros(R,dtype=np.int64)
 for m in range(1 if odd else 0,R,2):
  if der and m==0:continue
  val=pow(k,m,p)*pow(t,m-int(der),p)*inv(fact[m])
  if odd:val*=inv(9)
  if der:val*=m
  c[m]=val%p
 return c

def coeff(t,diag):
 C7=series(t,7);Cp7=series(t,7,der=True);C1=series(t,1);Cp1=series(t,1,der=True);S=series(t,1,odd=True);Sp=series(t,1,odd=True,der=True)
 one=np.zeros(R,dtype=np.int64);one[0]=1
 r=conv(one+C7,one-C1);rp=(conv(Cp7,one-C1)-conv(one+C7,Cp1))%p
 if diag:
  a=(-200*(C7-one)+20*r-2*conv(r,S))%p;ap=(-200*Cp7+20*rp-2*conv(rp,S)-2*conv(r,Sp))%p
 else:a=r;ap=rp
 assert not np.any(a[:2]) and not np.any(ap[:2]);return a[2:]*inv(-49)%p,ap[2:]*inv(-49)%p

def mul(s,A):
 out=np.zeros_like(A)
 for j,x0 in enumerate(s):
  if x0:out[j:]+=x0*A[:K-j]
 return out%p

def shift(A):
 out=np.zeros_like(A);out[:,1:]=A[:,:-1];return out
P0=np.zeros((K,42),dtype=np.int64);P0[0,0]=1;U0=np.zeros_like(P0)
D,Dp=coeff(inv(2),True)
P1=(shift(P0)-mul(D,P0))%p;U1=(-mul(Dp,P0))%p
for j in range(1,41):
 D,Dp=coeff((j+inv(2))%p,True);b,bp=coeff(j,False);b2=np.convolve(b,b)[:K]%p;b2p=2*np.convolve(b,bp)[:K]%p
 P2=(shift(P1)-mul(D,P1)-mul(b2,P0))%p
 U2=(shift(U1)-mul(D,U1)-mul(Dp,P1)-mul(b2,U0)-mul(b2p,P0))%p
 P0,P1,U0,U1=P1,P2,U1,U2
poly=lambda v:sp.Poly.from_list(list(map(int,v[::-1])),gens=x,modulus=p)
f0=poly(P1[0]);factors=sp.factor_list(f0)[1];print('factors',factors)
for i in range(K):
 q=poly(U1[i]);
 if not q.is_zero:print('first global nonzero',i,'degree',q.degree(),'gcd',s:=sp.gcd(q,f0).degree());break
# Compute formal root of P1 modulo each irreducible factor, evaluated in
# F_41[x]/factor using series Newton coefficient induction. Exact numpy
# modular ring operations with multiplication reduction.
for fac,_ in factors:
 d=fac.degree();fc=np.array(list(map(int,fac.all_coeffs()[::-1])),dtype=np.int64)%p
 def Fmul(a,b):
  r=np.convolve(a,b)%p
  for j in range(len(r)-1,d-1,-1):
   if r[j]:r[j-d:j]=(r[j-d:j]-r[j]*fc[:d])%p
  return r[:d]
 def Finv(a):
  z=poly(a);vv=sp.invert(z,fac);out=np.zeros(d,dtype=np.int64)
  for (j,),c in vv.terms():out[j]=int(c)%p
  return out
 zero=np.zeros(d,dtype=np.int64);one=zero.copy();one[0]=1
 if d==1:root=np.array([-fc[0]%p],dtype=np.int64)
 else:root=zero.copy();root[1]=1
 def eval_at(polyseries,b,lim):
  o=np.zeros((lim,d),dtype=np.int64)
  # Horner in root series; scalar polynomial coefficients arrays P[eta,lambda]
  for j in range(polyseries.shape[1]-1,-1,-1):
   z=np.zeros_like(o)
   for k in range(lim):
    for l in range(k+1):
     if np.any(o[k-l]) and np.any(b[l]):z[k]+=Fmul(o[k-l],b[l])
   z[:,0]+=polyseries[:lim,j];o=z%p
  return o
 b=np.zeros((K,d),dtype=np.int64);b[0]=root
 deriv=np.zeros_like(P1);deriv[:,:-1]=P1[:,1:]*np.arange(1,42)
 der0=eval_at(deriv,b,1)[0];idi=Finv(der0)
 m=None
 for j in range(K):
  if j:
   a0=eval_at(P1,b,j+1)[j];b[j]=(-Fmul(a0,idi))%p
  u=eval_at(U1,b,j+1)[j]
  if np.any(u):m=j;print('factor',fac.as_expr(),'m',m,'lead derivative',(-Fmul(u,idi))%p,flush=True);break
 if m is None:print('factor',fac.as_expr(),'no m through',K-1,flush=True)
