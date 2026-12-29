"""Frame/LP controls for full signed channel reproduction, with noncentral
finite laws, exact rational qubit rotations and 4th-moment loop checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools, math, collections, json
import numpy as np
from scipy.optimize import linprog
ct=collections.Counter();rg=np.random.default_rng(744157)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def parity(s):return (-1)**sum(s[i]>s[j] for i in range(len(s)) for j in range(i+1,len(s)))
def rat_inverse(A,y):
 n=len(y);M=[list(row)+[u] for row,u in zip(A,y)]
 for k in range(n):
    j=next(j for j in range(k,n) if M[j][k]);M[k],M[j]=M[j],M[k]
    v=M[k][k];M[k]=[x/v for x in M[k]]
    for j in range(n):
     if j!=k:
      v=M[j][k];M[j]=[x-v*w for x,w in zip(M[j],M[k])]
 return [row[-1] for row in M]
def quat_h(w,x,y,z):
 N=w*w+x*x+y*y+z*z
 return [Q(v,N) for v in [w*w+x*x-y*y-z*z,2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),w*w-x*x+y*y-z*z,2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),w*w-x*x-y*y+z*z]]
group=[]
for perm in itertools.permutations(range(3)):
 for sig in itertools.product([-1,1],repeat=3):
    if parity(perm)*math.prod(sig)==1:
     group.append([Q(1)]+[Q(sig[i]) if j==perm[i] else Q(0) for i in range(3) for j in range(3)])
assert len(group)==24
for ratios in [[1]*24,[1+j%4 for j in range(24)],[2+(j*j+3*j)%7 for j in range(24)]]:
 ps=[Q(q,sum(ratios)) for q in ratios]
 G=[[sum(p*f[i]*f[j] for p,f in zip(ps,group)) for j in range(10)] for i in range(10)]
 if len(set(ratios))==1:
    assert all(G[i][j]==(Q(0) if i!=j else Q(1) if i==0 else Q(1,3)) for i in range(10) for j in range(10))
 for qu in [(1,0,0,0),(1,2,3,4),(1,3,-4,7),(9,2,1,-1)]:
    v=[Q(1)]+quat_h(*qu)
    a=rat_inverse(G,v);ww=[dot(a,f) for f in group]
    assert [sum(p*w*f[i] for p,w,f in zip(ps,ww,group)) for i in range(10)]==v
    assert sum(p*w*w for p,w in zip(ps,ww))==dot(a,v)
    Z=[1+dot(f[1:],v[1:]) for f in group]
    assert min(Z)>=0 and max(Z)<=4
    assert sum(p*w*z for p,w,z in zip(ps,ww,Z))==4
    if len(set(ratios))==1:assert ww==[1+3*(z-1) for z in Z]
    # Add an actual coefficient-null direction by subtracting its projection.
    aux=[Q((i*i+3*i)%9) for i in range(24)]
    rhs=[sum(p*w*f[i] for p,w,f in zip(ps,aux,group)) for i in range(10)]
    b=rat_inverse(G,rhs);delta=[x-dot(b,f) for x,f in zip(aux,group)]
    assert sum(p*w*v0 for p,w,v0 in zip(ps,ww,delta))==0
    assert sum(p*(w+v0)**2 for p,w,v0 in zip(ps,ww,delta))==dot(a,v)+sum(p*v0*v0 for p,v0 in zip(ps,delta))
    # Solve full minimax in addition to the distinct analytic L2 optimum.
    M=np.array(group,float).T*np.array(ps,float);V=np.array(v,float)
    eq=np.c_[M,np.zeros(10)]
    ineq=np.vstack((np.c_[np.eye(24),-np.ones(24)],np.c_[-np.eye(24),-np.ones(24)]))
    lp=linprog(np.r_[np.zeros(24),1.],A_ub=ineq,b_ub=np.zeros(48),A_eq=eq,b_eq=V,bounds=[(None,None)]*24+[(0,None)],method='highs')
    assert lp.success and np.max(abs(eq@lp.x-V))<3e-12
    t=math.log(2);lo=(4-t)/sum(float(p)*abs(float(z)-t) for p,z in zip(ps,Z))
    assert lp.fun>=lo-3e-12 and lp.fun<=float(max(map(abs,ww)))+3e-12
    if max(Z)<4:assert min(lp.x[:24])<0
    ct['exact_rational_noncentral_channel_targets']+=1
    ct['exact_rational_feature_constraints']+=10
    ct['independent_full_minimax_LPs']+=1
perms=list(itertools.permutations(range(4)))
for n in (2,3,4):
 x=rg.normal(size=(n,)*4)
 el=np.eye(n)/n
 # left and right trace projections, T has distinct HS trace-free factors.
 T=x.copy()
 T-=np.einsum('ij,kl->ijkl',el,np.trace(T,axis1=0,axis2=1))
 T-=np.einsum('ij,kl->ijkl',np.trace(T,axis1=2,axis2=3),el)
 T/=np.linalg.norm(T)
 assert np.linalg.norm(np.trace(T,axis1=0,axis2=1))+np.linalg.norm(np.trace(T,axis1=2,axis2=3))<1e-14
 for s in perms:
  for t in perms:
   keyed=[]
   for i in range(4):keyed.extend((T,[i,s.index(i),i+4,t.index(i)+4]))
   val=np.einsum(*keyed,[],optimize=True)
   if any(i==s[i] or i==t[i] for i in range(4)):assert abs(val)<2e-14;ct['fixed_loop_annihilations']+=1
   else:assert abs(val)<=1+1e-13;ct['loop_free_HS_contractions']+=1
 # Mutation: without partial trace removal, a norm-one tensor has the identity
 # diagram of size n^4, so a dimension-independent cone bound is no longer valid.
 bad=np.einsum('ij,kl->ijkl',np.eye(n),np.eye(n))/n
 assert abs(np.linalg.norm(bad)-1)<1e-15 and abs(np.einsum('iijj',bad)**4-n**4)<1e-10
for n in (47,48,100,1000):
 assert Q(23,n)<Q(1,2)
 ct['fourth_Weingarten_reserves']+=1
# Exact scalar median-law algebra with finite atoms; threshold weights need
# correction if noncentral, so a target-free class simplification is forbidden.
q=quat_h(1,2,3,4);f0=np.array(group,float)
zz=1+f0[:,1:]@np.array(q,float)
hh=np.sign(zz-math.log(2))
ps=np.array([1+i%4 for i in range(24)],float);ps/=sum(ps)
obs=(ps*hh)@f0[:,1:]
proj=obs-np.dot(obs,np.array(q,float))*np.array(q,float)/3
assert np.linalg.norm(proj)>.01
ct['noncentral_threshold_without_correction_countertest']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
