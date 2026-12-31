#!/usr/bin/env python3
import numpy as np, json, math
from scipy.linalg import expm

def need(c,m):
 if not c:raise AssertionError(m)
def tr(a):return np.trace(a)/a.shape[0]
def hs(a):return float(np.linalg.norm(a,'fro')/math.sqrt(a.shape[0]))
def rr(n,rng):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def comm(U,V):return U@V@U.conj().T@V.conj().T
def ix(U,V):
 C=comm(U,V);dist=np.linalg.norm(C-np.eye(len(C)),2);need(dist<.8,'finite log ball')
 v=float(np.sum(np.angle(np.linalg.eigvals(C)))/(2*np.pi));need(abs(v-round(v))<1e-8,'integer log');return round(v),dist
def pd(A,B):return math.sqrt(max(0.,2-2*abs(tr(A.conj().T@B))))
def main():
 rng=np.random.default_rng(42);cases=0;bad=0;maxnorm=0;maxgrapherr=0;mintracebound=1e9;overlap=0;minmargin=1e9
 for n in (41,81,161):
  U0=np.diag(np.exp(2j*np.pi*np.arange(n)/n));V0=np.roll(np.eye(n,dtype=complex),1,axis=1)
  for pert in (0.,1e-5):
   H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=H+H.conj().T;H/=np.linalg.norm(H,2)
   Z=expm(1j*pert*H);K=expm(-1j*pert*H)
   U=Z@U0@Z.conj().T;V=K@V0@K.conj().T
   orig,_=ix(U,V);need(abs(orig)==1,'bare/perturbed primitive index')
   cap=max(1,int(math.sqrt(.05*n)))
   for a,b in [(1,1),(cap,1),(cap,cap)]:
    P=np.linalg.matrix_power(U,a);Q=np.linalg.matrix_power(V,b);Pm=P.conj().T;Qm=Q.conj().T
    i1,x1=ix(P,Q);i2,x2=ix(Pm,Qm);i3,x3=ix(P.conj(),Q.conj())
    need(i1==i2==a*b*orig and i3==-i1,'scaled and negative/conjugate Bott index')
    maxnorm=max(maxnorm,x1,x2,x3);bad+=int(i3!=i2);cases+=1
    Y=rr(n,rng);A=Y@P.conj()@Y.conj().T;B=Y@Q.conj()@Y.conj().T
    d1=pd(A,Pm);d2=pd(B,Qm)
    ratio=(d1+d2)*n/(2*a*b);mintracebound=min(mintracebound,ratio)
    need(ratio>1e-2,'normalized HS Bott discrepancy bound')
 for n in (3,5,7,9):
  for _ in range(30):
   A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=A@A.conj().T;A/=np.linalg.norm(A,'fro')
   B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));B=B@B.conj().T;B/=np.linalg.norm(B,'fro')
   a=np.trace(A).real/math.sqrt(n);b=np.trace(B).real/math.sqrt(n);x=math.sqrt(max(0.,1-a*a));y=math.sqrt(max(0.,1-b*b))
   margin=2-2*a*b-x*y-(x*x+y*y)/2;need(margin>=-1e-12,'two-vector whitening scalar margin');minmargin=min(minmargin,margin);overlap+=1
   J=rr(n,rng);K=rr(n,rng);W=rr(n,rng);c=np.exp(2j*np.pi*rng.random());V=c*K.T@W.conj()@J.conj()
   err=hs(W@J@V.T-c*K);need(err<1e-10,'two-chart negative graph fit');maxgrapherr=max(maxgrapherr,err)
 print(json.dumps({'scaled_bott_cases':cases,'wrong_conjugate_index_rejected':bad,'max_log_ball_distance_calibrated':maxnorm,'min_normalized_hs_index_ratio':mintracebound,'two_vector_scalar_checks':overlap,'min_scalar_margin':minmargin,'max_two_chart_graph_error':maxgrapherr,'status':'PASS'},sort_keys=True))
if __name__=='__main__':main()
