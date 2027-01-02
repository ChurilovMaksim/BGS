"""Outside-author tests of the exact anti-grid, doubled-projective-tape trace identity and joining obstruction. Finite tests, not evidence from an asymptotic plot."""
from fractions import Fraction
from itertools import product
from collections import Counter
from pathlib import Path
import hashlib,numpy as np,math,cmath,json
ct=Counter();bad=Counter()
def ck(k,x,amount=1):
 if not x:raise ArithmeticError(k)
 ct[k]+=amount
def neg(k,x):
 if not x:raise ArithmeticError('no negative: '+k)
 bad[k]+=1
H=[[3,2],[4,3]];T=np.array(H,dtype=object);I2=np.eye(2,dtype=object)
for h in range(1,6):
 A=np.linalg.matrix_power(T,h)+I2;det=int(A[0,0]*A[1,1]-A[0,1]*A[1,0]);Ja=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]],dtype=object);Ti=np.array([[3,-2],[-4,3]],dtype=object)
 corners=[tuple(int(Ja[j,i])%det for j in (0,1)) for i in range(2)];seen={(0,0)};pile=list(seen)
 while pile:
  x=pile.pop()
  for p in corners:
   v=tuple((a+b)%det for a,b in zip(x,p));
   if v not in seen:seen.add(v);pile.append(v)
 ck('complete_true_Sh_plus_I_anti_group_cardinality',len(seen)==det)
 shifts=[((0,0),),((1,-1),),((3,1),(-1,4)),((0,0),(2,-1),(0,1)),((-2,4),(1,-3),(1,-2))]
 for arr in shifts:
  disp=sum((np.linalg.matrix_power(Ti,(2*k+1)%h)@Ja@np.array(l,dtype=object) for k,l in enumerate(arr)),np.array([0,0],dtype=object));a,b=map(int,disp)
  for x,y in seen:
   v=((x+a)%det,(y+b)%det);ck('each_genuine_antigrid_pulse_word_scrambles_only_by_a_permutation',v in seen)
  ck('the_two_copies_are_exactly_opposite_not_equal',all(int(z)%det==0 for z in A@disp))
  if any(int(z)%det for z in (A-2*I2)@disp):bad['true_second_fibre_does_not_repeat_same_displacement']+=1
rng=np.random.default_rng(4135)
def U(n):
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(A);return q@np.diag(np.diag(r)/abs(np.diag(r))).conj()
def Ad(a):return np.kron(a.conj(),a)
for n in (2,3,5):
 eye=np.eye(n);e=eye.reshape(-1,order='F')/math.sqrt(n);P0=np.eye(n*n)-np.outer(e,e)
 for h in range(1,9):
  P=[U(n) for _ in range(h)];Q=[U(n) for _ in range(h)];S=[U(n) for _ in range(h)];Tt=[U(n) for _ in range(h)];W=[U(n) for _ in range(h)];V=[U(n) for _ in range(h)];AX=eye;BY=eye
  for a,b,c,d,w,v in zip(P,Q,S,Tt,W,V):AX=b@w@a@AX;BY=d@v@c@BY
  raw=abs(np.trace(BY@AX))**2;mix=np.trace(P0@Ad(BY)@P0@Ad(AX)@P0)
  ck('exact_native_Ad0_swap_plus_scalar_recovers_squared_trace',abs(raw-1-mix)<2e-12)
  if n==2:
   z=n*n;sw=np.eye(z*z).reshape(z,z,z,z).transpose(1,0,2,3).reshape(z*z,z*z);raw2=np.trace(sw@np.kron(P0@Ad(AX)@P0,P0@Ad(BY)@P0));ck('explicit_full_mixed_swap_not_a_product_of_separate_traces',abs(raw2-mix)<1e-12)
  if abs(raw-abs(np.trace(AX))**2*abs(np.trace(BY))**2)>.003:bad['product_of_unclosed_half_intensities_is_wrong']+=1
  if abs(raw-abs(np.trace(BY.conj().T@AX))**2)>.003:bad['physical_opposite_tape_is_not_the_adjoint_tape']+=1
# Exact single-coordinate design independently sampled in dates, but deliberately correlated across the two arcs; finite-dimensional structural-character representations with generic non-Haar marginals.
for n in (3,5,7,9):
 loc=rng.uniform(size=(n,2));yset=[U(n) for _ in range(4)];us=np.array(list(product(range(-2,3),repeat=2)));zx=np.arange(n)
 def diag(k):return np.exp(2j*np.pi*(loc@np.array(k)))
 for U1 in yset:
  mu=abs(U1)**2/n;dd=(loc[:,None,:]-loc[None,:,:])%1;Tbg=U(n);Qu=[diag(k)[:,None]*U1*diag(-k)[None,:] for k in us];X=np.array([q.ravel()/math.sqrt(n) for q in Qu]);GG=X.conj()@X.T;bound=(abs(GG)**2).mean()**.5;actual=np.mean([abs(np.trace(q@Tbg)/n)**2 for q in Qu]);ck('true_one_arc_Gram_allows_nonindependent_uncontrolled_complement',actual<=bound+4e-13)
  for i,k in enumerate(us):
   for j,l in enumerate(us):
    d=l-k;char=np.sum(mu*np.exp(2j*np.pi*(dd@d)));ck('positive_joining_character_is_signed_same_y_oriented_Gram_entry',abs(char-GG[i,j])<1e-12)
  v=(abs(GG)**2).mean();DIF=dd.reshape(-1,2)[:,None,:]-dd.reshape(-1,2)[None,:,:];val=np.prod([abs(np.mean(np.exp(2j*np.pi*DIF[:,:,q,None]*np.arange(-2,3)),axis=2))**2 for q in range(2)],axis=0);ck('same_joining_Fejer_collision_identity_in_both_label_directions',abs(np.sum(mu.ravel()[:,None]*mu.ravel()[None,:]*val)-v)<2e-13)
 # Full finite Haar obstruction / exact native-shaped odd Weyl group. Other arc uses the inverse of precisely the first, NOT an independent copy.
 Z=np.exp(2j*np.pi*zx/n);mub=np.zeros((n,n));ff=0;good=0
 for a,b in product(range(n),repeat=2):
  V=np.roll(np.eye(n,dtype=complex),a,axis=0)@np.diag(Z**b);mu=abs(V)**2/n;mub+=mu/n**2
  for j in range(n):
   d=Z**j;seq=d[:,None]*V*d.conj()[None,:];ff+=abs(np.trace(seq@V.conj().T)/n)**2/n**3
  ds=np.zeros(n);np.add.at(ds,(zx[:,None]-zx[None,:])%n,mu);ck('letterwise_displacement_measure_can_remain_a_random_Dirac',abs(ds.max()-1)<2e-13)
 ck('Haar_barycentre_can_be_exact_product_while_actual_correlated_squared_trace_is_one',np.max(abs(mub-1/n**2))<1e-15 and abs(ff-1)<2e-13);neg('replace_product_of_same_joining_by_independent_average_measures',abs(ff-1/n)>.5)
print(json.dumps({'checks':sum(ct.values()),'positive':dict(ct),'negative':dict(bad),'scope':'genuine lattice/permutations and paired swap closure; noncommuting finite test of independently proved analytic joining argument, not experimental calibration of full native large-N'},indent=2,sort_keys=True))
