if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb
# 977 exact Gramian and temporal-lag identities on rational Householder unitaries.
def I(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def transpose(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in transpose(B)] for row in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def sc(x,A):return [[x*v for v in row] for row in A]
ncheck=0
for n in range(3,7):
 for j in range(n):
  v=list(range(1,n+1));vv=sum(x*x for x in v)
  U=add(I(n),[[-F(2*x*y,vv) for y in v] for x in v])
  assert mm(U,transpose(U))==I(n)
  P=[[F(x==j and y==j) for y in range(n)] for x in range(n)]
  Q=add(I(n),sc(-1,P)); W=mm(Q,U)
  A=[[F((k+1)*(a+1),n*n) for a in range(n)] for k in range(n)]
  C=mm(transpose(A),A); powers=[I(n)]
  for k in range(14):powers.append(mm(W,powers[-1]))
  for R in range(1,11):
   G=sc(0,P)
   for r in range(R):G=add(G,mm(mm(powers[r],P),transpose(powers[r])))
   assert G==add(I(n),sc(-1,mm(powers[R],transpose(powers[R]))))
   for d in range(0,5):
    lhs=sum(tr(mm(mm(mm(C,powers[r+d]),P),transpose(powers[r]))) for r in range(R))
    rhs=tr(mm(mm(C,powers[d]),G))
    assert lhs==rhs
    ncheck+=1
print('977 rational finite Gramian/lag identities:',ncheck)
# 978 independent short bound and four-clock Cartan weights.
short=F(53,20)*F(9,100)*F(3,50)*F(24,25)
assert short==F(4293,312500)
p=F(5,41)
def w(t):return 16*max(F(0),1-4*abs(t-F(3,2)))**2
weights=[w(k*p)/2+w((k-1)*p)/4+w((k+1)*p)/4 for k in range(11,15)]
assert weights==[F(x,1681) for x in [6700,13616,10928,3308]]
beta=[F(58531379,156000000),F(4755863,13000000),F(4416841,12000000),F(5933297,15600000)]
val=sum(a*b*b for a,b in zip(weights,beta))-F(8,3)
assert val>F(1438698,10**7)
print('978 exact short/cartesian marked costs',short,val)
# 982 angular Markov bound
assert F(36,41)-F(164,5)*F(81,10**10)>F(878048,10**6)
assert F(36,41)-F(164,5)*F(22,10**7)>F(877976,10**6)
print('982 gap inequalities exact')
# 983 high-order margins, exact
alpha=F(199,400)
assert 1-2*alpha-(1-alpha)/101==F(1,40400)
assert 2**200<10**63
print('983 threshold exact margin 1/40400')
