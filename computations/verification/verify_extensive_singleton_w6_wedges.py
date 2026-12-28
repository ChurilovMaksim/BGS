#!/usr/bin/env python3
"""True twisted native geometric sectors and histogram/triangular algebra. No asymptotic inference from small dimensions."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from collections import defaultdict, Counter, deque
from functools import lru_cache
import itertools, json, math
import mpmath as mp
mp.mp.dps=106
cc=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cc[s]+=1
def fm(t):return mp.mpf(t.numerator)/t.denominator
@lru_cache(maxsize=50000)
def root(t):return mp.exp(2j*mp.pi*fm(t))
def E(t):return root(Q(t)%1)
L=(3,-4,-2,3)
def mv(U,x):
 a,b,c,d=U;p,q=x;return a*p+b*q,c*p+d*q
def matmul(U,V):
 a,b,c,d=U;e,f,g,h=V;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def fixed(M):
 a,b,c,d=M;D=abs(a*d-b*c);rg=[(d%D,(-c)%D),((-b)%D,a%D)];ok={(0,0)};q=deque(ok)
 while q:
  x,y=q.popleft()
  for k,l in rg:
   z=(x+k)%D,(y+l)%D
   if z not in ok:ok.add(z);q.append(z)
 ck(len(ok)==D,'complete_true_finite_group')
 return [(Q(x,D),Q(y,D)) for x,y in sorted(ok)]
def nt(t):a,b=t;return (3*a+2*b)%1,(4*a+3*b)%1
def nc(z):a,b=mv(L,z);return a%1,b%1
def orbit(z):
 o=[z];x=nc(z)
 while x!=z:o.append(x);x=nc(x)
 return min(o),len(o)
def F(x,y):return -(3*x*x-2*x*y+3*y*y)/8
def cs():
 r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),8:Q(-1,4),-8:Q(-1,4),6:Q(-1,4),-6:Q(-1,4)}
 c=Counter();c[7,0]=c[-7,0]=fm(Q(1,2))
 for k,v in r.items():
  u=fm(v);c[k,0]+=u/10
  for s in (-1,1):
   c[k+s,0]+=u*s/(200j);c[k,s]+=u*int((-1)**k)*(-3-4j*s)/1000
 c[0,0]-=fm(Q(1,10))
 return {k:v for k,v in c.items() if abs(v)>mp.mpf('1e-103')}
co=cs();N=3;P=3;tau=mp.mpf('1e-80');tol=mp.mpf('1e-92')
ck(sum(abs(v) for v in co.values())<2,'literal_plane_symbol_l1_generator_cap')
@lru_cache(maxsize=512)
def actual(t):
 al,si=t;al1,si1=nt(t);M=mp.matrix(N);A=mp.matrix(N)
 for i,j in itertools.product(range(N),repeat=2):
  y=(j+si)/N;x=(i+si1)/N
  M[i,j]=E(Q(3*N,8))/(2*mp.sqrt(N))*sum(E(N*F(x,y+l)-al*l) for l in range(4))
  A[i,j]=sum(a*E(k*(x+Q(v,2*N))-al1*((i+v)//N)) for (k,v),a in co.items() if (i+v)%N==j)
 ck(mp.norm(A.H-A)<tol and mp.norm(M.H*M-mp.eye(N))<tol,'actual_odd_interfibre_unitary_and_hermitian_kick')
 return (mp.eye(N)+1j*N*tau*A)*M,M,A
# Norm error of each linearized m-step trace; cyclic exact group Fourier inversion does not multiply this sup error.
ck(N*mp.exp(2*P*N*tau)*(2*P*N*tau)**2 < mp.mpf('1e-155'),'analytic_tau_squared_majorant_for_every_sector')
U0,_,A0=actual((Q(0),Q(0)));Ue=mp.expm(1j*N*tau*A0)*actual((Q(0),Q(0)))[1]
tr=lambda T:sum(T[i,i] for i in range(T.rows))
ptrue={k:tr(Ue**k) for k in range(1,P+1)}
Lpow=(1,0,0,1);orbs={};tj=defaultdict(dict);cover=0
for m in range(1,P+1):
 Lpow=matmul(Lpow,L);a,b,c,d=Lpow;R=(a-1,b,c,d-1);z=fixed(R);th=fixed((a-1,c,b,d-1));D=len(z);vals=[];bvals=[]
 for t in th:
  T=V=mp.eye(N);x=t
  for _ in range(m):
   U,M,A=actual(x);T=U*T;V=M*V;x=nt(x)
  ck(x==t,'complete_character_return_before_physical_mean')
  vals.append(tr(T));bvals.append(tr(V))
 for x in z:
  n=tuple(map(int,mv(R,x)));rr,j=orbit(x);orbs[rr]=j
  beta=sum(E(-al*n[0]-si*n[1])*s for (al,si),s in zip(th,vals))/D
  bare=sum(E(-al*n[0]-si*n[1])*s for (al,si),s in zip(th,bvals))/D
  if (m//j) in tj[rr]:ck(abs(tj[rr][m//j]-beta)<tol,'true_cyclic_repeated_monodromy_trace')
  tj[rr][m//j]=beta
  if abs(beta-bare)>mp.mpf('2e-82'):cover+=1
 ck(abs(sum(j*tj[r][m//j] for r,j in orbs.items() if m%j==0)-ptrue[m])<tol,'native_full_W6_primitive_repetition_identity_at_nonzero_tau')
ck(cover>20,'resolved_nonzero_coupling_in_actual_geometric_sectors')
def poly(t,k):
 pp=[{0:mp.mpf(1)}]
 for j in range(1,k+1):
  z=defaultdict(lambda:mp.mpc(0))
  for l in range(1,j+1):
   for r,a in pp[j-l].items():z[r]+=t[l]*a/j;z[r+l]-=t[l]*a/j
  pp.append(dict(z))
 return pp
def prod(a,b):
 z=defaultdict(lambda:mp.mpc(0))
 for r,x in a.items():
  for s,y in b.items():z[r+s]+=x*y
 return dict(z)
def Hkey(u,v):
 h=Counter()
 for i in u.keys()|v.keys():
  d=ds[i];j=u.get(i,0)-v.get(i,0)
  if j:h[(j,d)]+=1
 return tuple(sorted(h.items()))
ids=sorted(orbs);ds=[orbs[r] for r in ids]
pos=[[] for p in range(P+1)];pos[0]=[({}, {0:mp.mpf(1)})]
for i,r in enumerate(ids):
 d=ds[i];ar=poly(tj[r],P//d);old=[list(k) for k in pos]
 for p in range(P+1):
  for ids0,b0 in old[p]:
   for k in range(1,(P-p)//d+1):
    b1={d*x:v for x,v in ar[k].items()};u=dict(ids0);u[i]=k
    pos[p+d*k].append((u,prod(b0,b1)))
for p,rr in enumerate(pos):
 ref=poly(ptrue,p)[p]
 for r in range(p+1):
  ck(abs(sum(a.get(r,0) for _,a in rr)-ref.get(r,0))<tol,'literal_Fredholm_ratio_shore_vs_native_determinant_Newton')
raw=defaultdict(lambda:defaultdict(lambda:mp.mpc(0)))
for p,rr in enumerate(pos):
 for u,up in rr:
  for v,vp in rr:
   h=Hkey(u,v)
   for r,x in up.items():
    for s,y in vp.items():raw[h][p,r,s]+=x*mp.conj(y)
def kr(k):
 if k==0:return {(0,0):1}
 z=Counter()
 for j in range(k):
  for a,b in itertools.product((0,1),repeat=2):z[j+a,k-1-j+b]-=(-1)**(a+b)
 return z
norm=defaultdict(lambda:defaultdict(lambda:mp.mpc(0)))
for h,rr in raw.items():
 for (p,r,s),v in rr.items():
  for k in range(P-p+1):
   for (u,w),sg in kr(k).items():norm[h][p+k,r+u,s+w]+=sg*v
def mon(m,p,r,s,n):
 if p>m or n<r+s:return 0
 if n==r+s:return r*s
 return r*s*(p==m)+min(m-p,n-r-s)
def wedge(m,p,r,s,n):
 if p>m:return 0
 L=r+s
 return max(L-n,0)-max(n+p-L-m,0)+r*s*int(L==n or (p==m and L<n))
for h,ee in norm.items():
 if not h:continue
 M=sum(j*d*c for (j,d),c in h if j>0)
 ck(M==sum((-j)*d*c for (j,d),c in h if j<0),'actual_balanced_excess_histogram_both_shores')
 for cut in (0,1,2):
  hp=sum(d*c for (j,d),c in h if d>cut and j==1);hm=sum(d*c for (j,d),c in h if d>cut and j==-1)
  for (p,r,s),w in ee.items():
   if abs(w)>tol:ck(p>=M>=max(hp,hm) and max(r,s)<=p,'actual_normalized_histogram_support_each_shore')
 for p in range(P+1):
  for r in range(p+1):
   ck(abs(sum(ee.get((p,r,s),0) for s in range(p+1)))<tol and abs(sum(ee.get((p,s,r),0) for s in range(p+1)))<tol,'both_exact_source_margins_within_each_signed_histogram')
 for n in (1,2,3):
  for m in range(1,P+1):
   direct=sum(v*(r*s*int(p==m and r+s<=n)+(n-r)*(n-s)*int(r+s<n and p+n-r-s==m)) for (p,r,s),v in raw[h].items())
   resp=sum(v*mon(m,p,r,s,n) for (p,r,s),v in ee.items())
   wd=sum(v*wedge(m,p,r,s,n) for (p,r,s),v in ee.items())
   ck(abs(direct-resp)<tol and abs(resp-wd)<tol,'actual_signed_histogram_triangular_response_including_both_seams')
   if m>n:
    price=sum(v*wedge(m,p,r,s,n) for (p,r,s),v in ee.items() if 2*p>=min(2*(m-n),n))
    ck(abs(wd-price)<tol,'signed_macroscopic_wedge_degree_support_per_histogram')
# Exact sign of linear/quadratic expansion using synthetic small-complex matrix scalars, and every true primitive with a known square.
for r in ids:
 if 2 not in tj[r]:continue
 t,t2=tj[r][1],tj[r][2];T=mp.mpc('.32','.26');Tp=mp.mpc('-.41','.31');a=mp.mpc('1.02','.08');b=mp.mpc('.91','-.13');u=mp.mpc('.5','.31');v=mp.mpc('-.28','.4')
 q=2;d=ds[ids.index(r)];Y=T**d;Yp=Tp**d
 p2=poly(tj[r],q)[2];evalp=lambda P,x:sum(v*x**k for k,v in P.items())
 f=(1-Y)*t;g=(1-Yp)*mp.conj(t);L=u*a**d*f+v*b**d*g
 # Log(K/G) second coefficient: enumerate the six (k,l) total degrees 0,1,2, separately normalize G, compare oriented P2 identity.
 s2=(a*b)**d*f*g+a**(2*d)*evalp(p2,Y)+b**(2*d)*evalp({k:mp.conj(x) for k,x in p2.items()},Yp)
 qdirect=s2-(a*b)**d*f*g-L**2/2
 qind=(a**(2*d)*((1-Y**2)*t2+(1-Y)**2*t*t)+b**(2*d)*((1-Yp**2)*mp.conj(t2)+(1-Yp)**2*mp.conj(t)**2))/2-(u*a**d*f)**2/2-(v*b**d*g)**2/2-u*v*(a*b)**d*(1-Y)*(1-Yp)*abs(t)**2
 ck(abs(qdirect-qind)<tol,'actual_merged_doubles_and_absolute_mixed_square_log_with_two_singleton_radii')
 ck(abs(u*v*(a*b)**d*(1-Y)*(1-Yp)*abs(t)**2)>1e-6,'countercheck_omitting_unphased_mixed_square_fails')
# Exact integer counts of fully signed (j,d) profiles before balance versus the Euler product for the subexponential entropy estimate.
for M in range(1,33):
 dp=[1]+[0]*M
 for j in range(1,M+1):
  for d in range(1,M//j+1):
   for _ in range(2):
    for k in range(j*d,M+1):dp[k]+=dp[k-j*d]
 t=mp.mpf(M)**(-mp.mpf(1)/3);logp=-2*sum(mp.log(1-mp.exp(-t*j*d)) for j in range(1,M+1) for d in range(1,M//j+1))
 ck(mp.log(sum(dp))<=M*t+logp+tol,'complete_period_excess_histogram_entropy_not_number_of_orbits')
print(json.dumps({'checks':dict(sorted(cc.items())),'true_nonzero_rooted_changes':cover,'signed_histograms':len(raw)-1,'scope':'complete genuine odd dimension 3 sectors at nonzero literal tau via all-character inversion to certified first-order remainder below 1e-155; exact W6 histogram/ratio/response algebra, local log and entropy; no extrapolation or surviving phase estimate'},sort_keys=True))
