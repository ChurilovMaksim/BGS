#!/usr/bin/env python3
"""Independent exact-comb, integer strip, partition and changing-fibre controls. No input from an author replay. Numerical finite controls are NOT an asymptotic proof."""
from collections import Counter, defaultdict,deque
from fractions import Fraction as Fr
import math,json,itertools
import numpy as np
counts=Counter(); peaks=defaultdict(float);bad=Counter()
def eq(a,b,k):
 if a!=b: raise ArithmeticError((k,str(a),str(b)))
 counts[k]+=1
def near(a,b,k,tol=3e-10):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));
 if not math.isfinite(e) or e>tol: raise ArithmeticError((k,e,tol))
 peaks[k]=max(peaks[k],e);counts[k]+=1
def ensure(c,k):
 if not c:raise ArithmeticError(k)
 counts[k]+=1
# Integer matrices as tuples, no floats and no DLP oracle.
I=(1,0,0,1);L=(3,-4,-2,3);H=(3,2,4,3)
def mul(A,B):a,b,c,d=A;e,f,g,h=B;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def pw(A,r):
 res=I
 while r:
  if r&1:res=mul(res,A)
  r//=2;A=mul(A,A)
 return res
def mv(A,v):a,b,c,d=A;x,y=v;return a*x+b*y,c*x+d*y
def tr(A):a,b,c,d=A;return a,c,b,d
def dt(A):a,b,c,d=A;return a*d-b*c
def adj(A):a,b,c,d=A;return d,-b,-c,a
def ret(m):a,b,c,d=tr(pw(L,m));return a-1,b,c,d-1
def kernel(m):
 C=ret(m);D=abs(dt(C));g=adj(C);V={(0,0)};Q=deque(V)
 while Q:
  x,y=Q.popleft()
  for dx,dy in [(g[0],g[2]),(g[1],g[3])]:
   t=(int((x+dx)%D),int((y+dy)%D))
   if t not in V:V.add(t);Q.append(t)
 eq(len(V),D,'exact_returning_group_orders');return C,D,V
def ceildiv(x,y):return -((-x)//y)
p=41
# Manifest literal ordinary dictionary from FM001 via Fourier polynomial convolution.
r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,8:-.25,-8:-.25,6:-.25,-6:-.25};c=defaultdict(complex)
for i in [7,-7]:c[i,0]+=.5
for i,v in r.items():
 c[i,0]+=v/10;c[i+1,0]+=v/(200j);c[i-1,0]-=v/(200j);c[i,1]+=(-1)**i*v*(-3-4j)/1000;c[i,-1]+=(-1)**i*v*(-3+4j)/1000
c[0,0]-=.1;c={(-l,k):v for (k,l),v in c.items() if abs(v)>1e-13};eq(len(c),32,'mode_dictionary');near(c[(0,1)],.05-.005j,'fundamental_q_coeff');near(c[(-1,0)],(-3-4j)/1000,'fundamental_p_coeff');
for u,v in c.items():near(c[-u[0],-u[1]],np.conj(v),'ordinary_real_symbol')
a=sum(abs(x)**2 for x in c.values());b=sum(abs(x) for x in c.values())
# Complete orbits with literal Pell dynamics, nonprimitive test expected to have smaller period.
for n in [1,2,3]:
 N=p**n;d=5*p**(n-1)
 for u in list(c)+( [(41,0),(41,82)] if n>=2 else []):
  x0,y0=u;v=(x0%N,y0%N);start=v;v0=0
  while x0%p==0 and y0%p==0:x0//=p;y0//=p;v0+=1
  period=5*p**(n-1-v0); plist=[]
  for j in range(period):
   plist.append(v);eq((v[0]*v[0]-2*v[1]*v[1]-(u[0]**2-2*u[1]**2))%N,0,'orbit_quadratic_preservation');vx,vy=mv(L,v);v=vx%N,vy%N
  eq(v,start,'exact_return_to_start');eq(len(set(plist)),period,'exact_projected_orbit_period');
  # Include fixed test directions with p-adic divisibility and non-unimodular change of coordinates.
  for A,B in [(1,0),(0,1),(3,2),(5,7),(41,1),(0,41)]:
   Delta=B*B-2*A*A;C0=Delta*(u[0]*u[0]-2*u[1]*u[1]);ensure(C0!=0,'nondegenerate_fixed_integer'); h=Counter();max_len=0
   for x,y in plist:
    t=(A*x+B*y)%N;z=(B*x+2*A*y)%N;eq((z*z-2*t*t-C0)%N,0,'actual_strip_discriminant');h[t]+=1
   val=0;z=abs(C0)
   while z%p==0:val+=1;z//=p
   for ell in [3,max(1,N//100),max(1,N//19)]:
    Bnd=abs(Delta)*(2*ell+4*p**(val//2)*(ell/(math.sqrt(p)-1)+math.sqrt(p)*math.sqrt(N)/(math.sqrt(p)-1)))
    for a0 in [0,-ell//2,N//3,N//5]:ensure(sum(h[k%N] for k in range(a0,a0+ell))<=Bnd,'full_actual_orbit_strip_bound')
   bad['unit_root_bound_not_uniform_on_critical_value']+=int(max(h.values())>2)
# All invariant fibres, prescribed-residue joint counts vs separate elementary coset enumeration, no coprimality assumption.
for m in [2,3,4,5,6]:
 C,D,V=kernel(m);q=math.gcd(*C);co=sorted({(x%(D//q),y%(D//q)) for x,y in V});eq(len(co)*q*q,D,'cosets');sgn=1 if dt(C)>0 else -1;Bgrid=3
 for N in [7,41]:
  emp=Counter();W=Bgrid
  for x,y in V:
   w=mv(C,(x,y));eq((w[0]%D,w[1]%D),(0,0),'actual_integer_lift');a0,b0=(w[0]//D)%N,(w[1]//D)%N;emp[(W*x//D,W*y//D,a0,b0)]+=1
  for a0,b0 in itertools.product(range(N),repeat=2):
   h0=mv(adj(C),(a0,b0));h0=(sgn*h0[0],sgn*h0[1]);step=N*D//q
   for i,j in itertools.product(range(W),repeat=2):
    tot=0
    for dx,dy in co:
     X=(h0[0]+N*dx)%step;Y=(h0[1]+N*dy)%step
     f=lambda w,o:ceildiv((w+1)*D-W*o,W*step)-ceildiv(w*D-W*o,W*step)
     tot+=f(i,X)*f(j,Y)
    eq(tot,emp[(i,j,a0,b0)],'joint_cell_residue_nonindependent_direct_count');err=abs(tot-D/(N*W)**2);ensure(err<=len(co)*(2*q/(N*W)+1)+2e-10,'joint_cell_floor_error');bad['constant_displacement_loses_observed_census']+=int(tot>0 and (a0,b0)!=(0,0))
# Full native N=41 comb and changing-sheet chronology. A stress coupling is used for robust finite noncommuting examples, NOT as literal asymptotic evidence.
N=41;eye=np.eye(N);row=np.arange(N);jj,kk=np.meshgrid(row,row,indexing='ij');Ninv8=pow(8,-1,N);M=np.exp(2j*np.pi*((-Ninv8*(3*jj*jj-2*jj*kk+3*kk*kk))%N)/N)/math.sqrt(N);adjoint=lambda A:A.conj().T
norm=lambda A:float(np.linalg.norm(A,'fro')/math.sqrt(N));itr=lambda A:np.trace(A)/N
cache={}
def E(u):
 # Ordinary midpoint Weyls are 2N-periodic, not N-periodic in each integer label.
 u=tuple(int(x)%(2*N) for x in u);
 if u not in cache:
  x,y=u;T=np.zeros((N,N),complex);T[row,(row-x)%N]=np.exp(2j*np.pi*(((2*row-x)*y)%(2*N))/(2*N));cache[u]=T
 return cache[u]
def sym(chi):return sum(val*np.exp((2j*np.pi/N)*sum(t*float(z) for t,z in zip(u,chi)))*E(u) for u,val in c.items())
def step(chi):
 x,y=mv(H,chi);chi2=(x%1,y%1);v=mv(tr(L),chi2);w=(v[0]-chi[0],v[1]-chi[1]);ensure(all(t.denominator==1 for t in w),'one_step_deck_integral');dx,dy=map(int,w);return chi2,M@E((-dy,dx))
def kickword_flat(zz,r,tau):
 out=eye
 for ell in range(r):
  U=pw(L,ell);A0=np.zeros_like(M)
  for u,v in c.items():
   uv=mv(U,u);phase=np.exp(2j*np.pi*float((sum(int(t)*f for t,f in zip(uv,zz))/N)%1));A0+=v*phase*E(uv)
  vals,X=np.linalg.eigh(A0);out=out @ ((X*np.exp(1j*tau*N*vals))@adjoint(X))
 return out

def mulcycle(seq,start,length):
 z=eye
 for j in range(length):z=seq[(start+j)%len(seq)]@z
 return z
def echoc(B,D):return itr(adjoint(B)@D@B@adjoint(D))
for m,seed in [(52,(0,0)),(53,(1,0)),(60,(4,9)),(65,(3,1)),(70,(7,2))]:
 C=ret(m);dd=dt(C);v=mv(adj(C),seed);p0=tuple(Fr(z,dd)%1 for z in v);p0=tuple(map(Fr,p0));zz=p0;ZZ=[];Ms=[];As=[];Vs=[];stress=.067
 for j0 in range(m):
  ZZ.append(zz);new,mi=step(zz);Am=sym(new);vals,X=np.linalg.eigh(Am);near(itr(Am@Am),a,'flat_comb_generator_parseval');near(Am,adjoint(Am),'flat_comb_hermitian');near(itr(Am),0,'genuine_zero_mode');D=(X*np.exp(1j*stress*N*vals))@adjoint(X);Ms.append(mi);As.append(Am);Vs.append(D@mi);zz=new
 eq(zz,p0,'true_returning_twist');
 for start in range(3):
  B=mulcycle(Ms,start,m);F=mulcycle(Vs,start,m);cz=ZZ[start];w=tuple(mv(C,cz));ensure(all(t.denominator==1 for t in w),'m_step_deck_integral');vw=tuple(map(int,w))
  for u in [(0,1),(1,0),(-2,3),(1,-7),(3,2)]:
   lm=mv(pw(L,m),u);ph=np.exp(2j*np.pi*(sum(x*y for x,y in zip(u,vw))%N)/N);near(B@E(u)@adjoint(B),ph*E(lm),'return_comb_adjoint_true_label');bad['missing_deck_gives_wrong_matrix']+=int(norm(B@E(u)@adjoint(B)-E(lm))>.01)
  # Literal one-kick commutator evaluated stably for N=41 despite tau=10^-80. No finite-to-infinite conclusion.
  A0=sym(cz);ap=B@A0@adjoint(B);vals,X=np.linalg.eigh(A0);dsmall=(X*(np.expm1(1j*1e-80*N*vals)/1e-80))@adjoint(X); near(dsmall@ap-ap@dsmall,1j*N*(A0@ap-ap@A0),'stable_literal_linear_reference',3e-10);bad['finite_literal_first_order_norm_nonzero']+=int(norm(dsmall@ap-ap@dsmall)>1e-5)
  # Original scalar-aligned cyclic defect comparison, on true adjacent sheets.
  B1=mulcycle(Ms,start+1,m);F1=mulcycle(Vs,start+1,m);Ap1=B1@As[start]@adjoint(B1);K1=Vs[start]@adjoint(Ms[start]);t0=abs(itr(adjoint(B)@F));t1=abs(itr(adjoint(B1)@F1));ee=lambda t:math.sqrt(max(0.,2-2*t));e0,e1=ee(t0),ee(t1); delta=ee(abs(itr(adjoint(K1)@B1@K1@adjoint(B1)))); ensure(delta<=e0+e1+2e-10,'optimized_adjacent_cyclic_distance');ensure(norm(K1@Ap1-Ap1@K1)<=2*b*delta+2e-10,'generator_commutator_distance_bound');ensure(norm(K1@Ap1-Ap1@K1)**2<=16*b*b*((1-t0*t0)+(1-t1*t1))+2e-10,'sum_of_deficits_constant')
  # Arbitrary Hermitian finite inequalities, actually using cyclic velocities, aliases and relative-fibre products.
  G=[];y=[]
  for lag in range(4):
   mlag=mulcycle(Ms,start,lag);vlag=mulcycle(Vs,start,lag);Bt=mulcycle(Ms,start+lag,m);Ft=mulcycle(Vs,start+lag,m);near(Bt@mlag,mlag@B,'bare_cyclic_chronology');near(Ft@vlag,vlag@F,'full_cyclic_chronology');Dt=vlag@adjoint(mlag);near(abs(echoc(Bt,Dt)),abs(itr(adjoint(B)@adjoint(vlag)@Bt@vlag)),'conjugated_four_factor_correlation');Drot=Bt@Dt@adjoint(Bt);p=ZZ[(start+lag)%m];
   if lag:
    Dflat=kickword_flat(p,lag,stress);near(Dflat,Dt,'true_fixed_lag_word_flat_gauge_lifts');pp=tuple(x+Fr(1 if x<Fr(1,2) else -1,9001) for x in p);Dp=kickword_flat(pp,lag,stress);grad=sum(abs(v)*math.hypot(*mv(pw(L,z),u)) for z in range(lag) for u,v in c.items());ensure(np.linalg.norm(Dp-Dflat,ord=2)<=2*math.pi*stress*grad*math.sqrt(2)/9001+2e-10,'actual_relative_word_lipschitz');bad['freezing_whole_lift_square_not_exact']+=int(norm(Dp-Dflat)>1e-6)
    bound=0.;ww=Drot
    for select in np.array_split(row,5):
     P0=eye[:,select]@eye[select,:];P=Bt@P0@adjoint(Bt);PP=ww@P@adjoint(ww);rk=itr(P).real;t=float(itr(PP@Dt@P@adjoint(Dt)).real);bound+=math.sqrt(rk*max(t,0));bad['incoming_outgoing_bins_need_not_coincide']+=int(norm(PP-P)>1e-3)
    ensure(abs(itr(adjoint(Drot)@Dt))<=bound+2e-10,'transported_two_partition_bound')
   G.append(adjoint(vlag)@Bt@vlag); y.append(abs(itr(adjoint(Bt)@Ft))**2)
  gram=np.array([[itr(adjoint(x)@y) for y in G] for x in G]); ensure(sum(y)<=np.linalg.eigvalsh(gram)[-1]+2e-10,'Bessel_actual_changing_sheet'); near([abs(itr(adjoint(z)@F))**2 for z in G],y,'projection_identifies_actual_fidelity');
 # Full finite Fourier Parseval at sampled anchored literal m, for a genuine relative word stress t and all residues via DFT plus direct nontrivial holonomies.
 K=mulcycle(Vs,0,3)@adjoint(mulcycle(Ms,0,3)); bareM=np.linalg.matrix_power(M,m);coef=np.zeros((N,N),complex);kmod=np.zeros((N,N),complex);Cmat=pw(L,m)
 for k1,k2 in itertools.product(range(N),repeat=2):
  u=(k1,k2);v=mv(Cmat,u);k=itr(adjoint(E(u))@K);kv=itr(adjoint(E(v))@K);coef[u]=k*np.conj(kv);kmod[u]=k
 near(np.sum(abs(kmod)**2),1,'all_character_parseval_energy');
 # fft implements either sign, and echoc uses cyclic ordering; direct polynomial B* K B K* is conjugate of tr(K* B K B*).
 polys=np.fft.ifft2(coef)*N**2; near(np.mean(abs(polys)**2),np.sum(abs(coef)**2),'weighted_bloch_residue_parseval'); ensure(np.mean(abs(polys)**2)<=np.max(abs(kmod)**2)+1e-11,'uniform_coeff_bound');
 for x,y in [(0,0),(1,3),(5,7),(30,14)]:
  bh=bareM@E((-y,x));near(polys[x,y],np.conj(echoc(bh,K)),'direct_physical_residue_character_polynomial')
for k,v in bad.items():
 if not v:raise ArithmeticError('negative witness inactive: '+k)
print(json.dumps({'counts':dict(counts),'total':sum(counts.values()),'maximum_absolute_errors':dict(peaks),'adverse_distinguishing_witnesses':dict(bad),'mode_norm_sq_sum':a,'mode_abs_sum':b,'scope':'Exact discrete tests and N=41 dense finite identities, not an asymptotic numerical demonstration. Dense chronology stress t=.067, literal one-kick first-order consistency separately at 1e-80.'},sort_keys=True,indent=2))
