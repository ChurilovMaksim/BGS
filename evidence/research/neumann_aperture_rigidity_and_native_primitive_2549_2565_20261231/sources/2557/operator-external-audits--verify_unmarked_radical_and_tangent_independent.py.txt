if not __debug__:raise RuntimeError('unoptimized verification required')
from fractions import Fraction as F
import numpy as np, itertools, math,json,hashlib,pathlib
from scipy.linalg import solve
root=pathlib.Path(__file__).resolve().parents[1]
src={'radical':('signed_giant62/native_unmarked_w6_arithmetic_radical_true_critical_crossover.md','358497db'),'tangent':('frontier/tangent-metric/planck_free_propagation_iff_no_measurable_tangent_metric_and_smooth_twists.md','d3280d8f')}
for key in list(src):
 f,h=src[key];z=hashlib.sha256((root/f).read_bytes()).hexdigest();assert z.startswith(h);src[key]=z
cnt={};neg={};eps={}
def ck(k,y):
 if not y:raise AssertionError(k)
 cnt[k]=cnt.get(k,0)+1
def err(k,x,tol=2e-8):
 eps[k]=max(eps.get(k,0),float(x));ck(k,x<tol)
def bad(k,y):
 if y:neg[k]=neg.get(k,0)+1
# Recover the entire RAW symbol from its sampled defining real trigonometric function, not an imported label table.
size=43
x=np.arange(size)/size;r=(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x));a0=np.arctan2(.8,-.6)
f=np.cos(14*np.pi*x)[:,None]+r[:,None]/10+(r*np.sin(2*np.pi*x))[:,None]/100+r[:,None]*np.cos(2*np.pi*x-a0)[None,:]/100-.1
ff=np.fft.fft2(f)/size**2
raw={}
for i,j in itertools.product(range(-size//2+1,size//2+1),repeat=2):
 z=ff[i%size,j%size]*4000; zz=complex(round(z.real),round(z.imag))
 err('raw_Fourier_table_from_position_function',abs(z-zz))
 if zz:raw[i,j]=zz
ck('finite_32_modes_centered',len(raw)==32 and (0,0) not in raw)
I=((1,0),(0,1));T=((3,2),(4,3));S=((3,-2),(-4,3))
def mul(A,B):return tuple(tuple(sum(A[k][h]*B[h][l] for h in range(2)) for l in range(2)) for k in range(2))
def mv(A,d):return tuple(sum(a*b for a,b in zip(row,d)) for row in A)
def subI(A):return tuple(tuple(A[i][j]-I[i][j] for j in range(2)) for i in range(2))
def power(A,n):
 out=I
 while n:
  if n&1:out=mul(out,A)
  n>>=1;A=mul(A,A)
 return out
ST=tuple(zip(*S));Tt=tuple(zip(*T));orbits=[]
unused=set(raw)
while unused:
 a=min(unused);ls=[d for d in raw if any(mv(power(b,k),a)==d for k in range(8) for b in (S,T))]
 orbits.append(ls);unused.difference_update(ls)
sum0=sum(abs(z)**2 for z in raw.values());nu=sum(abs(sum(raw[d] for d in o))**2 for o in orbits)
err('diagonal_integer_energy',abs(sum0-6603300),1e-8)
err('true_signed_orbital_energy',abs(nu-6603300+112),1e-8)
erho=lambda d,x,q:np.exp(2j*np.pi*((d[0]*x[0]+d[1]*x[1])%q)/q)
for q,mlist in ((41,[20,25,40,55]),(1681,[205])):
 for m in mlist:
  A=subI(power(T,m));det=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0]);C=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
  canon=lambda d:tuple(v%det for v in mv(C,d))
  for orig in ((0,0),(1,0),(0,7),(9,2),(25,11),(41,1),(82,41)):
   v=orig;K=I;Kwrong=I;Xs=[];freq={};wr={}
   for t in range(m):
    v=tuple(z%q for z in mv(ST,v));Xs.append(v)
    for d,alpha in raw.items():
     z=alpha*(1-erho(d,v,q))
     idx=canon(mv(K,d));freq[idx]=freq.get(idx,0)+z
     idx=canon(mv(Kwrong,d));wr[idx]=wr.get(idx,0)+z
    K=mul(S,K);Kwrong=mul(T,Kwrong)
   ck('chronological_true_character_closure',Xs[-1]==tuple(z%q for z in orig))
   # This single squared Fourier norm incorporates cyclic wrap, both relative shoulders, true complex coefficient phases.
   gram=sum(abs(z/4000)**2 for z in freq.values())
   ob=sum(abs(sum(raw[d]/4000 for d in o))**2*sum(abs(1-erho(o[0],x,q))**2 for x in Xs) for o in orbits)
   err('quotient_full_second_action_vs_lifted_orbit_weights',abs(gram-ob))
   bad('opposite_calendar_Gram_detected',abs(ob-sum(abs(z/4000)**2 for z in wr.values()))>1e-7)
   bad('all_radicals_not_pointwise_mean',abs(ob-2*m*nu/4000**2)>.1)
  for o in orbits:
   d=tuple(v%q for v in o[0]);f=d;freq=set()
   for _ in range(m):freq.add(f);f=tuple(z%q for z in mv(T,f))
   ck('genuine_raw_label_period_full',f==d and len(freq)==5*q//41)
   if q==41:
    grid=np.indices((q,q));arr=sum(np.exp(2j*np.pi*((a*grid[0]+b*grid[1])%q)/q) for a,b in freq)/len(freq)
    err('full_radical_average_exact_variance',abs(np.mean(abs(arr)**2)-1/len(freq)))
W=lambda q:sum(max(0,4-16*abs(F(5*k,q)-F(3,2)))**2 for k in range(q//4,7*q//20+2))
# Exact cubic count polynomial q^2 W(q) on q=1 mod40; interpolate 4 values and check many independent complete enumerations.
qs=[41,81,121,161]
def poly(x):
 return sum(F(q*q*W(q))*math.prod(F(x-j,q-j) for j in qs if j!=q) for q in qs)
for z in range(30):q=1+40*z;ck('full_counts_rational_quasipolynomial',poly(q)==q*q*W(q))
c0=poly(0);c3=(poly(3)-3*poly(2)+3*poly(1)-c0)/6;c2=(poly(2)-2*poly(1)+c0-6*c3)/2;c1=poly(1)-c0-c2-c3
res=(1-F(1,41**2))*sum(c*F(41)**(r-2)/(1-F(41)**(r-4)) for r,c in enumerate((c0,c1,c2,c3)))
ck('exact_undeformed_radical_all_layers',res==F(157511996,7245215))
for n in (11,21,31,43,61,83):
 j=np.arange(n);p=sum(np.exp(-np.pi*(j+z*n)**2/(2*n)) for z in range(-5,6));h=np.fft.fft(p)/n
 for m in (1,2,-3):
  v=.07*np.cos(2*np.pi*j/n)+.03*np.sin(4*np.pi*j/n)
  L=np.exp(2j*np.pi*m*n*(v[None,:]-v[(j[None,:]+j[:,None])%n]))
  ft=np.fft.fft(L,axis=1)/n
  corr=np.array([p@np.roll(p,-ix) for ix in j])
  direct=np.sum(p[:,None]**2*corr[None,:]*abs(ft)**2)/n
  DD=np.array([np.sum(np.roll(L,-ix,axis=1)*L.conj(),axis=1)/n for ix in j]).T
  val=np.sum(p[:,None]**2*abs(h)[None,:]**2*DD)
  err('true_nonlinear_twist_Egorov_without_formal_tangent_limit',abs(direct-val))
  bad('wrong_single_difference_instead_of_rectangle',abs(val-np.sum(p[:,None]**2*abs(h)[None,:]**2*L))>.05)
  ck('true_center_lag_integral_reality',abs(val.imag)<2e-11 and val.real>=0)
 # Gaussian tangent correlation at randomly conjugated parabolics and at genuine noncompact-uniform measurable coboundaries.
 rng=np.random.default_rng(n);kap=rng.normal(size=15);theta=rng.uniform(-np.pi,np.pi,len(kap))
 mats=np.array([np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])@np.diag([np.exp(k),np.exp(-k)]) for th,k in zip(theta,kap)])
 for ix,m0 in enumerate(mats):
  b=mats[(ix+1)%len(mats)];D=np.linalg.solve(b,m0);G=b.T@b
  err('unbounded_metric_tangent_coboundary_fibre_identity',np.linalg.norm(D.T@G@D-m0.T@m0))
  tr=2/np.sqrt(2+np.sum(D*D));actual=2/np.sqrt(np.linalg.det(np.eye(2)+D.T@D));err('Gaussian_fixed_clock_tangent_norm',abs(tr-actual))
ck('all_adverse_witnessed',len(neg)==3 and min(neg.values())>=4)
print(json.dumps({'status':'PASS','signed':src,'counts':cnt,'total':sum(cnt.values()),'negative':neg,'max_errors':eps},sort_keys=True,indent=2))
