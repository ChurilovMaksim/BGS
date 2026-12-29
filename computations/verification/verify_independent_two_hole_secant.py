#!/usr/bin/env python3
"""Independent exact alternant verification including confluence and terminal toric exponents."""
if not __debug__:raise RuntimeError('Optimized mode forbidden: active mathematical checks required.')
import itertools,math,json,random
P=65537
def ck(x,msg):
 if not x:raise RuntimeError(msg)
def det(M):
 A=[r.copy() for r in M];d=1;n=len(A)
 for i in range(n):
  piv=next((k for k in range(i,n) if A[k][i]%P),None)
  if piv is None:return 0
  if i!=piv:A[i],A[piv]=A[piv],A[i];d=-d
  c=A[i][i]%P;d=d*c%P
  for k in range(i+1,n):
   t=A[k][i]*pow(c,-1,P)%P
   for j in range(i+1,n):A[k][j]=(A[k][j]-t*A[i][j])%P
 return d%P
def binom(e,h):
 out=1
 for j in range(h):out=out*(e-j)//(j+1)
 return out
def alternant(u,x):
 # Fully confluent columns for repeated labels use Hasse derivatives.
 seen={};cols=[]
 for z in x:
  h=seen.get(z,0);seen[z]=h+1;cols.append((z,h))
 return det([[(binom(e,h)*pow(z,e-h,P))%P for z,h in cols] for e in u])
def one(n,x):
 rho=list(range(n-1,-1,-1));norm=pow(alternant(rho,x),-1,P);M=(7*n+3)//4-1
 def wt(m):
  y=n-abs(4*m-6*n)
  return 16*max(0,y)**2*pow(n*n,-1,P)%P
 def rat(e):return alternant(e,x)*norm%P
 hnum=cnt=0;rights=0
 for s in range(n-1):
  h=n-1-s
  for d in range(s+2,M+1):
   for p in range(s+1):
    q=s-p;i=p;j=n-q-1
    v=[d-p]+[1]*p+[0]*(n-2-s)+[-1]*q+[-d+q]
    char=rat([u+r for u,r in zip(v,rho)])
    ep=rho.copy();ep[i]+=d;ep[j]-=d
    ck((rat(ep)-(-1)**s*char)%P==0,'sorted positive arm')
    em=rho.copy();em[i]-=d+h;em[j]+=d+h
    ck((rat(em)-(-1)**(s+1)*char)%P==0,'two-clock sorted reversed arm')
    rights+=(wt(d)-wt(d+h))*(-1)**s*char;cnt+=2
 lhs=sum(wt(m)*(sum(pow(z,m,P) for z in x)*sum(pow(z,-m,P) for z in x)-n) for m in range(n+1,M+1))
 ck((lhs-rights)%P==0,'full canonical first differences')
 return cnt
def toric():
 cases=0;guards=0
 for n in [4,5,11,41,79,123]:
  u=[4*n*n*i+i*i for i in reversed(range(n))];D=u[0]-u[-1];M=(7*n+3)//4-1
  A=[u[0]-v for v in u[1:-1]];B=[v-u[-1] for v in reversed(u[1:-1])]
  X=sorted(A+B);ck(len(X)==len(set(X)),'native-Sidon surrogate costs all distinct')
  ck(all(2*v<D for v in X[:n-2]),'complementary D/2 price')
  es=[]
  for s in range(n-1):
   cand=[sum(A[:p])+sum(B[:s-p]) for p in range(s+1)];mc=min(cand)
   ck(cand.count(mc)==1 and mc==sum(X[:s]),'unique toric extreme')
   es.append(M*D-mc)
   ck(2*es[-1]>(2*M-(n-2))*D,'actual algebraic readout degree guard')
   for p in range(s+1):
    q=s-p;v=[M-p]+[1]*p+[0]*(n-2-s)+[-1]*q+[-M+q]
    ck(sum(uu*vv for uu,vv in zip(u,v))==M*D-cand[p],'lexicographic leading exponent')
    guards+=1
  ck(all(a>b for a,b in zip(es,es[1:])),'separation after all arms and clocks summed')
  cases+=1
 # Nonsidon equally-spaced energy array has colliding arm assignments; independent control.
 a=[0,1,2,3];ck(a[0]+a[3]==a[1]+a[2],'without Sidon uniqueness fails')
 return cases,guards
def main():
 count=checks=0
 for n in [2,3,4,5,7,9]:
  vals=[3+2*j for j in range(n)]
  for x in [vals,[3]*n,[5+2*(j//3) for j in range(n)]]:
   checks+=one(n,x);count+=1
 t=toric()
 print(json.dumps({'result':'PASS','reviewed_source_sha256':'b65cbb2075fd44175851be275d89c68d5c80b105000e9e02cf851bd1c6ddfe7d','finite_exact_prime_field_alternants_and_confluence':count,'individual_two_hole_orientation_guards':checks,'growing_sidon_cost_arrays_and_extrema':t,'scope':'Algebraic finite guards; no empirical assertion about the Archimedean canonical limit or a proof by finite samples.'},indent=2,sort_keys=True))
if __name__=='__main__':main()
