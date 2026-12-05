#!/usr/bin/env python3
"""Exact finite incidence checks for isolated transverse shared-edge packets."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from random import Random
p=1009
iv=lambda x:pow(x%p,-1,p)
def mm(A,B):return [[sum(x*y for x,y in zip(r,c))%p for c in zip(*B)] for r in A]
def tr(A):return [list(a) for a in zip(*A)]
def dag(A):return tr(A)
def diag(v):return [[x if i==j else 0 for j in range(len(v))] for i,x in enumerate(v)]
def power(A,n):
 o=diag([1]*len(A))
 while n:
  if n%2:o=mm(o,A)
  A=mm(A,A);n//=2
 return o
def had(A,B):return [[u*v%p for u,v in zip(a,b)] for a,b in zip(A,B)]
def mk(n):
 v=list(range(1,n+1))
 Q=[[((i==j)-2*x*y*iv(sum(k*k for k in v)))%p for j,y in enumerate(v)] for i,x in enumerate(v)]
 ph=[3+3*i for i in range(n)]
 W=mm(diag(ph),Q);Wi=mm(Q,diag([iv(x) for x in ph]))
 lam=[9+2*i for i in range(n)]
 U=mm(mm(W,diag(lam)),Wi);Ub=tr(mm(mm(W,diag([iv(x) for x in lam])),Wi))
 assert mm(U,tr(Ub))==diag([1]*n)
 return W,Wi,U,Ub,lam


def main():
    rng=Random(91304);raw=paths=0
    for n in [2,3]:
     W,Wi,U,Ub,_=mk(n)
     for ori in [0,1]:
      V,Vb=(U,Ub) if ori==0 else (Ub,U)
      P=had(V,Vb);T=had(P,Vb)
      for a,l1,l2 in [(1,3,3),(2,3,3),(2,3,4),(3,4,4),(3,5,4),(4,5,5),(4,6,5)]:
       X=power(V,1+raw%3);Y=power(Vb,3);Z=power(Vb,2)
       ans=0
       for v in product(range(n),repeat=l1+l2-a):
        b,e,c0,c1=v[0],v[-1],v[l1-a],v[l1-1]
        mul=X[e][b]*Y[c1][c0]*Z[e][b]%p
        for i in range(len(v)-1): mul=mul*V[v[i]][v[i+1]]%p
        for interval in (v[:l1],v[l1-a:]):
         for i,j in zip(interval,interval[1:]):mul=mul*Vb[i][j]%p
        ans=(ans+mul)%p;paths+=1
       A=power(P,l1-a);E=power(P,l2-a);Tn=power(T,a-1)
       f=sum(A[b][c0]*Tn[c0][c1]*E[c1][e]*X[e][b]*Y[c1][c0]*Z[e][b] for b,c0,c1,e in product(range(n),repeat=4))%p
       assert ans==f;raw+=1
    assert (raw,paths)==(28,9646)
    print('direct geometric pair cells',raw,'explicit raw paths',paths)
    # One tensor cut per noncommuting overlap, not two independent symbols: exact physical vs mode/equality expansion.
    n=2; W,Wi,U,Ub,lam=mk(n);Ts=[had(had(U,Ub),V) for V in (Ub,U)]
    cells=0
    for oris in [(0,),(1,),(0,1),(1,0),(0,0),(1,1)]:
     s=len(oris);h=3*s
     # each formal rank-one slot lists row physical endpoint (v) and col physical endpoint (u), with auxiliary block L/U.
     marks=[]
     for j,ori in enumerate(oris):
      b,c0,c1,e=range(4*j,4*j+4)
      if ori==0:marks.extend([('x',b,e),('y',c1,b),('y',e,c0)])
      else:marks.extend([('y',e,b),('x',b,c1),('x',c0,e)])
     for it in range(12):
      pi=list(range(h));rng.shuffle(pi)
      vals=[[rng.randrange(1,p) for i in range(n)] for j in range(h)]
      # Include actual endpoint U/unitary rotation phases: u_y=U*|end>, v_x*=<end|U, v_y*=<start|,u_x=|start>.
      K=[]
      for i,j in enumerate(pi):
       di=[val*(lam[k] if marks[i][0]=='x' else 1)*(iv(lam[k]) if marks[j][0]=='y' else 1)%p for k,val in enumerate(vals[i])]
       vals[i]=di;K.append(mm(mm(W,diag(di)),Wi))
      left=0
      for role in product(range(n),repeat=4*s):
       t=1
       for j,ori in enumerate(oris):t=t*Ts[ori][role[4*j+1]][role[4*j+2]]%p
       for i,j in enumerate(pi):t=t*K[i][role[marks[i][2]]][role[marks[j][1]]]%p
       left=(left+t)%p
      # inverse orthogonality for b,e and one cut carrying W^−1 T^(orientation) W
      right=0
      for modes in product(range(n),repeat=h):
       t=1;us={};vs={}
       for i,j in enumerate(pi):vs[marks[i][2]]=modes[i];us[marks[j][1]]=modes[i];t=t*vals[i][modes[i]]%p
       for j,ori in enumerate(oris):
        b,c0,c1,e=range(4*j,4*j+4)
        if us[b]!=vs[b] or us[e]!=vs[e]:t=0;break
        u=c1 if ori==0 else c0; v=c0 if ori==0 else c1
        T=tr(Ts[ori]) if ori==0 else Ts[ori]
        cut=mm(mm(Wi,T),W)
        t=t*cut[us[u]][vs[v]]%p
       right=(right+t)%p
      assert left==right,(oris,it,left,right)
      cells+=1
    assert cells==72
    print('arbitrary entry permutation cuts, mixed orientations',cells)


if __name__ == "__main__":
    main()
