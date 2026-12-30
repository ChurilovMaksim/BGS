#!/usr/bin/env python3
"""Exact finite group/greedy/confluent controls and native separate positive quadratures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,itertools,math,json,random
from fractions import Fraction as F
from collections import Counter,defaultdict
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise RuntimeError("scientific verification requires assertions")
import numpy as np
import mpmath as mp
from scipy.integrate import quad
def ck(x):
    if not x:raise ArithmeticError("Matérn rank finite verification failed")
C=Counter(); rng=random.Random(31041)
def det(rows):
    if not rows:return 1
    if len(rows)==1:return rows[0][0]
    return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in rows[1:]]) for i,v in enumerate(rows[0]))
def wdg(vs):
    return tuple(det([[v[j] for j in mask] for v in vs]) for mask in itertools.combinations(range(len(vs[0])),len(vs)))
def jet(q,l,w):return (-w)**l*(1+q*w-l)
for n in range(1,7):
 for z in itertools.combinations(range(1,9),n):
    lhs=det([[x**i*(1+x-i) for x in z] for i in range(n)])
    vm=math.prod(y-x for i,x in enumerate(z) for y in z[i+1:])
    rhs=vm*(math.prod(z)+sum(math.prod(z[:j]+z[j+1:]) for j in range(n)))
    ck(lhs==rhs>0);C["exact_confluent_alternants"]+=1
# Calculate every Laurent coefficient of each full exterior Jacobian, including collisions, for nonstandard signed supports.
pats=[[1],[1,1],[1,2],[2,2,2],[3,2,1],[1,1,3],[2,2,1,1],[2,1,2,3],[1,1,1,1]]
for rep in range(19):
 d=4; R=7
 fun=(6,17,31,53);vs=[];zs=[]
 while len(vs)<R:
    v=tuple(rng.randint(-2,3) for _ in range(d));z=sum(x*y for x,y in zip(v,fun))
    if z>0 and z not in zs:vs.append(v);zs.append(z)
 for pat in pats:
    n=len(pat); forms=[];qcount=Counter();amp={q:[rng.choice([-7,-5,-3,-1,2,4,9]) for _ in vs] for q in set(pat)}
    for q in pat:
        l=qcount[q];qcount[q]+=1;forms.append([q*b*jet(q,l,z) for b,z in zip(amp[q],zs)])
    full=defaultdict(lambda:[0]*math.comb(d,n));weightsets=defaultdict(set)
    for ids0 in itertools.combinations(range(R),n):
        w0=wdg([vs[i] for i in ids0])
        if not any(w0):continue
        for perm in itertools.permutations(range(n)):
            I=tuple(ids0[j] for j in perm);sign=(-1)**sum(a>b for h,a in enumerate(perm) for b in perm[h+1:])
            u=tuple(sum(q*vs[i][j] for q,i in zip(pat,I)) for j in range(d));z=sum(x*y for x,y in zip(u,fun))
            weightsets[z].add(tuple(sorted(zip(pat,I))))
            fac=sign*math.prod(A[i] for A,i in zip(forms,I));row=full[u]
            for j,x in enumerate(w0):row[j]+=fac*x
            C["full_signed_jacobian_occupation_assignments"]+=1
    greedy=[]
    for i in sorted(range(R),key=zs.__getitem__):
        if any(wdg([vs[j] for j in greedy+[i]])):greedy.append(i)
        if len(greedy)==n:break
    ck(len(greedy)==n)
    qs=sorted(pat,reverse=True); lowest=tuple(sorted(zip(qs,greedy)));lvl=sum(q*zs[j] for q,j in lowest)
    ck(weightsets[min(weightsets)]=={lowest} and min(weightsets)==lvl)
    lead=[row for u,row in full.items() if sum(x*y for x,y in zip(u,fun))==lvl]
    ck(len(lead)==1 and any(lead[0]));C["nonzero_exact_aggregated_leading_wedge_with_collisions"]+=1
# Necessary boundaries: copied width duplicate, sparse derivative vanishes, and bare center may fold purely imaginary Fourier coefficients away.
ck(det([[2,3],[2,3]])==0 and jet(1,2,1)==0 and (1j+(-1j))==0)
C["explicit_failure_or_extra_hypothesis_controls"]=3
p=41
def ppart(x):
    k=0
    while x%p==0:x//=p;k+=1
    return k
for n in range(1,23):
 for m in range(1,n):
    for num1,num2 in ((2,9),(3,16),(17,4),(1+p**(n-1)+10,7)):
        z1=F(num1,40*p**(n-1))+rng.randint(-7,7);z2=F(num2,40*p**(m-1))+rng.randint(-7,7)
        ck(ppart(z1.denominator)==n-1 and ppart(z2.denominator)==m-1 and z1!=z2)
        C["exact_distinct_level_valuation_conductors"]+=1
# Independent direct convolution and width-derivative integration on the *complete literal* generator at N=3 (calibration outside the tower).
mp.mp.dps=106;tw=2*mp.pi;N=3
def e(x):return mp.exp(1j*tw*x)
r={0:F(1),-1:F(1,2),1:F(1,2),6:F(-1,4),-6:F(-1,4),7:F(-1,2),-7:F(-1,2),8:F(-1,4),-8:F(-1,4)}
def rat(x):return mp.mpf(x.numerator)/x.denominator
A=mp.matrix(N);M=mp.matrix(N);iv2=pow(2,-1,N);iv8=pow(8,-1,N)
for x in range(N):
 for b in range(-9,10):
    for leg in [-1,0,1]:
        t=r.get(b,F(0))
        c=(rat(F(abs(b)==7,2)+t/10-F(b==0,10))+(rat(r.get(b-1,F(0))-r.get(b+1,F(0))))/(200j)) if leg==0 else rat(t)*(-3-leg*4j)/1000
        A[x,(x+leg)%N]+=c*e(mp.mpf((b*(x+iv2*leg))%N)/N)
 for y in range(N):M[x,y]=e(mp.mpf((-iv8*(3*x*x-2*x*y+3*y*y))%N)/N)/mp.sqrt(N)
av,W=mp.eighe(A);B=W.H*M*W;tau=mp.mpf('1e-80');U=mp.diag([mp.exp(1j*N*tau*t) for t in av])*B
ck(mp.mpf('1e-84')<mp.norm(U-B)<mp.mpf('1e-78'))
occ=defaultdict(lambda:mp.mpc(0))
for m in (4,5):
    gg=defaultdict(lambda:mp.mpc(0));wt=16*(1-4*abs(mp.mpf(m)/N-mp.mpf('1.5')))**2
    for word in itertools.product(range(N),repeat=m):
        n=tuple(word.count(i) for i in range(N));gg[n]+=mp.fprod(U[word[j],word[(j-1)%m]] for j in range(m))/N;C["literal_unrestricted_rooted_words"]+=1
    for x,g in gg.items():
      for y,h in gg.items():occ[tuple(a-b for a,b in zip(x,y))]+=wt*g*h.conjugate()
freq=[sum(z*t for z,t in zip(x,av))/N for x in occ];coeff=list(occ.values());wv=np.array([float(x) for x in av]);un=np.array(U.tolist(),dtype=complex)
def vdir(h):
    E=np.exp(1j*h*wv/N)[:,None]*un
    return sum(16*(1-4*abs(m/N-1.5))**2*abs(np.trace(np.linalg.matrix_power(E,m))/N)**2 for m in (4,5))
def pd(h,a,j):
    t=a*a+h*h
    if j==0:return 2*a**3/(math.pi*t*t)
    if j==1:return 2*a*a*(3*h*h-a*a)/(math.pi*t**3)
    return 4*a*(a**4-8*a*a*h*h+3*h**4)/(math.pi*t**4)
for s in (0.,.51):
 for a in (.37,1.14):
  for j in range(3):
    exact=sum(c*mp.exp(1j*s*w)*jet(a,j,abs(w))*mp.exp(-a*abs(w)) for w,c in zip(freq,coeff)).real
    H=95
    obs=quad(lambda h:pd(h,a,j)*vdir(s+h),-H,H,epsabs=1e-11,limit=800)[0]
    # Absolute tail: sup V <=32/9 for these two clocks, and large-|h| derivative numerators bounded separately.
    bound=F(32,9)*2*(2*a**3 if j==0 else (8*a*a if j==1 else 28*a))/(3*math.pi*H**3)
    ck(abs(obs-float(exact))<=float(bound)+3e-9);C["positive_physical_width_jet_quadratures_vs_full_words"]+=1
# Exact actual bare p-adic canonical sum grouped by levels, using compact tent on arithmetic progressions in O(n).
def sumsq(a,b):return (b*(b+1)*(2*b+1)-(a-1)*a*(2*a-1))//6 if b>=a else 0
def prog(N,t):
    def part(a,b,base,slope):
        if a>b:return 0
        nn=b-a+1;s1=nn*(a+b)//2
        return F(16*(nn*base*base+2*base*slope*s1+slope*slope*sumsq(a,b)),N*N)
    l=(5*N)//(4*t)+1;m=(3*N)//(2*t);h=(7*N)//(4*t)
    return part(l,m,-5*N,4*t)+part(m+1,h,7*N,-4*t)
B41=F(157511996,7245215)
for n in range(1,19):
    N=41**n;e=prog(N,1)
    for j in range(1,n+1):e+=(41**(2*j)-41**(2*j-2))*prog(N,5*41**(j-1))
    v=e/(N*N);ck(v>20 and abs(v-B41)<F(30,N));C["exact_native_bare_canonical_clock_sums"]+=1
# Direct Matérn integration, normalized by 2L p_u(H), all-width and far asymptotics. Adaptive u extremely small to extremely large.
mp.mp.dps=62
for H in map(mp.mpf,('1e4','1e9','1e20')):
 for rel in map(mp.mpf,('1e-13','.01','1','1.7320508075688772935','1e7','1e15')):
  u=H*rel;L=H**mp.mpf('.23')
  ratio=mp.quad(lambda z:((u*u+H*H)/(u*u+(H+z*L)**2))**2,[-1,1])/2
  ck(abs(ratio-1)<10*(L/H)**2);ck(0<2*rel**3/(1+rel**2)**2<=3*mp.sqrt(3)/8+mp.mpf('1e-40'))
  C["all_width_remote_positive_density_and_sharp_scale_controls"]+=1
print(json.dumps(dict(**C,status="PASS",scope="Exact finite wedge, repeated-width and native finite tail checks. Not a proof by computation of the arithmetic or the limit of the physical pin."),indent=2,sort_keys=True))
