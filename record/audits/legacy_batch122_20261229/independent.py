#!/usr/bin/env python3
"""Independent exact arithmetic controls for TRACE1909–1912, not native all-N gap proof."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import gcd,prod
import random,sys
C=Counter(); rng=random.Random(19121909); fl=sys.argv[1] if len(sys.argv)>1 else ''
def ck(b,s):
 if not b:raise ArithmeticError(s)
 C[s]+=1
Z=(Q(0),Q(0));E=(Q(1),Q(0));I=(Q(0),Q(1)); R0=(E,I,(-Q(1),Q(0)),(Q(0),-Q(1)))
def ad(a,b):return(a[0]+b[0],a[1]+b[1])
def su(a,b):return(a[0]-b[0],a[1]-b[1])
def mu(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def co(a):return(a[0],-a[1])
def sc(a,c):return(a[0]*c,a[1]*c)
def sq(a):return a[0]**2+a[1]**2
def sm(v):
 s=Z
 for a in v:s=ad(s,a)
 return s
def pw(a,n):
 o=E
 for _ in range(n):o=mu(o,a)
 return o
def unit(t):return(Q((1-t*t),(1+t*t)),Q(2*t,1+t*t))
# Exact classical support arithmetic, transformed modes, primitive unimodular basis.
S=((3,4),(2,3)); L=((3,-4),(-2,3)); L2=((17,-24),(-12,17)); w=(-4,3);w2=(-24,17);k=(7,-5)
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def om(x,y):return x[0]*y[1]-x[1]*y[0]
for b in (1,2,7):
 src=[(a,j) for a,j in product(range(-1,2),range(-9,10)) if mv(L,(a,j))[0]==-4*b]
 src2=[(a,j) for a,j in product(range(-1,2),range(-9,10)) if mv(L2,(a,j))[0]==-4*b]
 ck(src==[(0,b)] and src2==[],'actual backward position stripe uniqueness')
 ck(om(w2,(b*w[0],b*w[1]))==-4*b,'actual backward position jet symplectic factor')
ck([x for x in product(range(-1,2),range(-9,10)) if mv(L,x)[0]==7]==[(1,-1)],'first mixed stripe unique')
ck([x for x in product(range(-1,2),range(-9,10)) if mv(L2,x)[0]==7]==[(-1,-1)],'second mixed stripe unique')
ck(mv(L,(1,-1))==mv(L2,(-1,-1))==k,'actual common mixed Weyl label')
ck(om(w,k)==-1 and om(w2,k)==1,'actual mixed symplectic signs')
ck(tuple(5*a+3*b for a,b in zip(w,k))==(1,0) and tuple(7*a+4*b for a,b in zip(w,k))==(0,1),'unimodular primitive reconstruction')
# Endpoint quantitative strict cutoff: choose rational conservative constants, then integer cube N=t^3.
for Cc in (Q(1),Q(10),Q(1000),Q(10000)):
 for Cst in (Q(1),Q(1000),Q(10**92)):
  for ccl in (Q(1,7),Q(1,100),Q(1,10**120)):
   # epsilon smaller than needed; lambda is exact square so no floating roots.
   eps=ccl/(1000*Cc); rootlam=ccl*eps/(1000*Cst); lam=rootlam**2
   ck(Cc*eps**3<=ccl/16 and 2*Cst*rootlam/eps<=ccl/64,'critical cutoff fixed margins')
   t=10**200; N=t**3; K=int(eps*t*t); ck(1<=K<N//2 and K>=eps*t*t/2,'critical floor cutoff')
   tail=Cst*Q(N,K)*rootlam/t
   # 2sqrt(2L)<=3rootlam/t; square-root bound conservatively rational.
   rhs=3*rootlam/t+2*tail+Cc*(Q(K**3,N*N)+Q(K**3,N**3)+Q(K,N))
   ck(rhs<ccl*(Q(1,2) if fl!='--bad-cutoff' else Q(1,10**15)),'critical endpoint strict contradiction')
# Actual ideal phase separation, including global unrestricted joint positions.
r=(Q(99,101),Q(20,101)); rr=co(r); u7=pw(rr,7); ck(sq(su(E,u7))>1 and abs(pw(rr,2)[1])>Q(38,100),'native phase margins')
ps=[unit(Q(a,b)) for a,b in product(range(-12,13),range(1,13))]+[(-Q(1),Q(0)),rr,r]
def H(x,y):return (ad(x,mu(r,y)),su(pw(x,2),pw(y,2)),ad(pw(x,7),pw(y,7)))
for i in range(1900):
 x,y,xp,yp=[rng.choice(ps) for _ in range(4)]; h=H(x,y);hp=H(xp,yp); d=max(sq(su(x,xp)),sq(su(y,yp))); vals=[sq(su(a,b)) for a,b in zip(h,hp)]
 ck(d<=1001**2*max(vals),'unrestricted joint position bound')
 a,b=Q(rng.randint(-100,100),13),Q(rng.randint(-100,100),17); v=ad(sc(x,a),sc(mu(r,y),b));v2=su(sc(pw(x,2),a),sc(pw(y,2),b));ck(max(a*a,b*b)<=101**2*max(sq(v),sq(v2)),'projective real covector span')
# Exact antipodal cancellation of H1,H2 alone; H7 essential.
x=E;xp=sc(E,-1);y=sc(rr,-1);yp=rr;h=H(x,y);hp=H(xp,yp);vals=[sq(su(a,b)) for a,b in zip(h,hp)]
ck(vals[0]==vals[1]==0 and vals[2]>0,'two-mode exact degeneracy')
ck(4<=1001**2*max(vals[:2] if fl=='--bad-position' else vals),'seventh mode indispensable')
# Exact normalized alias energy simple finite 1D slice with phases actually arising from W_N(a,b)
for n in (5,7,11,17):
 for k0 in range(-(n//2),n//2+1):
  for b in range(-3,4):
   k=[k0+n*j for j in (-2,-1,0,1,2)]; coeff=[Q(rng.randint(-8,8),13) for _ in k]; phases=[(-1)**((j%2)*(b%2)) for j in (-2,-1,0,1,2)]
   # exact Cauchy with Sobolev weights r=3 on alias tail
   tail=[i for i in range(5) if i!=2]; lhs=sum(coeff[i]*phases[i] for i in tail)**2
   rhs=sum(Q(1,(1+k[i]**2+b*b)**3) for i in tail)*sum(coeff[i]**2*(1+k[i]**2+b*b)**3 for i in tail)
   ck(lhs<=rhs,'normalized alias tail Cauchy')
# Exact all-power leakage comparison on rational finite matrices. Complex rational vectors, 4-phase diagonals.
for n in range(2,12):
 for _ in range(60):
  phase=rng.randrange(4); labels=[rng.randrange(4) for j in range(n)]; vec=[(Q(rng.randrange(-5,6),7),Q(rng.randrange(-5,6),11)) for j in range(n)]
  loss=sum(sq(v) for r,v in zip(labels,vec) if r!=phase)
  for power in range(9):
   defect=sum(sq(su(mu(R0[(r*power)%4],v),mu(R0[((phase+int(fl=='--bad-phase'))*power)%4],v))) for r,v in zip(labels,vec))
   ck(defect<=4*loss,'all-power projective leakage')
# Exact twist ratio algebra for arbitrary matrices: E scalar diagonal (invertible), B arbitrary matrix;
# use 2x2 rational matrices with complex entries, actual matrix multiplication.
def mm(a,b):return tuple(tuple(sm(mu(a[i][k],b[k][j]) for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
def ms(a,b):return tuple(tuple(su(x,y) for x,y in zip(r,s)) for r,s in zip(a,b))
def ma(a,b):return tuple(tuple(ad(x,y) for x,y in zip(r,s)) for r,s in zip(a,b))
def mc(a,c):return tuple(tuple(mu(x,c) for x in r) for r in a)
def tr(a):return sm(a[i][i] for i in range(len(a)))
def eye(n):return tuple(tuple(E if i==j else Z for j in range(n)) for i in range(n))
def mat(n):return tuple(tuple((Q(rng.randrange(-4,5),7),Q(rng.randrange(-4,5),11)) for j in range(n)) for i in range(n))
for n in (2,3,4):
 for _ in range(80):
  X=mat(n);B=mat(n); cs=[(Q(j+1),Q(0)) for j in range(n)];A=tuple(tuple(cs[i] if i==j else Z for j in range(n)) for i in range(n)); inv=tuple(tuple((1/cs[i][0],Q(0)) if i==j else Z for j in range(n)) for i in range(n));theta=rng.choice(R0)
  dx=ms(mm(X,A),mc(mm(A,X),theta));di=ms(mm(X,inv),mc(mm(inv,X),co(theta)))
  ck(di==mc(mm(mm(inv,dx),inv),sc(co(theta),-1)),'twisted inverse identity')
  db=ms(mm(X,B),mc(mm(B,X),theta)); lhs=ms(mm(X,mm(B,inv)),mm(mm(B,inv),X)); rhs=ma(mm(db,inv),mc(mm(B,di),theta))
  ck(lhs==rhs,'twisted ratio cancels phases')
# Exact tensor fold, seam and relative record identities on synthetic rational rotation.
Qm=(((Q(3,5),Q(0)),(Q(-4,5),Q(0))),((Q(4,5),Q(0)),(Q(3,5),Q(0))))
P=[((E,Z),(Z,Z)),((Z,Z),(Z,E))]
def kron(a,b):return tuple(tuple(mu(a[i][j],b[k][l]) for j in range(len(a[0])) for l in range(len(b[0]))) for i in range(len(a)) for k in range(len(b)))
def mp(a,n):
 r=eye(len(a))
 for _ in range(n):r=mm(a,r)
 return r
def A(w):
 r=eye(2)
 for c in w:r=mm(mm(P[c],Qm),r)
 return r
def swaptrace(a):return sm(a[2*j+i][2*i+j] for i,j in product(range(2),repeat=2))
for d in range(1,7):
 ws=list(product(range(2),repeat=d)); As={w:A(w) for w in ws}
 for a in ws:
  K=tuple(tuple(Z for _ in range(4)) for _ in range(4))
  for w in ws:K=ma(K,kron(As[w],As[tuple((x+y)%2 for x,y in zip(w,a))]))
  direct=eye(4); V=kron(Qm,Qm)
  for x in a:Pa=ma(kron(P[0],P[x]),kron(P[1],P[(1+x)%2]));direct=mm(mm(Pa,V),direct)
  ck(K==direct,'relative calendar tensor identity')
  for r1,r2 in [(0,0),(1,2),(3,1)]:
   lhs=sm(tr(mm(mm(mm(mp(Qm,r2),As[w]),mp(Qm,r1)),As[tuple((x+y)%2 for x,y in zip(w,a))])) for w in ws)
   rhs=swaptrace(mm(kron(mp(Qm,r2 if fl!='--bad-seam' else 0),mp(Qm,r1)),K))
   ck(lhs==rhs,'free seam exact swap identity')
# Arbitrary chronological partition crossing, exact tensor contraction and relabelled record assignments.
from math import factorial
def partitions(n):
 if n==0:return [()]
 out=[]
 for p in partitions(n-1):
  out.append(p+( (n-1,), ))
  for i in range(len(p)):out.append(p[:i]+(p[i]+(n-1,),)+p[i+1:])
 return out
def mob(p):return prod((-1)**(len(c)-1)*factorial(len(c)-1) for c in p)
for k in (3,4,5):
 ps0=partitions(k)
 for row in product(range(3),repeat=k):
  direct=int(len(set(row))==k); z=sum(mob(p) for p in ps0 if all(len({row[i] for i in c})==1 for c in p))
  ck(z==direct,'exact all-distinct partition Mobius')
for k in (3,4):
 for d in (1,2,3):
  words=list(product(range(2),repeat=d)); As={w:A(w) for w in words}
  for p in partitions(k):
   rel=[tuple(rng.randrange(2) for _ in range(d)) for i in range(k)]
   classof={j:i for i,c in enumerate(p) for j in c}
   shifted=lambda w,j:tuple((x+y)%2 for x,y in zip(w,rel[j]))
   lhs=Z
   for cw in product(words,repeat=len(p)):
    O=eye(2)
    for j in range(k):O=mm(As[shifted(cw[classof[j]],j)],O)
    lhs=ad(lhs,tr(O))
   rhs=Z
   for col in product(range(2),repeat=k):
    row=col[1:]+col[:1]
    factors=[sm(prod_c for prod_c in [__import__('functools').reduce(mu,(As[shifted(w,j)][row[j]][col[j]] for j in c),E) for w in words]) for c in p]
    rhs=ad(rhs,__import__('functools').reduce(mu,factors,E))
   ck(lhs==rhs,'arbitrary chronological relabelled tensor partition')
# Finite winding-intensity decoder with rational Gaussian amplitudes and known rational moduli.
for _ in range(250):
 # single finite X=Z4^2, arbitrary affine sum map to Z4, amplitude absolute exact rational.
 X=list(product(range(4),repeat=2)); a={}; p={};
 for x in X:
  mag=Q(rng.randrange(1,9),11); rot=rng.choice(R0);a[x]=sc(rot,mag);p[x]=mag*mag
 tot=sum(p.values()); p={x:v/tot for x,v in p.items()}; c,d=(rng.randrange(1,4),rng.randrange(1,4)); Amap=lambda x:(c*x[0]+d*x[1])%4
 q={j:sum(p[x] for x in X if Amap(x)==j) for j in range(4)}
 Rv={j:sq(sm(a[x] for x in X if Amap(x)==j))/tot for j in range(4)}; mass=sum(Rv.values());
 eps=sum(Q(1,tot)*abs(a[x][0]+a[x][1])*abs(a[y][0]+a[y][1]) for x in X for y in X if x!=y and Amap(x)==Amap(y))
 ck(sum(abs(Rv[j]-q[j]) for j in q)<=eps,'entire winding intensity coherence bound')
 decoder={j:max([x for x in X if Amap(x)==j],key=lambda x:p[x]) for j in q if q[j]>0};err=sum(q[j]-p[x] for j,x in decoder.items())
 ck(2*err<=eps,'exact decoder error half coherence')
 if mass:
  R={j:v/mass for j,v in Rv.items()};tilde={x:Q(0) for x in X}
  for j,x in decoder.items():tilde[x]=R[j]
  ck(sum(abs(p[x]-tilde[x]) for x in X)<=3*eps,'decoded intensity TV bound')
  # exact shift covariance in fixed Fourier gauge
  for h in range(4):
   F=lambda z:sm(mu(a[x],co(R0[(z*Amap(x))%4])) for x in X)
   lhs=sc(sm(mu(F((z+h)%4),co(F(z))) for z in range(4)),Q(1,4)/tot)
   rhs=sm(sc(R0[(h*j)%4] if fl=='--bad-covariance' else co(R0[(h*j)%4]),Rv[j]) for j in Rv)
   ck(lhs==rhs,'exact common-dual shifted covariance')
# Fixed nonzero character orbit period on actual G_m: exact integer lattice test for moderate m.
LT=((3,-2),(-4,3)); Id=((1,0),(0,1));
def im(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def idiff(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
powers=[Id]
for m in range(1,21):powers.append(im(LT,powers[-1]))
for m in range(2,21):
 B=idiff(powers[m],Id); det=B[0][0]*B[1][1]-B[0][1]*B[1][0]; adj=((B[1][1],-B[0][1]),(-B[1][0],B[0][0]))
 for k in ((1,0),(0,1),(7,0)):
  if m==2:continue
  ds=[d for d in range(1,m+1) if m%d==0 and all(x%det==0 for x in mv(adj,mv(idiff(powers[d],Id),k)))]
  ck(ds[-1]==m and m%ds[0]==0,'actual character periodicity divisibility')
  if m>=7:ck(ds[0]==m,'actual fixed character full period moderate m')
print(dict(sorted(C.items())),'total',sum(C.values()))
