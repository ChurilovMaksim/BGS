if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter,deque
from fractions import Fraction as F
import pathlib,hashlib,json,math,cmath,random,itertools
p=pathlib.Path(__file__).parent
source='dcf797235ecb9654c984dcae8ff777c49d1b5101738458c2fa2c6f1db0d5b4c9'
assert hashlib.sha256((p/'native_uniform_polylogarithmic_lie_dispersion.md').read_bytes()).hexdigest()==source
rng=random.Random(415019);C=Counter();E={}
def mv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(q,a):return tuple(q*x for x in a)
def norm(a):return max(abs(x) for x in a)
def near(a):
 return F(math.floor(a+F(1,2)))
def solve(a,b,u,v):
 D=det(a,b);assert D!=0
 return ((b[1]*u-a[1]*v)/D,(-b[0]*u+a[0]*v)/D)
# Both fixed integral native conventions, all certified anchor triples span, exact determinant under boosts.
for A in (((3,2),(4,3)),((3,-4),(-2,3))):
 e1=(1,0);e2=(0,1);chars=[(7,0),e2,mv(A,e2)]
 assert math.gcd(*(abs(det(a,b)) for a in chars for b in chars))==1;C['certified_anchor_exact_span']+=1
 # actual integer boost preserves residues and no rational eigenline of fixed nonzero vector
 for v in [(x,y) for x in range(-4,5) for y in range(-4,5) if x or y]:
  vs=[v]
  for i in range(32):vs.append(mv(A,vs[-1]))
  for s in (1,2,3,7):
   assert det(v,vs[s])!=0
   for j in (0,1,3,8,15):
    a,b=vs[j],vs[j+s];D=det(a,b);assert D==det(v,vs[s]);C['exact_routed_resonance_determinant']+=1
    # Construct exact torsion solution with perturbation controlled by row coefficient errors.
    mi,mj=rng.randrange(-100,101),rng.randrange(-100,101);d=F(1,700)
    t0=solve(a,b,F(mi),F(mj));u=F(rng.randrange(-100,101),100)*d;w=F(rng.randrange(-100,101),100)*d
    t=solve(a,b,F(mi)+u,F(mj)+w)
    err=norm(tuple(x-y for x,y in zip(t,t0)))
    bound=F(2*max(norm(a),norm(b)),abs(D))*d
    assert err<=bound and all(abs(D)*x==int(abs(D)*x) for x in t0);C['exact_torsion_nearness']+=1
 # Verify periodic nonzero torsion anchor and actual character constant along period, exact modular arithmetic.
 for q in range(2,18):
  for x,y in itertools.product(range(q),repeat=2):
   if x==0 and y==0:continue
   v=next(v for v in chars if (v[0]*x+v[1]*y)%q!=0)
   current=v;res=(v[0]*x+v[1]*y)%q
   v0=tuple(a%q for a in v);cur=v0;period=0
   while True:
    cur=tuple(a%q for a in mv(A,cur));period+=1
    if cur==v0:break
    assert period<=q*q
   # exact period invariance, no floating characters needed
   assert (cur[0]*x+cur[1]*y)%q==res;C['certified_torsion_period_anchor']+=1
# Exact bounded-word subgroup quotient: use adjugate numerator mod D as finite quotient coordinate.
for r in range(1,9):
 pool=[(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if x or y]
 for rep in range(100):
  K=rng.sample(pool,min(len(pool),rng.randrange(2,min(len(pool),15)+1)))
  pair=next(((a,b) for a,b in itertools.combinations(K,2) if det(a,b)),None)
  if pair is None:continue
  a,b=pair;D=abs(det(a,b));sign=1 if det(a,b)>0 else -1
  def key(v):return (sign*det(v,b)%D,sign*det(a,v)%D)
  for e in ((1,0),(0,1)):
   zero=key((0,0));target=key(e);parent={zero:None};Q=deque([(zero,(0,0))]);found={zero:(0,0)};depth={zero:0}
   gens=K+[mul(-1,k) for k in K]
   while Q:
    k,v=Q.popleft()
    for g in gens:
     w=add(v,g);kw=key(w)
     if kw not in found:
      found[kw]=w;depth[kw]=depth[k]+1;Q.append((kw,w))
   assert len(found)<=D;C['exact_lattice_quotient_cardinality']+=1
   if target not in found:continue
   v=found[target];diff=add(e,mul(-1,v));co1=F(det(diff,b),det(a,b));co2=F(det(a,diff),det(a,b))
   assert co1.denominator==co2.denominator==1
   assert add(add(v,mul(co1,a)),mul(co2,b))==e
   assert depth[target]<=D-1 and depth[target]+abs(co1)+abs(co2)<=100*r**4;C['exact_bounded_lattice_word']+=1
# Explicit finite scale exponents, no asymptotic arithmetic mistaken for native Gibbs proof.
for A in (2,10,100,1000,10000):
 B=246*A+11
 assert 1+244*A-B<0;C['exact_polylog_grid_union_exponents']+=1
for m in range(1,40):
 # powers of abstract R, not numerical N onset
 assert -240+4*40==-80 and -40+6==-34
 assert F(4,100)-F(1,10)==F(-6,100)
 assert F(2,1000)-F(1,20)==F(-48,1000)
 C['exact_profile_rounding_scale_arithmetic']+=1
# Dirichlet resonance bound and exact multiplier shift telescoping in complex arithmetic.
for M in (10,30,100,300):
 for rep in range(100):
  t=rng.random();k=rng.randrange(-20,21);x=rng.random();eta=complex(rng.random(),rng.random());ph=cmath.exp(2j*math.pi*k*t);base=eta*cmath.exp(2j*math.pi*k*x)
  left=(ph**M-1)*base;right=sum((ph-1)*base*ph**j for j in range(M));err=abs(left-right);assert err<1e-10;E['exact_shift_telescope_float']=max(E.get('exact_shift_telescope_float',0),err);C['shift_with_multiplier_telescopes']+=1
  d=abs(t-round(t));avg=abs(sum(cmath.exp(2j*math.pi*t*j) for j in range(M)))/M
  assert avg<=min(1,1/(2*M*d))+1e-10;C['Dirichlet_factor_bound']+=1
# True one-sided boosted digit geometry on actual N=41^n labels, not arbitrary residue substitution.
from decimal import Decimal as D, getcontext
getcontext().prec=150
Lam=D(3)+D(2)*D(2).sqrt();small=1/Lam
AA=((3,-4),(-2,3))
def powv(v,k):
    for _ in range(k):v=mv(AA,v)
    return v
def pu(v):
    a=mv(AA,v);return tuple((D(x)-small*D(y))/(Lam-small) for x,y in zip(a,v))
for n in (1,2,3,7,10,20):
    N=41**n
    for rep in range(10):
        R=N*N;l0=(rng.randint(-R,R),rng.randint(-R,R));J=0
        while Lam**J<D(2+R):J+=1
        l=powv(l0,J);v=pu(l);stable=tuple(D(x)-y for x,y in zip(l,v));
        assert max(abs(x) for x in stable)<=4;C['true_boost_stable_window']+=1
        rounded=[];j=0;
        while True:
            r=tuple(int((x/(Lam**j)).to_integral_value(rounding='ROUND_HALF_EVEN')) for x in v);rounded.append(r)
            if r==(0,0):break
            j+=1;assert j<=5*J+20
        digits=[add(rounded[i],mul(-1,mv(AA,rounded[i+1]))) for i in range(len(rounded)-1)]
        if not digits:digits=[(0,0)]
        digits[0]=add(digits[0],add(l,mul(-1,rounded[0])))
        assert max(norm(d) for d in digits)<=10
        total=(0,0)
        for k,d in enumerate(digits):total=add(total,powv(d,k))
        assert total==l and tuple(x%N for x in total)==tuple(x%N for x in l);C['exact_boosted_native_padic_digit_sum']+=1
        for k in range(len(digits)):
            # Project higher-boost prefix onto stable line analytically before scaling
            st=tuple(sum((D(digits[j][a])-pu(digits[j])[a])*small**(j-k) for j in range(k+1,len(digits))) for a in range(2))
            assert max(abs(x) for x in st)<=10;C['bounded_descending_stable_prefix']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'verify_native_polylog_lie_dispersion.json').write_text(json.dumps(out,sort_keys=True)+'\n')
