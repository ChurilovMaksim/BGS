#!/usr/bin/env python3
"""Finite exact check of the signed oracle, including full partition transition and a nonzero biased input."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit('REFUSED: assertions disabled')
from collections import Counter,defaultdict
from itertools import permutations,combinations,product
from fractions import Fraction as F
from math import comb,prod,atan,pi
import json

def canon(v):
 c={};return tuple(c.setdefault(x,len(c)) for x in v)
def cyc(p):
 cls=[-1]*len(p);j=0
 for i in range(len(p)):
  if cls[i]>=0:continue
  while cls[i]<0:cls[i]=j;i=p[i]
  j+=1
 return cls,j
def eye(m):return [[F(int(i==j)) for j in range(m)] for i in range(m)]
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,f):return [sum(a*b for a,b in zip(row,f)) for row in A]
def ax(A,B,b=F(1)):return [[a+b*c for a,c in zip(x,y)] for x,y in zip(A,B)]
def inf(A):return max(sum(abs(x) for x in row) for row in A)
def inv(A):
 n=len(A);T=[list(row)+v for row,v in zip(A,eye(n))]
 for i in range(n):
  assert T[i][i];T[i]=[x/T[i][i] for x in T[i]]
  for j in range(n):
   if j!=i and T[j][i]:b=T[j][i];T[j]=[x-b*y for x,y in zip(T[j],T[i])]
 return [r[n:] for r in T]
def evenmom(z,n):return F(sum(a**z for a in [1]*(n//2)+[-1]*(n-n//2)),n) if z>=0 else evenmom(-z,n)

def check():
 c=Counter();examples=[]
 for n in (3,11,41):
  for k in (3,4):
   # Direct newest-label insertion, checking total mass against brute permutations at every step.
   sm={(0,):F(1)}
   for j in range(1,k):
    nxt=defaultdict(F)
    for pp,prob in sm.items():
     nxt[pp+(j,)]+=prob*F(n,n+j)
     for old in range(j):
      q=list(pp)+[pp[old]];q[old]=j;nxt[tuple(q)]+=prob/F(n+j)
    mg=prod(n+l for l in range(j+1));assert len(nxt)==prod(range(1,j+2));assert all(p==F(n**cyc(q)[1],mg) for q,p in nxt.items());c['exact_insertion_permutation_probabilities']+=len(nxt);sm=nxt
   weights={p:v for p,v in sm.items() if cyc([(a+1)%k for a in p])[1]==1};accept=sum(weights.values());W={p:v/accept for p,v in weights.items()};A=sum(F(n)**(cyc(p)[1]-k) for p in weights);assert accept==A/prod(1+F(j,n) for j in range(k));c['rejection_normalizers']+=1
   parts=sorted(set(canon(v) for v in product(range(k),repeat=k)),key=lambda t:(-len(set(t)),t));idx={t:i for i,t in enumerate(parts)};z=len(parts);I=eye(z);K=[[F(0)]*z for _ in range(z)];T=[[F(0)]*z for _ in range(z)];expected=[F(0)]*z;G=Counter();pbad=F(0)
   impulses=tuple(range(1,k))+(-sum(range(1,k)),);f=[]
   for l in parts:f.append(prod(evenmom(sum(impulses[i] for i,v in enumerate(l) if v==a),n) for a in set(l)))
   for l in parts:
    i=idx[l];h=len(set(l));K[i][i]=1-F(comb(h,2),comb(k,2));
    for a,b in combinations(range(h),2):K[i][idx[canon(a if q==b else q for q in l)]]+=F(1,comb(k,2))
   for p,pwt in W.items():
    cycL,cnt=cyc(p);d=k-cnt;G[d]+=pwt;matches=max(Counter(cycL).values())<=2;dis=F(prod(k-j for j in range(2*d)),(k*(k-1))**d) if 2*d<=k else F(0);pbad+=pwt*(1-dis if matches else 1)
    for v in permutations(range(k)):
     for l in parts:
      i=idx[l];ql=idx[canon(cycL[v[a]] for a in l)];q=pwt/F(prod(range(1,k+1)));T[i][ql]+=q;bias=F(1 if (sum(v[:2])+cnt+i)%2 else -1,1000);single=F(1,n**d)*(f[ql]+bias);expected[i]+=q*n**d*single;c['bounded_reweighted_terminal_calendar_cases']+=1
   M=[[F(0)]*z for _ in range(z)];B=I
   for d in range(k):M=ax(M,B,G[d]);B=mul(B,K)
   R=ax(T,M,-1);assert inf(R)<=2*pbad;C=1/sum(wd*((-1)**(d//2)) for d,wd in G.items());assert C>0 and all(d%2==0 for d,wd in G.items() if wd)
   S=inv(M);U=inv(T);RS=mul(R,S);assert mul(ax(I,RS),M)==T and mul(U,T)==I and inf(S)<=C;c['full_matrix_noncommutative_inverse_identities']+=3*z
   truth=mv(U,expected);assert max(abs(x-y) for x,y in zip(f,truth))<=inf(U)/1000;c['terminal_relative_bias_guards']+=z
   # Truncated paths' exact cumulative means versus full-inverse oracle and geometric majorant.
   if 8*pbad*C*C<1:
    vec=list(expected);acc=list(vec);als=[]
    for j in range(1,8):
     vec=[-a for a in mv(RS,vec)];acc=[x+y for x,y in zip(acc,vec)];tt=mv(S,acc);err=max(abs(q-r) for q,r in zip(truth,tt));major=C*(2*pbad*C)**(j+1)*max(abs(y) for y in expected)/(1-2*pbad*C);assert err<=major;c['exact_truncated_neumann_bias_bounds']+=z
    m2=2*C*C*F(1001,1000)**2/(1-8*pbad*C*C);assert m2>=1;examples.append((k,n,float(pbad),float(C),float(m2)));c['second_moment_admissible_parameters']+=1
   else:c['outside_finite_roulette_guard']+=1
   # Exact positive reciprocal law at even indices, compared to direct multiplication.
   rec=[1/G[0]]
   for j in range(1,70):rec.append(-sum(G[d]*rec[j-d] for d in G if 1<=d<=j)/G[0]);assert not rec[j] if j%2 else ((-1)**(j//2))*rec[j]>=0
   assert sum(map(abs,rec))<=C and sum(map(abs,rec))>C*F(999,1000);c['reciprocal_coefficients']+=len(rec)
 print(json.dumps({'status':'PASS','checks':dict(c),'variance_control_samples_k_N_failure_absnorm_moment':examples,'scope':'finite oracle law and variance checks. Counts no cost of evaluating a physical contraction.'},sort_keys=True,indent=2))
if __name__=='__main__':check()
