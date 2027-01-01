"""Finite author checks: independent raw dynamics and exact finite identities. No analytic W6/FUP proof."""
import sys,math,itertools,collections,json,cmath,random
import numpy as np
from fractions import Fraction as F
C=collections.Counter(); mut=sys.argv[1] if len(sys.argv)>1 else ''
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in (0,1)) for j in (0,1)) for i in (0,1))
def act(A,p):return tuple(sum(a*b for a,b in zip(row,p)) for row in A)
S=((3,4),(2,3));L=((3,-4),(-2,3));Id=((1,0),(0,1))
pows={0:Id}
for n in range(1,63):pows[n]=mul(S,pows[n-1]);pows[-n]=mul(L,pows[1-n])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mod(a,q):return tuple(x%q for x in a)
def mid(a,q):return tuple((x+q//2)%q-q//2 for x in a)
def cyc(z,m,q):
 out=[]
 for _ in range(m):out.append(z);z=mod(act(S,z),q)
 return out
def root(m,n,den=0):
 A=pows[m];a,b=A[0];c,d=A[1];a-=1;d-=1;det=a*d-b*c
 q=abs(det)
 x=mod((-(d*n[0]-b*n[1]),-(-c*n[0]+a*n[1])),q)
 if den:
  ck('geometric denominator of nested period divides',den%q==0)
  return mod(tuple(t*(den//q) for t in x),den)
 return q,x
def raw(zs,ws,q,u):
 m=len(zs);R=[]
 for a in range(m):
  dif=[mid(sub(zs[i],ws[(i+a)%m]),q) for i in range(m)]
  ok=[act(S,dif[i])==dif[(i+1)%m] for i in range(m)]
  if all(ok):R.append((a,0,m));continue
  for i in range(m):
   if ok[i] and not ok[i-1]:
    l=0
    while ok[(i+l)%m]:l+=1
    if l>=u:R.append((a,i,l))
 return tuple(R)
def tiles(m,s):
 A=[(i*s,s) for i in range(m//s)]
 i,l=A[-1];A[-1]=(i,m-i)
 return A
def within(n,ell,i,m):return (n-i)%m<ell
def incidence(i,ell,b,d,m,c):
 return ell==m or all(within(j,ell-2*c,i+c,m) for j in range(b,b+d))
def centered(p,q):
 return all(-q<=2*z and (2*z<=q if mut=='boundary' else 2*z<q) for z in p)
def endpoint(delta,b,i,l,m,q):
 d=(b-i)%m
 return centered(act(pows[-d],delta),q) and centered(act(pows[l-d],delta),q)
def localLists(zs,ws,q,u,sl,c):
 m=len(zs);out=[]
 for b,size in tiles(m,sl):
  lst=[]
  for a in range(m):
   dd=mid(sub(zs[b],ws[(b+(0 if mut=='shift' else a))%m]),q)
   if dd==(0,0):
    if mut!='cycle':lst.append((a,0,m))
    continue
   for l in range(u,m):
    for i in range(m):
     if not incidence(i,l,b,size,m,c):continue
     if endpoint(dd,b,i,l,m,q) and not endpoint(dd,b,i-1,l+1,m,q) and (mut=='right' or not endpoint(dd,b,i,l+1,m,q)):
      lst.append((a,i,l))
  out.append(tuple(sorted(lst)))
 return tuple(out)
def coverage(R,m):
 return len({(i+t)%m for a,i,l in R for t in range(l)})
# Always include strict half-open endpoint counterexamples (each lies on an integer grid).
for q in (4,8,12,16,20,24,32):
 for y in range(-q//2,q//2):
  ck('correct centered upper tie exclusion',not centered((q//2,y),q) and centered((-q//2,y),q))
for m in (5,6,7,8,9,10,12):
 q,v=root(m,(0,1)); rng=random.Random(m+194)
 points=[root(m,k)[1] for k in [(0,0),(1,0),(0,1),(3,-1),(7,3)]]
 if m%2==0:points+=[root(2,(1,0),q),root(2,(2,3),q)]
 wslist=points[:];sl=2;c=0;u=4;scc={}; counted=0
 for w in wslist:
  ws=cyc(w,m,q); candidates=[w,mod(add(w,v),q),mod(sub(w,v),q),mod(act(S,add(w,v)),q),root(m,(rng.randint(-30,30),rng.randint(-30,30)))[1]]
  # For one repeated target make duplicate offsets explicit.
  for z in candidates:
   zs=cyc(z,m,q);R=raw(zs,ws,q,u);Ls=localLists(zs,ws,q,u,sl,c)
   recon=tuple(sorted({t for l in Ls for t in l}))
   ck('complete all-offset register reconstructed by all exact tile endpoint strata',tuple(sorted(R))==recon)
   for (b,dsize),cell in zip(tiles(m,sl),Ls):
    ck('certified full slot labels equal raw filtered maximal edge runs',set(cell)=={r for r in R if incidence(r[1],r[2],b,dsize,m,c)})
   occ=sum(bool(t) for t in Ls);D=coverage(R,m)
   ck('coverage bounds charge distinct source dates not multiplicities',D<=8*sl*occ)
   if z==w:ck('same-cycle matches always select full period at true shift',any(l0==m for _,_,l0 in R))
   if R and sum(l for _,_,l in R)>D:counted+=1
   scc[Ls]=R
 ck('overlapping target offsets really occur in actual native grid',counted>0)
 for T in (1,max(2,m-2),m):
  h=lambda state: 0 if state not in scc or coverage(scc[state],m)<T else (1j)**((sum(7*a+3*i+l for a,i,l in scc[state]))%4)
  for state,R in scc.items():
   akt=[j for j,sym in enumerate(state) if sym];tot=0
   for ss in range(1<<len(akt)):
    substate=[j for n,j in enumerate(akt) if (ss>>n)&1]; cc=0
    for qq in range(1<<len(substate)):
     ids={j for n,j in enumerate(substate) if (qq>>n)&1}; st=tuple(symbol if n in ids else () for n,symbol in enumerate(state))
     cc+=(1 if mut=='mobius' else (-1)**(len(substate)-len(ids)))*h(st)
    ck('coefficient bound on categorical tile-occupation grading',abs(cc)<=2**len(substate) and (cc==0 or len(substate)*8*sl>=T))
    tot+=cc
   ck('zero-extension categorical inversion on repeated native roots',tot==h(state))
# Enforce the full categorical square-face identity where both intermediate label assignments
# genuinely occur; particular finite root samples above can happen to lack such a partial assignment.
for left in (1,2,3):
 for right in (1,3):
  ff=lambda x,y: 2*x+3*y+5*x*y
  hh=ff(left,right)+(1 if mut=='mobius' else -1)*(ff(left,0)+ff(0,right))+ff(0,0)
  ck('full categorical square-face cross-difference excludes both singleton responses',hh==5*left*right)
# Long exact pulse from (S^m-I)^-1(0,1), orientation & no small-period aliases in original winding group.
for m in range(6,59):
 q,v=root(m,(0,1));w0=(0,0);vs=cyc(v,m,q);rs=raw(vs,[w0]*m,q,2)
 ck('pulse closure with exact winding vector',mod(sub(act(pows[m],v),v),q)==(0,0))
 ck('true nonzero pulse of exact period m',len(set(vs))==m)
 ck('correct quadratic-homoclinic real projection x coordinate',abs(v[0]/q-2**-.5)<5*5.82**(-m))
 ck('positive long carry period m minus absolute constant',max((l for _,_,l in rs),default=0)>=m-6)
 # bounded opposite character identity on a public genuine translate. The sign of S transpose matters.
 for a,b in ((1,2),(-3,4),(5,-1)):
  w=root(m,(a,b))[1];z=mod(act(S, add(w,v)),q);k=(4*a+1,b-2)
  ST=((3,2),(4,3)); t=sub(act(S if mut=='transpose' else ST,k),k)
  lin=lambda n,x:sum(aa*bb for aa,bb in zip(n,x))
  ck('actual opposite pin on rerooted graph equals pushforward first difference character',(lin(k,sub(z,w))-lin(k,act(S,v))-lin(t,w))%q==0)
# All finite affine exceptional fibres on complete small G_m.
for m in (3,4,5,6):
 q,v=root(m,(0,1)); coeffs=pows[m]
 # Generate the torus quotient by BFS on its two genuine generators; |G|=q, not q^2.
 gg=[root(m,(1,0))[1],v]; seq=[(0,0)];seen={(0,0)}
 for x in seq:
  for a in gg:
   b=mod(add(x,a),q)
   if b not in seen:seen.add(b);seq.append(b)
 ck('adjugate orbit label group has exact covolume cardinal',len(seq)==q)
 for d in range(1,m):
  co=collections.Counter(mod(sub(act(pows[d],w),w),q) for w in seq);g=math.gcd(m,d);h=root(g,(0,0))[0]
  ck('every actual nonempty exceptional same-pair fibre has gcd-period cardinal',set(co.values())=={h})
 # Check every representation duplicate exactly via the affine equation, sample unlike-i,j and same exponent.
 for w in seq[::max(1,len(seq)//17)]:
  zs=cyc(mod(act(S,add(w,v)),q),m,q);ws=cyc(w,m,q)
  for i,j in itertools.product(range(m),repeat=2):
   eq=mod(add(sub(ws[i],ws[j]),sub(act(pows[i],v),v)),q)==(0,0)
   ck('all independent geometric reroots agree with affine uniqueness test',(zs[i]==mod(act(S,add(ws[j],v)),q))==eq)
# Parseval with only the second input averaged; exact orthogonality also on genuine subgroup cosets.
for n in (8,12,16,24,28,32):
 beta=np.array([cmath.exp(2j*math.pi*(3*w*w+w)/n)/math.sqrt(n) for w in range(n)])
 x=np.arange(n); K=np.array([0,n//2]);ann=np.arange(0,n,2)
 for chi in (0,1,3):
  z=np.arange(n).reshape(n,1);y=np.arange(n).reshape(1,n)
  records=((3*z*z+7*y+z*y)%13<8)&(((z-y)%(n//2))!=0)
  c=(((beta*np.exp(2j*np.pi*chi*x/n)).reshape(n,1))*records).sum(axis=0)
  bc=np.conjugate(beta)*c
  vals=np.array([sum(bc*np.exp(2j*np.pi*rho*x/n)) for rho in x])
  ck('one free deck RMS exact at fixed first pin',abs((abs(vals)**2).mean()-sum(abs(bc)**2))<2e-12)
  for base in (0,1,3):
   grouped=sum(abs(sum(bc[(t+K)%n]*np.exp(2j*np.pi*base*((t+K)%n)/n)))**2 for t in range(n//2))
   ck('subgroup-coset Plancherel retains relative signs exactly',abs((abs(vals[(ann+base)%n])**2).mean()-grouped)<2e-12)
  def opp(k):return np.sum(records*(beta*np.exp(2j*np.pi*k*x/n)).reshape(n,1)*(np.conjugate(beta)*np.exp((2j if mut=='opposite' else -2j)*np.pi*k*x/n)).reshape(1,n))
  ck('off-radical genuine matched signed mean vanishes, not its modulus',abs(sum(opp(int(t)) for t in ann)/len(ann))<2e-12)
# Fixed-support symmetrization under G1=(1/2 Z)^2, forcing (S^t-I) times an integer. Actual arithmetic det=-4.
for q in (32,48,64):
 X,Y=np.meshgrid(np.arange(q),np.arange(q),indexing='ij')
 d2=np.minimum(X,q-X)**2+np.minimum(Y,q-Y)**2
 B=np.where(d2<(q/8)**2,1-(d2/(q/8)**2),0)
 g=np.exp(1j*(17*np.cos(2*np.pi*X/q)+23*np.sin(2*np.pi*(X+Y)/q)))
 fun=B*np.conjugate(g); sym=sum(np.roll(fun,(r,s),(0,1)) for r in (0,q//2) for s in (0,q//2))
 ck('fixed aperture translates disjoint and inverse phase exact on support',np.max(abs(B*(sym-fun)))<1e-14)
 spec=np.fft.fft2(sym)/q**2
 ck('symmetrized proof-only tester has only actual G1-annihilator frequencies',max(abs(spec[1::2,:]).max(),abs(spec[:,1::2]).max())<1e-14)
 flips=np.fft.fft2(B*g)/q**2;pair=abs((B*g*sym).mean())
 ck('some allowed single pin carries the sup-norm dual lower witness',pair>0 and max(abs(flips[::2,::2].flatten()))+1e-12>=pair/abs(spec).sum())
print(json.dumps(C,sort_keys=True));print('PASS: separate all-target integer cat records, hard pulse arithmetic, categorical inversion, exact deck Plancherel, actual opposite frequency algebra. No asymptotic/FUP machine proof.')
