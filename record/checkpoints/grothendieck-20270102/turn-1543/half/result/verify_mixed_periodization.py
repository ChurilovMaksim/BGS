import json
import mpmath as mp
mp.mp.dps=110
lam=3+2*mp.sqrt(2)
S=mp.matrix([[3,4],[2,3]])
I=mp.eye(2)
Pu=(S-I/lam)/(lam-1/lam); Ps=I-Pu

def smooth(x):
 return mp.cos(2*mp.pi*x[0])+mp.sin(2*mp.pi*(x[0]+x[1]))/3 + mp.cos(2*mp.pi*x[1])/5

def rough(x): return mp.sqrt(mp.sin(mp.pi*x[0])**2+mp.sin(mp.pi*x[1])**2)

def increments(n,d,f):
 nu=Pu*n; ns=Ps*n; zero=mp.matrix([0,0]); f0=f(zero)
 finite=0; inf=0; geom=mp.mpf(0)
 for j in range(d):
  sj=-lam**(-j)*ns/(1-lam**(-d)); uj=lam**(j-d)*nu/(1-lam**(-d)); a=sj+uj
  # Confirm exact periodicization formula against original inverse matrix.
  a2=(S**j)*(S**d-I)**-1*n
  geom=max(geom,mp.norm(a-a2))
  finite+=f(a)-f0
 for j in range(-130,131):
  b=-lam**(-j)*ns if j>=0 else lam**j*nu
  inf+=f(b)-f0
 if geom>mp.mpf('1e-50'): raise RuntimeError(('geometry',str(geom)))
 return abs(finite-inf)

max_ratio=mp.mpf(0);count=0
for d in (6,10,16,24,32,40,48,56):
 for n0,n1 in ((1,0),(0,1),(1,1),(2,-3),(-4,7),(9,2)):
  n=mp.matrix([n0,n1]); e=increments(n,d,smooth)
  ratio=e/(d*(1+mp.norm(n))**2*lam**(-d)); max_ratio=max(max_ratio,ratio)
  if ratio>1000: raise RuntimeError(('mixed',d,n0,n1,str(ratio)))
  count+=1
n=mp.matrix([1,0]); rs=[increments(n,d,rough) for d in (16,24,32,40)]
# A cusp has ordinary Lipschitz regularity but not mixed-product regularity. At larger d
# its d*lambda^-d normalization grows exponentially, unlike the smooth test.
rr=[a/(d*lam**(-d)) for a,d in zip(rs,(16,24,32,40))]
if not (rr[-1]>10000*rr[0]): raise RuntimeError(('rough adverse',[str(x) for x in rr]))
print(json.dumps({'status':'PASS finite exact eigenperiodization and synthetic mixed-vs-Lipschitz adverse only','smooth_cases':count,'max_smooth_ratio':float(max_ratio),'rough_ratio_growth':float(rr[-1]/rr[0])},sort_keys=True))
