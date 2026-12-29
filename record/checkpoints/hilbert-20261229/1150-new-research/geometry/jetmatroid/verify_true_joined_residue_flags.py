"""Recompute the finite flags from the frozen public 41-site Jacobi continuant. No network/float."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from math import comb
from itertools import product
import argparse,importlib.util,json,sys
sys.dont_write_bytecode=True
UP='242dd4cef0d93dab0784b72bff02a6cb8421f5b63dcc4bcc3dffbe92cb98309b'
PIV=[[0,2,3,4,6,7,8,10,11,12,13,14,15,16,18,19,20,23,24,28,32,36,40,44,48,52,56,60],
[17,18,19,20,21,22,24,25,26,28,29,30,32,33,34,36,37,38,42,46],
[1,2,3,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22,26,30,34]]
C=Counter()
def ck(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def getsource(arg):
 if arg:P=Path(arg)
 else:
  rel=Path('computations/verification/replay_native_41_late_clock_gaussian_plateau.py')
  P=next((x/rel for x in (Path.cwd(),*Path(__file__).resolve().parents) if (x/rel).is_file()),None)
  if P is None:raise FileNotFoundError("pass --upstream with the project's pinned TRACE-826 replay")
 ck(sha256(P.read_bytes()).hexdigest()==UP,"pinned_actual_native_input")
 s=importlib.util.spec_from_file_location('upstream_native_41_tile',P);mod=importlib.util.module_from_spec(s);s.loader.exec_module(mod);return mod
def pv(W):
 W=[x[:] for x in W];ans=[];k=0
 for j in range(len(W[0])):
  i=next((i for i in range(k,len(W)) if W[i][j]%41),None)
  if i is None:continue
  W[k],W[i]=W[i],W[k];inv=pow(W[k][j]%41,-1,41);W[k]=[u*inv%41 for u in W[k]]
  for i in range(len(W)):
   if i!=k and W[i][j]:
    a=W[i][j];W[i]=[(b-a*c)%41 for b,c in zip(W[i],W[k])]
  ans.append(j);k+=1
 return ans
def flags(z):
 z.PREC=38;D,U,E,V,R=z.local_data();n0=38
 def add(A,B):return [z.qadd(x,y) for x,y in zip(A,B)]
 def sub(A,B):return [z.qsub(x,y) for x,y in zip(A,B)]
 def neg(A):return [z.qsub(0,a) for a in A]
 def second(coef,x,offset):
  out=[];dx=0
  for j,c in enumerate(coef):
   h=j+offset;out.append((c*h*(h-1)*pow(x,h-2,41)-dx)*21%41);dx=c*h*pow(x,h-1,41)
  return out
 # Diagonal coeff at x=1; squared-link coeff at its first positive site 1.
 D2=[second(D[21],(j+21)%41,2) for j in range(41)]
 E2=[second(E[0],j,4) for j in range(1,41)]
 def quotient(H,A,s,T):
  w=[]
  for j in range(T):
   x=H[j]
   for i in range(1,j+1):x=z.qsub(x,z.qmul(w[j-i],A[s+i]))
   w.append(z.qmul(x,z.qinv(A[s])))
  return w # coefficients after pulling eta^-s out, H *starts at its supplied degree*
 roots=[];betas=[];C2=[]
 for d,lam in enumerate(R[:21]):
  if d<20:s,disc,X=z.pair_factor(lam,D,E,R)
  else:
   s=0;g0,_=z.g0_g1(lam,R);xx=[lam]+[0]*37
   for j in range(1,n0):
    cc,_,_=z.chi_jet(xx,D,U,E,V,j+1,False);xx[j]=-cc[j]*pow(g0,-1,41)%41
   X=[xx]
  for x in X:
   P,A,B=z.chi_jet(x,D,U,E,V,n0)
   ck(not any(P) and next(i for i,v in enumerate(A) if v)==s,"frozen_characteristic_and_simple_derivative")
   b=quotient(neg(B[s:]),A,s,n0-s)
   ck(all(z.qadd(B[j],z.convquad(A,b,n0)[j])==0 for j in range(24)),"first_implicit_jet")
   roots.append(x[:31]);betas.append(b[:24])
   n=24;zero=[0]*n
   def prod3(g,h):
    return [z.convquad(g[0],h[0],n),
     add(z.convquad(g[1],h[0],n),z.convquad(g[0],h[1],n)),
     add(add(z.convquad(g[2],h[0],n),z.convquad(g[1],h[1],n)),z.convquad(g[0],h[2],n))]
   prev=(zero,zero,zero);p=([1]+[0]*(n-1),zero,zero)
   for j in range(41):
    cur=prod3(p,(sub(x[:n],D[j][:n]),sub(b[:n],U[j][:n]),neg(D2[j][:n])))
    if j:
     Bk=prod3(prev,(E[j-1],V[j-1],E2[j-1]));cur=[sub(t,y) for t,y in zip(cur,Bk)]
    prev,p=p,cur
   ck(not any(p[0]) and not any(p[1]),"second_jet_lower_coefficients")
   q=quotient(neg(p[2]),A,s,18) # eta^-s times q
   x2=[0]*(7-s)+q
   for t in range(8,18):x2[t]=z.qadd(x2[t],z.qmul(21,b[t-8]))
   ck(next(t for t,x in enumerate(x2) if x)-7==-s,"quadratic_split_lead")
   C2.append(x2[:18])
 W0=[sub(x,roots[-1]) for x in roots];rows=[W0,betas,C2]
 output=[]
 for i,packed in enumerate(rows):
  W=[[v for entry in row for v in (entry%41,entry//41)] for row in packed]
  piv=pv(W);ck(piv==PIV[i],"all_three_true_residue_flags")
  ck(pv(W[::-1])==piv,"independent_row_order")
  output.append({"pivots":piv,"dimension":len(piv),"packed_sha256":sha256(json.dumps(packed,separators=(',',':')).encode()).hexdigest()})
 return output
def stencils():
 def power_expand(e,x,h,d):
  # coefficient of X^d in ( ((1+eX)^x-1)/e )^h at integer x.
  if h==0:return int(d==0)
  return sum(Fraction(comb(x,j))*e**(j-1)*power_expand(e,x,h-1,d-j) for j in range(1,min(d,x)+1))
 L1=[Fraction(-3,2),Fraction(2),Fraction(-1,2)];L2=[Fraction(1),Fraction(-5,2),Fraction(2),Fraction(-1,2)]
 for e in [Fraction(-5,3),Fraction(7,4),Fraction(11)]:
  for h in range(1,6):
   y=sum(v*power_expand(e,a,h,2) for a,v in enumerate(L2));ck(y==(e/2 if h==1 else 1 if h==2 else 0),"true_repeated_hessian")
   if h==3:ck(sum(v*power_expand(e,a,h,3) for a,v in enumerate(L2))==0,"true_repeated_cubic_cancelled")
   def tpower(a,b,h,i,j):
    if h==0:return int(i==j==0)
    return sum(comb(a,g)*comb(b,k)*e**(g+k-1)*tpower(a,b,h-1,i-g,j-k)
               for g in range(min(i,a)+1) for k in range(min(j,b)+1) if g or k)
   for i,j in [(1,1),(2,1),(1,2)]:
    result=sum(v*w*tpower(a,b,h,i,j) for a,v in enumerate(L1) for b,w in enumerate(L1))
    if (i,j)==(1,1):ck(result==(e if h==1 else 2 if h==2 else 0),"true_mixed_hessian")
    elif h==3:ck(result==0,"true_mixed_cubic_cancelled")
def conductors():
 p=41
 def span(n):
  D=40*p**(n-1);forms={}
  def add(fam,base,m,P):
   for j in P:
    deg=base+j//2+m;u=Fraction(deg,D)
    if u in forms:ck(forms[u][0]==fam,"same_family_only");forms[u][1]+=1
    else:forms[u]=[fam,1]
  add(('base',),2,0,PIV[0])
  for i in range(1,n):add(('first',i),p**i+1,0,PIV[1])
  for i in range(1,n):
   for j in range(i,n):add(('second',i,j),p**i+p**j,-7,[x for x in PIV[2] if x//2!=7])
  ck(sum(v[1] for v in forms.values())==28+20*(n-1)+20*comb(n,2),"full_integer_quota")
  ck(all(0<u<1 and (u.denominator//p**(n-1))%p!=0 and u.denominator%p**(n-1)==0 for u in forms),"genuine_conductors")
  return forms
 S=[None]+[span(n) for n in range(1,23)]
 def check(I):
  n=max(I);forms=set.union(*(set(S[t]) for t in I));L=0
  ck(len(forms)==sum(len(S[t]) for t in I),"distinct_level_grades")
  for i in range(1,n):
   for j in range(i,n):
    if i==j and n-i in I:continue
    u=Fraction(p**i+p**j,40*p**(n-1));ck(u not in forms,"new_lower_conductor_axis");forms.add(u);L+=1
  ck(L==comb(n-1,2)+n-1-len(I-{n}),"true_joint_sparse_surplus")
 for mask in range(1,2**9):check({n+1 for n in range(9) if mask>>n&1})
 for n in (10,15,17,22):check({n});check(set(range(1,n+1)))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--upstream');arg=ap.parse_args()
 out=flags(getsource(arg.upstream));stencils();conductors()
 print(json.dumps({"checks":dict(sorted(C.items())),"status":"PASS","residue_flags":out,"upstream_sha256":UP},sort_keys=True))
if __name__=='__main__':main()
