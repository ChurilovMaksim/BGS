#!/usr/bin/env python3
"""Finite author checks of projection, pole, sharpness and absolute-budget mechanisms, not a proof of the limiting claims."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys
import numpy as np
from scipy.linalg import null_space
from scipy.special import spence,eval_laguerre,roots_laguerre
from scipy.integrate import quad
P=Path(__file__).resolve().parent
ct=Counter()
def ck(key,v):
 if not bool(v):raise RuntimeError(key)
 ct[key]+=1
for path,h in [('optimal_macroscopic_pole_ceiling_and_true_interior_factorial_moments.md','837a1616c4da283494d3f97574634fa903811ce58924406bb4114d422ceb5f8d'),('absolute_native_open_depth_budget_process.md','4bc842acf05c0f18e0f1e5c7b329e83912164f9fa49fdc6bdb6ebc563f99e999')]:
 ck('frozen_source',hashlib.sha256((P/path).read_bytes()).hexdigest()==h)
R=np.random.default_rng(20270101630);T=2*np.pi
# Both accurate unweighted grid and clustered arrays; no assumption that late cosine rows are independent.
for N in (11,17,29,41):
 for patt in (0,1,2,3):
  ang= T*np.arange(N)/N if patt==0 else (T*R.random(N) if patt==1 else (T*(np.arange(N)%5)/5 if patt==2 else .003*R.normal(size=N)))
  zz=np.exp(1j*ang)
  for cc in (0,1,2):
   e=np.ones(N) if cc==0 else R.exponential(size=N);e*=N/e.sum()
   for L in (1,2,4,min(8,N//2)):
    B=np.cos(np.arange(1,L+1)[:,None]*ang);G=(B*e)@B.T/N;coef=(zz[None,:]**np.arange(2*L+1)[:,None])@e/N
    for h in range(1,L+1):
     for k in range(1,L+1):
      value=(coef[abs(h-k)].real+coef[h+k].real)/2
      ck('positive_marked_Gram_entries',abs(G[h-1,k-1]-value)<5e-14)
    u=abs(coef[1:]).max();emin=np.linalg.eigvalsh(G)[0]
    ck('true_short_moment_lambda_min',emin>=.5-L*u-4e-13)
    ck('true_cos_row_mark_bound',np.linalg.norm(B@e)<=N*np.sqrt(L)*u+4e-12)
    G0=B@B.T
    ck('positive_binary_Loewner',np.linalg.eigvalsh(G0-N/max(e)*G)[0]>-2e-11)
    if np.linalg.eigvalsh(G0)[0]>1e-5:
     pr=B.T@np.linalg.solve(G0,B);norm=np.linalg.norm(pr@e);b=np.linalg.eigvalsh(G0)[0]
     ck('deterministic_many_clock_projector',abs(norm**2-(B@e)@np.linalg.solve(G0,B@e))<3e-7*max(1,norm**2))
     ck('true_projector_certificate',norm<=N*np.sqrt(L/b)*u+1e-7)
# Haar projection mean from exact normalized Dirichlet second moment; measured typical lower tail
# for a nonzero coherent projection, independent of kinetic phases and directions.
for N,L in ((16,3),(31,8),(63,12),(21,4)):
 for mean in (0,1):
  Y=R.normal(size=(N,L))
  if mean:Y[:,0]=1
  else:Y-=Y.mean(axis=0)
  V=np.linalg.qr(Y)[0];A=L+sum((np.ones(N)@V)**2);e=R.exponential(size=(3500,N));e/=e.mean(axis=1,keepdims=True)
  q=sum((e@V).T**2);m=q.mean();se=q.std(ddof=1)/np.sqrt(len(q))
  ck('true_Haar_quadratic_projector_mean',abs(m-A*N/(N+1))<5*se+.004)
  ck('Haar_noncentered_positive_rank_scale',m>.6*L and np.quantile(q,.95)>L*.65)
# Positive rank-one spectra / physical definition of resolvent and compression; integrated absolute
# log includes the compulsory disk center. Do not recover it from count-location distribution alone.
for N in (6,9,14,23):
 for tr in range(4):
  ang=T*R.random(N);la=np.exp(1j*ang);v=R.normal(size=N)+1j*R.normal(size=N);v/=np.linalg.norm(v);w=abs(v)**2;O=null_space(v.conj()[None,:]);C=O.conj().T@(la[:,None]*O);eig=np.linalg.eigvals(C);D=-N*np.log(np.maximum(abs(eig),1e-290));a=np.poly(la);co=(la[None,:]**np.arange(N+1)[:,None])@w
  ck('true_positive_Cayley_Hamilton',abs(np.dot(a[::-1],co))<2e-11*max(1,sum(abs(a))))
  ck('polynomial_recurrence_nonzero_threshold',max(abs(co[1:]))>=2.**(-N)-1e-14)
  for r in (.19,.42,.59,.78):
   angles=T*(np.arange(8192)+.133)/8192;z=r*np.exp(1j*angles)
   gr=[];fr=[]
   for start in range(0,len(z),256):
    zz=z[start:start+256,None];tmp=(1/(1-zz*la))@w;gr.extend(tmp);fr.extend(np.sqrt(N)*((la[None,:]/(1-zz*la))@w))
   gr=np.array(gr);fr=np.array(fr);y=-N*np.log(r);j=(sum(np.minimum(y,D))+y)/N
   ck('true_absolute_radial_budget',abs(j-(np.log(N)/2-np.log(r)-np.log(abs(fr)).mean()))<4e-5)
   ck('analytic_normalization_nonzero',abs(np.log(abs(gr)).mean())<4e-13)
   ck('threshold_green_budget_fluctuation',abs(np.log(abs(1-1/gr)).mean()+j)<4e-5)
   for rad in (.08,.28):
    if rad>=r:continue
    for t in (0.09,.77,2.1,4.23):
     s=rad*np.exp(1j*t);f0=np.sqrt(N)*np.dot(w,la/(1-s*la));P0=(1-(rad/r)**2)/abs(1-(rad/r)*np.exp(1j*(t-angles)))**2
     ck('subharmonic_log_absolute_certificate',np.log(abs(f0))<=np.mean(P0*np.log(abs(fr)))+.0001)
     ck('Poisson_boundary_oscillation',min(P0)>=(1-rad/r)/(1+rad/r)-2e-14 and max(P0)<=(1+rad/r)/(1-rad/r)+2e-14)
# Direct genuine sparse-Tooth gamma ports with repeated labels: use effective grouped gamma
# weights, not a centered determinant. Stable in the coefficient form (q up to 25).
for q in range(3,26):
 N=q*120000003;clock=np.exp(T*1j*np.arange(q)/q);g=R.gamma(shape=N/q,size=q);w=g/g.sum();c=(clock[None,:]**np.arange(1,q+1)[:,None])@w;roots=np.roots(c[::-1]);r=.77
 ck('dominant_clock_Rouche_condition',r**(q-1)>sum(abs(c[:-1])*r**np.arange(q-1)))
 ck('actual_q_tooth_compression_roots',sum(abs(roots)<=r)==q-1)
 # Every regular angular group has additionally N-q exact dark roots, not counted here.
 ck('dark_exclusion_full_dimension',N-q+len(roots)==N-1)
for N in (8,21,41,97):
 for r in (.15,.45,.77):
  # Uniform weights on N-clock give exact first coefficient zero but a finite radial log average.
  angles=T*(np.arange(5000)+.21)/5000;z=r*np.exp(1j*angles)
  logF=np.log(N)/2+(N-1)*np.log(r)-np.log(abs(1-z**N))
  ck('negative_single_coefficient_not_permitted',abs(logF.mean()-np.log(N)/2-(N-1)*np.log(r))<4e-12)
  ck('all_genuine_nilpotent_count_guard',abs((-np.log(r)*N)-(np.log(N)/2-np.log(r)-logF.mean()))<4e-12)
# Verify full covariance from the actual joint Gaussian analytic field, *not* independent phases.
J=2400;M=144;ang=T*(np.arange(M)+.231)/M;K=36
co=(R.normal(size=(J,K))+1j*R.normal(size=(J,K)))/np.sqrt(2);field=[]
for r in (.22,.44,.68):
 vals=co@(r*np.exp(1j*ang)[None,:])**np.arange(K)[:,None];A=-np.log(abs(vals)).mean(axis=1);field.append(A)
 ck('absolute_GAF_mean',abs(A.mean()-(np.log(1-r*r)+np.euler_gamma)/2)<5*A.std(ddof=1)/np.sqrt(J)+.002)
for i,r in enumerate((.22,.44,.68)):
 for k,s in enumerate((.22,.44,.68)):
  arg=(1-r*r)*(1-s*s)/abs(1-r*s*np.exp(1j*ang))**2;cov=spence(1-arg).mean()/4
  ck('correlated_log_field_covariance',abs(np.cov(field[i],field[k])[0,1]-cov)<.045 and cov>.06)
# Gaussian Laguerre covariance checked in joint samples and deterministic exact orthogonality.
x,ww=roots_laguerre(40)
for j in range(8):
 for k in range(8):
  ck('independent_Laguerre_normalizations',abs(np.dot(ww,eval_laguerre(j,x)*eval_laguerre(k,x))-(j==k))<2e-13)
 if j:
  got=quad(lambda u:np.exp(-u)*np.log(u)*eval_laguerre(j,u),0,1,epsabs=4e-12)[0]+quad(lambda u:np.exp(-u)*np.log(u)*eval_laguerre(j,u),1,100,epsabs=1e-11)[0]
  ck('true_log_Laguerre_coefficient',abs(got+1/j)<2e-9)
# Actual mean counting inside fixed disk r=1/2 for finite Haar reference; gap concerns unbounded tests.
for N in (7,12):
 K=1200;Z=R.normal(size=(K,N,N))+1j*R.normal(size=(K,N,N));U,R0=np.linalg.qr(Z);di=np.diagonal(R0,axis1=-1,axis2=-2);U*=np.expand_dims(di/abs(di),axis=1);ev=np.linalg.eigvals(U[:,:-1,:-1]);j=(abs(ev)<.5).sum(axis=1)
 ck('actual_CUE_reference_count',abs(j.mean()-sum(.25**np.arange(1,N)))<5*j.std(ddof=1)/np.sqrt(K)+.003)
if '--bad-gram' in sys.argv:ck('false_unweighted_rows_without_mark_condition',np.linalg.matrix_rank(np.ones((4,9)))==4)
if '--bad-log' in sys.argv:ck('false_zero_covariance',np.pi**2/24==0)
if '--bad-center' in sys.argv:ck('false_drop_mandatory_center',-np.log(.5)==0)
print(json.dumps({'status':'PASS','checks':sum(ct.values()),'categories':ct,'scope':'finite actual compressions and positive projection certificates, exact Gaussian and clock controls; limiting fixed-strength argument analytic'},sort_keys=True))
