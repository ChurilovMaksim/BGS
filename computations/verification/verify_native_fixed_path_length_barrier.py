if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json
import numpy as np
from scipy.linalg import expm,schur
from scipy.optimize import linear_sum_assignment
import mpmath as mp
from collections import defaultdict

def exact():
 cp=(F(-3,5),F(3,5));q0=[-F(784,5)+F(2,25)*r for r in cp];q1=[F(984,5)+F(98,25)*r for r in cp]
 assert all(r<0 for r in q0)and all(r>0 for r in q1) and sum(q1)/8==F(246,5) and abs(q0[0]-q0[1])/8==F(3,250)
 assert (F(246,5)-F(3,250))/2==F(12297,500)>24
 assert F(11,10)-F(9,20)>F(1,2)
 assert (F(1499,1000)-F(121,100))**2/F(4251,1000)>F(19,1000)
 assert (F(17,4)-F(1,10**65))/(F(3,2)+F(1,10**68))>F(282,100)
 assert (1+4*F(22,7)*F(53,1000))**2<F(282,100)
 mp.mp.dps=160;worst=mp.inf;ct=0
 for n in (41,41**3,41**31,41**59,41**61,41**102):
  for j in range(1,14):
   t=mp.mpf(j)/13*mp.mpf('1e-80');f=lambda x:1/(2*mp.sqrt(1-t*(mp.mpf(x.numerator)/x.denominator)*mp.pi/2));A=f(q0[0])-f(q0[1]);B=f(q1[0])+f(q1[1]);z=A*mp.exp(mp.j*9*n*t/10)+B*mp.exp(mp.j*(3*mp.pi*n/2-11*n*t/10));za=mp.mpf('0.9')*A*mp.exp(mp.j*9*n*t/10)-mp.mpf('1.1')*B*mp.exp(mp.j*(3*mp.pi*n/2-11*n*t/10));assert abs(za)>mp.mpf('.64') and abs(z)>1;v=(abs(z)-1)/(mp.pi*t);assert v>=mp.mpf(12297)/250-mp.mpf('1e-60');worst=min(worst,v);ct+=1
 return ct,mp.nstr(worst,14)
def projective_cost(X,Y):
 n=len(X);cand=(Y[:,None]-X[None,:]).ravel();best=math.inf
 for c in cand:
    D=abs((Y[None,:]-X[:,None]-c+.5)%1-.5);r,v=linear_sum_assignment(D);best=min(best,D[r,v].sum())
 return best
def true_mats(n):
 c=defaultdict(lambda:[0,0])
 for u,a in ((-7,-1),(0,2),(7,-1)):
  for v,b in ((-1,1),(0,2),(1,1)):
   for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
    z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
 c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
 x=np.arange(n);xx,yy=np.meshgrid(x,x,indexing='ij')
 M=np.exp((2j*np.pi/n)*((-pow(8,-1,n)*(3*xx*xx-2*xx*yy+3*yy*yy))%n))/np.sqrt(n);A=np.zeros_like(M)
 for (q,l),(u,v) in c.items():A[x,(x+l)%n]+=(u+1j*v)/4000*np.exp((2j*np.pi/n)*((q*(x+l*pow(2,-1,n)))%n))
 return A,M
def velocity():
 ct=wit=0;worst=0; rg=np.random.default_rng(4113)
 for n in (11,13,17,19,23):
    A,M=true_mats(n);assert abs(np.trace(A))<1e-13
    for t in (0.023,0.041,0.064,0.101):
        U=expm(1j*n*t*A)@M;V,X=schur(U,output='complex');a=np.diag(X.conj().T@A@X).real
        vv=n*n/(2*math.pi)*np.mean(abs(a-np.median(a)));zz=np.abs(np.trace(A@U))
        assert vv+1e-12>=n/(4*math.pi)*zz;assert abs(np.sum(np.diag(V)*a)-np.trace(A@U))<1e-12
        h=3e-8;yn=np.angle(np.linalg.eigvals(expm(1j*n*h*A)@U))/(2*np.pi);xn=np.angle(np.diag(V))/(2*np.pi)
        diff=projective_cost(xn,yn)/h;assert abs(diff-vv)<1.9e-4;worst=max(worst,abs(diff-vv));ct+=1
        Y=rg.random(n);cst=projective_cost(xn,Y)
        for m in (1,2,3,7):
            a0=abs(np.exp(2j*np.pi*m*xn).sum());b0=abs(np.exp(2j*np.pi*m*Y).sum());assert abs(a0-b0)<=2*np.pi*m*cst+1e-12;wit+=1
 return ct,wit,worst
def mesh():
 # scaled frequencies, true four-curvature coefficients, finite nonasymptotic proxy
 tau=.000011;rg=np.random.default_rng(22318);ct=0;sm=0
 for n in (101**3,109**3,127**3,149**3,191**3,223**3):
    left=2*tau/3;right=5*tau/6;step=math.pi/(12*n);nodes=[0.]
    while nodes[-1]<tau:nodes.append(min(tau,nodes[-1]+step*(.5+.5*rg.random())))
    nodes=np.array(nodes);phaseJ=int(np.ceil((2*n*left+np.pi*(n%4)/2)/np.pi));phaseK=int(np.floor((2*n*right+np.pi*(n%4)/2)/np.pi))
    ks=np.arange(phaseJ,phaseK+1);centers=(ks*np.pi-np.pi*(n%4)/2)/(2*n);ix=np.array([np.argmin(abs(nodes-x))for x in centers],dtype=int)
    assert np.all(np.diff(ix)>0) and np.all(abs(np.cos(2*n*nodes[ix]+np.pi*(n%4)/2))>=math.cos(math.pi/6)-1e-10)
    ct+=len(ks);sm+=len(nodes)
 return ct,sm
def main():
 a,b=exact();c,d,e=velocity();k,l=mesh();return dict(physical_stationary_weight_at_160_digits_checks=a,smallest_observed_first_harmonic_excess_over_pi_t=b,actual_native_projective_velocity_checks=c,largest_finite_difference_derivative_error=e,circular_rotation_optimized_harmonic_checks=d,prime_moment_and_curvature_rational_budgets=8,alternating_extrema_on_generic_fine_mesh=k,total_mesh_nodes=l,scope='Finite source coefficients, correct rotation-quotient metric derivative and mesh witnesses. No misinterpretation as growing endpoint distance or physical Sine law.')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
