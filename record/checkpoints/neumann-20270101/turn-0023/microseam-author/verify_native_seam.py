"""Independent exact toral-cocycle/Green finite controls for ec72fcc2. Hyperbolic straight-leaf numerical specialization is τ=0, never substituted in the native proof."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import hashlib,json,random,mpmath as mp
mp.mp.dps=200; C=Counter(); rng=random.Random(310535)
D=Path(__file__).resolve().parent
PINS={'native_bounded_balanced_seam_action_and_vanishing.md':'ec72fcc2d1e1c74eddf5fb802377de886256783f8688ac6a95efbb643f4b934d'}
def ck(k,x,n=1):
 if not x:raise ArithmeticError(k)
 C[k]+=n
for f,h in PINS.items():ck('primary_sha',hashlib.sha256((D/f).read_bytes()).hexdigest()==h)
I=(1,0,0,1);L=(3,-4,-2,3);S=(3,4,2,3)
def mul(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def vec(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def V(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def red(x):return tuple(t%1 for t in x)
def cen(x):return tuple((t+Q(1,2))%1-Q(1,2) for t in x)
def sig(x,y):return x[0]*y[1]-x[1]*y[0]
def inv(A,b):
 a,c,d,e=A;det=a*e-c*d
 return (Q(e*b[0]-c*b[1],det),Q(a*b[1]-d*b[0],det))
pows={0:I}
for t in range(1,141):pows[t]=mul(L,pows[t-1]);pows[-t]=mul(S,pows[1-t])
def tr(k,v):return vec(pows[k],v)
def mi(k):a,b,c,d=pows[k];return (a-1,b,c,d-1)
def action(x,m):
 n=sub(tr(m,x),x);ck('exact_winding_integral',all(x.denominator==1 for x in n))
 return (n[0]*n[1]+sig(n,x))/2
# Exact dataa+b√2; evaluation only at final nearest-integer/tiny phase bound.
def sq(a=0,b=0):return (Q(a),Q(b))
def plus(v,w):return (v[0]+w[0],v[1]+w[1])
def opp(v):return (-v[0],-v[1])
def pr(v,w):return (v[0]*w[0]+2*v[1]*w[1],v[0]*w[1]+v[1]*w[0])
def sc(v,q):return pr(v,sq(q))
def ws(z,w):return plus(pr(z[0],w[1]),opp(pr(z[1],w[0])))
def tosq(v):return sq(v[0]),sq(v[1])
def bracket(p,h):return (sq(p[0]-h[0]/2,h[1]/2),sq(p[1]-h[1]/2,h[0]/4))
def local_branch(p,e,h):
 q=sub(p,h);qact=tr(e,p);n=sub(q,qact);ck('branch_deck_exact',all(x.denominator==1 for x in n));z=bracket(p,h)
 # Symmetric connection d+iπ(q dp−p dq), L on universal plane is identity on fibre.
 num=plus(plus(ws(tosq(p),z),ws(z,tosq(q))),sq(n[0]*n[1]-sig(n,qact)))
 return sc(num,Q(-1,2)),int(n[0]*n[1])%2

def val(s):
 a,b=s;return mp.mpf(a.numerator)/a.denominator+mp.sqrt(2)*mp.mpf(b.numerator)/b.denominator
def norm1(x):return abs(x-mp.nint(x))
def records(x,y,m,d):
 v=cen(sub(x,red(tr(d,y))));bits=[]
 for _ in range(m):w=cen(tr(1,v));bits.append(tr(1,v)==w);v=w
 if all(bits):return []
 out=[]
 for q in range(m):
  if bits[q] and not bits[q-1]:
   t=1
   while bits[(q+t)%m]:t+=1
   if 2*t>=m:out.append((q,t))
 return out
maxerr=mp.mpf(0);neg=0;native=0
for m in (12,18,24,31,42,52,53,60,67,70,80,96,110):
 for e in (-3,-2,-1,1,2,3):
  for off in (-1,0,1):
   k=m//2+off
   for rep in range(6):
    g=(rng.randrange(-5**m,5**m),rng.randrange(-5**m,5**m));y=red(inv(mi(m),g));yd=red(tr(e,y));v=red(tr(k,y));vd=red(tr(k+e,y));n0=(rng.randrange(-1,2),rng.randrange(-1,2));nk=(rng.randrange(-1,2),rng.randrange(-1,2))
    h0=V(sub(yd,y),n0);hk=V(sub(v,vd),nk)
    a=tuple(-t for t in inv(mi(m),V(tr(m-k,hk),h0)))
    aK=V(tr(k,a),hk);ck('true_periodic_two_jump_solution',V(tr(m-k,aK),h0)==a)
    x=red(V(y,a));ck('native_bare_pair_group',red(tr(m,x))==x and red(tr(m,y))==y)
    for t in (0,1,k-1,k,m-1):ck('two_reference_rail_glues_mod_lattice',red(V(red(tr(t if t<k else t+e,y)),tr(t,a) if t<k else tr(t-k,aK)))==red(tr(t,x)))
    b,par=local_branch(v,e,hk);f,par2=local_branch(yd,-e,h0);exact=action(x,m)-action(y,m);seams=plus(b,f);diff=plus(sq(exact%1),opp(seams));z=norm1(val(diff));maxerr=max(maxerr,z)
    ck('true_comb_distinct_seam_exponential_error',z<mp.mpf(250)*(3+2*mp.sqrt(2))**(-min(k,m-k)))
    if par^par2 and z<mp.mpf('.1'):
     neg+=1;ck('deleting_odd_deck_multiplier_fails',norm1(val(plus(diff,sq(Q(1,2)))))>mp.mpf('.4'))
    # True gauge reroot: same W6 winding phase at both starting points.
    ck('odd_comb_action_reroot_exact',(action(red(tr(1,x)),m)-action(x,m)).denominator==1)
    if 52<=m<=71:ck('literal_band_N41_phase_bound',norm1(41*val(diff))<mp.mpf(11000)*(3+2*mp.sqrt(2))**(-min(k,m-k)))
    rec1=records(x,y,m,0);rec2=records(x,y,m,e)
    if rec1 and rec2 and red(sub(x,y))!=(0,0):native+=1
# Exact signed geometric area rectangle: on bare Darboux plane, p1,p2=(u,s),q=(λ^e u,λ^(−e)s),z=(q_u,s).
for d in range(1,16):
 lam=sq(pows[d][0],-pows[d][2]);lm=sq(pows[d][0],pows[d][2]);ck('exact_eigenpair',pr(lam,lm)==sq(1))
 for s in (-3,-1,1,2,7):
  for u,v in ((-2,5),(2,3),(-7,1),(Q(3,2),Q(9,4))):
   # In s du potential F^*α=α; path phase (λ^d−1) u s; area equals upper width times height.
   pp=lambda t: sc(plus(lam,sq(-1)),t*s);c=plus(pp(v),opp(pp(u)))
   a=pr(sc(lam,v-u),sc(plus(sq(1),opp(lm)),s));ck('one_seam_ribbon_area_exact_Qsqrt2',a==c!=sq(0))
ck('real_qualifying_two_flag_witnesses',native>0,native);ck('wrong_deck_controls_nonempty',neg>0)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'max_level_one_error':mp.nstr(maxerr,10),'note':'exact finite comb/gauge and bare real finite controls, not finite numerical native asymptotic proof'},sort_keys=True,indent=2))
