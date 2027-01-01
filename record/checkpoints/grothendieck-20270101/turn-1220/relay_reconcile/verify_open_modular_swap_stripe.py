#!/usr/bin/env python3
"""Finite toy arithmetic and exact Fourier-stripe controls, not native asymptotic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,random
import numpy as np
R=random.Random(20270101);rng=np.random.default_rng(20270101);C={};mx={}
def ck(k,b,e=0.):
    assert b,(k,e)
    C[k]=C.get(k,0)+1;mx[k]=max(mx.get(k,0.),float(e))
S=((3,4),(2,3));I=((1,0),(0,1))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def plus(v,w):return tuple(x+y for x,y in zip(v,w))
def neg(v):return tuple(-x for x in v)
def sub(v,w):return plus(v,neg(w))
def sc(a,v):return tuple(a*x for x in v)
def powm(A,h):
 B=I
 for _ in range(h):B=mul(B,A)
 return B
def invv(A,v):
 d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 return (F(A[1][1]*v[0]-A[0][1]*v[1],d),F(-A[1][0]*v[0]+A[0][0]*v[1],d))
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def tr(A):return tuple(zip(*A))
def ctr(v,N):return tuple((a+N//2)%N-N//2 for a in v)
def Rnorm(u):return abs(u[0])+math.sqrt(2)*abs(u[1])
def Pnorm(u):return abs(u[0])+abs(u[1])/math.sqrt(2)
# Exact random carry/deck phase multipliers on anti group (rational exponents).
for h in (1,2,3,8,17,50):
 A=powm(S,h);B=add(A,I);Rt=tr(B)
 for _ in range(500):
  theta=invv(Rt,(R.randint(-100,100),R.randint(-100,100)))
  c0=tuple(R.randint(-2,2)for _ in range(2));ch=tuple(R.randint(-2,2)for _ in range(2));k=tuple(R.randint(-15,15)for _ in range(2))
  raw=plus(k,sub(mv(A,c0),ch));diff=dot(theta,sub(sub(neg(raw),plus(c0,ch)),neg(k)))
  ck('same_sign_carry_exact',diff.denominator==1)
  wrong=dot(theta,sub(sub(neg(raw),sub(ch,c0)),neg(k)))
  if wrong.denominator!=1:ck('wrong_conjugation_adverse',True)
# Toy narrowed aperture, not literal τN at these small dimensions.
for N,scale in ((101,.0008),(1009,.002),(10007,.002)):
 U=[(i,j)for i in range(-9,10)for j in range(-12,13)if Pnorm((i,j))<=4096*scale]
 V=[(i,j)for i in range(-7,8)for j in range(-7,8)if Rnorm((i,j))<=2800*scale]
 for h in (1,2,3,7):
  A=powm(S,h);B=add(A,I)
  # exercise selected and unselected paths in the swap stripe.
  for _ in range(2200):
   u0=R.choice(U);fs=[R.choice(V) for _ in range(h)]
   u=u0;raw=u0;retained=True
   for f in fs:
    raw=plus(mv(S,raw),f);u=ctr(plus(mv(S,u),f),N);retained &= Pnorm(u)<=4096*scale
   if u not in U or Rnorm(plus(u,u0))>600*scale:continue
   d=sub(raw,u);ck('integer_reduced_winding',all(x%N==0 for x in d));k=tuple(x//N for x in d)
   l=invv(B,k);selected=all(x.denominator==1 for x in l)
   ck('open_swap_stripe_equivalence',selected==retained)
   if selected:ck('exact_zero_winding',k==(0,0))
# Full exact finite character Gram window and same-sign Schur identity.
for N in (5,7,9):
 B={(0,0),(1,0),(0,1)};f=lambda v:len(B&{((x+v[0])%N,(y+v[1])%N) for x,y in B})/len(B)
 ch=[(i,j)for i in range(N)for j in range(N)];p=np.array([abs(sum(np.exp(2j*np.pi*dot(k,b)/N)for b in B))**2/(N*N*len(B))for k in ch]);ck('positive_Fourier_weights',np.min(p)>=0 and abs(p.sum()-1)<1e-12)
 u=ch;nn=len(u);A=(rng.normal(size=(nn,nn))+1j*rng.normal(size=(nn,nn)))/np.sqrt(nn)
 Z=np.array([[np.exp(2j*np.pi*dot(k,v)/N)for v in u]for k in ch]);G=sum(w*z[:,None]*A*z[None,:]for w,z in zip(p,Z))
 direct=np.array([[f(((a[0]+b[0])%N,(a[1]+b[1])%N))for b in u]for a in u])*A
 err=np.linalg.norm(G-direct);ck('same_sign_schur_exact',err<1e-10,err)
 for label,metric in [('op',lambda a:np.linalg.norm(a,2)),('fro',lambda a:np.linalg.norm(a,'fro')),('trace',lambda a:np.linalg.svd(a,compute_uv=False).sum())]:ck('Schatten_contraction_'+label,metric(G)<=metric(A)+1e-10,max(0.,metric(G)-metric(A)))
 inv=np.array([u.index(((-a[0])%N,(-a[1])%N)) for a in u]);err=abs(np.trace(G[inv,:])-np.trace(A[inv,:]));ck('full_swap_trace_preserved',err<1e-10,err)
print(json.dumps({'scope':'finite toy cut/carry and Schur algebra only; no physical asymptotic or gap','checks':C,'total':sum(C.values()),'maximum_residual':mx},sort_keys=True,indent=2))
