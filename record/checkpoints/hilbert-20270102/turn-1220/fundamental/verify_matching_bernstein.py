"""Finite exact-structure Riemann grid projected ensembles and arbitrary weighted graphs."""
import json, math, itertools
import numpy as np
from fractions import Fraction
rng=np.random.default_rng(4117020984)
def ck(ok):
 if not ok: raise ArithmeticError("finite matching Bernstein check")
def coloring(edges, copies):
 n=max((max(e) for e in edges),default=-1)+1; incident=[set() for _ in range(n)]; deg=[0]*n
 col=[]
 for k,(i,j) in enumerate(edges):
  for _ in range(copies[k]):
   c=0
   while c in incident[i] or c in incident[j]: c+=1
   while c>=len(col): col.append([])
   col[c].append(k)
   for v in set((i,j)):
    incident[v].add(c); deg[v]+=1
 for layer in col:
  g=[z for k in layer for z in set(edges[k])]
  ck(len(set(g))==len(g))
 ck(len(col)<=2*max(deg,default=0))
 ck(all(sum(i in c for c in col)==x for i,x in enumerate(copies)))
 return col
graphs=0; matching_ineq=0; holder=0; orientations=0; actual_bands=0
worst_product=0.; worst_holder=0.; worst_band=0.; smallest_signed_bad=1.0
for b in range(1,16):
 for _ in range(26):
  e=[(i,j) for i in range(b) for j in range(i,b) if rng.random()<.54]
  a=rng.random(len(e))*1.5
  for Q in (1,2,5,11):
   k=(Q*a).astype(int).tolist()
   cc=coloring(e,k); G=max((sum(v for z,v in zip(e,a) if i in z) for i in range(b)),default=0)
   ck(len(cc)<=2*Q*G+1e-12); graphs+=1
for B,grid,n in [(3,6,2),(4,8,2),(4,8,3),(5,10,3),(5,10,4),(6,12,4)]:
 subs=np.array(list(itertools.combinations(range(grid),n)))
 mode=np.arange(n)
 unit=np.exp(2j*np.pi*np.arange(grid)[:,None]*mode[None,:]/grid)/np.sqrt(grid)
 prob=np.abs(np.linalg.det(unit[subs,:]))**2; ck(abs(prob.sum()-1)<2e-13)
 prob/=prob.sum(); masks=np.zeros((len(subs),grid)); masks[np.arange(len(subs))[:,None],subs]=1
 cell=np.arange(grid)*B//grid
 for j in range(14):
  A=rng.normal(size=(grid,grid))
  edges=[(i,k) for i in range(B) for k in range(i,B)]
  a=[]; y=[[],[]]
  for i,k in edges:
   I=np.flatnonzero(cell==i); J=np.flatnonzero(cell==k)
   P=A[np.ix_(I,J)] + (A[np.ix_(J,I)].T if i!=k else 0)
   aa=max(np.max(abs(P)),.001); a.append(aa)
   for s in (0,1):
    Pn=np.maximum(P*(1 if s==0 else -1),0)/aa
    y[s].append(np.einsum("ob,bd,od->o",masks[:,I],Pn,masks[:,J]))
  y=np.array(y); a=np.array(a); yc=y-np.einsum("seo,o->se",y,prob)[:,:,None]
  full=np.einsum("ob,bd,od->o",masks,A,masks)
  ck(np.max(np.abs(full-a@(y[0]-y[1])))<1e-12);orientations+=1
  for Q in (1,3):
   copies=(Q*a).astype(int).tolist(); colors=coloring(edges,copies); M=len(colors)
   if not M: continue
   for sign in (0,1):
    percol=[]
    for group in colors:
     items=yc[sign,group,:]; percol.append(np.sum(items,axis=0)/B)
     for t in (-.7,-.11,.25,.8):
      factors=np.exp(t*items)
      lhs=prob@np.prod(factors,axis=0); rhs=float(np.prod(factors@prob))
      ratio=float(lhs/rhs-1);worst_product=max(worst_product,ratio)
      ck(ratio<2e-12);matching_ineq+=1
    percol=np.array(percol)
    for t in (-.41,.4):
     lhs=np.log(prob@np.exp(t*np.sum(percol,axis=0)/Q))
     rhs=np.log(np.exp((t*M/Q)*percol)@prob).mean()
     worst_holder=max(worst_holder,float(lhs-rhs));ck(lhs<=rhs+1e-12);holder+=1
 angles=2*np.pi*subs/grid
 for weight in (lambda x:np.maximum(4-16*abs(x-1.5),0)**2,lambda x:np.cos(x*3.1)*(1-np.cos(x*2))):
  m=np.arange(1,3*n+1); w=weight(m/n)
  direct=(abs(np.exp(1j*angles[:,:,None]*m).sum(axis=1))**2@w)/n**2
  dif=(angles[:,:,None]-angles[:,None,:])
  spatial=np.cos(dif[:,:,:,None]*m)@w/n
  err=np.max(abs(direct-spatial.sum(axis=(1,2))/n));worst_band=max(float(err),worst_band)
  ck(err<1e-11);actual_bands+=len(subs)
# Hard negative controls: two disjoint signed scores can have POSITIVE covariance even for projection DPP of one point.
for t in (.1,.5,1.1,2.1):
 n0=np.array([0.,1.]); n1=1-n0
 L=np.exp(t*(n0-n1)).mean(); R=np.exp(t*n0).mean()*np.exp(-t*n1).mean()
 ck(L>R);smallest_signed_bad=min(smallest_signed_bad,float(L/R-1))
# Absence of the row-degree bound really matters. Independent centre Bernoulli and deterministic leaves.
for n in (10,30,75,220):
 sigma2=(1-1/n)**2/4
 ck(sigma2>0.20 and n*sigma2>2)
# For an iid Poisson(1) diagonal score, E exp(t n_i^2)=infinity at every t>0: late consecutive summand ratios diverge.
for T in (Fraction(1,10),Fraction(1,3),Fraction(1,2),Fraction(5,2)):
 k=1000
 ck(float(T)*(2*k+1)-math.log(k+1)>20)
print(json.dumps({"weighted_graph_colorings":graphs,"position_dependent_projection_dpp_NA_mgf":matching_ineq,
 "weighted_holder_mgf":holder,"signed_full_matrix_orientation_checks":orientations,"actual_grid_spectral_band_identities":actual_bands,
 "largest_NA_relative_roundoff":worst_product,"largest_holder_roundoff":worst_holder,
 "maximum_fourier_pair_reconstruction_error":worst_band,"smallest_wrong_signed_NA_strict_relative_violation":smallest_signed_bad,
 "weighted_degree_star_counterexamples":4,"poisson_squared_exponential_counterexamples":4},indent=2,sort_keys=True))
