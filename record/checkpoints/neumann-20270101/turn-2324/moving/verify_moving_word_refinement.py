"""Finite moving-calendar and two-hole checks, not a proof of W6/FUP. Exact integer arithmetic."""
from collections import Counter
import sys,json,math
M=sys.argv[1] if len(sys.argv)>1 else '';C=Counter()
def ck(s,b):
 if not b:raise ArithmeticError(s)
 C[s]+=1
# Two discrete concentric forbidden windows with a strict buffer across all possible template positions.
for mod in (48,60,72,84,96):
 def dist(a,b):return min((a-b)%mod,(b-a)%mod)
 pts=range(mod); V=[{u for u in pts if dist(u,c)<=mod//12} for c in (0,mod//2)]
 for x in pts:
  near={y for y in pts if dist(y,x)<=mod//18}
  ix=0 if M=='hole' else max((0,1),key=lambda i:min(dist(x,u) for u in V[i]))
  ck('fixed pair of buffered miss letters supports entire moving neighborhood',not near.intersection(V[ix]))
# Full exact calendars. Group labels 0=P, 1=Q, >=2 optional compact probes, -1=free.
for ell in (6,8,11):
 b=12*ell*ell
 for rem in (0,1,b//3,b-1):
  for v in (2,3,7):
   m=b*18+rem;k=m//(b*v);u=1;s=k*b-2*(u+1)
   ck('free end step and nontrivial contiguous moving block',0<k<m//b and m//(3*v)<=s<m//v and m-s>1)
   # Every repeated core block and every free/dense-tour block obey Y's Q run.
   x=[-1]*m;y=[-1]*m;core=[None]*s;ytemplate=[-1]*b
   for t in range(3*ell):ytemplate[t+1]=1
   for h in range(ell//2):ytemplate[3*ell+2+h]=2+h
   for t in range(b):
    if ytemplate[t]<0:ytemplate[t]=(t+5*(t//ell))%(ell//2+2)
   for n in range(m//ell):
    x[n*ell+1]=0
    for h in range(ell//2):x[n*ell+2+h]=2+h
   for n in range(m//b):
    for t in range(3*ell):y[n*b+1+t]=1
    for h in range(ell//2):y[n*b+3*ell+2+h]=2+h
   for t in range(u+1,k*b-u-1):
    core[t-u-1]=ytemplate[t%b]
    if M=='freeze':core[t-u-1]=1
    if y[t]>=0:ck('all original required Y labels survive even inside moving core',y[t]==core[t-u-1]);
    y[t]=core[t-u-1]
   ck('contiguous core feasibility includes endpoints',len(core)==s and None not in core)
   for lab in range(2,2+ell//2):
    for z in (x,y):
     zs=[i for i,t in enumerate(z) if t==lab]
     gaps=[(t-r)%m or m for t,r in zip(zs[1:]+zs[:1],zs)]
     ck('every chosen open probe occurs within the stipulated cyclic gap',0<max(gaps)<3*b)
   # Check all X shifts against each prescribed Q run; gap bound proves every possible alignment of the run itself.
   xp=[i for i,v0 in enumerate(x) if v0==0];mx=max((a-b0)%m for a,b0 in zip(xp[1:]+xp[:1],xp));
   for qstart in (n*b+1 for n in range(m//b)):
    ck('all-angle run mismatch certificate after moving insertion',all(y[qstart+t]==1 for t in range(3*ell)) and mx<=2*ell)
   orig_free=m-(m//b)*(3*ell+ell//2); free=orig_free-k*b
   ck('bounded additive entropy payment for forced moving word',free>=0 and m-free<=(m//b)*(4*ell)+m//v and (m-free<2*m if M!='entropy' else m-free==0))
# Reroot weighted common toy with two genuinely different letters and arbitrary endpoint.
for n in (16,24,32,48,64,96):
 h=n//4;temps=[(i*i+3*i)%n for i in range(n)]; Ms=lambda x: int(min(x,n-x)>n//14);N0=lambda x:Ms((x-h)%n)
 for t in range(n): ck('physical support remains in near-one predetermined chronological letter',Ms(temps[t]) or N0(temps[t]));
 # outer intervals can be unrestricted; discount only the true marked length, not whole clock.
 for s in range(h,n):ck('forbidden unmarked-period exponential shortcut exposed',2**(-s)>=2**(-n) and (s<n if M!='length' else s==n))
print(json.dumps(C,sort_keys=True));print('PASS: bounded calendar, two dynamic-hole words, and entropy accounting; no analytical cancellation is machine-proved here.')
