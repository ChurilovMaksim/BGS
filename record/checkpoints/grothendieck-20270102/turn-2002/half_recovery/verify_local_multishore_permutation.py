import itertools, math, random, json
rng=random.Random(30102); alpha=.13

def q(u,s): return -2*(s-u)/(3+math.sqrt(9-4*alpha*(s-u)))
def rho(u,s): return 1/(3+2*alpha*q(u,s))
def G(u,s):
 Q=q(u,s); return u*Q-Q**2-s*Q-Q**2/2-alpha*Q**3/3

def T(X,p): return [(X[i][0],X[p[i]][1]) for i in range(len(X))]
def F(X): return sum(math.sin(2*u+s)+u*s for u,s in X)
def D(X,p): return F(T(X,p))-F(X)
def amp(X,p): return math.sqrt(math.prod(rho(*x) for x in T(X,p))/math.prod(rho(*x) for x in X))
def R(X,p): return amp(X,p)*complex(math.cos(80*(sum(G(*x) for x in X)-sum(G(*x) for x in T(X,p)))+D(X,p)), math.sin(80*(sum(G(*x) for x in X)-sum(G(*x) for x in T(X,p)))+D(X,p)))
def K(u,s,Y,Z): return rho(u,s)**(-.5)*complex(math.cos(80*(-u*Y+Y**2+s*Z+Z**2/2+alpha*Z**3/3+G(u,s))), math.sin(80*(-u*Y+Y**2+s*Z+Z**2/2+alpha*Z**3/3+G(u,s))))
errors={k:0. for k in ('composition','gauge','kernel','feedback')}; checks=0
for n in [2,3,4,5]:
 perms=list(itertools.permutations(range(n)))
 for _ in range(120):
  X=[(rng.uniform(-.1,.1),rng.uniform(-.1,.1)) for i in range(n)]
  Y=[rng.uniform(-.1,.1) for i in range(n)]; Z=[rng.uniform(-.1,.1) for i in range(n)]
  p=rng.choice(perms); s=rng.choice(perms); comp=[p[s[i]] for i in range(n)]; inv=[p.index(i) for i in range(n)]
  assert T(T(X,p),s)==T(X,comp)
  lhs=R(X,p)*R(T(X,p),s); rhs=R(X,comp)
  errors['composition']=max(errors['composition'],abs(lhs-rhs)); checks+=1
  B=lambda W: sum(D(W,t) for t in perms)/len(perms)
  errors['feedback']=max(errors['feedback'],abs(D(X,p)+B(T(X,p))-B(X))); checks+=1
  lhs=math.prod(K(*X[i],Y[i],Z[inv[i]]) for i in range(n)); gauge=R(X,p)/complex(math.cos(D(X,p)),math.sin(D(X,p))); rhs=gauge*math.prod(K(*T(X,p)[i],Y[i],Z[i]) for i in range(n))
  errors['kernel']=max(errors['kernel'],abs(lhs-rhs)); checks+=1
  errors['gauge']=max(errors['gauge'],abs(amp(X,p)*amp(T(X,p),inv)-1)); checks+=1
assert max(errors.values())<1e-10
print(json.dumps({'scope':'finite nonlinear model permutation/cocycle/kernel only','checks':checks,'max_errors':errors},indent=2))
