#!/usr/bin/env python3
"""Finite block-leading coefficients, actual native confluent samples, sharp proper confluent countermodels."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, itertools as it
from collections import defaultdict
from fractions import Fraction as Q
import mpmath as mp
import sympy as sp
# Direct permutation expansion and completely independent contiguous-partition minors, including Cauchy block gates.
lead=minor=ties=0
for ranks in ((2,2),(3,1),(1,3),(2,1,2),(3,2),(1,1,2,1)):
 q=sum(ranks);R=list(it.chain.from_iterable([(j,a) for a in range(r)] for j,r in enumerate(ranks)))
 for scale in it.permutations(range(1,len(ranks)+1)):
  for gates in (0,1):
   T=tuple(2*i-q-1 for i in range(q));pool=defaultdict(Q)
   def w(j,a,u):return (Q(1,20+j+a+T[u]) if gates else Q((-1)**((u+2*j)%3)*(1+((u+j)**2%5))*T[u]**a))
   for perm in it.permutations(range(q)):
    sig=(-1)**sum(perm[i]>perm[j] for i,j in it.combinations(range(q),2));weight=sum(scale[j]*T[u] for (j,a),u in zip(R,perm));pool[weight]+=sig*math.prod(w(j,a,u) for (j,a),u in zip(R,perm))
   ordered=sorted(range(len(ranks)),key=lambda j:scale[j]);start=0;mx=0;factor=Q(1)
   for j in ordered:
    for subset in it.combinations(range(q),ranks[j]):
     assert sp.det(sp.Matrix([[w(j,a,u) for u in subset] for a in range(ranks[j])]))!=0;minor+=1
    S=tuple(range(start,start+ranks[j]));start+=ranks[j];mx+=scale[j]*sum(T[u] for u in S);factor*=Q(sp.det(sp.Matrix([[w(j,a,u) for u in S] for a in range(ranks[j])])));ties+=math.factorial(ranks[j])-1
   assert max(pool)==mx and abs(pool[mx])==abs(factor)>0;lead+=1
# True FM001 physical kernel and trace-zero raw tridiagonal; no double-precision zero-kick approximation.
mp.mp.dps=200;native=literal=above=0
for n in (3,5):
 ii2=pow(2,-1,n);ii8=pow(8,-1,n);om=lambda a:mp.exp(2j*mp.pi*(a%n)/n); A=mp.matrix(n)
 def R(j):x=mp.mpf(j%n)/n;return (1-mp.cos(14*mp.pi*x))*(1+mp.cos(2*mp.pi*x))
 for x in range(n):
  q=mp.mpf(x)/n;A[x,x]=mp.cos(14*mp.pi*q)+R(x)*(mp.mpf(1)/10+mp.sin(2*mp.pi*q)/100)-mp.mpf(1)/10
  A[x,(x+1)%n]=(-3-4j)*R(x+ii2)/1000;A[x,(x-1)%n]=(-3+4j)*R(x-ii2)/1000
 M=mp.matrix([[om(-ii8*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n) for y in range(n)] for x in range(n)])
 for t in (mp.mpf(1)/7,n*mp.mpf('1e-80')):
  vals=mp.eig(mp.expm(1j*t*A)*M,left=False,right=False); assert max(abs(1-abs(x)) for x in vals)<mp.mpf('1e-175')
  for inds in it.combinations(range(n),2):
   for ranks in ((2,2),(2,3),(3,3)):
    q=sum(ranks);T=tuple(range(-3,q-3));T=(T if t<mp.mpf('1e-74') else tuple(h if i<2 else h+1 for i,h in enumerate(T)))
    yy=[vals[i] for i in inds];arg=mp.mpc(3,4)/5
    for y in (yy,[arg*yy[0]**(-2),-yy[1]**(-2)]):
     D=mp.matrix([[k**a*z**k for k in T] for j,z in enumerate(y) for a in range(ranks[j])]);d=abs(mp.det(D)); assert d>mp.mpf('1e-140');native+=1;literal+=int(t<mp.mpf('1e-74'));above+=int(q>n)
# Full sharp temporal and dual profile tests at exact positive rational reference nodes.
x=(sp.Rational(1,3),sp.Rational(2),sp.Rational(5));sharp=pivot=0
for ranks in ((2,2,0),(1,0,3),(1,2,2),(0,3,1)):
 R=[(j,a) for j,d in enumerate(ranks) for a in range(d)];q=len(R)
 for T in (tuple(range(1-q,0)),tuple(3*j-4 for j in range(q-1))):
  A=sp.Matrix([[k**a*x[j]**k for j,a in R] for k in T]);ker=A.nullspace();assert len(ker)==1
  assert all(ker[0][i]!=0 for i,(j,a) in enumerate(R) if a==ranks[j]-1)
  assert all(sum(ker[0][i]*k**a*x[j]**k for i,(j,a) in enumerate(R))!=0 for k in range(-10,14) if k not in T);sharp+=1
  ex=tuple(sorted(set(T)|{19}));assert len(ex)==q
  C=sp.Matrix([[k**a*x[j]**k for k in ex] for j,a in R[:-1]]);pol=C.nullspace();assert len(pol)==1 and all(pol[0]);pivot+=1
z=sp.symbols('z');hs=[0,1,2,5];D=sp.Matrix([[h**a*w**h for h in hs] for w in (1,z) for a in (0,1)]);assert sp.expand(D.det()-z*(z-1)**4*(3*z*z+4*z+3))==0
zz=(-2+sp.I*sp.sqrt(5))/3;assert sp.simplify(zz*sp.conjugate(zz))==1 and sp.simplify(zz+1/zz)==-sp.Rational(4,3)
# Distinct eigenscale sampling alone gives regular full spark here, yet the order-(2,2) minor is EXACTLY zero.
assert sp.simplify(3*zz**2+4*zz+3)==0
print(json.dumps({'status':'PASS','independent_contiguous_leaders':lead,'exact_algebraic_block_gate_minors':minor,'within_block_tied_permutations':ties,'actual_native_confluent_200digits':native,'actual_literal_confluent':literal,'actual_total_order_exceeds_N':above,'sharp_prescribed_temporal_nulls':sharp,'dual_all_coefficients_nonzero':pivot,'ordinary_fullspark_not_confluent_unitary_countermodel':True},sort_keys=True,indent=2))
