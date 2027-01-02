from fractions import Fraction as F
import itertools,random,json

def require(c,m):
 if not c:raise RuntimeError(m)
def prod(a):
 r=F(1)
 for x in a:r*=x
 return r
rng=random.Random(44);n=0;termcnt=0
for M in range(1,8):
 for _ in range(17):
  ax=[F(rng.randrange(9),8) for i in range(M)];ay=[F(rng.randrange(9),8) for i in range(M)]
  bx=[1-x for x in ax];by=[1-y for y in ay]
  direct=prod(1-x*y for x,y in zip(ax,ay));s=F(0)
  for w in itertools.product(range(3),repeat=M):
   x=prod(bx[i] for i,t in enumerate(w) if t!=1); y=prod(by[i] for i,t in enumerate(w) if t!=0)
   s+=(-1)**w.count(2)*x*y;termcnt+=1
   require(any(t!=1 for t in w) or any(t!=0 for t in w),'some hole')
  require(s==direct,'boolean')
  n+=1
# Exact rational margin and far-error cost
for M in range(1,201):
 e=F(1,10**9);m=41
 require(1-(1-m*e)**M<=M*m*e,'far patch')
 require(1-(1-e)**2<=2*e,'near patch')
print(json.dumps({'identities':n,'terms':termcnt,'margin_controls':400,'status':'PASS'},sort_keys=True))
