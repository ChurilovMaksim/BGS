#!/usr/bin/env python3
"""Finite structural checks, not a proof of the analytic estimate or its limit.
Uses only standard Python except for the last, optional NumPy physical matrix test.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product, combinations

L=((3,-4),(-2,3)); A=((3,2),(4,3)); S=((3,4),(2,3)); eye=((1,0),(0,1))
def mv(A,x): return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def pw(A,n):
 d=eye
 while n:
  if n&1:d=mm(d,A)
  n>>=1;A=mm(A,A)
 return d
def ct(x,q):return (x+q//2)%q-q//2
def cp(x,q):return tuple(ct(a,q) for a in x)
def norm(x):return max(map(abs,x))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def sc(k,x):return tuple(k*a for a in x)
def det(M):return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def trange(x,q):return cp(mv(L,x),q)
def inside(x,q,rho):return norm(cp(x,q))*rho.denominator<=q*rho.numerator
def run(x,q,h,rho):
 for j in range(h+1):
  if not inside(x,q,rho):return False
  x=trange(x,q)
 return True
def endpt(x,q,h,rho):
 x=cp(x,q)
 return inside(x,q,rho) and norm(mv(pw(L,h),x))*rho.denominator<=q*rho.numerator

def endpoint_replay():
 good=bad=wrong=0
 for q in [41,101,211,313]:
  for rho in [F(1,100),F(1,17)]:
   v=q*rho.numerator//rho.denominator
   for x in product(range(-v-1,v+2),repeat=2):
    for h in range(1,9):
     ordinary=run(x,q,h,rho); assert ordinary==endpt(x,q,h,rho)
     good+=ordinary;bad+=not ordinary
     if inside(x,q,rho) and inside(mv(pw(L,h),x),q,rho) and not ordinary:wrong+=1
 assert min(good,bad,wrong)>0
 return good,bad,wrong

def periodic_x(m,pulses,template=(F(1,41),F(0))):
 # Real bounded representative not needed here. x0=b+(I-L^m)^(-1)(d+sum L^{m-1-s} pulse_s).
 # Added d chooses the nonclosing reference seam; x0 is actually m-periodic on the torus.
 Lm=pw(L,m); B=((1-Lm[0][0],-Lm[0][1]),(-Lm[1][0],1-Lm[1][1])); dt=det(B)
 rem=tuple(x-round(x) for x in sub(mv(Lm,template),template))
 for s in pulses:rem=add(rem,mv(pw(L,m-1-s),(1,0)))
 adj=((B[1][1],-B[0][1]),(-B[1][0],B[0][0]))
 yy=tuple(z/dt for z in mv(adj,rem))
 xx=add(yy,template); q=abs(dt)*41
 assert all((u*q).denominator==1 for u in xx)
 x=cp(tuple(int(z*q) for z in xx),q); xs=[x]
 for j in range(m):xs.append(trange(xs[-1],q))
 assert xs[-1]==xs[0]
 return q,xs[:-1]
def nearest(x,q,N):
 # rho=1/100: for N=41 no tie permitted between two good centers.
 cand=tuple(int(round(F(t*N,q)))%N for t in x)
 if cand==(0,0):return None
 return cand if norm(cp(sub(x,sc(q//N,cand)),q))*100<=q else None
def marker_test(m,h,pulses):
 q,xs=periodic_x(m,pulses); N=41
 labs=[nearest(x,q,N) for x in xs]
 def chk(j):
  c=labs[j]
  if c is None:return False
  for k in range(1,h+1):
   c=tuple(z%N for z in mv(L,c))
   if labs[(j+k)%m]!=c:return False
  return True
 starts=[j for j in range(m) if chk(j)]
 def pred(j):
  a0=labs[(j-1)%m]
  return a0 is not None and tuple(z%N for z in mv(L,a0))==labs[j]
 entrance=[j for j in starts if not pred(j)]
 exact=all(w%(q//N)==0 for w in xs[0])
 assert bool(starts)==bool(entrance or exact)
 assert not(exact and entrance)
 if len(entrance)>1:
  gaps=[(entrance[(t+1)%len(entrance)]-x)%m for t,x in enumerate(entrance)]
  assert min(gaps)>h # at chosen N, 2rho < 1/N, so uniqueness already on one date
 ie=sum((-1)**(t+1)*len(list(combinations(entrance,t))) for t in range(1,len(entrance)+1))
 assert ie==int(bool(entrance))
 digits=[sub(xs[(j+1)%m],mv(L,xs[j])) for j in range(m)]
 assert all(all(v%q==0 for v in x) for x in digits)
 blank=runlen=0
 for v in digits+digits:
  runlen=runlen+1 if v==(0,0) else 0
  blank=max(blank,runlen)
 return bool(starts),len(entrance),exact,blank,(q,xs[0])

def cyclic_replay():
 samples=ep=nonclosing=with_two=longest=0; found=set()
 for m in [157,160]:
  subset=[44,64,84,104,124]
  for mask in range(1<<len(subset)):
   pulses=[s for j,s in enumerate(subset) if mask>>j&1]
   success,nent,exact,bl,key=marker_test(m,13,pulses)
   assert success and bl<=48 and key not in found; found.add(key)
   samples+=1;ep+=exact;nonclosing+=int(m%5!=0 and not exact);with_two+=int(nent>=2);longest=max(longest,bl)
 assert ep==1 and with_two>0 and nonclosing>0
 return samples,ep,nonclosing,with_two,longest

def exact_gauge():
 nall=nalias=0
 for n in [19,41]:
  for r in [(n//2,n//2),(-n//2,2),(n//3,2*n//5)]:
   for j in range(5):
    r1=cp(mv(A,r),n); s=mv(pw(S,6-j),(2,3)); s0=mv(S,s)
    for p,p1 in product(product(range(-1,2),repeat=2),repeat=2):
     u=sub(p1,mv(A,p)); assert norm(u)<=8
     raw=sub(add(r1,p1),mv(A,add(r,p)))
     assert cp(raw,n)==u
     lhs=sum(t*u0 for t,u0 in zip(s,u))
     rhs=sum(t*p0 for t,p0 in zip(s,p1))-sum(t*p0 for t,p0 in zip(s0,p))
     assert lhs==rhs
     nall+=1;nalias+=int(raw!=u)
    r=r1
 assert nalias>0
 return nall,nalias

def native_matrix():
 import numpy as np
 N=41; inv8=pow(8,-1,N); v=np.arange(N); I=np.eye(N,dtype=complex)
 x=v[:,None]; y=v[None,:]
 M=np.exp((2j*np.pi/N)*((-inv8*(3*x*x-2*x*y+3*y*y))%N))/np.sqrt(N)
 def W(label): # label=(k,l) corresponds to W_N(l,k), ordinary half
  k,l=label
  return np.exp((2j*np.pi/N)*(k*(v+l/2)))[:,None]*I[(v+l)%N]
 def g(q,p):
  r=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
  ca=-.6;sa=.8
  return np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100+r(q+.5)*(ca*np.cos(2*np.pi*p)+sa*np.sin(2*np.pi*p))/100-.1
 z=np.arange(64)/64; C=np.fft.fft2(g(z[:,None],z[None,:]))/(64**2)
 modes=[((k,l),C[k%64,l%64]) for k in range(-9,10) for l in range(-1,2) if abs(C[k%64,l%64])>1e-14]
 def generator(t):return sum(c*np.exp(2j*np.pi*np.dot(d,t))*W(d) for d,c in modes)
 P=list(product(range(-1,2),repeat=2))
 r0=(17,-18); f0=(11/1009,23/1009)
 worst=gwrong=covar=0.0; diag00=None
 # Degree-two adjoint Taylor polynomial, *not* full uncut large-strength propagator:
 # every net winding innovation has |k|<=18,|l|<=2; for P×P, N=41 gives unique net lift.
 # Both the literal beta (numerically tiny) and a nonliteral conditioning stress beta are checked.
 for beta in [float(N)*1e-80,0.37]:
  r=r0; product0=np.eye(9,dtype=complex);productz=product0.copy()
  for j in range(3):
   r1=cp(mv(A,r),N); sj=np.array(mv(pw(S,2-j),f0)); smj=np.array(mv(S,sj))
   out=np.array([W(add(r1,p)) for p in P]); ins=[W(add(r,p)) for p in P]
   B=generator((0,0));Bz=generator(sj)
   assert max(np.max(np.abs(B-B.conj().T)),np.max(np.abs(Bz-Bz.conj().T)))<1e-11
   li=np.exp(2j*np.pi*np.array(P)@sj);ri=np.exp(-2j*np.pi*np.array(P)@smj)
   K0=np.zeros((9,9),complex);Kz=K0.copy()
   for c,X in enumerate(ins):
    Y=M@X@M.conj().T
    covar=max(covar,float(np.max(np.abs(Y-W(mv(A,add(r,P[c])))))))
    def step(H):
     C1=H@Y-Y@H;return Y+(1j*beta)*C1-(beta**2/2)*(H@C1-C1@H)
    K0[:,c]=np.einsum("aij,ij->a",out.conj(),step(B))/N
    Kz[:,c]=np.einsum("aij,ij->a",out.conj(),step(Bz))/N
   err=max(abs(Kz-li[:,None]*K0*ri[None,:]).ravel());worst=max(worst,float(err))
   gwrong=max(gwrong,float(max(abs(Kz-li[:,None]*K0*ri.conj()[None,:]).ravel())))
   product0=K0@product0;productz=Kz@productz
   if j==0:diag00=ri
   if j==2:worst=max(worst,float(max(abs(productz-li[:,None]*product0*diag00[None,:]).ravel())))
   r=r1
 assert covar<1e-10 and worst<1e-10 and gwrong>1e-3
 return len(modes),covar,worst,gwrong

if __name__=="__main__":
 print("endpoint true/false and false toral-final matches:",endpoint_replay())
 print("cyclic samples/exact exceptions/nonclosing/multi-entrance/max zero run:",cyclic_replay())
 print("integer twist checks / genuinely aliased center lifts:",exact_gauge())
 print("native Fourier modes / cat covariance / staged gauge max residual / wrong-sign max residual:",native_matrix())

