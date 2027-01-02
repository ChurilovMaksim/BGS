import json, cmath, math, itertools
import numpy as np
# Exact algebra on finite Laurent Fourier dictionaries (floating phase factors).
def add(a,b,scale=1):
 c=a.copy()
 for k,v in b.items():c[k]=c.get(k,0)+scale*v
 return c
def smul(a,z):return {k:v*z for k,v in a.items()}
def mul(a,b):
 c={}
 for k,v in a.items():
  for l,w in b.items():
   j=tuple(x+y for x,y in zip(k,l));c[j]=c.get(j,0)+v*w
 return c
def shift(a,j,h):return {k:v*cmath.exp(1j*h*k[j]) for k,v in a.items()}
def fresnel(a,Hinv,N):return sum(v*cmath.exp(-.5j*np.asarray(k)@Hinv@np.asarray(k)/N) for k,v in a.items())
cases=0; maxerr=0.; max_tail=0.; improved=0
for H in (np.array([[1.]]),np.array([[-2.]]),np.array([[1.,0.],[0.,-1.]]),np.array([[1.,1.],[1.,-1.]])):
 d=H.shape[0]; Hinv=np.linalg.inv(H); one={(0,)*d:1.}; denom=8*d
 for N,L in [(101,4),(257,7),(997,12 if d==1 else 8)]:
  ds=[]; dstar=[]; D={}
  for j in range(d):
   k=tuple(int(x) for x in H[:,j]); z=cmath.exp(.5j*H[j,j]/N)
   ds.append(add({k:z},one,-1));dstar.append(add({tuple(-x for x in k):z.conjugate()},one,-1));D=add(D,mul(ds[-1],dstar[-1]))
  P=add(one,D,-1/denom); Ppow=one.copy(); sumP={}
  for a in range(L):sumP=add(sumP,Ppow);Ppow=mul(Ppow,P)
  chi=Ppow;bs=[smul(mul(a,sumP),1/denom) for a in dstar]
  # arbitrary finite polynomial Fourier marker B (tests R0 not just 1).
  for R0 in [one,add(one,{tuple(1 if j==0 else 0 for j in range(d)):.31+.17j})]:
   R=R0; accum={}; orig=fresnel(R0,Hinv,N); tails=[]
   for J in range(1,4):
    accum=add(accum,R); DR={}
    for j,b in enumerate(bs):
     br=mul(b,R);DR=add(DR,add(shift(br,j,-1/N),br,-1))
    R=DR
    target=fresnel(mul(chi,accum),Hinv,N);tail=fresnel(R,Hinv,N);err=abs(orig-target-tail)
    if err>5e-12:raise ArithmeticError(('Ward',H.tolist(),N,L,J,err))
    maxerr=max(maxerr,float(err));tails.append(abs(tail));max_tail=max(max_tail,float(abs(tail)));cases+=1
   if tails[-1] < tails[0]:improved+=1
# Polynomial Gaussian integration-by-parts exact moment recurrence over complex arithmetic.
poly=0; max_poly_err=0.
for H in (1.,-1.,2.,-3.,.5):
 def M(k):
  if k%2:return 0j
  return (1j/H)**(k//2)*math.prod(range(1,k,2))
 for k in range(1,22):
  err=abs(k*M(k-1)+1j*H*M(k+1));scale=1+abs(k*M(k-1))
  if err>1e-12*scale:raise ArithmeticError(('gauss ibp',H,k,err))
  max_poly_err=max(max_poly_err,float(err/scale));poly+=1
print(json.dumps(dict(exact_Laurent_stationary_Ward_controls=cases,polynomial_Fresnel_IBP_controls=poly,largest_Ward_error=maxerr,largest_normalized_polynomial_error=max_poly_err,groups_remainder_improves=improved,max_first_or_later_signed_tail=max_tail),sort_keys=True,indent=2))
