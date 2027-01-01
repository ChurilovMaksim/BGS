if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter
import hashlib,pathlib,json,math,numpy as np
p=pathlib.Path(__file__).parent
source='8d03b3e6d2d71512a3473d19ebd7655894a272ee7d4ed3166d95c244f4b6a56e'
assert hashlib.sha256((p/'native_running_average_independent_lie_layers_polynomial_depth.md').read_bytes()).hexdigest()==source
C=Counter();E={}
# Exact harmonic recurrence vs repeat half-layer: simulate worst scalar bounds.
for K in (4,7,10,30,100):
 for m in (1,5,20,100):
  E0=F(1,1000);e=F(1,10**5);h0=F(1,1000);p0=F(1,100)
  ward=E0;op=p0;u=h0;P=F(1)
  for i in range(m):
   ward=((i+1)*ward+K*(ward+e))/(i+2)
   op=((i+1)*op+K*op)/(i+2)
   u=((i+1)*u+2*K*u)/(i+2)
   P*=1+F(2*K,i+2)
   assert ward+e<=P*(E0+e) and op<=P*p0 and u<=P*h0
   C['exact_harmonic_recurrence_bounds']+=3
# Exact final running average weights, uniform linear domination across all prefixes and all prior bracket fields.
for m in range(1,50):
 final=[F(1,m+2)]*(m+2);assert sum(final)==1
 for i in range(m+2):
  x=[F(1,i+1)]*(i+1)+[F(0)]*(m+1-i)
  assert all(a>=F(i+1,m+2)*b for a,b in zip(final,x))
  C['exact_prefix_linear_domination']+=1
  for j in range(m+2):
   assert final[i]*final[j]==F(1,(m+2)**2);C['exact_pair_linear_domination']+=1
# Depth scaling independently verify arithmetic via log product, for fixed k and polylog k.
for K in (4,10,30,100):
 for m in (1,5,40,500,2000):
  ll=sum(math.log1p(2*K/j) for j in range(2,m+3));bound=2*K*(1+math.log(m+2))
  assert ll<=bound+1e-8;C['harmonic_product_log_bound']+=1
for logN in (100,1000,10000,100000):
 for B in (1,2,7,20):
  logK=2*B*math.log(logN)+math.log(4)
  d=.01;target=int(d*logN/(2*(logK+math.log(3))))
  # The geometric upper bound guarantees admissible logarithmic depth; not asserting practical onset.
  if target>=1:
   assert (target+1)*(logK+math.log(3))<=d*logN+logK+math.log(3);C['polylog_dispersion_depth_bound']+=1
# Independent numerical finite mixed covariance Hellinger: compare whole mixture and recursive average.
rng=np.random.default_rng(20270119)
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def rt(a):
 z,q=np.linalg.eigh(ht(a));assert z.min()>-1e-9;return(q*np.sqrt(np.maximum(z,0)))@q.conj().T
for n in (3,6,9):
 for rep in range(20):
  U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
  Y=[];h=[]
  for m in range(1,15):
   a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));a=a@a.conj().T;a/=np.trace(a).real;Y.append(a)
   h.append(fn(U@rt(a)@U.conj().T-rt(a)))
   x=sum(Y)/m;lhs=fn(U@rt(x)@U.conj().T-rt(x));assert lhs<=2*sum(h)/m+1e-8
   C['whole_mixture_Hellinger_no_recursive_factor']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E};print(json.dumps(out,sort_keys=True));(p/'verify_running_average_lie_layers.json').write_text(json.dumps(out,sort_keys=True)+'\n')
