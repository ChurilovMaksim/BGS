"""Independent exact native bare group replay of 31188025 + precursor algebra.
Do not interpret the deliberately arbitrary invariant test amplitudes as W6 coefficients.
"""
from pathlib import Path
from collections import Counter,deque
from math import gcd,isqrt
from itertools import product
import numpy as np, hashlib,json
here=Path(__file__).resolve().parent
src=here.parent.parent/'neumann_20270101/native_noncommon/hard'
pins={'native_once_counted_all_relative_half_clock_w6_flights.md':'3118802564198a70706fd2ba69d72d3d7f65db22db6356b0fd708cdaae256abd','native_all_target_relative_contact_signed_column_total_variation.md':'25b897626953563968ba19a9ec35b2bc2e1d1b72ddde815f6bd66439097836b9','native_single_free_deck_plancherel_and_radical_pairing.md':'45155cdeae7d04c692f6cd092f5a84d2d6eb4bb5a04d8593145b7446b593d407','native_distinct_homoclinic_graph_joint_pin_obstruction.md':'2dfe551a108d9951b2e854a29bdc3cfa1d50b327f1be2fc76e3be8248f562519'}
if any(hashlib.sha256((src/k).read_bytes()).hexdigest()!=v for k,v in pins.items()):raise RuntimeError('source pin')
C=Counter();examples=[];badcos=0;badonce=0;twisted=0;negend=0
def check(key,cond,num=1):
 if not cond: raise ArithmeticError(key)
 C[key]+=int(num)
def near(key,a,b,tol=1e-8):
 check(key,np.max(np.abs(np.asarray(a)-np.asarray(b)))<=tol*(1+np.max(np.abs(b))))
I=(1,0,0,1);S=(3,4,2,3);A={}
def mat(X,Y):return (X[0]*Y[0]+X[1]*Y[2],X[0]*Y[1]+X[1]*Y[3],X[2]*Y[0]+X[3]*Y[2],X[2]*Y[1]+X[3]*Y[3])
def act(X,v):return X[0]*v[0]+X[1]*v[1],X[2]*v[0]+X[3]*v[1]
def power(m):
 X=I
 for k in range(m):X=mat(X,S)
 return X
def diff(X):return X[0]-1,X[1],X[2],X[3]-1
def adj(X):return X[3],-X[1],-X[2],X[0]
def det(X):return X[0]*X[3]-X[1]*X[2]
def group(m):
 X=diff(power(m));D=abs(det(X));a=adj(X);u=(a[0],a[2]);v=(a[1],a[3]);q=deque([(0,0)]);S0={(0,0)}
 while q:
  x=q.popleft()
  for g in (u,v):
   y=((x[0]+g[0])%D,(x[1]+g[1])%D)
   if y not in S0:q.append(y);S0.add(y)
 check('complete_group_det',D==len(S0))
 return D,sorted(S0),u,v
def center(x,D):return tuple((a+D//2)%D-D//2 for a in x)
def orbit(v,D,m):
 out=[]
 for _ in range(m):
  out.append(center(v,D))
  v=act(S,v);v=(v[0]%D,v[1]%D)
 return out
def rec(bits,u):
 n=len(bits)
 if all(bits):return ((0,n),)
 res=[]
 for j in range(n):
  if bits[j] and not bits[j-1]:
   d=1
   while bits[(j+d)%n]:d+=1
   if d>=u:res.append((j,d))
 return tuple(res)
def sign_sqrt(a,b):                    # exact sign(a+b sqrt(2))
 if a==0:return (b>0)-(b<0)
 if b==0:return (a>0)-(a<0)
 if (a>0)==(b>0):return 1 if a>0 else -1
 c=a*a-2*b*b
 return ((c>0)-(c<0))*(1 if a>0 else -1)
def striptest(n,R):
 # strict margins |n_q-sqrt2 n_p|<2, |n_q+sqrt2 n_p|<2 lambda^R, lambda^R=c+d sqrt(2).
 X=power(R);cc,dd=X[0],X[2]
 return all(sign_sqrt(2-s*n[0],s*n[1])>=0 and sign_sqrt(2*cc-s*n[0],2*dd-s*n[1])>=0 for s in (-1,1))
for m in range(1,7):
 D,V,g1,g2=group(m);idx={x:i for i,x in enumerate(V)}
 M=diff(power(m));P=[power(i) for i in range(m+1)]
 values=np.array(V,dtype=np.int64);keys=values[:,0]*D+values[:,1];order=keys.argsort()
 def lookup(ar):
  k=(ar[...,0]%D)*D+ar[...,1]%D
  return order[np.searchsorted(keys[order],k)]
 dates=np.stack([lookup(values@np.array(X).reshape(2,2).T) for X in P])
 full=np.ones((m+1,D),dtype=bool);lng=[];fr=[]
 for it,v in enumerate(V):
  o=orbit(v,D,m)
  bits=[act(S,x)==y for x,y in zip(o,o[1:]+o[:1])]
  if it and any(a==-D//2 for x in o for a in x):
   # Ties included in the half-open guard, not rounded floating point.
   C['centered_boundary_orbits']+=1
  rs=rec(bits,1);lng.append(max((l for _,l in rs),default=0))
  fr.append([sum(l for _,l in rec(bits,u)) for u in range(1,m+1)])
  for l in range(1,m+1):
   end=act(P[l],o[0]);f=all(-D//2<=c<D//2 for c in end)
   full[l,it]=f
   check('exact_half_open_endpoint_implies_all_edges',f==all(bits[:l]))
   if not f and all(-D//2<=c<=D//2 for c in end):negend+=1
   if f:
    q=act(M,o[0]);check('winding_integer',q[0]%D==q[1]%D==0)
    n=(q[0]//D,q[1]//D)
    check('oriented_exact_quadratic_strip',striptest(n,m-l))
 for u in range(1,m+1):
  masks=np.array(lng)>=u;masks[0]=False
  frag=np.asarray(fr)[:,u-1];check('fragmentation_vs_single',all(0<=frag[i]<=m and (frag[i]>=u)==(i==0 or bool(masks[i])) for i in range(D)),D)
  for d in range(1,m):
   g=gcd(m,d);pg=tuple(sum(X[i] for X in P[:m:g]) for i in range(4))
   PV=lookup(values@np.array(pg).reshape(2,2).T)
   H=lookup(values[dates[d]]-values)
   check('quotient_kernel_equals_shift_image',set(np.where(PV==idx[(0,0)])[0])==set(H))
   Gg=abs(det(diff(power(g))))
   check('primitive_projection_is_onto',len(set(PV))==Gg and np.all(np.bincount(PV)[np.bincount(PV)!=0]==D//Gg))
   num=Counter(PV[np.where(masks)[0]]);predict=Gg*sum(v*v for v in num.values())
   naive=Gg*int(masks.sum())**2
   badcos+=naive>predict
   if m<=4:
    # Direct actual (x,y) test; never look at quotient or component labels in counting.
    got=0
    for i in range(0,D,96):
     yy=values[i:i+96,:,None];ww=values[dates[d,i:i+96],:,None]
     x=values.T[None,:,:]
     z=lookup((x-yy).transpose(0,2,1));zp=lookup((x-ww).transpose(0,2,1))
     got+=int((masks[z]&masks[zp]).sum())
    check('true_joint_all_pairs_matches_fibre_formula',got==predict,D*D)
   if u>m//2 and m>=4:examples.append((m,u,d,g,int(masks.sum()),max(num.values(),default=0),predict,naive))
  if m<=4:
   # Exact source multiplicity vs one count, original overlaps including repeat displacements.
   allsh=np.zeros((D,D),dtype=np.int16)
   for i in range(m):
    for st in range(0,D,96):
     yy=values[dates[i,st:st+96]]
     allsh[st:st+96,:]+=masks[lookup(values[None,:,:]-yy[:,None,:])]
   kp=allsh[allsh>=2].astype(np.int64)
   check('arbitrary_record_linearization_error_cap',not len(kp) or np.max(1+kp-2*kp*(kp-1))<=0)
   badonce+=int(np.sum(allsh)-np.count_nonzero(allsh)>0)
 # True pulse graph and independent reroot uniqueness on native finite G and actual K_41.
 pulse=act(adj(M),(0,1));sig=1 if det(M)>0 else -1;v=(sig*pulse[0]%D,sig*pulse[1]%D);vv=idx[v]
 Kmask=np.all((41*values)%D==0,axis=1)
 check('actual_41_radical_subgroup',int(Kmask.sum())<=41**2)
 if m==5:check('first_native_nontrivial_41_radical',int(Kmask.sum())==41**2)
 if m>=2:
  check('pulse_least_period',len(set(dates[:m,vv]))==m)
  zidx=dates[1,lookup(values+np.array(v))]
  R=np.ones(D,dtype=int);viol=np.zeros(D,dtype=bool);equal=np.zeros(D,dtype=bool)
  for i,j in product(range(m),repeat=2):
   if i==j==0:continue
   X=dates[i,zidx];Y=dates[j]
   R+=dates[1,lookup(values[Y]+np.array(v))]==X
  for i,j in product(range(m),repeat=2):
   X=dates[i,zidx];Y=dates[j]
   viol|=Kmask[lookup(values[X]-values[Y])]
   equal|=X==Y
  primitive=np.ones(D,dtype=bool)
  for i in range(1,m):primitive&=dates[i]!=np.arange(D)
  good=primitive&primitive[zidx]&(~viol)&(~equal)&(R==1)
  check('exact_unique_root_count_on_good',np.all(R[good]==1))
  count=0
  for it,w in enumerate(V):
   if not good[it]:continue
   kw=(5,-3);freq=(2*kw[0]+2*kw[1],4*kw[0]+2*kw[1]) # (S^t-I)k
   z=V[zidx[it]];Sv=act(S,v)
   lhs=kw[0]*(z[0]-w[0])+kw[1]*(z[1]-w[1])
   rhs=(kw[0]*Sv[0]+kw[1]*Sv[1])+freq[0]*w[0]+freq[1]*w[1]
   if (lhs-rhs)%D:raise ArithmeticError('opposite pin orientation')
   if ((lhs-rhs)+2*(freq[0]*w[0]+freq[1]*w[1]))%D:twisted+=1
   count+=1
  check('true_homoclinic_shift_opposite_pin',True,count)
  examples.append(('pulse',m,D,int(Kmask.sum()),int(good.sum()),int(R.max())))
 # Finite Fourier on G (not a single cyclic Z/D model), fixed output-independent target mark.
 if m<=3:
  reps={}
  for a in range(D):
   for b in range(D):
    k=((a*g1[0]+b*g1[1])%D,(a*g2[0]+b*g2[1])%D)
    if k not in reps:reps[k]=(a,b)
  F=np.exp(2j*np.pi*((np.array(list(reps.values()))@values.T)%D)/D)
  near('dual_orthogonality',F@F.conj().T,D*np.eye(D));check('correct_two_generator_dual',F.shape==(D,D))
  # Honest arbitrary complex arrays for testing finite harmonic identities only.
  c=(1+(np.arange(D)%7))*np.exp(.137j*np.arange(D)**2)/9
  beta=(2+np.arange(D)%9)*np.exp(.335j*np.arange(D))/15
  rho0=F[(D//3+1)%D];v0=c*beta.conj();Y=F@(rho0*v0)
  near('true_finite_output_Parseval',np.mean(abs(Y)**2),np.sum(abs(v0)**2))
  for ds in (2,4,7,41):
   K=np.where(np.all((ds*values)%D==0,axis=1))[0]
   Hh=np.where(np.max(np.abs(F[:,K]-1),axis=1)<1e-8)[0];seen=set();rhs=0
   for i in range(D):
    if i in seen:continue
    ix=lookup(values[K]+values[i]);seen.update(map(int,ix));rhs+=abs(sum(rho0[ix]*v0[ix]))**2
   near('annihilator_fibres_before_absolute_square',np.mean(abs(Y[Hh])**2),rhs)
 nearstart=0
# Long actual fixed points for pulse n0, all carry orientations incl seam; no numerical approximations.
for m in (13,19,32,47,85,127,231):
 M=diff(power(m));D=abs(det(M));v=tuple(((-1 if det(M)<0 else 1)*z)%D for z in act(adj(M),(0,1)))
 o=orbit(v,D,m);bits=[act(S,x)==y for x,y in zip(o,o[1:]+o[:1])]
 r=rec(bits,1);k=max(k for _,k in r)
 check('lifted_pulse_nearly_whole_genuine_clock',k>=m-5 and len(set(o))==m)
 for u in (1,max(1,m//4),m-5,m-2,m):
  rt=rec(bits,u);D0=sum(k for _,k in rt)
  check('nonmonotone_endpoint_guard',0<=D0<=m and (bool(rt)==(k>=u)))
check('wrong_fibre_multiplicity_negative',badcos>10)
check('once_multiplicity_is_not_union',badonce>3)
check('wrong_deck_orientation_negative',twisted>500)
check('closed_upper_face_trap',negend>5)
print(json.dumps({'pinned':list(pins.values()),'total':sum(C.values()),'controls':dict(C),'distinct_negative_witnesses':[badcos,badonce,twisted,negend],'examples':examples,'scope':'exact actual bare torus groups through m=6 and selected m=231; full signed high-clock W6 estimates analytic; finite Fourier amplitudes deliberately synthetic.'},sort_keys=True))
