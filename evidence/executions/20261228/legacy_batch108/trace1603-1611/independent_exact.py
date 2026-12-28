from fractions import Fraction as F
from itertools import product
from math import isqrt,comb
def require(x,msg):
 if not x: raise RuntimeError(msg)
T=lambda k:(3*k[0]+2*k[1],4*k[0]+3*k[1])
Ti=lambda k:(3*k[0]-2*k[1],-4*k[0]+3*k[1])
# exact geometry and no reentry with a modest aperture, independent of repository replay
G={k for k in product(range(-6,7),repeat=2) if abs(k[0])<=4 and k[1]**2<=2*(4-abs(k[0]))**2}
W=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
n=0
for k in G:
 for jumpseq in product(W,repeat=5):
  a=k; escaped=False
  for w in jumpseq:
   x,y=T(a); a=(x+w[0],y+w[1]); escaped|=a not in G
  require(not (escaped and a in G),'lift reentry'); n+=1
print('unwrapped path no-return:',n)
# exact greedy cat digit reconstruction
c=[1,6,34]
while c[-1]<10**12:c.append(6*c[-1]-c[-2])
for a in range(10000):
 z=a
 for x in reversed(c):
  d,z=divmod(z,x); require(d<=5,'large digit')
 require(z==0,'bad reconstruction')
print('greedy digits:',10000)
# weighted constants and native score
def r(k):return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(k),0)
def coeff(k,c):
 if c==0:return (2000*(abs(k)==7)+100*r(k)-400*(k==0),5*(r(k+1)-r(k-1)))
 sign=(-1 if k%2 else 1)
 return (-3*sign*r(k),-4*c*sign*r(k))
g={(k,c):coeff(k,c) for k,c in product(range(-9,10),[-1,0,1]) if coeff(k,c)!=(0,0)}
require(len(g)==32,'support')
pairs=[(v,T(v)) for v in g if T(v) in g]
require(set(pairs)=={((1,-1),(1,1)),((-1,1),(-1,-1))},'lag pairs')
require(all(T(T(v))[0]*T(T(v))[1]>0 and abs(T(T(v))[1])>=7 for v in g),'lag exclusion')
v=sum(a*a+b*b for a,b in g.values())
u=sum(sum(a*b for a,b in zip(g[w],g[z])) for w,z in pairs)
require((v,u)==(6603300,-56),'variance')
require(F(v+2*u,4000**2)==F(1650797,4000000),'variance fraction')
require(min(F(sum(a*a for a in g[v]),4000**2) for v in W[1:])==F(1,40000),'seed')
# finite neutral exact threshold and deficit
tau=F(1,10**80)
require(2*(2048*41**47*tau)**2<1<2*(2048*41**48*tau)**2,'aperture threshold')
require((1-F(234,100)*41**47*tau)**2/F(62160000)>F(1,64000000),'literal deficit')
# finite algebraic singleton support, invertibility
for w in W[1:]:
 q=lambda v:2*v[0]**2-v[1]**2
 require([v for v in g if q(v)==q(w) and (v[0]>0 if v[0] else v[1]>0)==(w[0]>0 if w[0] else w[1]>0)]==[w],'singleton')
for v in g:require(Ti(T(v))==v,'T inverse')
print('score, correlation, threshold, 4 singleton and 32 inverse guards PASS')
# explicit source constants (rational conservative estimates pi<22/7, exp(.16)<6/5)
require(F(44,7)*22*16*F(6,5)*18*F(117,100)<2*10**5,'analytic energy derivative')
require(F(63)*F(12,7)<120,'monomial aperture')
require(F(70,41)*41**99*tau**2<F(790526,10**6),'n33 m beta squared')
require(F(70,41)*41**96*tau**2<F(11471,10**9),'n32 m beta squared')
print('exact analytic constant guards PASS')
