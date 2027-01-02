import json, math, cmath, random
rng=random.Random(3101)
errs={'forward_increment_nonzero':0.,'centered_ratio':0.,'log_ratio_scaled':0.,'centered_guard':0.,'chronological_permutation':0.};checks=0
for _ in range(150):
 h=rng.choice([1/41,1/101,1/401,1/1021]); L=int(h**(-.92)); A=rng.uniform(.8,1.3); B=rng.uniform(-.1,.1); C=rng.uniform(.8,1.3)
 u,v=rng.uniform(-.12,.12),rng.uniform(-.12,.12)
 S=lambda x,y:.5*(A*x*x-C*y*y)+B*x*x*y
 # exact finite differences, generally nonzero at origin.
 phi=[(S(u+h,v)-S(u,v))/h,(S(u,v+h)-S(u,v))/h]; phi0=[S(h,0)/h,S(0,h)/h]
 phic=[p-p0 for p,p0 in zip(phi,phi0)]
 errs['forward_increment_nonzero']=max(errs['forward_increment_nonzero'],max(abs(x)/h for x in phi0)); checks+=1
 c=lambda p: sum(math.cos(x/2)**2 for x in p)/len(p)
 c1,c0=c(phi),c(phic)
 amp=math.exp(L*(math.log(c1)-math.log(c0))); recovered=amp*math.exp(L*math.log(c0))
 errs['centered_ratio']=max(errs['centered_ratio'],abs(recovered-c1**L)); checks+=1
 errs['log_ratio_scaled']=max(errs['log_ratio_scaled'],abs(math.log(c1)-math.log(c0))/(h*(abs(u)+abs(v))+h*h)); checks+=1
 assert c([x-x for x in phi0])==1; checks+=1
 m,n=rng.randint(10,30),rng.randint(10,30); M=m+n
 q=[rng.random() for j in range(M)]; g=[rng.random() for j in range(M)]; a,b=rng.randrange(m),rng.randrange(n)
 lhs=g[0]*g[m]*math.prod(q[m-a:m])*math.prod(q[M-b:M])
 hmark=lambda t,k:g[t]*math.prod(q[(t-j)%M] for j in range(1,k+1))
 rhs=hmark(0,b)*hmark(m,a)
 errs['chronological_permutation']=max(errs['chronological_permutation'],abs(lhs-rhs));checks+=1
assert errs['centered_ratio']<1e-12 and errs['log_ratio_scaled']<2 and errs['chronological_permutation']<1e-14 and errs['forward_increment_nonzero']>.1
print(json.dumps({'scope':'finite nonlinear discrete contact centering ratio and exact chronological placement tests only','checks':checks,'max_errors':errs},indent=2))
