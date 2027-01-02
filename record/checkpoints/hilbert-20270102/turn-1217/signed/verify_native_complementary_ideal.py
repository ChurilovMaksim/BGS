"""Finite opposite-sector calibration and ideal scope guards."""
from fractions import Fraction as F
import numpy as np, math, json, argparse
from collections import Counter
import sympy as sp
from verify_foliated_corner import group,mi,power,mv
def ck(t,a):
 if not t:raise ValueError(a)
def go(c,fault):
 for m in (3,4):
  D,G=group(m);g=sorted(G);den=math.lcm(*[D//math.gcd(D,a,b) for a,b in g]);g=np.array(g)//(D//den)
  arr=np.empty((m,len(g),2),dtype=np.int64);arr[0]=g
  for i in range(1,m):arr[i]=(arr[i-1]@np.array([[3,-2],[-4,3]]))%den
  period=np.full(len(g),m)
  for i in range(m-1,0,-1):period[np.all(arr[i]==g,axis=1)]=i
  B0=np.zeros((den,den),dtype=bool)
  vv=(arr+den//2)%den-den//2
  ed=np.all(vv@np.array([[3,-2],[-4,3]])==np.roll(vv,-1,axis=0),axis=2)
  f=np.any(np.array([np.all(np.roll(ed,-i,axis=0)[:(m+1)//2],axis=0) for i in range(m)]),axis=0)&~np.all(ed,axis=0)
  B0[g[:,0],g[:,1]]=f
  A=mi(power(m));actions=[]
  for x,y in g.tolist():
   n,j=mv(A,(x,y));n//=den;j//=den
   actions.append(F(n*j*den+n*y-j*x,2*den))
  Q=math.lcm(*[(41*a).denominator for a in actions]);z=np.exp(2j*np.pi*np.arange(Q)/Q)
  e=np.array([int((41*a%1)*Q) for a in actions]);B=np.zeros(Q,dtype=np.int64);Dg=B.copy();R=B.copy();allg=B.copy()
  for i in range(len(g)):
   diff=(g[i]-arr)%den
   same=np.all(diff==0,axis=2).any(axis=0)
   pm=(period[i]==m)&(period==m)
   obs=B0[diff[:,:,0],diff[:,:,1]].any(axis=0)&~same&pm
   rr=(~obs if fault=='omit-direct' else ~obs&~same)
   dd=(e[i]-e)%Q
   for vec,ms in ((Dg,same),(B,obs),(R,rr),(allg,np.ones_like(rr))):
    vec+=np.bincount(dd[ms],minlength=Q)
   c['complete_physical_label_partitions']+=len(same)
  ck(np.array_equal(B+R+Dg,allg),'missing direct in true complement')
  ck(Dg[0]==sum(period) and sum(Dg[1:])==0,'same geometry is rational at zero')
  for M,e2 in [(41,1),(41**3,41**2),(41**5,41**4)]:
   za=z[(e2*np.arange(Q))%Q]
   K=sum((M*int(x))%den==0 and (M*int(y))%den==0 for x,y in g)
   P=np.dot(allg,za)/D;R0=np.dot(R,za)/D;Bv=np.dot(B,za)/D
   ck(abs(P-K)<2e-10,'bare full intensity not integer torsion')
   ck(abs(P-Dg[0]/D-Bv-R0)<2e-10,'exact affine closed-intensity relation')
   c['true_Gauss_D_and_complement_conjugates']+=1
 X,Y,R,S,T,U=sp.symbols('X Y R S T U')
 for c0 in (-3,1,7):
  for c1 in (-2,2,5):
   for j in (1,3,7,17,31):
    vals={R:c0-X,S:c1-Y,T:5,U:-2}
    h=(T-5)*(X+Y+R+S*T**j)+(U+2)*X**2*U**j+(R+X-c0)*(Y**2+T**j*U)+(Y+S-c1)*(X**2+T**j)
    ck(sp.expand(h.subs(vals,simultaneous=True))==0,'exact specialization ideal generators')
    h2=h+X**2*Y+R**2
    ck(sp.Poly(h2.subs(vals,simultaneous=True),X,Y).total_degree()==3,'unbounded observation degree confused hidden degree')
    c['observation_polynomial_substitutions']+=2
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--fault',choices=('omit-direct',));args=p.parse_args()
 c=Counter();go(c,args.fault);print(json.dumps(dict(sorted(c.items())),indent=2))
