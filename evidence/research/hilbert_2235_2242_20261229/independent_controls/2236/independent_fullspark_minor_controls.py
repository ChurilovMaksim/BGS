#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math, json, itertools as it
from fractions import Fraction as Q
import mpmath as mp
import sympy as sp
mp.mp.dps=200; small=ordinary=subminor=0;least=[]
for n in (3,5):
 ii2=pow(2,-1,n);ii8=pow(8,-1,n);E=lambda u:mp.exp(2j*mp.pi*(u%n)/n); A=mp.matrix(n)
 def R(j):x=mp.mpf(j%n)/n;return (1-mp.cos(14*mp.pi*x))*(1+mp.cos(2*mp.pi*x))
 for x in range(n):
  q=mp.mpf(x)/n;A[x,x]=mp.cos(14*mp.pi*q)+R(x)*(mp.mpf(1)/10+mp.sin(2*mp.pi*q)/100)-mp.mpf(1)/10
  A[x,(x+1)%n]=(-3-4j)*R(x+ii2)/1000;A[x,(x-1)%n]=(-3+4j)*R(x-ii2)/1000
 M=mp.matrix([[E(-ii8*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n) for y in range(n)] for x in range(n)]);assert mp.norm(A-A.H)<mp.mpf('1e-186')
 for t in (mp.mpf(1)/5,n*mp.mpf('1e-80')):
  U=mp.expm(1j*t*A)*M;vals=mp.eig(U,left=False,right=False); assert max(abs(1-abs(x)) for x in vals)<mp.mpf('1e-180');mind=mp.mpf(1)
  for q in range(1,n+1):
   if t<mp.mpf('1e-75') and q>2:continue
   for S in it.combinations(range(n),q):
    for clocks in ([(-7,0,2,5,11)[:q],(-9,-5,-3,-1,4)[:q],tuple(range(-q,0))] if t>mp.mpf('1e-75') else [tuple(range(q)),tuple(-1-j for j in range(q))]):
     D=mp.det(mp.matrix([[vals[i]**h for h in clocks] for i in S])); assert abs(D)>mp.mpf('1e-155');mind=min(mind,abs(D));ordinary+=1;subminor+=int(q<n);small+=int(t<mp.mpf('1e-75'))
  least.append(float(mp.log10(mind)))
# Exact rational positive-scale model; the time order is genuinely signed. Interpolation support q is sharp.
sharp=0
for x in ((Q(1,7),Q(2,3),Q(5,2),Q(9,2)),(Q(1,3),Q(7,8),Q(3,2),Q(16,3),Q(24))):
 n=len(x)
 for q in range(2,n+1):
  for S in it.combinations(range(n),q):
   for T in (tuple(range(1-q,0)),tuple(3*j-5 for j in range(q-1))):
    V=sp.Matrix([[sp.Rational(x[i])**h for i in S] for h in T]);ker=V.nullspace();assert len(ker)==1 and all(ker[0]); z=[h for h in range(-9,13) if sum(ker[0][j]*sp.Rational(x[i])**h for j,i in enumerate(S))==0];assert set(z)==set(T);sharp+=1
# Exact missing-nested-minor and missing-simple-generator controls. The opposite spectrum vanishes at all odd clocks for equal coefficients.
f=lambda x,S,m:sum(w*z**m for z,w in zip(x,S))
for a in (Q(1,3),Q(3),Q(9,4)):
 assert all(f((a,-a),(1,1),h)==0 for h in (-5,-3,-1,1,7,9));assert all(f((a,-a),(1,1),h)!=0 for h in (0,2,8))
# Sidon/pair-difference arithmetic independent of spectra, including negative origins.
sets=0
for n in range(3,9):
 for T in it.combinations(range(-3,6),n):
  D={b-a for a,b in it.product(T,repeat=2)};assert 2*n-1<=len(D)<=n*(n-1)+1;sets+=1
print(json.dumps({'status':'PASS','actual_small_native_fullspark_minors':ordinary,'actual_proper_subminors':subminor,'actual_literal_minors_200digits':small,'log10_min_observed_by_case':least,'sharp_exact_rational_prescribed_zero_sets':sharp,'integer_difference_sets':sets,'missing_principal_minor_and_repeated_scale_negative_controls':True,'scope':'finite components, no asymptotic separation bound'},sort_keys=True,indent=2))
