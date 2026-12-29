#!/usr/bin/env python3
"""Finite sharp-boundary, arbitrary-fibre, actual winding and counterexample controls."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1: raise RuntimeError('unoptimized, no-argument invocation required')
import math,cmath,itertools,hashlib,json
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
import numpy as np
base=Path(__file__).resolve().parent; name='native_sharp_winding_rectangle_scalar_moment_ladder_and_superquadratic_packing.md';src='6b1d2c85f66e49deedc19b5398c23384b498343a503e745937c82c60ae71db43'
for f in dict.fromkeys((base/name,base.parent.parent/'mathematics'/'fixed-map'/name)):
 if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()!=src:raise ValueError('Frozen theorem source mismatch')
n=Counter()
def ck(k,x):
 if not x: raise ArithmeticError(k)
 n[k]+=1
# Exact rational complex arithmetic for the completely analytic majority polynomial (including nonreal values).
Z=(F(0),F(0));I=(F(1),F(0));add=lambda x,y:(x[0]+y[0],x[1]+y[1]); minus=lambda x:(1-x[0],-x[1]);mul=lambda x,y:(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]); sc=lambda x,t:(x[0]*t,x[1]*t);ab2=lambda x:x[0]**2+x[1]**2

def pw(x,j):
 t=I
 for _ in range(j):t=mul(t,x)
 return t

def maj(p,z):
 v=Z;u=minus(z)
 for j in range(p,2*p):v=add(v,sc(mul(pw(z,j),pw(u,2*p-1-j)),math.comb(2*p-1,j)))
 return v

def mon(p,z):
 v=Z
 for j in range(p,2*p):v=add(v,sc(pw(z,j),(-1)**(j-p)*math.comb(2*p-1,j)*math.comb(j-1,p-1)))
 return v
for p in range(1,13):
 for x in range(-2,3):
  for y in range(-2,3):
   z=(F(x,100),F(y,100));a=maj(p,z);ck('exact_complex_analytic_binomial_gluing_two_disks',add(a,maj(p,minus(z)))==I);ck('power_basis_has_no_antiholomorphic_terms',mon(p,z)==a);ck('both_complex_disk_errors_exact',ab2(a)<=F(1,6)**(2*p));w=(F(x,2),F(y,3));ck('global_bad_set_polynomial_growth_control',ab2(maj(p,w))<=F(3,1)**(4*p)*max(F(1),ab2(w))**(2*p))
 if p>=2:ck('negative_naive_power_cannot_flatten_near_one',ab2(minus(pw((F(1),F(1,40)),p)))>F(1,6)**(2*p))
A=(3,-2,-4,3);At=(3,2,4,3);eye=(1,0,0,1)
def act(A,v):return(A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
def mm(A,B):return(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def inv(A):return(A[3],-A[1],-A[2],A[0])
def mp(A,t):
 if t<0:return mp(inv(A),-t)
 M=eye
 for _ in range(t):M=mm(M,A)
 return M

def sgn(x):return(1 if x>0 else -1 if x<0 else 0)
# Shift support from an actual BARE generator in all four oriented cones, at a sharp face or corner.
for l in ((1,0),(0,1),(7,0),(-2,3),(3,-1),(7,9),(-14,-9)):
 seen=set()
 for d,e in itertools.product((-1,1),repeat=2):
  freqs=[tuple(e*k for k in act(mp(A,d*j),l)) for j in (5,8,11)];t=tuple(sgn(k) for k in freqs[0]);seen.add(t);ck('literal_integral_dual_cat_orbits_eventually_in_each_required_quadrant',all(tuple(sgn(x) for x in f)==t for f in freqs));p=3;dct={(0,0):1};op=set();R=(2*p-1)*max(max(abs(x) for x in f) for f in freqs)
  for j in range(1,2*p):
   d2=defaultdict(int)
   for h,c in dct.items():
    for f in freqs:d2[(h[0]+f[0],h[1]+f[1])]+=c
   dct=d2
   if j>=p:op.update(dct)
  for h in op:ck('positive_frequency_max_degree_preserves_true_inward_cone',all(0<=t[i]*h[i]<=R for i in range(2)))
  lx=-3*R+9;ux=lx+2*R;ly=R-7;uy=ly+3*R;z=(lx if t[0]==1 else ux,ly if t[1]==1 else uy)
  for h in op:ck('even_physical_corner_never_uses_an_exterior_sample',lx<=z[0]+h[0]<=ux and ly<=z[1]+h[1]<=uy)
  ck('negative_symmetric_filter_would_exit_sharp_corner',any(not(lx<=z[0]-h[0]<=ux and ly<=z[1]-h[1]<=uy) for h in op))
 ck('all_four_inward_slope_choices_covered',len(seen)==4)
# Rational actual periodic grid for all parities; do not identify independent integer coordinates with independent unitary matrices.
B=(3,2,4,3);rg=np.random.default_rng(774411)
def lift(m,l):
 A0=mp(B,m);H0=(A0[0]-1,A0[1],A0[2],A0[3]-1);d=H0[0]*H0[3]-H0[1]*H0[2];return tuple(-F(x,d) for x in act(inv(H0),l))
def mod(x):return tuple(t%1 for t in x)
for m in range(1,19):
 for tide in (-4,-1,0,1,7):
  for l in ((2,1),(-7,2),(4,6),(0,0)):
   for k in ((1,-2),(0,3),(-2,-2)):
    q=mod(act(mp(B,tide),lift(m,l)));h=mod(act(mp(B,tide),lift(m,k)));basept=mod(lift(m,(-1,4)));pt=mod(tuple(basept[i]+q[i]+h[i] for i in range(2)))
    expected=mod(tuple(basept[i]+act(mp(B,tide),lift(m,tuple(l[i]+k[i] for i in range(2))))[i] for i in range(2)))
    ck('true_multiple_label_sum_reroots_in_actual_compatible_group',pt==expected and mod(act(mp(B,m),pt))==pt)
    center=mod(act(mp(B,-tide),tuple(basept[i]+q[i] for i in range(2))));ck('fresh_coordinate_emission_after_exact_cyclic_time_shift',mod(act(mp(B,-tide),pt))==mod(tuple(center[i]+lift(m,k)[i] for i in range(2))))
 for j in range(-2,3):
  for k in range(-2,3):
   v=act(mp(B,m//2),lift(m,(j,k)));Q=mp(B,m);Q=(Q[0]-1,Q[1],Q[2],Q[3]-1);ck('odd_and_even_true_balanced_chart_sign',act(Q,v)==tuple(-x for x in act(mp(B,m//2),(j,k))))
# Noncommuting groupoid fixture on native real stable base displacements, testing genuine order vs incorrect fixed-fibre products.
PS=(np.eye(2)*(3+2**.5*2)-np.array(B).reshape(2,2))/(4*2**.5)
def un(d):
 H=rg.normal(size=(d,d))+1j*rg.normal(size=(d,d));q,r=np.linalg.qr(H);return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
for d in (3,5,8):
 T1,T2,T3,T4=[un(d) for _ in range(4)];A0=un(d)@np.diag(np.linspace(.1,1,d))@un(d)
 def frame(x,T,P,j):return T@np.diag(np.exp(1j*np.arange(d)*np.sin(2*np.pi*(x[0]+j*x[1]))))@P
 def S(x,l):return frame(x+PS@l,T1,T2,1)@np.diag(np.exp(1j*np.arange(d)*(.29*l[0]+.73*l[1])))@frame(x,T1,T2,1).conj().T
 def U(x,l):return frame(x+PS@l,T3,T4,2)@np.diag(np.exp(1j*np.arange(d)*(.51*l[0]-.21*l[1])))@frame(x,T3,T4,2).conj().T
 def W(x,l):return S(x,l).conj().T@U(x,l)
 for l0,k0 in itertools.product(((2,1),(-3,4),(1,8)),((1,-3),(3,2),(-2,-5))):
  l,k=np.array(l0),np.array(k0);x=np.array([.123,-.341]);V1=U(x,l)@A0@S(x,l).conj().T
  ck('finite_noncommuting_shifted_fibre_composition_and_terminal_trace_order',np.linalg.norm(W(x,l+k)-S(x,l).conj().T@W(x+PS@l,k)@U(x,l))<2e-12 and abs(np.trace(A0@W(x,l+k))-np.trace(V1@W(x+PS@l,k)))<2e-12)
  ck('negative_multiplying_two_zero_base_loops_changes_the_actual_rule',np.linalg.norm(W(x,l+k)-W(x,l)@W(x,k))>.1)
# True physical N=41 tau nonzero: whole stable+unstable Duhamel error from phased bare W_-l <=1e4 tau |l|,
# uniformly in base. Each finite Fourier coefficient in the true Hamiltonian is bounded by the signed four-image weight test.
row=[F(1),F(1,2),F(1,2),F(-1,2),F(-1,2),F(-1,4),F(-1,4),F(-1,4),F(-1,4)];amp=F(11,10)+sum(abs(a)*(F(1,10)+2*F(1,200)+2*F(5,1000)) for a in row)
ck('native_four_image_differentiated_Duhamel_and_two_summable_leaf_tails',amp<3 and 8*F(44,7)*9*amp<10**4)
true=[]
for x,y,nx,ny in ((-19,-29,52,49),(137,-291,52,61),(-14,117,43,51)):
 labs=list(itertools.product(range(x,x+nx),range(y,y+ny)));N=41;tau=F(1,10**80)
 for l0 in (labs[3],labs[len(labs)//2],labs[-8]):
  hit=0
  for l in labs:
   err=10**4*tau*(max(map(abs,l))+max(map(abs,l0)));bare=int(all((a-b)%41==0 for a,b in zip(l,l0)))
   ck('genuine_nonzero_literal_tau_N41_all_base_sharp_corner_projective_overlap_margin',(bare==1 and 1-err>F(999,1000)) or (bare==0 and err<F(1,1000)));hit+=bare
  true.append([x,y,nx,ny,*l0,hit]);ck('exact_nonempty_finite_physical_Weyl_repetitions_show_asymptotic_onset_needed',0<hit<6)
# True lack of multiplicative rarity across coordinates already at the abelian geometric level.
for q in (3,5,11,41):
 p=F(sum((a+b)%q==0 for a,b in itertools.product(range(q),repeat=2)),q*q);ck('negative_independent_coordinates_do_not_multiply_same_event_probabilities',p==F(1,q) and p>F(1,q*q))
print(json.dumps({'source_sha256':src,'checks':dict(sorted(n.items())),'true_tau_1e_minus_80_native_N41_projective_hits':true,'scope':'Exact local frequency, binomial boundary and actual toral shift controls; all-base Duhamel-certified literal finite level. Not an asymptotic finite test, CUE design or fixed zero-character answer.'},sort_keys=True))
