from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import gcd,prod,comb
counts=Counter()
def ck(v,k):
 if not v:raise ArithmeticError(k)
 counts[k]+=1
def mm(A,B):
 return tuple(tuple(sum(A[i][l]*B[l][j] for l in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def pw(A,n):
 R=eye(len(A))
 for _ in range(n):R=mm(R,A)
 return R
def add(A,B):return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def sub(A,B):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
# 2089 physical schedules and primitive force arithmetic, finite exact examples (scaled toy constants).
def shift(d,k):return d[k%len(d):]+d[:k%len(d)]
def L(d):return tuple(6*x-y-z for x,y,z in zip(d,shift(d,1),shift(d,-1)))
for L0 in (1,2,3):
 D=5;W=(2*L0+8)*D
 for B in (2,3,4):
  for rem in (0,1,W-1):
   m=(B+10)*W+rem
   for a in product(range(1,2*L0+1),repeat=B):
    d=[0]*m
    for i,k in enumerate(a):
     d[i*W+(k-1)*D]=1
    r=L(tuple(d));nz=[i for i,x in enumerate(r) if x]
    gaps=[(nz[(i+1)%len(nz)]-x)%m for i,x in enumerate(nz)]
    ck(sum(g>3*W for g in gaps)==1 and max(gaps)<=14*W+2,'2089_seam')
    ck(all(shift(r,q)!=r for q in range(1,m) if m%q==0),'2089_primitive')
# Exact conditional halo signed / absolute comparison with a rational rotation.
U=((F(3,5),F(4,5)),(F(-4,5),F(3,5)));P=tuple(tuple(x*x for x in r) for r in U)
for g in range(2,12):
 Pg=pw(P,g);eps=max(abs(2*x-1) for r in Pg for x in r)
 for a,b,p,q in product(range(2),repeat=4):
  SL=sum(Pg[p][u]*U[u][a]*U[u][b] for u in range(2));AL=sum(Pg[p][u]*abs(U[u][a]*U[u][b]) for u in range(2))
  SR=sum(U[a][v]*U[b][v]*Pg[v][q] for v in range(2));AR=sum(abs(U[a][v]*U[b][v])*Pg[v][q] for v in range(2))
  ck(abs(SL*SR)<=AL*AR if a==b else abs(SL*SR)<=AL*AR*(eps/(1-eps))**2,'2089_halo')
# 2090 exhaustive gap budgets, delete support sites without increasing short gaps.
def gaps(S,m):
 if not S:return []
 S=sorted(S);return [S[i+1]-S[i] for i in range(len(S)-1)]+[S[0]+m-S[-1]]
for m in range(2,11):
 for bits in product((0,1),repeat=m):
  S=[i for i,b in enumerate(bits) if b]
  if not S:continue
  gs=gaps(S,m);q=sum(h<=2 for h in gs)
  for eta in (F(1,8),F(1,2),F(7,8)):
   us=[max(1,int(eta*(h-2)/4)) for h in gs if h>=4]
   ck(sum(2*u for u in us)+sum(h-1 for h in gs if h<=3)<=2*len(S)+eta*m/2,'2090_hidden')
   ck(sum(2*(u-1) for u in us)>=eta*m/2-(4+5*eta/2)*len(S),'2090_exponent')
  for a in S:
   ck(sum(h<=2 for h in gaps([x for x in S if x!=a],m))<=q,'2090_short_delete')
# Exact kernel saturation tests and no wrap/primitive force for fixed-background sparse deviation.
for N,m in ((3,3),(3,4),(5,3),(9,3)):
 G=list(product(range(N),repeat=m));mod=lambda d:tuple(x%N for x in d)
 addw=lambda a,b:mod(tuple(x+y for x,y in zip(a,b)))
 Fmap=lambda d:mod(L(d))
 K=[d for d in G if not any(Fmap(d))]
 E=[d for d in G if sum(x!=0 for x in d)<=1]
 T=[G[1],G[-1]];Fset={Fmap(addw(t,e)) for t,e in product(T,E)}
 pre={d for d in G if Fmap(d) in Fset}
 rhs={addw(addw(t,k),e) for t,k,e in product(T,K,E)}
 ck(pre==rhs,'2090_kernel_saturation')
for m in range(30,120):
 D=9;s=m//D-2
 if s<1:continue
 e=[0]*m
 for j in range(s):e[j*D]=j%3+1
 r=L(tuple(20+x for x in e))
 ck(all(x>0 for x in r) and all(shift(r,q)!=r for q in range(1,m) if m%q==0),'2090_dense_force')
# 2091 stencil nonzero and bounded; cyclic support row powers correct.
for m in range(2,48):
 z=(1,)+(0,)*(m-1)
 for s in range(1,m):
  a=L(tuple(x-y for x,y in zip(shift(z,s),z)))
  ck(any(a) and sum(x!=0 for x in a)<=6 and max(map(abs,a))<=16,'2091_stencil')
  for q in range(1,m):
   if m%q:continue
   b=tuple(x-y for x,y in zip(shift(a,q),a))
   ck(any(b) and sum(x!=0 for x in b)<=12 and max(map(abs,b))<=32,'2091_primitive_stencil')
# two-coordinate image cardinality formula, literal 41-adic factor through moderate powers.
A=((0,1),(-1,6));I=eye(2)
def val(a):
 if not a:return 10000
 n=0
 while a%41==0:a//=41;n+=1
 return n
def e(u):
 return 0 if u%5 else 1+val(u)
for p in range(1,90):
 Ap=pw(A,p)
 ck(min(val(x) for row in sub(Ap,I) for x in row)==e(p),'2091_41_v')
 for g in range(1,p+1):
  if p%g:continue
  T=((0,0),(0,0))
  for i in range(p//g):T=add(T,pw(A,g*i))
  ck(mm(sub(pw(A,g),I),T)==sub(Ap,I),'2091_T_identity')
  v=e(p)-e(g)
  ck(min(val(x) for row in T for x in row)==v,'2091_T_v')
  if p<=20:
   K=sum(all((row[0]*a+row[1]*b)%41==0 for row in T) for a,b in product(range(41),repeat=2))
   ck(K==41**(2*min(1,v)),'2091_T_kernel')
# exact 2092 guards using conservative rational upper/lower constants from source
tau=F(1,10**80);a=F(1151,1000);D=F(41,5);rho=F(1,1000)
for n in range(1,33):
 N=41**n;T=5*N//41;s=N*tau
 ck(a*s<F(1,2),'2092_guard')
 if n<=31:ck(s*s*N<F(975,10**13),'2092_guard31')
 else:ck(s*s*N<F(672,10**8),'2092_guard32')
 d=F(1,10**6) if n<=31 else F(1,3000)
 ck((a*s)**3*T/(3*d)<rho,'2092_remainder')
# exact upper bound on W1 with source conservative c,B, log bounds
for c,B,d,lg,cap in [(F(324,10**13),234,F(1,10**6),14,F(39,10**6)),(F(224,10**8),244,F(1,3000),9,F(43,1000))]:
 b=c/9*(1/d+B/(1-d))**2
 # generous upper replacing B²(2-1/(1-d)) by B²
 upper=2*d*(D+2*b)+2*c/9*(1/d+2*B*lg+B*B)
 ck(upper<cap,'2092_Wguard')
# exact sine upper bounds using rational pi bounds and cubed buffer coefficient
pi_lo=F(314159,100000);v=F(15,1000);R=1024;H=F(41**5,5)
ck(F(8,3)*(1-F(6931,10000))/(4*pi_lo**6)<v*v,'2092_vguard')
b=F(553,100000)
ck(((1+4/pi_lo)**3*v/R**2)<b**3,'2092_buffer_guard')
t=F(213,10000)
ck(4*8*R/(pi_lo*(H-4*R))<t*t,'2092_sine_offdiag_guard')
ck((F(1,2)+b)**2+2*b+t<F(290,1000),'2092_sine_final')
ck(F(1,2)-F(34,100000)-2*F(39,10**6)>F(4995,10000),'2092_native31')
ck(F(1,2)-F(34,100000)-2*F(43,1000)>F(413,1000),'2092_native32')
print(dict(sorted(counts.items())),sum(counts.values()))
