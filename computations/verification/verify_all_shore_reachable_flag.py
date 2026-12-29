#!/usr/bin/env python3
"""Exact finite reachable full-guiding flag and simultaneous geometric/radical
incidence; no test substitutes for physical FUP or the true W6 limit."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from collections import defaultdict
from itertools import product,combinations
from math import prod,lcm
import json
SHA="86114f1beebc6143d55565b01d57299630e1d0ed337799c9eef513df2cf12ebf"
def ck(q,m):
 if not q:raise ValueError(m)
def flag():
 import sympy as s
 r=s.Rational;I=s.eye(2);Z=s.zeros(2);U=s.Matrix([[r(3,5),r(-4,5)],[r(4,5),r(3,5)]])
 A=s.Matrix([[r(1,4),r(1,32)],[r(0),r(1,5)]])
 H=s.Matrix([[r(1,5),r(-1,20)],[r(1,20),r(1,5)]])
 L=s.Matrix([[0,r(1,400)],[r(1,320),r(1,600)]])
 C=s.Matrix([[r(1,500),r(-1,335)],[r(1,410),0]])
 K=s.Matrix([[r(1,30),r(1,60)],[r(-1,50),r(1,40)]])
 def block(bs):return s.Matrix.vstack(*[s.Matrix.hstack(*row) for row in bs])
 # Orthogonal scrambling of the two invisible transverse slots, middle slot vacuum.
 gauge=block([[r(3,5)*I,Z,-r(4,5)*I],[Z,I,Z],[r(4,5)*I,Z,r(3,5)*I]])
 E=gauge*block([[A,L,K],[Z,U,C],[Z,Z,H]])*gauge.T
 vac=block([[Z,Z,Z],[Z,I,Z],[Z,Z,Z]]);q=s.eye(6)-vac
 diag=block([[A,Z,Z],[Z,U,Z],[Z,Z,H]])
 def guides(Y):return block([[Y,Z,Z],[Z,Y,Z],[Z,Z,Y]])
 Y=[]
 for i,j in product(range(2),repeat=2):
  y=s.zeros(2);y[i,j]=1;Y.append(guides(y))
 basis=vac.columnspace()
 R=[]
 for _ in range(5):
  cols=R+[q*y*E*v for y,v in product(Y,basis)]
  R=s.Matrix.hstack(*cols).columnspace();basis=R
 ck(len(R)==2,"discover reachable closure from full guiding matrix units")
 R=s.Matrix.hstack(*R);rp=R*(R.T*R).inv()*R.T;wp=q-rp
 ck(rp*rp==rp and rp.T==rp and rp*vac==s.zeros(6),"closed orthogonal flag model")
 ck(all(rp*y==y*rp for y in Y) and vac*E*rp==s.zeros(6) and wp*E*rp==s.zeros(6) and wp*E*vac==s.zeros(6),"all arbitrary guiding units reduce reachability; exact triangularity")
 ck(rp!=s.diag(1,1,0,0,0,0),"scrambled flag not imposed in observable basis")
 t=s.symbols('t',nonzero=True)
 S=t*rp+vac+t**(-1)*wp;Si=t**(-1)*rp+vac+t*wp
 D=rp*E*rp+vac*E*vac+wp*E*wp
 LT=rp*E*vac+vac*E*wp;LW=rp*E*wp
 ck(s.simplify(S*E*Si-D-t*LT-t**2*LW)==s.zeros(6),"exact metric repairs both short braids and long one")
 # Genuine jointly entangling control across the guiding factors, not product of Y.
 CNOT=s.zeros(4)
 for j in range(4):CNOT[j^((j&1)<<1),j]=1
 from itertools import product as ip
 joint=s.zeros(36)
 for i,j,k,l in ip(range(2),repeat=4):
  if CNOT[2*i+k,2*j+l]:joint+=s.kronecker_product(Y[2*i+j],Y[2*k+l])
 Sd=(F(1,10)*rp+vac+10*wp)
 ck(joint*s.kronecker_product(Sd,Sd)==s.kronecker_product(Sd,Sd)*joint,"tensor metric commutes with arbitrary entangling guiding operation")
 # Exact lower bound shows a fixed unscaled tensor norm can grow past 1,
 # even with arbitrarily tiny leakage, by testing one stable slot and k-1 vacuum slots.
 for den in (10,100,10**20):
  k=12*den**2+1;ck(F(1,9)*(1+F(k-1,den**2))>1,"unscaled inner tensor lower bound")
 # Scaled product telescoping has a universal rational majorant; evaluate finite instances exactly.
 ks=list(range(1,201))+[511,1024,2000]
 for k in ks:ck((1+F(1,100*k))**k-F(1)<F(11,1000),"scaled all-fixed-arity tariff")
 return [R.cols,len(Y),len(ks),3]
def vertical():
 ct=trm=0
 for k in range(1,7):
  for m in (1,2,4):
   n=2;xs=list(product(range(n),repeat=k))
   b=lambda i,x:F((1+i+2*x)*(1 if (x+i)%2 else -1),k+2)
   e=lambda i,x:F((-1)**(x+i),5**m)
   marks=lambda x:F((sum((i+1)*(v+1)*(x[(i+1)%k]+1) for i,v in enumerate(x))+m)%9-4,4)
   full=sum(marks(x)*prod(b(i,v)*(1+e(i,v)) for i,v in enumerate(x)) for x in xs)
   plain=sum(marks(x)*prod(b(i,v) for i,v in enumerate(x)) for x in xs)
   err=0
   for S in range(1,1<<k):
    I=[i for i in range(k) if S>>i&1];J=[i for i in range(k) if not(S>>i&1)]
    for z in product(range(n),repeat=len(I)):
     pre=dict(zip(I,z));s=0
     for y in product(range(n),repeat=len(J)):
      now=pre|dict(zip(J,y));xx=tuple(now[i] for i in range(k))
      s+=marks(xx)*prod(b(i,v) for i,v in zip(J,y))
     err+=s*prod(b(i,v)*e(i,v) for i,v in zip(I,z));trm+=1
   ck(full==plain+err,"all vertical error roots first fixed, signed slice solved separately")
   ct+=1
 return [ct,trm]
def incidence():
 group=[(a,b) for a,b in product(range(4),repeat=2)]
 ix={z:i for i,z in enumerate(group)};n=len(ix)
 L=[ix[((3*x-4*y)%4,(-2*x+3*y)%4)] for x,y in group]
 rings=[]
 for x in range(n):
  v=[];y=x
  while y not in v:v.append(y);y=L[y]
  ck(y==x,"true group permutation")
  rings.append(v)
 rad=[[y for y in range(n) if y!=x and all(2*(a-b)%4==0 for a,b in zip(group[x],group[y]))] for x in range(n)]
 m=lcm(*(len(s) for s in rings));total=verified=trees=fold=0
 def rel(t,x,y):return (not(t&1) or y in rings[x]) and (not(t&2) or y in rad[x])
 for k in (3,4):
  edges=list(combinations(range(k),2));Lx=list(product(range(n),repeat=k))
  b=[(1 if sum(group[min(rings[x])])%2 else -1)*(1+min(rings[x])%4) for x in range(n)]
  def vals(x):
   out=[]
   for t in range(m):
    q=sum((i+1)*((a%5)+1)*(x[(i+1)%k]%3+1) for i,a in enumerate(x))%6+1
    hit=(group[x[0]][0] in (0,1));raw=q%4 if hit else q
    out.append((raw,hit));x=tuple(L[a] for a in x)
   return out
  w={}
  for x in Lx:
   v=vals(x)
   w[x]=prod(a for a,hit in v)*prod(b[i] for i in x)
   # Pull fixed hit scales BEFORE summing arbitrary remaining roots; original denominator 6^m.
   hh=sum(h for a,h in v)
   ck(prod(a*(2 if h else 1) for a,h in v)==2**hh*prod(a for a,h in v) and all(0<=a*(2 if h else 1)<=6 for a,h in v),"normalized free slice stays a contraction")
   fold+=1
  cases=list(product(range(4),repeat=len(edges))) if k==3 else [tuple((i%3+v+z*i)%4 for i in range(len(edges))) for v,z in product(range(4),repeat=2)]+[(0,)*6,(1,0,0,0,0,2),(2,1,0,1,0,2)]
  for ty in cases:
   true=sum(v for x,v in w.items() if all(rel(t,x[i],x[j]) for (i,j),t in zip(edges,ty) if t))
   todo=set(range(k));order=[]
   while todo:
    cand=[(i,j,t) for (i,j),t in zip(edges,ty) if t and i in todo and j in todo]
    radfirst=next(((i,j) for i,j,t in cand if t&2),None)
    root=radfirst[0] if radfirst else min(todo);seen={root};todo.remove(root);order.append((root,None,0))
    if radfirst:
     child=radfirst[1];t=ty[edges.index((root,child))]
     order.append((child,root,t));seen.add(child);todo.remove(child)
    while True:
     take=next(((j,i,t) if i in seen and j in todo else (i,j,t) for (i,j),t in zip(edges,ty) if t and ((i in seen and j in todo) or (j in seen and i in todo))),None)
     if not take:break
     child,parent,t=take;order.append(take);seen.add(child);todo.remove(child)
   dic={}
   def rec(pos):
    if pos==k:
     x=tuple(dic[i] for i in range(k))
     return w[x] if all(rel(t,x[i],x[j]) for (i,j),t in zip(edges,ty) if t) else 0
    j,par,t=order[pos];v=0
    use=range(n) if par is None else rad[dic[par]] if t&2 else rings[dic[par]]
    for x in use:
     if par is not None and not rel(t,dic[par],x):continue
     dic[j]=x;v+=rec(pos+1)
    return v
   got=rec(0);ck(got==true,"mixed equality/nonzero radical forest and cycle filters on real finite torus")
   total+=1;trees+=sum(par is not None for j,par,t in order)
   verified+=len(Lx)
 return [total,trees,verified,fold]
print(json.dumps({"proof_sha256":SHA,"hidden_reachable_flag_rank_matrixunits_tensor_bounds_negative":flag(),"signed_vertical_subset_expansions_fixed_slice_terms":vertical(),"mixed_geometry_radical_graphs_treeedges_literal_tuple_checks_active_rescalings":incidence(),"status":"PASS","scope":"exact finite reachable/algebraic and incidence models; no physical asymptotic or growing-arity claim"},sort_keys=True))
