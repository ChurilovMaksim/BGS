if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
import json, math
import numpy as np
import scipy.linalg as sla

def modes():
 c=defaultdict(lambda:[0,0]);
 for u,a in ((-7,-1),(0,2),(7,-1)):
  for v,b in ((-1,1),(0,2),(1,1)):
   for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
    c[(l,u+v+k)][0]+=a*b*r;c[(l,u+v+k)][1]+=a*b*i
 c[0,7][0]+=2000;c[0,-7][0]+=2000;c[0,0][0]-=400
 c={x:tuple(y)for x,y in c.items()if y!=[0,0]};assert len(c)==32 and (0,0) not in c and tuple(map(sum,zip(*c.values())))==(3600,0);return c

def run():
 c=modes();n0=0;n1=1;ncase=0;quad_counts=[];ds=[(3,4,2,3),(3,-4,-2,3),(3,2,4,3),(3,-2,-4,3)]
 for j in range(1,62):
  n=n1;n0,n1=n1,6*n1-n0
  if j%2==0 or j<3:continue
  T=2*j;assert n%2==1
  for a,b,d,e in ds:
   def advance(v):return (a*v[0]+b*v[1],d*v[0]+e*v[1])
   def orb(v):
    seen=[];z=tuple(u%n for u in v)
    while z not in seen:
     seen.append(z);z=tuple(u%n for u in advance(z));assert len(seen)<=T
    assert z==seen[0] and T%len(seen)==0;return tuple(sorted(seen))
   O=defaultdict(lambda:[0,0]);
   for v,coef in c.items():
    o=orb(v);O[o][0]+=coef[0];O[o][1]+=coef[1]
   mass=sum(F(u*u+v*v,len(o)*4000**2) for o,(u,v)in O.items());assert mass>=F(81,100*32*T);ncase+=1
   if a==3 and b==4 and j in [9,13,17,21,25]:
    L=j//4;v=list(c);w=[]
    for _ in range(L):w+=v;v=[advance(z)for z in v]
    assert 4*max(max(abs(x),abs(y)) for x,y in w)<n
    ct=Counter((x+xx,y+yy)for x,y in w for xx,yy in w);quad=sum(k*ct.get((-x,-y),0)for(x,y),k in ct.items());assert quad>=len(w)**2;quad_counts.append([L,quad])
 n=35;T=6; x=np.arange(n); X,Y=np.meshgrid(x,x,indexing='ij'); inv8=pow(8,-1,n);inv2=pow(2,-1,n)
 M=np.exp((2j*np.pi/n)*((-inv8*(3*X*X-2*X*Y+3*Y*Y))%n))/np.sqrt(n); A=np.zeros_like(M)
 for (l,k),(u,v) in c.items():A[x,(x+l)%n]+=(u+1j*v)/4000*np.exp((2j*np.pi/n)*((k*(x+l*inv2))%n))
 assert np.linalg.norm(A-A.conj().T)<1e-12; P=np.linalg.matrix_power(M,T);assert np.linalg.norm(P-np.trace(P)/n*np.eye(n))<1e-11
 tw=[A];
 for _ in range(T-1):tw.append(M@tw[-1]@M.conj().T)
 B=sum(tw)/T;K=-sum(u*H for u,H in enumerate(tw))/T;assert np.linalg.norm((K-M@K@M.conj().T)-(A-B))<1e-11
 assert np.linalg.norm(B,'fro')**2/n>float(F(81,100*32*T));b=np.linalg.eigvalsh(B);PZ=float(np.mean(abs(b)>=math.sqrt(.81/(64*T))))
 eps=math.sqrt(T)/n;aa=sla.expm(1j*eps*A)@M;dd=sla.expm(1j*eps*B)@M;Q=sla.expm(1j*eps*K);op=np.linalg.norm(aa-Q@dd@Q.conj().T,2);assert op<=eps**2*(1+np.linalg.norm(K,2))**2*4
 phases=np.linalg.eigvals(aa);base=np.linalg.eigvals(M);motion=np.array([min(abs(np.angle(z/y))for y in base)*n for z in phases]);assert np.count_nonzero(motion>.01)>0
 return dict(actual_raw_mode_count=len(c),exact_orbital_variance_bounds=ncase,exact_no_wrap_signed_quartet_counts=quad_counts,physical_dimension=35,pell_tower_scale_T=T,actual_root_phases_above_point01_in_radian_spacing_units=int(np.count_nonzero(motion>.01)),joint_basis_fraction_above_proof_threshold=round(PZ,7),homological_conjugacy_error=round(float(op),10),scope='finite arithmetic and actual scalar family near t=0; not the fixed nonlinear pin')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
