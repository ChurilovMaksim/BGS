import sys,json,math
from pathlib import Path
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(81479031); counts={};reported={};
def check(n,b):counts[n]=counts.get(n,0)+1;assert bool(b),n
def maxv(n,b):reported[n]=max(float(b),reported.get(n,0))
I=lambda d:np.eye(d,dtype=complex);sym=lambda A:(A+A.conj().T)/2;adj=lambda A:A.conj().T; fn=lambda A:np.linalg.norm(A,'fro');tn=lambda A:np.linalg.svd(A,compute_uv=False).sum();op=lambda A:np.linalg.norm(A,2);ev=lambda A:np.linalg.eigvalsh(sym(A));
def noise(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def unit(n):q,r=np.linalg.qr(noise(n,n));return q@np.diag(np.diag(r)/np.maximum(abs(np.diag(r)),1e-300))
def recsv(A,a):u,s,v=np.linalg.svd(A,full_matrices=True);s=np.r_[s,np.zeros(A.shape[1]-len(s))];return adj(v)@np.diag(1/(1+a*s*s))@v
# Spectra designed across 24 orders rather than merely uniform scale; rectangular and rank-deficient maps.
for n in (1,3,7,17,64,128):
 for m in (max(1,n//2),n,2*n+1):
  for a in (1e-6,.03,1,1e3):
   for e in (0,4,8,12):
    p=min(m,n);U=unit(m)[:,:p];V=unit(n)[:,:p];s=np.geomspace(1e-2,10.**e,p)/math.sqrt(a);A=(U*s)@adj(V)
    if n>1 and e>=8:A=(U*np.where(np.arange(p)%3==0,0,s))@adj(V)
    eps=10**(-int(rng.integers(1,6)))/math.sqrt(a);B=A+eps*noise(m,n)/max(m,n)
    R=recsv(A,a);S=recsv(B,a);actual=tn(R-S);bound=math.sqrt(a*n)*fn(A-B)
    # Absolute numerical guard for roundoff in rank-deficient, condition 1e14 systems; most no ill-conditioning.
    slack=2e-3 if e==12 else 5e-7 if e==8 else 1e-10
    check('inverse_gram_no_trace_cap',actual<=bound+slack);maxv('Gram_trace_over_domain_n',fn(A)**2/n);maxv('max_inverse_bound_ratio_well_resolved',actual/max(bound,1e-16) if bound>100*slack else 0)
# Exact adversarial trace instability amid bounded reciprocal stability: rank-all diagonal scalar frames.
for N in (10,100,1000,10000):
 for c in (1,10,1e6):
  # pair-scaled raw trace changes N^2 c d; one-shore partial trace changes N c d.
  d=1/N;a=1.;q=N*c*c;qp=N*(c+d)**2;raw=abs(qp-q);err=abs(1/(1+a*qp)-1/(1+a*q));
  check('raw_trace_instability_with_large_trace',N*raw>1 and err<1/N);maxv('adversarial_raw_trace_difference',N*raw)
# Deterministically noncommuting relative phase perturbations on broad high-frequency positive/negative spectra,
# preserving an additional stationary block, followed by partial trace and full noncommuting reciprocal products.
def partial(Y,N):return np.trace(Y.reshape(N,N,N,N),axis1=1,axis2=3)
def stack(Y,N):return np.concatenate([Y[:,j::N]for j in range(N)],axis=0)
def K(B,c):d=len(B);r=abs(c);return (1-r)*(I(d)-1j*B)@np.linalg.solve((1+c)*I(d)-1j*(1-c)*B,I(d))
for N in (2,3,5,7):
 d=N*N
 for exponent in (0,4,8,10):
  q=unit(d);b=(np.linspace(.4,2,d)*10.**exponent)*np.where(np.arange(d)%2==0,1,-1);B=(q*b)@adj(q);D=np.sqrt(1+b*b);F=sym(noise(d,d));F=F/op(F);E=q@(F*np.minimum.outer(D,D))@adj(q)*.0004/d;Bp=B+E
  check('noncommuting_B_E',fn(B@E-E@B)>1e-8)
  for micro in (.08,1e-3,1e-6):
   r=1-micro
   for shift in (-.6,.7):
    c=r*np.exp(1j*shift*micro);M=-2j*c*np.linalg.solve((1+c)*I(d)-1j*(1-c)*Bp,E)@np.linalg.inv(I(d)-1j*B);delta=op(M);kb=K(B,c);kp=K(Bp,c)
    check('relative_exact_matrix_identity',fn(kp-(I(d)+M)@kb)<=3e-7*max(1,fn(kb)));check('relative_delta_small',delta<.01);maxv('relative_absolute_B_difference',op(E))
    Mc=abs(1-c)/micro;rel=op(E@np.linalg.inv(I(d)-1j*B));check('relative_M_bound',delta<=2*r*Mc/(1+r)*rel+1e-11)
    # Norm ≤1 positive metric with noncommuting fixed phase/stationary block, built on same pair space.
    qq=unit(d);ls=np.linspace(.15,.98,d);L=(qq*ls)@adj(qq);D0=(qq*np.sqrt(1-ls*ls))@adj(qq);s=micro**2/abs(1-c)**2;
    Y=np.concatenate([np.sqrt(s)*D0,kb@L]);Yp=np.concatenate([np.sqrt(s)*D0,kp@L]);G=adj(Y)@Y;Gp=adj(Yp)@Yp
    check('two_block_lower_Loewner',ev(Gp-(1-delta)**2*G).min()>-2e-7);check('two_block_upper_Loewner',ev((1+delta)**2*G-Gp).min()>-2e-7)
    P=partial(G,N);Pp=partial(Gp,N);check('partial_trace_preserves_relative_squeeze',min(ev(Pp-(1-delta)**2*P).min(),ev((1+delta)**2*P-Pp).min())>-2e-7)
    for a in (.01,1,100):
     A=recsv(stack(Y,N),a);Ap=recsv(stack(Yp,N),a);normbound=max(1/(1-delta)**2-1,1-1/(1+delta)**2);check('no_trace_reciprocal_squeeze',tn(A-Ap)/N<=normbound+3e-7);maxv('noncommuting_phase_Gram_trace',np.trace(G).real)
     # Relative comparison of fixed mixed product with arbitrary unrelated noncommuting contraction factors.
     unrelated=recsv(noise(3*N,N),a);check('mixed_sensor_telescope',abs(np.trace(A@unrelated@A-Ap@unrelated@Ap))/N<=2*tn(A-Ap)/N+1e-12)
# Independently recover the full stationary defect from actual W=U⊗bar U. Explicit transversality and a separate stationary scalar anchor.
for N in (2,3,4,6,8):
 d=N*N;ids=np.array([i*N+j for i in range(N)for j in range(N)if i!=j]);P=I(d)-I(d)[:,ids]@adj(I(d)[:,ids]);Q=I(d)[:,ids]
 for case in range(8):
  V=unit(N) if case%2 else expm(1j*.1*sym(noise(N,N)))
  angles=np.arange(N)*2*np.pi/N + .02*rng.uniform(size=N);z=np.exp(1j*angles);u=(V*z)@adj(V);W=np.kron(u,u.conj());stat=np.column_stack([np.kron(V[:,j],V[:,j].conj())for j in range(N)]);E=stat@adj(stat);E0=adj(Q)@E@Q;H=I(len(ids))-E0
  check('intensity_transversality',np.linalg.svd(abs(V)**2,compute_uv=False).min()>1e-10);check('orthonormal_stationary_partial_trace',fn(partial(E,N)-I(N))<1e-11)
  ident=np.eye(N).reshape(-1);check('sharper_shared_identity_tensor',fn((I(d)-P)@ident[:,None])<1e-12 and fn((I(d)-E)@ident[:,None])<1e-10)
  C=adj(Q)@W@Q;A=I(len(ids))-C;SS=A+adj(A);HH=A@np.linalg.solve(SS,adj(A));check('true_raw_recovered_H',fn(HH-H)<2e-7);check('stationary_defect_metric_transverse',ev(H).min()>-1e-9)
  en,ve=np.linalg.eigh(E0);ff=ve[:,en>1e-9];F=ff@adj(ff);check('rank_critical_defect_sharper_bound',ff.shape[1]<=N-1);PE=np.trace(P@E).real;hf=np.trace(F@H).real;check('rank_critical_F_trace_identity',abs(hf-(ff.shape[1]-np.trace(E0).real))<1e-8);check('rank_critical_F_trace_upper',hf<=PE+1e-8)
  # Source's duality inequality: E <= true centered positive mask B0, including transported aperture.
  pairs=(z[:,None]*z[None,:].conj()).ravel();ZZ=np.kron(V,V.conj());r=1-1/N;F0=(1-r)**2/abs(1-r*pairs)**2;Bcenter=(ZZ*F0)@adj(ZZ);check('stationary_positive_domination',ev(Bcenter-E).min()>-2e-10)
  T=partial(P@E,N);l,s,rr=np.linalg.svd(T);X=adj(rr)@adj(l);PX=np.kron(X,I(N))@P@np.kron(adj(X),I(N));assert op(X)<1+1e-12;tx=np.trace(PX@Bcenter).real;tb=np.trace(P@Bcenter).real;check('stationary_partial_trace_dual',tn(T)<=math.sqrt(tx*tb)+1e-10);check('stationary_scalar_replacement_dual',tn(I(N)-partial(Q@E0@adj(Q),N))<=2*math.sqrt(tx*tb)+tb+1e-10)
  for off in (-.2,.3):
   c=r*np.exp(1j*off*(1-r));f=(1-r)**2/abs(1-c*pairs)**2;f1=(1-r)**2/abs(1-c)**2;non=(ZZ*np.where(abs(pairs-1)<1e-10,0,f))@adj(ZZ);g=sym(adj(Q)@non@Q);val,vec=np.linalg.eigh(g);Y=(vec*np.sqrt(np.maximum(val,0)))@adj(vec);Yp=Y@(I(len(ids))-F)
   check('F_column_delete_not_all_stationary',fn(Y-Yp)**2<=hf+2e-9);D0=np.linalg.eigh(E0);ea,evc=D0;stable=(evc*np.sqrt(np.maximum(ea,0)))@adj(evc);Y=np.concatenate([np.sqrt(f1)*stable,Y])@adj(Q);Yp=np.concatenate([np.sqrt(f1)*stable,Yp])@adj(Q)
   # Explicit scalar stationary anchor after deletion; normalized trace-norm stability follows by triangle.
   a=.83;old=recsv(stack(Y,N),a);new=recsv(stack(Yp,N),a);check('F_reciprocal_delete_bound',tn(old-new)<=math.sqrt(a*N)*fn(Y-Yp)+2e-9)
   replaced=np.linalg.inv(I(N)+a*(partial(adj(Yp)@Yp,N)+f1*(I(N)-partial(Q@E0@adj(Q),N))));check('stationary_scalar_replacement_resolvent',tn(replaced-new)<=a*f1*tn(I(N)-partial(Q@E0@adj(Q),N))+2e-9)
print(json.dumps({'status':'PASS','total':sum(counts.values()),'counts':counts,'max_diagnostics':reported},sort_keys=True,indent=2))
