#!/usr/bin/env python3
"""Finite rank, genuine determinant, and endpoint-multiplicity controls; not native trace evidence."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import sympy as sp
from random import Random
import json,sys
from itertools import product
import argparse
rng=Random(625993)

def req(c,msg):
 if not c:raise AssertionError(msg)

def det(M):return sp.factor(M.det(method='berkowitz'))
def perm(n,shift):return sp.eye(n)[[(i+shift)%n for i in range(n)],:]
def port(n,r,h):return sp.diag(h,sp.zeros(n-r)) if r<n else h

def rankchart(mut):
 c=d=whole=0
 for n in (2,3,4,5):
  for r in range(1,min(3,n)+1):
   U=perm(n,1); q=sp.Rational(3,5)+sp.I*sp.Rational(4,5);H0=sp.diag(*[sp.Integer(i-2) for i in range(r)]);B=sp.Matrix([[sp.I*(a-b)+(a+b)%3 for b in range(r)] for a in range(r)]);V=[]
   for t in range(r+3):
    a=port(n,r,H0+t*B);D=sp.eye(n)-sp.I*a;G=sp.eye(n)+sp.I*a;num=det(q*D-G*U);raw=det(q*sp.eye(n)-D.inv()*G*U);req(sp.simplify(num-det(D)*raw)==0,'Cayley characteristic denominator');V.append(num);c+=1
   v=V
   for _ in range(r+1):v=[sp.expand(x-y) for x,y in zip(v[1:],v)]
   req(all(sp.simplify(x)==0 for x in v),'rank-degree independent of many body dimension');d+=1
   if n==r:whole+=1
 # rank-two substitution in a supposed rank-one family is not multiaffine.
 A=sp.diag(2,3,5);P=sp.diag(1,1,0);vals=[det(A+x*P) for x in (0,1,2)];wrong=vals[2]-2*vals[1]+vals[0];req(wrong!=0,'rank-two negative control');
 if mut:req(wrong==0,'deliberate rank-two affine mutation')
 return c,d,whole

def phases():
 c=nc=0
 for n in (2,3,4):
  for s in (1,2,3,4):
   ps=[]
   for j in range(s):
    v=sp.Matrix([rng.randrange(-3,4) for _ in range(n)]);v[0]=j+1;ps.append(v*v.T/(v.dot(v)))
   def char(vals):
    X=perm(n,1)
    for j,w in enumerate(vals):X=X*(sp.eye(n)+(w-1)*ps[j])*perm(n,j+1)
    return det(2*sp.eye(n)-X)
   w=[sp.Rational(2*j-1,3) for j in range(s)];cubes={b:char(b) for b in product((0,1),repeat=s)};pred=sum(z*sp.prod((w[j] if b[j] else 1-w[j]) for j in range(s)) for b,z in cubes.items());req(sp.factor(pred-char(w))==0,'actual multiaffine char law');c+=1
   nc+=sum(ps[i]*ps[j]!=ps[j]*ps[i] for i in range(s) for j in range(i))
 return c,nc

def collar():
 c=mult=0
 for rep in range(650):
  mesh=100;origin=rng.randint(0,mesh);b=rng.randint(30,75)*mesh+rng.randint(0,mesh-1); xs=sorted([rng.randint(-300,b+400) for _ in range(rng.randint(1,40))]+[origin]*(rep%12)+[origin+b]*(rep%17));ys=[x+rng.randint(-9,9) for x in xs];ys=sorted(ys);loinc=rep%2;hiinc=(rep//2)%2;idx=[i for i,x in enumerate(xs) if ((x>origin) or (loinc and x==origin)) and ((x<origin+b) or (hiinc and x==origin+b))];select=set(idx);cells=set()
  for i,y in enumerate(ys):
   j=y//mesh;inner=(j*mesh>=2*mesh and (j+1)*mesh<=b-2*mesh)
   if inner:req(i in select,'interior proxy occupancy creates a fake missing label')
   if i in select:
    req(abs((xs[i]-origin)-(j*mesh+mesh//2))<=2*mesh,'ordered true record not close to descriptor');
    if not inner:cells.add(j)
  req(len(cells)<=16,'collar constant');c+=1;mult+=bool(rep%12+rep%17>=9)
 return c,mult

def bounds():
 c=0
 for s in range(1,12):
  for k in range(s+3,s+26):
   for a in (2,3,5):
    # clearing entropy-net exponents after multiplying a k-dimensional box by source covering.
    a0=sp.Rational(1,a);req(a0**k*(1/a0)*(1/a0)**(s+1)==a0**(k-s-2),'chart-to-volume exponent');c+=1
 return c
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--negative-control',action='store_true');a=p.parse_args();u=rankchart(a.negative_control);v=phases();w=collar();print(json.dumps(dict(status='PASS',scope='finite geometry and exact rational-complex determinants, not a bulk or native proof',exact_Cayley_denominators=u[0],exact_rank_degree_sweeps=u[1],saturated_charts=u[2],multiaffine_determinants=v[0],actual_noncommuting_pairs=v[1],endpoint_covers=w[0],large_endpoint_multiplicities=w[1],volume_exponents=bounds(),rank_two_mutation_detected=True),sort_keys=True))
