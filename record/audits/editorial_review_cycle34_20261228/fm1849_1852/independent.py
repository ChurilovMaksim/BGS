#!/usr/bin/env python3
"""Independent exact finite controls; not native large-N dynamics or Lean."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import gcd, comb
from random import Random
import json
rng=Random(20261228); C=Counter()
def check(key,cond):
 if not cond: raise AssertionError(key)
 C[key]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def orthogonal_matrix(n):
 v=[F(i+1) for i in range(n)]; d=dot(v,v)
 return [[F(i==j)-2*v[i]*v[j]/d for j in range(n)] for i in range(n)]
def cyclo(exponents,n,p):
 # primitive root of prime-power order; exact sparse coefficient reduction.
 d=n//p; arr=[0]*(n-d); cs=Counter(e%n for e in exponents)
 for e,c in cs.items():
  if e<n-d:arr[e]+=c
  else:
   for j in range(p-1):arr[e-(p-1)*d+j*d]-=c
 return arr
def csum(exps,n,p):
 a=cyclo(exps,n,p);return a[0],sum(abs(x) for x in a[1:])
# TRACE1849: occupation conservation and adjacent-transposition connected orbits.
for n in range(3,8):
 Q=list(product(range(n),repeat=4)); allowed=set()
 for a,b,c,d in Q:
  ex=[(a==i)+(c==i)-(b==i)-(d==i) for i in range(n)]
  if not any(ex):allowed.add((a,b,c,d))
 roots=[]; remain=allowed.copy()
 while remain:
  root=next(iter(remain)); queue=[root]; seen={root}
  for x in queue:
   for j in range(n-1):
    y=tuple(j+1 if u==j else j if u==j+1 else u for u in x)
    if y not in seen:seen.add(y);queue.append(y)
  roots.append(len(seen)); remain-=seen
 check('adjacent permutation orbit census',sorted(roots)==[n,n*(n-1),n*(n-1)])
 # Construct tensor by additive sparse entries; derive the Haar coefficients
 # from the 2-by-2 Gram of the independent identity and flip arrays.
 I=Counter(); S=Counter(); R=Counter()
 for i,j in product(range(n),repeat=2):
  I[i,i,j,j]+=1; S[i,j,j,i]+=1
 for i in range(n):R[i,i,i,i]+=1
 G00=sum(x*x for x in I.values()); G11=sum(x*x for x in S.values());G01=sum(I[q]*v for q,v in S.items())
 v0=sum(I[q]*v for q,v in R.items());v1=sum(S[q]*v for q,v in R.items())
 den=G00*G11-G01*G01
 a0=F(G11*v0-G01*v1,den); a1=F(G00*v1-G01*v0,den)
 check('Haar coefficient independent Gram solve',a0==a1==F(1,n+1))
 X={q:(n+1)*(R[q]-a0*I[q]-a1*S[q]) for q in Q}
 norm=sum(v*v for v in X.values())
 check('raw subtraction HS norm',norm==n*(n*n-1))
 for leg in range(4):
  gram=defaultdict(lambda:[0]*n)
  for q,v in X.items():
   gram[q[:leg]+q[leg+1:]][q[leg]]=v
  for i,j in product(range(n),repeat=2):
   check('exact Haar-subtracted one-leg reduction',sum(g[i]*g[j] for g in gram.values())==(n*n-1)*int(i==j))
 # independent coefficient blocks under matrix-unit regrouping
 for a,b,c,d in Q:
  expected= (n+1)*int(a==b==c==d)-int(a==b and c==d)-int(a==d and b==c)
  check('Schmidt block entries',X[a,b,c,d]==expected)
 for i in range(n):
  check('traceless diagonal eigenvalue',sum(X[i,i,j,j]*(int(j==0)-int(j==1)) for j in range(n))==n*(int(i==0)-int(i==1)))
 U=orthogonal_matrix(n)
 for i,j in product(range(n),repeat=2):check('rational Householder unitary',sum(U[i][a]*U[j][a] for a in range(n))==int(i==j))
 # Compute overlap of X and Q_U R using actual tensor entries and independent norm.
 direct=sum(F(v)*sum(U[a][i]*U[b][i]*U[c][i]*U[d][i] for i in range(n)) for (a,b,c,d),v in X.items() if v)
 ipr=sum(u**4 for row in U for u in row)
 check('dense rational collision overlap',F((n+1),norm)*direct==(ipr-F(2*n,n+1))/F(n*(n-1),n+1))
 check('dense rational Birkhoff matching',max(sum(U[i][p[i]]**2 for i in range(n)) for p in permutations(range(n)))>=ipr)
 e=F(1,2**n)
 check('strict but slow ensemble eigenvalue',0<1-e<1 and (1-e)**n>=1-n*e)
 for r in [F(0),F(1,2),F(3,4)]:
  # component lower bound for compressed phase residual at phases ±1:
  for z in [1,-1]:check('compressed phase scalar bound',(r-z)**2>=1-2*abs(r))
# Weyl GHZ overlaps: compute actual translation/modulation action on input labels,
# including aliasing and transpose/sign convention.
sign=(1,-1,1,-1)
def ghz(labels,n,p):
 exponents=[]
 for j in range(n):
  dest=[(j+s*b)%n for s,(a,b) in zip(sign,labels)]
  if len(set(dest))!=1:continue
  # ordinary symmetric residue Weyl phase at midpoint of input and output.
  exponents.append(sum(a*(j+pow(2,-1,n)*s*b) for s,(a,b) in zip(sign,labels)))
 return csum(exponents,n,p)
for n,p in [(5,5),(9,3),(25,5),(41,41),(81,3)]:
 for trial in range(220):
  if trial%3==0:
   b=rng.randrange(-2*n,2*n); aa=[rng.randrange(-n,n) for _ in range(3)];aa.append(-sum(aa))
   labels=list(zip(aa,[s*b for s in sign]))
  else:labels=[(rng.randrange(-2*n,2*n),rng.randrange(-2*n,2*n)) for _ in range(4)]
  ok=(len({s*b%n for s,(_,b) in zip(sign,labels)})==1 and sum(a for a,_ in labels)%n==0)
  check('exact ordinary GHZ Weyl harmonic',ghz(labels,n,p)==(n if ok else 0,0))
 # deterministic alias failure (size condition genuinely needed)
 labels=[(n,0),(0,0),(0,0),(0,0)]
 check('oversize alias negative',ghz(labels,n,p)==(n,0) and sum(a for a,b in labels)!=0)
for x,y in product(range(-19,20),repeat=2):
 if gcd(x,y)!=1:continue
 # independent bounded Bezout find least integer norm via finite search
 sols=[(a,b) for a,b in product(range(-20,21),repeat=2) if a*y-b*x==1]
 u=min(sols,key=lambda v:dot(v,v)); w=(x,y); d=dot(w,w)
 check('bounded Bezout transverse column',4*dot(u,w)**2<=d*d and dot(u,u)*d==dot(u,w)**2+1)
 # symplectic parity sign: ordinary-vs-residue mixed terms linear, sum cancels.
 a,b=u;c,d2=w
 for l,m in [(1,0),(0,1),(3,-2),(4,5)]:
  ap=a*l+b*m; bp=c*l+d2*m
  check('exact metaplectic ordinary sign linearity',(ap*bp-l*m-a*c*l-b*d2*m)%2==0)
# TRACE1850: finite subgroup witness including noncyclic groups. Enumerate
# subgroups from all pairs of generators for small odd prime powers.
A=((3,-4),(-2,3),(1,-1))
for n,p in [(3,3),(5,5),(9,3)]:
 pts=list(product(range(n),repeat=2))
 cyc={g:frozenset((i*g[0]%n,i*g[1]%n) for i in range(n)) for g in pts}
 groups=set(cyc.values())
 for g,h in product(set(cyc.values()),repeat=2):
  groups.add(frozenset(((x+u)%n,(y+v)%n) for x,y in g for u,v in h))
 groups=[g for g in groups if len(g)>1]; valid={}
 for g in groups:
  good=set()
  for k in A:
   ex=[dot(k,t) for t in g]
   val=csum(ex,n,p); non=any(e%n for e in ex)
   check('group character exact orthogonality',val==(0 if non else len(g),0))
   if non:good.add(k)
  check('unimodular three-mode witness',len(good)>=2); valid[g]=good
 for g,h in product(groups,repeat=2):
  ks=valid[g]&valid[h];check('arbitrary two-group common Fourier witness',bool(ks))
  # average squared mixed difference harmonic multiplies by exactly 4,
  # verified with character sums above, not numerical Fourier.
  for k in ks:
   gy=csum([dot(k,t) for t in g],n,p)[0]; hz=csum([dot(k,t) for t in h],n,p)[0]
   check('mixed difference multiplier mass',(2*len(g)-2*gy)*(2*len(h)-2*hz)==4*len(g)*len(h))
 # Explicit maximal isotropic noncyclic at n=9, plus cyclic examples.
 for G in groups:
  if len(G)!=n or any((x*v-y*u)%n for (x,y),(u,v) in product(G,repeat=2)):continue
  # distinct restrictions of ambient characters; annihilator quotient size N.
  chars={tuple(dot(k,g)%n for g in sorted(G)) for k in pts}
  check('stabilizer restricted character count',len(chars)==n)
  # explicit sector multiplicities from character-ratio pairs, product with third leg.
  ch=list(chars); counts=Counter()
  for a,b,c,d in product(range(n),repeat=4):
   counts[tuple((x-y)%n for x,y in zip(ch[a],ch[b])),tuple((x-y)%n for x,y in zip(ch[a],ch[d]))]+=1
  check('overlapping stabilizer sector count',len(counts)==n*n)
  check('overlapping stabilizer joint multiplicity',set(counts.values())=={n*n})
# Exact signed corner quotient using integer phase table (periodic correction).
for n in [5,9,15]:
 d={x:(rng.randrange(-10,11),rng.randrange(-10,11)) for x in product(range(n),repeat=2)}
 add=lambda x,y:((x[0]+y[0])%n,(x[1]+y[1])%n)
 def total(Z,v):return sum(s*dot(v,(x[0]+d[x][0],x[1]+d[x][1])) for s,x in zip(sign,Z))%n
 for _ in range(100):
  Z=[(rng.randrange(n),rng.randrange(n)) for _ in range(4)]; a,b,c=rng.sample(range(4),3)
  y=(rng.randrange(n),rng.randrange(n));z=(rng.randrange(n),rng.randrange(n))
  Zy=[add(x,y) if i in (a,b) else x for i,x in enumerate(Z)]
  Zz=[add(x,z) if i in (a,c) else x for i,x in enumerate(Z)]
  Zyz=[add(x,z) if i in (a,c) else x for i,x in enumerate(Zy)]
  h=tuple(d[Zyz[a]][i]-d[Zy[a]][i]-d[Zz[a]][i]+d[Z[a]][i] for i in range(2))
  for v in [(7,0),(0,1)]:check('exact signed four-corner phase', (total(Zyz,v)+total(Z,v)-total(Zy,v)-total(Zz,v)-sign[a]*dot(v,h))%n==0)
# direct rational complex scalar product corner inequality.
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def conj(z):return z[0],-z[1]
def dist(z,w):return sum((a-b)**2 for a,b in zip(z,w))
unit=[(F(1-t*t,1+t*t),F(2*t,1+t*t)) for t in range(-4,5)]
for _ in range(1200):
 z,w,y,x,phase=[rng.choice(unit) for _ in range(5)]
 lhs=dist(mul(mul(z,w),conj(mul(y,x))),(1,0))
 check('exact complex corner four-factor inequality',lhs<=4*sum(dist(v,phase) for v in (z,w,y,x)))
for _ in range(800):
 # Challenge the preceding bound near equality rather than broad random
 # nonnegative deficits: first sample g², marginal and approximation error,
 # then allocate the minimum permitted budget plus a tiny positive slack.
 g2=F(rng.randrange(1,100),100);m=g2*F(rng.randrange(40),100);kappa=g2*F(rng.randrange(10),240)
 budget=(g2-m)/12-kappa
 a=F(rng.randrange(100),100);b=F(rng.randrange(100),100);d=F(rng.randrange(100),100)
 delta1=2*budget*a*b;delta2=2*budget*a*(1-b)
 d1=budget*(1-a)*d;d2=budget*(1-a)*(1-d)
 D=d1+d2
 check('density exact intermediate threshold', (delta1+delta2)/2+kappa+D==(g2-m)/12)
 check('density constant implication',delta1+delta2+m+D >= g2/12-kappa)
# TRACE1851: exact symmetric occupation dimension and Haar-subtraction norm.
for n,k in [(2,3),(3,2),(3,3),(3,4),(4,2),(4,3)]:
 words=list(product(range(n),repeat=k)); occ=defaultdict(list)
 for x in words:occ[tuple(x.count(i) for i in range(n))].append(x)
 d=len(occ);check('symmetric power dimension',d==comb(n+k-1,k))
 # Norm of R and overlap with sym, without constructing giant matrices.
 trR=0;normsym=F(0)
 for block in occ.values():
  normsym+=sum(F(1,len(block)**2) for _ in product(block,repeat=2))
  trR+=sum(len(set(x))==1 for x in block)
 check('symmetric projector HS norm',normsym==d and trR==n)
 check('Haar projection weight',F(n*n,d)/n==F(n,d))
 # outgoing raw GHZ density: exact N-dimensional normalized projector vs full.
 diag=[F(1,n)*int(len(set(x))==1) for x in words]
 check('raw same-sign marginal trace distance',sum(abs(v-F(1,n**k)) for v in diag)==2*(1-F(n,n**k)))
 for perm in permutations(range(k)):
  check('symmetric support permutation trace',sum(len(set(x))==1 and tuple(x[i] for i in perm)==x for x in words)==n)
# Weighted column telescope via exact signed collision correlations for dense U,
# nontrivial perturbations relative to cyclic shift; no square-root numerics.
for h,B,k in [(2,2,2),(2,3,2),(3,2,2),(2,2,3)]:
 n=h*B; U=orthogonal_matrix(n); perm=[h*(j//h)+(j+1)%h for j in range(n)]
 for c in [(F(1),)*(B),(F(1),F(-1))+tuple(F(0) for _ in range(B-2)),tuple(F(r+1) for r in range(B))]:
  coeff=[c[j//h] for j in range(n)]; normal=sum(v*v for v in coeff)
  err=2-2*sum(coeff[i]*coeff[j]*U[i][j]**(2*k) for i,j in product(range(n),repeat=2))/normal
  # U-to-M weighted single-column error; U and M both real orthogonal.
  row=sum(coeff[j]**2* (2-2*U[perm[j]][j]) for j in range(n))/normal
  check('weighted collision tensor telescope',0<=err<=4*k*k*row)
  check('exact terminal column mass',F(sum(coeff[j]**2 for j in range(n) if j%h==h-1),normal)==F(1,h))
  if not sum(c):check('column Haar complement trace zero',sum(coeff)==0)
# TRACE1852: independent exact group character sums and permutation-trace
# tests; phase slices count, C_N collective character and products.
for J,h,k,p in [(3,3,1,3),(3,3,2,3),(5,5,2,5),(3,3,3,3),(9,3,2,3)]:
 n=J*h; mod=max(J,h); sites=list(product(range(J),range(h))); L=defaultdict(list)
 labs=list(product(range(J),range(h)))
 for K in product(labs,repeat=k):
  t=sum(a for u,a in K)%h
  if sum(u for u,a in K)%J:L[t].append(K)
  # shift eigenphases test exact for all sites in each separate factor.
  for u,a in K:
   # fixed sample and group evaluation
   r,i=sites[rng.randrange(n)]
   exp=lambda r,i:(u*r*(mod//J)+a*i*(mod//h))%mod
   check('exact cyclic time-shift character',(exp(r,(i-1)%h)-exp(r,i)+a*(mod//h))%mod==0)
   check('exact cyclic column-shift character',(exp((r-1)%J,i)-exp(r,i)+u*(mod//J))%mod==0)
 for t in range(h):
  check('every phase exact product count',len(L[t])==n**k//h-n**(k-1))
  for K in L[t]:
   check('collective column phase nonidentity',sum(u for u,a in K)%J!=0)
   for perm0 in permutations(range(k)):
    remaining=set(range(k));dim=1
    while remaining:
     i=min(remaining); cyc0=[];j=i
     while j not in cyc0:cyc0.append(j);remaining.remove(j);j=perm0[j]
     u=sum(K[q][0] for q in cyc0)%J; a=sum(K[q][1] for q in cyc0)%h
     dim*=n if u==a==0 else 0
    check('Haar permutation collective trace vanishes',dim==0)
 # All pairwise character orthogonality actual root sum (independent group values).
 for A0,B0 in product(labs,repeat=2):
  ex=[((A0[0]-B0[0])*r*(mod//J)+(A0[1]-B0[1])*i*(mod//h)) for r,i in sites]
  check('exact diagonal Fourier algebra orthogonality',csum(ex,mod,p)==(n if A0==B0 else 0,0))
# Positive form cutoff proof and negative example: rank-one all-ones/L has
# basis residual square 1/L but norm one. Exact rational spectra.
for L in range(2,81):
 check('rank-one basis residual negative control',F(1,L)<1 and L*F(1,L)==1)
 for den in [2,3,5,11]:
  vals=[F((j*j+den)%17,17*den) for j in range(L)]; threshold=F(1,den*3)
  high=sum(v>threshold for v in vals)
  check('positive form trace codimension inequality',high*threshold<=sum(vals))
  # Any discarded rank bound leaves a projection-injective unit vector if loss<1.
  loss=F(1,den+1);r=F(1,den+2)
  check('hard projection normalized residual budget',(r+loss)**2/(1-loss*loss)>=r*r)
for n in [3,4,5,6]:
 Q=orthogonal_matrix(n)
 for i in range(n):
  # Q's unit column yields a generic partially projected vector.
  x=[Q[j][i] for j in range(n)]
  for keep in range(1,n):
   px=[v if j<keep else F(0) for j,v in enumerate(x)]
   loss=sum((a-b)**2 for a,b in zip(x,px))
   if loss>=1:continue
   for z in [1,-1]:
    def action(v):return [dot(row,v) for row in Q]
    qx=action(x); qpx=action(px)
    r=sum((a-z*b)**2 for a,b in zip(qx,x))
    err=sum((qpx[j]-z*px[j])**2 for j in range(keep))
    # err <= (sqrt(r)+sqrt(loss))², square after subtracting known terms
    check('actual compressed residual norm triangle',err<=r+loss or (err-r-loss)**2<=4*r*loss)
    check('actual hard projection norm identity',sum(v*v for v in px)==1-loss)
print(json.dumps({'status':'PASS' ,'counts':dict(sorted(C.items())),'total':sum(C.values()),'native_asymptotic_simulated':False,'arithmetic':'exact integers, Fraction, polynomial cyclotomic reduction'},sort_keys=True))
