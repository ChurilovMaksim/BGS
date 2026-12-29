"""Finite trace-norm transport and principal-log index controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import pi
from random import Random
import json
from pathlib import Path
import sys
import numpy as np
import scipy.linalg as la
from scipy.optimize import linear_sum_assignment


def match(xs,p):
    n=len(xs);delta=np.abs(((xs+p)%n)[:,None]-xs[None,:]);C=np.minimum(delta,n-delta)
    i,j=linear_sum_assignment(C)
    # Q v_{pi(j)}=v_j; row j,col pi(j)
    Q=np.zeros((n,n),complex);Q[i,j]=1
    cost=float(np.mean(C[i,j]));return Q,cost


def nuclear(A):return float(np.linalg.svd(A,compute_uv=False).sum())

def controls():
    rng=np.random.default_rng(20261229);count=0;randcount=0;index=0;logcount=0;fixed=0;maxlog=0.;comm=0
    for n in (3,5,7,9,13,21,35,41):
        for mode in ('random','repeated','clock'):
            if mode=='random':xs=rng.uniform(0,n,n)
            if mode=='repeated':xs=rng.integers(0,n//2+1,n).astype(float)
            if mode=='clock':xs=np.arange(n,dtype=float)
            D=np.diag(np.exp(2j*pi*xs/n))
            for p in (1,2,-1,-2):
                Q,T=match(xs,p);lam=np.exp(2j*pi*p/n);Z=Q@D@Q.conj().T@D.conj().T
                err=nuclear(Z-lam*np.eye(n))
                assert 4*T<=err+1e-10 and err<=2*pi*T+1e-10
                count+=1
                if n>2*abs(p):
                    assert np.trace(Q).real/n<=T/abs(p)+1e-12;fixed+=1
                # lower bound for arbitrary abstract identifications
                G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));P,R=np.linalg.qr(G);P=P*(np.diag(R)/np.abs(np.diag(R)))
                arbitrary=P@D@P.conj().T-lam*D
                assert nuclear(arbitrary)>=4*T-1e-10;randcount+=1
                assert abs(nuclear(Q@D-D@Q)-nuclear(Z-np.eye(n)))<1e-10;comm+=1
                if err<.1 and n>2*abs(p):
                    eig=np.linalg.eigvals(Z);args=np.angle(eig);b=sum(args)/(2*pi)
                    assert abs(b-p)<1e-10;index+=1
                    R=Z/lam;eps=la.norm(R-np.eye(n),2)
                    logsum=sum(np.angle(np.linalg.eigvals(R)))
                    if err>1e-13:
                        ratio=abs(logsum)/(err/(1-eps));assert ratio<=1+1e-10;maxlog=max(maxlog,ratio)
                    logcount+=1
    # Odd period-two crystal as in the actual conditional implication.
    crystals=[]
    for n in (21,41,81,161):
        l=(n-1)//2;h=n/l;xs=np.sort(np.r_[np.ravel(np.array([np.arange(l)*h,np.arange(l)*h+.6]).T),.3])
        D=np.diag(np.exp(2j*pi*xs/n));Q,T=match(xs,2);Z=Q@D@Q.conj().T@D.conj().T;err=nuclear(Z-np.exp(4j*pi/n)*np.eye(n))
        assert err<=2*pi*T+1e-10
        b=float(sum(np.angle(np.diag(Z)))/(2*pi));assert abs(b-2)<1e-10
        crystals.append([n,T,err,b]);index+=1
    return {'transport_permutation_controls':count,'arbitrary_unitary_lower_controls':randcount,'fixed_label_trace_controls':fixed,'commutator_trace_norm_controls':comm,'small_defect_bott_index_controls':index,'trace_log_stability_controls':logcount,'max_trace_log_ratio':maxlog,'odd_crystal_bott_controls':crystals}


def main():
    result=controls();result['status']='PASS (finite controls only)';data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
