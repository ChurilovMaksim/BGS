if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product,combinations
from math import comb
import sympy as sp
# Exact rational non-symmetric unitaries via nonoverlapping Givens rotations.
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def trans(a):return list(map(list,zip(*a)))
def unit(n):
    s=[[F((-1)**((i&j).bit_count()),int(n**.5)) for j in range(n)] for i in range(n)]
    for j,c,t in [(0,F(3,5),F(4,5)),(3,F(5,13),F(12,13))]:
        for row in s:
            x,y=row[j:j+2];row[j],row[j+1]=c*x+t*y,-t*x+c*y
    assert mm(s,trans(s))==[[int(i==j) for j in range(n)] for i in range(n)]
    return s
count=0
for n in (16,64):
  s=unit(n)
  for s in (s,trans(s)):
    p=[[x*x for x in row] for row in s];k=mm(p,p);p3=mm(k,p);delta=max(map(max,p))
    c=2*delta/(1-delta)**2+delta*(1+delta)/(1-delta)**3
    d=4/(1-delta)+2*delta/(1-delta)**2
    for i,j in [(0,0),(0,1),(2,5),(7,7)]:
      mean=F(0);squares=[F(0)]*6
      raw={F(1):F(0),F(-1):F(0)}
      for e in range(n):
        if e in (i,j):continue
        a=s[e][e];den=1-a*a
        A=B=C=D=FF=coh=quad=cube=F(0)
        for l in range(n):
          if l==e:continue
          x,y=p[i][l],p[l][j]
          al=s[i][e]*s[e][l]*s[i][l];be=s[l][e]*s[e][j]*s[l][j]
          b,dd=p[i][e]*p[e][l],p[l][e]*p[e][j]
          A+=y*al+x*be;B+=x*dd+y*b+2*al*be;C+=al*be;D+=al*dd+be*b;FF+=b*dd
          coh+=al*be;quad+=x*dd+y*b;cube+=a*(al*dd+be*b)
        r=p[i][e]*p[e][j]
        avg=-r+(quad+2*coh)/den+2*cube/den**2+(1+a*a)*FF/den**3
        mean+=avg
        for ix,v in enumerate((r,A,B,C,D,FF)):squares[ix]+=v*v
        for w in raw:
          q=w/(1-a*w)
          direct=sum((s[i][l]+q*s[i][e]*s[e][l])**2*(s[l][j]+q*s[l][e]*s[e][j])**2 for l in range(n) if l!=e)-k[i][j]
          assert direct==-r+2*q*A+q*q*B+2*q*q*C+2*q**3*D+q**4*FF
          raw[w]+=direct**2
          if delta<=F(1,16):
            # squared bound with radical removed by a safe exact equivalent.
            slack=abs(direct)-18*delta**2
            assert slack<=0 or slack**2<=(12*delta)**2*k[i][j]
          count+=1
      K=k[i][j];P3=p3[i][j]
      bounds=[delta**2*K,10*delta**2*K,delta**2*(6*P3+12*K),delta**2*K,4*delta**3*P3,delta**4*K]
      assert all(x<=y for x,y in zip(squares,bounds))
      assert mean<=-(1-c)*K+2*delta*p[i][j]+d*P3
      assert all(v<=2600*delta**2*(K+P3) for v in raw.values())
    for i in (0,2,7):
      R=sum(x*x for x in p[i]);Ai=sum(x*y for x,y in zip(p[i],k[i]));mean=F(0);squares=[F(0)]*6
      raw={F(1):F(0),F(-1):F(0)}
      for e in range(n):
        if e==i:continue
        a=s[e][e];den=1-a*a;A=B=C=D=FF=F(0)
        for j in range(n):
          if j==e:continue
          x=p[i][j];al=s[i][e]*s[e][j]*s[i][j];b=p[i][e]*p[e][j]
          A+=2*x*al;B+=4*x*b;C+=al*al;D+=2*al*b;FF+=b*b
        r=p[i][e]**2
        mean+=-r+B/den+2*a*D/den**2+(1+a*a)*FF/den**3
        for ix,v in enumerate((r,A,B,C,D,FF)):squares[ix]+=v*v
        for w in raw:
          q=w/(1-a*w)
          direct=sum((s[i][j]+q*s[i][e]*s[e][j])**4 for j in range(n) if j!=e)-R
          assert direct==-r+2*q*A+q*q*B+2*q*q*C+2*q**3*D+q**4*FF
          raw[w]+=direct**2
          if delta<=F(1,16):
            slack=abs(direct)-34*delta**2
            assert slack<=0 or slack**2<=(8*delta)**2*R
          count+=1
      assert all(x<=y for x,y in zip(squares,[delta**2*R,10*delta**2*R,16*delta**2*Ai,delta**2*Ai,4*delta**3*Ai,delta**4*R]))
      assert mean<=-(1-c)*R+d*Ai+p[i][i]**2
      assert all(v<=3500*delta**2*(R+Ai) for v in raw.values())
print("exact rational complete pair/row updates, diagonal and transpose",count)
# Actual nonnormal stochastic compression, all proper retained subsets
count=0
for n in (3,4,5,6):
  J=sp.ones(n)/n
  C=sp.zeros(n)
  for i in range(n):C[i,(i+1)%n]=1
  R=sp.eye(n);R[0,0]=R[1,1]=0;R[0,1]=R[1,0]=1
  P=J/2+C/3+R/6
  assert P*P.T!=P.T*P
  G=(sp.eye(n)-P+J).inv()-J
  for u in range(1,n+1):
    for A in combinations(range(n),u):
      E=[i for i in range(n) if i not in A];pc=P.extract(A,A)
      if E:pc+=P.extract(A,E)*(sp.eye(len(E))-P.extract(E,E)).inv()*P.extract(E,A)
      j=sp.ones(u)/u;q=sp.eye(u)-j
      assert q*G.extract(A,A)*q==(sp.eye(u)-pc+j).inv()-j
      count+=1
print("exact centered stochastic complements",count)
# Exact stopped toy martingale, state-dependent predictable masks. Enumerate
# full branching paths and check conditional weighted variance, deactivation,
# slack and integrating factors; no assertion about physical trajectories.
count=0
for a in (F(1),F(4,3)):
 for threshold in (F(0),F(1),F(2),F(3)):
  b,m=12,5;F0=F(3,2);beta=F0/a
  for signs in product((-1,1),repeat=b-m):
    Y={b:F(1,2)};xi={};eps={};active=True
    for v,sgn in zip(range(b,m,-1),signs):
      # amplitude depends on past; whole crossing retained.
      mag=(1+abs(Y[v]))/(v*10) if active else F(0)
      xi[v]=sgn*mag;eps[v]=F(1,100*v) if active else F(0)
      Y[v-1]=(1-a/v)*Y[v]+F0/v+xi[v]-eps[v]
      if active and Y[v-1]>threshold:active=False
    for u in range(m,b+1):
      def weight(v):
        out=F(1)
        for t in range(u+1,v):out*=1-a/t
        return out
      r=weight(b+1);s=sum(weight(v)*xi[v] for v in range(u+1,b+1));loss=sum(weight(v)*eps[v] for v in range(u+1,b+1))
      assert Y[u]==beta+r*(Y[b]-beta)+s-loss
      assert loss>=0 and all(0<weight(v)<=1 for v in range(u+1,b+1))
      count+=1
print("exact stopped adaptive scalar path/depth evaluations",count)
# Independent Gaussian-rational Cayley block check and differentiated
# feedback graph, including arbitrary rectangular rank regimes.
I=sp.I
cnt=0
for u,q in ((1,1),(1,3),(2,1),(2,3),(3,2),(3,3)):
  n=u+q
  A=sp.Matrix(u,u,lambda i,j:sp.Rational(i+j+1,7)+I*sp.Rational(i-j,9))
  X=sp.Matrix(q,u,lambda i,j:sp.Rational(i+2*j+1,11)+I*sp.Rational(i-j+2,13))
  # add full-rank rectangular minor to ensure rectangular atom counted
  for i in range(min(q,u)):X[i,i]+=sp.Rational(1,3)
  B=X*(A+I*sp.eye(u))
  D=sp.Matrix(q,q,lambda i,j:sp.Rational(i+j+2,5)+I*sp.Rational(i-j,8))
  C=A.row_join(B.H).col_join(B.row_join(D))
  U=(C-I*sp.eye(n))*(C+I*sp.eye(n)).inv()
  U=U.applyfunc(sp.simplify)
  def simp(M):return M.applyfunc(sp.simplify)
  assert simp(U*U.H)==sp.eye(n)
  ids=range(u);es=range(u,n);R=U.extract(es,es);V=U.extract(es,ids);L=U.extract(ids,es)
  inv=(sp.eye(q)-R).inv();graph=simp(inv*V)
  assert graph==X
  S=simp(U.extract(ids,ids)+L*graph)
  assert simp(S-(A-I*sp.eye(u))*(A+I*sp.eye(u)).inv())==sp.zeros(u)
  # derivative d[z(I-zR)^-1 V]/dz at z=1
  deriv=simp(graph+inv*R*graph)
  Fprime=simp(S+L*deriv)
  assert simp(S.H*Fprime-sp.eye(u)-X.H*X)==sp.zeros(u)
  assert (X.H*X).rank()==min(q,u)
  G=sp.eye(q)+X*X.H
  assert sp.simplify((sp.eye(n)+I*C).det()-(sp.eye(u)+I*A).det()*(G+I*(D-X*A*X.H)).det())==0
  cnt+=1
print("exact Cayley graph derivative, determinant, rectangular rank",cnt)
