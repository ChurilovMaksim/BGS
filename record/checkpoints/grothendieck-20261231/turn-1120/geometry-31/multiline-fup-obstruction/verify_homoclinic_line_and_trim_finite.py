import numpy as np,json,mpmath as mp
mp.mp.dps=100
lam=3+2*mp.sqrt(2); L=mp.matrix([[3,2],[4,3]]);Li=mp.matrix([[3,-2],[-4,3]]);Ps=(lam*mp.eye(2)-L)/(lam-1/lam);Pu=mp.eye(2)-Ps
center=lambda x:mp.matrix([v-mp.nint(v) for v in x]);norm=lambda x:max(abs(v) for v in x)
checks=0;bad=0;worst=mp.mpf(0)
for i,j in [(1,0),(0,1),(3,-2),(7,5),(21,-15),(70,-49)]:
 m=mp.matrix([i,j]);z=center(Ps*m);xs=[center(k*z) for k in (1,2,3,4)]
 assert all(norm(center(xs[a]-xs[b]))>mp.mpf('1e-80') for a in range(4) for b in range(a))
 assert norm(center(xs[0]-xs[1]-xs[2]+xs[3]))<mp.mpf('1e-80')
 for n in [3,8,15,25,40]:
  for k in (1,2,3,4):
   xp=center(L**n*(k*z));xm=center(Li**n*(k*z));assert norm(xp)<=norm(k*Ps*m)*lam**(-n)+mp.mpf('1e-65');assert norm(xm)<=norm(k*Pu*m)*lam**(-n)+mp.mpf('1e-65')
   wrong=center(L**n*(k*mp.matrix([mp.mpf('.1234'),mp.mpf('.2345')])));bad+=norm(wrong)>norm(k*Ps*m)*lam**(-n)+mp.mpf('1e-65');checks+=1
# Synthetic compact profile perturbation arithmetic: not a literal conjugacy numerical test.
rng=np.random.default_rng(411310);osc=0;wrong_sign=0;wrong_velocity=0;maxrel=0
for n in [6,10,15,22,32]:
 r=float(lam**(-n));beta=.32;cs=np.exp(rng.uniform(-1,1,4));eps=rng.uniform(-1,1,4)*r
 def b(t):return t+.1*np.sign(t)*abs(t)**1.4
 for t in np.linspace(-1,1,101):
  terms=np.array([b((1+eps[i])*t)+r**beta*np.sin((i+1)*t) for i in range(4)])
  val=r*(terms[0]-terms[1]-terms[2]+terms[3]);assert abs(val)<=10*r**1.25;osc+=1
  if abs(t)>.2:
   wrong_sign+=abs(r*sum(terms))>abs(val)*2
   w=np.array([b(cs[i]*t)+r**beta*np.sin((i+1)*t) for i in range(4)]);wrong_velocity+=abs(r*(w[0]-w[1]-w[2]+w[3]))>abs(val)*2
  maxrel=max(maxrel,abs(val)/r**1.25)
# Ball/line modulus geometry for test monotone functions: explicit sampled holes, not native proof.
holes=0
for _ in range(100):
 p=rng.normal(size=4);r=rng.uniform(.1,.8);a=np.exp(rng.uniform(-2,2,4));eps=np.array([1,-1,-1,1]);target=rng.normal()*3
 def B(x):return np.sum(eps*a*(x+.1*np.arctan(x)))
 M=np.max(4*r*a);i=np.argmax(a);u=p.copy();v=p.copy();u[i]+=r/2;v[i]-=r/2
 q=u if abs(B(u)-target)>abs(B(v)-target) else v
 assert abs(B(q)-target)>=a[i]*r/2
 # ball radius .025r, coordinate Lipschitz sum <=4*1.1 max a
 assert abs(B(q)-target)-4*1.1*a[i]*.025*r>M/20;holes+=1
# Scaling trim exponents and Cohen effective semiclassical scale.
ex=0
for gamma in [.4,.42,.45,.47]:
 assert 4-12*gamma<0;ex+=1
for gamma,kappa in [(.45,.3),(.46,.29),(.47,.2)]:
 assert 2-kappa-4*gamma<0;ex+=1
print(json.dumps(dict(actual_homoclinic_identity_and_tail_controls=checks,wrong_nonhomoclinic_controls=int(bad),normalized_profile_synthetic_controls=osc,wrong_sign_controls=int(wrong_sign),wrong_velocity_controls=int(wrong_velocity),max_synthetic_rate_ratio=maxrel,ambient_ball_controls=holes,trim_exponent_controls=ex)))
