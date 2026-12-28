"""Independent finite centre interpolation, winding chart, and crossed twirl controls."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import pi
import json
import numpy as np
from scipy.linalg import expm
C=Counter();rng=np.random.default_rng(625)
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def tr(x):return np.trace(x)/len(x)
def op(x):return np.linalg.norm(x,2)
def Weyl(n,a,b):
    x=np.arange(n);W=np.zeros((n,n),complex);W[x,(x+b)%n]=np.exp(2j*pi*a*(x+b/2)/n);return W
def chars(x):return np.exp(2j*pi*np.remainder(x,1))
for n in (3,7,9,13,41):
  xs=np.arange(-n//2+1,n//2+1);j=np.arange(n)
  labels=np.array(list(product(xs,repeat=2)));W=np.array([Weyl(n,*a) for a in labels]);H=W.reshape(n*n,-1)
  A=cg(n);A/=op(A);D=cg(n);D/=op(D);a=H.conj()@A.ravel()/n;d=H.conj()@D.ravel()/n
  for t in ((.172,-.4999),(n-.03,2.25),(0.,2.),(-1./n,1./n),(.5,.5)):
    ph=chars(labels@np.array(t)/n);Am=(a*ph)@H;Dm=(d*ph)@H
    sx=chars(xs[:,None]*(t[0]-j[None,:])/n).mean(axis=0);sy=chars(xs[:,None]*(t[1]-j[None,:])/n).mean(axis=0)
    # In this orientation conjugation by W_{u,v} yields e((a v-b u)/N).
    Y=np.zeros((n,n),complex)
    for u,v in product(range(n),repeat=2):
        X=Weyl(n,-u,v)
        Y+=sx[v]*sy[u]*(X@A@X.conj().T)
    ck(op(Am.reshape(n,n)-Y)<2e-12,'fractional_interpolation_exact_physical_conjugations')
    ck(op(Am.reshape(n,n))<=sum(abs(sx))*sum(abs(sy))*op(A)+1e-12,'operator_norm_tariff_l1_not_HS_dimension')
    ck(abs(tr(Am.reshape(n,n)@Dm.reshape(n,n).conj().T)-tr(A@D.conj().T))<1e-12,'normalized_cross_fiber_HS_invariant')
    ck(max(sum(abs(sx)),sum(abs(sy)))<4*np.log(2*n),'logarithmic_1D_Dirichlet_tariff')
  if n>13:continue
  # Use actual non-bare native physical family at visible tau.
  x=np.arange(n);i,j=x[:,None],x[None,:]
  bare=chars((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n/n)/np.sqrt(n)
  q=x/n;g=lambda y:(1-np.cos(14*pi*y))*(1+np.cos(2*pi*y))
  G=np.diag(np.cos(14*pi*q)+g(q)/10*(1+.1*np.sin(2*pi*q))-.1).astype(complex)
  for b in (-1,1):G[x,(x+b)%n]=g(q+.5+b/(2*n))*(-3-4j*b)/1000
  U=expm(1j*n*.032*G)@bare
  avg=np.mean([X@A@X.conj().T for X in W],axis=0)
  ck(op(avg-tr(A)*np.eye(n))<2e-13,'true_composite_Weyl_twirl')
  for m in (1,3,7):
    Z=np.linalg.matrix_power(U,m)
    Xs=np.array([Z@Weyl(n,1,1),Z,Z@Z,Weyl(n,0,1),np.eye(n)])
    for X in Xs:
       L=np.array([np.trace(wa@X) for wa in W])
       L2=np.array([np.trace(A.conj().T@wa@D.conj().T@X) for wa in W])
       lhs=np.mean(L*L2.conj())
       rhs=tr(X@A@X.conj().T@D)
       ck(abs(lhs-rhs)<3e-13,'crossed_normalized_twirl_orientation_not_adjoint_swap')
       # finite distribution arbitrary, test exact upper Markov on low chord.
       # This does not pretend the physical sequence here is a uniform design.
    mass=np.abs(Xs.reshape(len(Xs),-1)@H.conj().T/n)**2
    ck(np.max(abs(mass.sum(axis=1)-1))<2e-12,'true_unitary_holonomy_comparator_mass')
    avg=mass.mean(axis=0);t=2*np.sin(pi*labels/n);g2=np.sum(t*t,axis=1)
    direct=[]
    for X in Xs:direct.append(sum(np.linalg.norm(Weyl(n,*e)@X-X@Weyl(n,*e))**2/n for e in ((1,0),(0,1))))
    direct=np.array(direct);ck(np.max(abs(direct-mass@g2))<3e-12,'actual_elementary_two_commutator_mass_formula')
    for s in (0.,.1,.4,.7,1.,2.,4.):
       p=np.mean(direct<=s*s+1e-24);good=(g2<=4*s*s+1e-24)
       ck(p<=4/3*avg[good].sum()+1e-12,'anti_centrality_from_coordinate_mass_bound')
# Exact midpoint lattice chart for every parity-even test without floating
# cancellation of enormous central powers.
B=((3,2),(4,3));Bi=((3,-2),(-4,3))
def mul(A,B):return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def sub(A,B):return tuple(tuple(a-b for a,b in zip(row,v)) for row,v in zip(A,B))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def neg(A):return tuple(tuple(-a for a in row) for row in A)
def inv(A):
    a,b=A[0];c,d=A[1];r=det(A);return ((F(d,r),F(-b,r)),(F(-c,r),F(a,r)))
def matv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
I=((1,0),(0,1));P=I;Q=I
for j in range(1,16):
    P=mul(B,P);Q=mul(Bi,Q);E=sub(mul(P,P),I);G=neg(inv(sub(P,Q)));G2=neg(mul(P,inv(E)))
    ck(G==G2 and abs(det(G))==F(1,abs(det(E))),'even_middle_chart_exact_lattice_area')
    if j<3:continue
    for R in (1,2,4,8):
        pts=set()
        for l in product(range(-R,R+1),repeat=2):
            x=matv(G,l);t=matv(E,x);ck(all(v.denominator==1 for v in t),'middle_shift_is_complete_compatible_twist')
            rec=matv(neg(mul(E,Q)),x);ck(rec==l,'exact_closed_box_inverse_integer_labels')
            pts.add(x)
        ck(len(pts)==(2*R+1)**2,'actual_parallelogram_winding_cardinality')
# Exact pressure-jet coefficient numerical bracket with decimal lower/upper pi.
lo=F(314159265358979323846,10**20);hi=lo+F(1,10**20)
coef=F(62677248488,32000000)
ck(19331<coef*lo*lo<coef*hi*hi<19332,'literal_prior_pressure_coefficient_interval')
# Pressure gap <9666e-160+2.5e-184 and χ>1.7.
ck((F(19332,2*10**160)+F(25,10**185))/(8*F(17,10))<F(1,10**157),'entropy_based_lower_horizon_cannot_reach_K')
print(json.dumps({'scope':'Finite algebra and exact lattice chart guards of 409f; no actual scalar spectral limit asserted','checks':C},sort_keys=True,indent=2))
