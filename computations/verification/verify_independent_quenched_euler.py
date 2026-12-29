#!/usr/bin/env python3
"""Independent rooted-cofactor, reciprocal determinant, cyclic two-shore matrix and near-gap controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit('REFUSED: assertions disabled')
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod, factorial, log
import json

def det(A):
 if not A:return 1
 b=[list(r) for r in A];old=1;s=1
 for i in range(len(b)-1):
  j=next((x for x in range(i,len(b)) if b[x][i]),None)
  if j is None:return 0
  if j!=i:b[i],b[j]=b[j],b[i];s=-s
  val=b[i][i]
  for y in range(i+1,len(b)):
   for z in range(i+1,len(b)):
    w=val*b[y][z]-b[y][i]*b[i][z]
    if isinstance(w,int) and isinstance(old,int):assert w%old==0;b[y][z]=w//old
    else:b[y][z]=w/old
  old=val
 return s*b[-1][-1]
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def matrixpow(A,k):
 X=[[int(i==j) for j in range(len(A))] for i in range(len(A))]
 for _ in range(k):X=mul(X,A)
 return X
def tr(A):return sum(r[i] for i,r in enumerate(A))
def Dsig(x,n,q):return tuple(sum(1 for i in range(a,len(x),q) if x[i]==u) for a in range(q) for u in range(n))

def check():
 c=Counter();guard=0
 for n,ms in ((2,[4,6,8,10,12]),(3,[3,5,6,7,8]),(4,[4,5,6])):
  den=n*(n+1)//2;P=[[F(n-(i-j)%n,den) for j in range(n)] for i in range(n)]
  for m in ms:
   Z=tr(matrixpow(P,m));fac=factorial
   for q in range(1,m+1):
    if m%q:continue
    L=m//q;reg=Counter();Elen=q*n*n
    for x in product(range(n),repeat=m):
     arr=[0]*Elen
     for t,v in enumerate(x):arr[(t%q*n+v)*n+x[(t+1)%m]]+=1
     reg[tuple(arr)]+=1;c['complete_rooted_words']+=1
    dist=F(0);ent=0.;example_prior=0
    for e,number in reg.items():
     d={i:sum(e[i*n:i*n+n]) for i in range(q*n)};supp=[i for i in d if d[i]];Zp=prod(fac(f) for f in e);deg=prod(fac(d[i]-1) for i in supp);
     W=prod(P[u][v]**e[(a*n+v)*n+u] for a in range(q) for v in range(n) for u in range(n));prob=number*W/Z;dist+=prob
     # Directed Laplacian: rows are tails, columns heads; loops disappear.
     A=[[d[i]*int(i==j)-int(j//n==(i//n+1)%q)*e[i*n+j%n] for j in supp] for i in supp];minor=lambda ix:det([[A[a][b] for b in range(len(supp)) if b!=ix] for a in range(len(supp)) if a!=ix]);t=minor(0)
     assert t>0 and t==minor(len(supp)-1);B=F(L*t*deg,Zp);assert B==number
     theta=F(t,prod(d[i] for i in supp));assert 0<theta<=1 and F(L)*theta*prod(fac(d[i]) for i in supp)/Zp==number;ent-=float(prob)*log(float(theta));c['independent_BEST_cofactor_tables']+=1
     if q!=1 and t:assert F(m*t*deg,Zp)!=number;c['wrong_m_root_factor_rejected']+=1
     if max(e)>1:c['parallel_edge_cofactor_controls']+=1
    assert dist==1
    M=matrixpow(P,q);co=[1]+[sum((-1)**j*det([[M[a][b] for b in ix] for a in ix]) for ix in combinations(range(n),j)) for j in range(1,n+1)];hh=[F(1)]
    for i in range(1,L+1):hh.append(-sum(co[h]*hh[i-h] for h in range(1,min(n,i)+1)))
    p0=Z/(L*hh[-1]);assert 0<p0<=1 and 0<=ent<=-log(float(p0))+1e-11;c['independent_absorption_entropy_normalizers']+=1
 # signed coherent occupation Fourier sums vs full two-array transfer at each fixed offset
 V=[[3,4],[-4,3]];n=2
 for q,L in ((1,2),(2,2),(3,2),(4,2),(5,2),(2,3),(3,3),(2,4)):
  m=q*L;by=defaultdict(int)
  for x in product(range(n),repeat=m):by[Dsig(x,n,q)]+=prod(V[x[(i+1)%m]][x[i]] for i in range(m))
  Ftot=sum(a*a for a in by.values());seq=list(product(range(n),repeat=L));states=[(a,b) for a in seq for b in seq if sorted(a)==sorted(b)];idx={v:i for i,v in enumerate(states)};T=[[prod(V[i][j]*V[u][v] for i,j,u,v in zip(a,e,b,f)) for e,f in states] for a,b in states];G=matrixpow(T,q)
  U=sum(G[idx[(a[1:]+a[:1],b[1:]+b[:1])]][i] for i,(a,b) in enumerate(states));assert Ftot==U and Ftot<=n*n*5**(2*m);c['fixed_offset_physical_signed_two_array_transfers']+=1;c['fixed_offset_words']+=2**m
 # Count short-gap configurations with arbitrary cyclic endpoint ordering, using exact two-step-mixing nonnormal kernels.
 n=4;z=(1,1,-1,-1);zz=(1,-1,1,-1);P=[[F(1,4)+F(z[i]*zz[j],8) for j in range(n)] for i in range(n)];J=[[F(1,4)]*n for _ in range(n)];assert mul(P,P)==J and P!=[list(x) for x in zip(*P)];cap=max(map(max,P))
 for m in (22,30,36):
  for p0,p1,p2 in combinations(range(1,m),3):
   marks=(0,p0,p1,p2);gap=[(marks[(j+1)%4]-v)%m for j,v in enumerate(marks)];nshort=sum(h==1 for h in gap)
   for pair in ((0,0,1,1),(0,1,0,1),(0,1,1,0)):
    if min(min((marks[i]-marks[j])%m,(marks[j]-marks[i])%m) for i in range(4) for j in range(i+1,4) if pair[i]==pair[j])<8:continue
    assert nshort<=2
    if nshort==1:assert all(pair[i]!=pair[(i+1)%4] for i,h in enumerate(gap) if h==1)
    if nshort==2:assert all(pair[i]!=pair[(i+1)%4] for i,h in enumerate(gap) if h==1);assert all(gap[(i+1)%4]!=1 for i,h in enumerate(gap) if h==1)
    # Kernels commute by being powers, but P is oriented and nonsymmetric.
    val=F(0)
    for a,b in product(range(n),repeat=2):
     ys=[(a,b)[p] for p in pair];val+=prod((P if h==1 else J)[ys[(i+1)%4]][ys[i]] for i,h in enumerate(gap))
    if nshort<2:assert val==F(1,n*n)
    else:assert val<=cap/n
    c['four_date_'+str(nshort)+'_short_orientations']+=1
 print(json.dumps({'status':'PASS','checks':dict(c),'scope':'exact rooted BEST count, independent ensemble entropy, nonnormal closed-bridge tests, fixed-offset physical Fourier/compression identity; no full BGS claim'},sort_keys=True,indent=2))
if __name__=='__main__':check()
