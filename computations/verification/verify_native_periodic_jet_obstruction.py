if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json, random
import mpmath as mp


def modes():
 c=defaultdict(lambda:[0,0]);
 for u,a in ((-7,-1),(0,2),(7,-1)):
  for v,b in ((-1,1),(0,2),(1,1)):
   for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
    z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
 c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
 c={(k,l):tuple((-1 if k*l%2 else 1)*z for z in v)for(k,l),v in c.items()if v!=[0,0]};assert len(c)==32;return c


def equilibrium():
 c=modes();qq=[];rs=[];ct=0
 for q,p in product((0,1),repeat=2): # q,p denote twice the physical grid coordinates.
  def jet(i,j):return tuple(sum(Q(x**i*y**j*z[t]*(-1 if (q*x+p*y)%2 else 1),4000)for(x,y),z in c.items())for t in (0,1))
  for ij in [(1,0),(0,1),(0,2),(1,1)]:assert jet(*ij)==(0,0);ct+=1
  qq.append(str(jet(2,0)[0]));dx=Q((1 if q==0 else -1)*(1+(-1 if p else 1)),2);dy=0
  # In particular the equilibrium Hamiltonian shear fixes the second column exactly at all strengths.
  for h in (Q(0),Q(1,10**80),Q(32,7),Q(-9,11)):
   DF=((3+4*h,4),(2+3*h,3));g0=(dx,dy);gF=(dx*DF[0][0],dx*DF[0][1]);fourpi_r=-(g0[0]*gF[1]-g0[1]*gF[0]);assert fourpi_r==(-4 if p==0 else 0);ct+=1
  rs.append(str(fourpi_r))
 return ct,qq,rs


def cycles():
 rng=random.Random(921404);good=bad=0;total=0
 for n in range(3,27,2):
  f=lambda x:((3*x[0]+4*x[1])%n,(2*x[0]+3*x[1])%n);pts=set(product(range(n),repeat=2));orb=[]
  while pts:
   z=min(pts);cy=[]
   while z in pts:cy.append(z);pts.remove(z);z=f(z)
   assert z==cy[0];orb.append(cy)
  for _ in range(3):
   h={x:Q(rng.randrange(-100,101),rng.randrange(1,17)) for cy in orb for x in cy};r={x:h[x]-h[f(x)]for x in h};jj={}
   for cy in orb:
    v=Q(0)
    for x in cy:jj[x]=v;v-=r[x]
    assert v==0;good+=1
   assert all(jj[x]-jj[f(x)]==r[x]for x in r)
   # Corrupt different periodic classes with opposite masses. Global mean remains zero, no cohomological solution.
   r[orb[0][0]]+=1;r[orb[-1][0]]-=1;assert sum(r.values())==0 and sum(r[x]for x in orb[0])==1 and sum(r[x]for x in orb[-1])==-1;bad+=1;total+=len(r)
 return good,bad,total


def native_packet_telescope():
 mp.mp.dps=112;j=mp.j;p=mp.pi;t=mp.mpf('1e-80');count=0;slack=mp.mpf(0);coe=modes()
 for n in (3,5,9):
  def W(a,b):
   T=mp.matrix(n)
   for x in range(n): T[x,(x+b)%n]=mp.exp(p*j*a*(2*x+b)/n)
   return T
  M=mp.matrix(n);A=mp.matrix(n)
  for (a,b),(u,v) in coe.items():A+=mp.mpc(u,v)*W(a,b)/4000
  for x,y in product(range(n),repeat=2):M[x,y]=mp.exp((2*p*j/n)*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n))/mp.sqrt(n)
  U=mp.expm(j*n*t*A)*M;B=W(0,1)*mp.expm(j*(W(1,0)+W(-1,0))/13);V=B*U
  assert mp.norm(U-M)>mp.mpf('1e-82')
  for a,b in ((0,0),(1,2),(-2,1)):
   G=mp.matrix([sum(mp.exp(-p*(x+n*l)**2/n)for l in range(-9,10))for x in range(n)]);G=W(a,b)*G;G/=mp.norm(G)
   X=G.copy();Y=G.copy();phase=1;budget=0
   for d in range(1,6):
    z=mp.exp(j*(a+2*b+d)/(d+4));X=U*X;Y=V*Y;budget+=mp.norm(B*X-z*X);phase*=z
    err=mp.norm(Y-phase*X);assert err<=budget+mp.mpf('1e-92') and abs(abs((G.H*Y)[0])-abs((G.H*X)[0]))<=budget+mp.mpf('1e-92');slack=max(slack,budget-err);count+=1
 return count,float(slack)


def run():
 ct,qs,rs=equilibrium();g,b,n=cycles();p,s=native_packet_telescope();return dict(exact_true_half_grid_equilibrium_jet_and_shear_checks=ct,qq_fourier_moments_in_unit_4pi_square=qs,exact_four_pi_times_first_obstruction=rs,finite_periodic_zero_sums_and_primitive_reconstructions=g,zero_global_mean_but_incompatible_periodic_examples=b,exact_grid_livsic_reconstruction_nodes=n,actual_tau_native_coherent_absolute_telescope_checks=p,largest_strict_origin_vector_telescope_slack=s,scope='Actual native fixed-point symbol and finite telescoping controls; no claim that finite matrix tests prove smooth Livsic, long-time cap, or BGS.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
