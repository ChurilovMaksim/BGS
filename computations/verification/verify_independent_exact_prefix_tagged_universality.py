"""Finite tests for tagged necessity, arbitrary local patterns, real prefix correction and comb lower bound."""
from fractions import Fraction as F
from collections import Counter
import os,json,numpy as np,math,itertools
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('independent prefix control failed')
C=Counter();r=np.random.default_rng(952311)
# Discrete cyclic version of the exact one-common-origin affine expectation and tagged density loss.
for N in (31,59,101):
    pts=r.integers(0,N,size=N);tag=r.integers(-4,7,N)
    bins=np.bincount(pts,minlength=N)
    for h in range(1,7):
        X=np.array([sum(bins[(a+j)%N] for j in range(-h,h+1)) for a in range(N)])
        lhs=int(np.dot(tag,X));rhs=sum(int(tag[(i-j)%N]) for i in pts for j in range(-h,h+1))
        check(lhs==rhs and X.sum()==N*(2*h+1))
        for D in (0,1,2,4,8):
            check(sum(bins[bins>D])<=sum(X[X>D]))
            check(sum(bins**2)<=N*D+bins.max()*sum(bins[bins>D]))
            C['tagged_Fubini_and_first_UI_upper_splits']+=1
# Exact stationary conditional motif test: intensity-two/empty mixture (not componentwise <=1),
# exact occupancy reserves, and entire missing bulk masses at single sites. Check window probabilities.
for length in (32,64,96):
    K=12;n=length*K
    for motif in ('mixture','empty','clustered'):
        b=n-9; targets=[(j+1)*b//K-j*b//K for j in range(K)]
        raw=[([2]*(length//2)+[0]*(length//2)) if motif=='mixture' else ([0]*length if motif=='empty' else ([1,0,0,0]* (length//4))) for _ in range(K)]
        before=sum(raw,[]);after=[];removed=0;sites=0
        for row,t in zip(raw,targets):
            row=row.copy()
            if sum(row)>t:
                diff=sum(row)-t;removed+=diff
                for j in range(len(row)):
                    cap=min(row[j],diff);row[j]-=cap;diff-=cap
            elif sum(row)<t: row[-1]+=t-sum(row);sites+=1
            check(sum(row)==t);after+=row
        for rad in (1,2,4):
            changed=sum(any(before[(i+j)%n]!=after[(i+j)%n] for j in range(-rad,rad+1)) for i in range(n))
            check(changed<=(2*rad+1)*(removed+sites));C['hard_cell_allotment_and_window_mask']+=n
# Work with explicitly solved nonlinear equations. Compare recovery of full complex vector and zero-total
# determinant, and crossing-resistance along the exact counter-rotation one-dimensional constraint.
for r1,r2 in ((53,57),(101,103),(251,257)):
    t=2*np.pi*np.arange(r1)/r1;te=2*np.pi*np.arange(r2)/r2
    for H in (2,3,5,7):
        h=np.arange(1,H+1);E=np.exp(1j*h[:,None]*t)
        target=.3*np.exp(1j*r.uniform(-np.pi,np.pi,H))
        prev=None
        for a2 in np.linspace(.09,.16,9):
            c=.322;a1=(c-r2*a2)/r1;g=target*np.exp(-1j*h*a1);y=g.copy()
            for it in range(32):
                delta=2*np.real(np.sum((y/(1j*h*r1))[:,None]*E.conj(),axis=0))
                Fv=np.sum(E*np.expm1(1j*h[:,None]*delta),axis=1)
                if np.max(abs(Fv-g))<5e-14:break
                y+=g-Fv
            first=a1+t+delta;second=a2+te
            check(max(abs(np.exp(1j*h[:,None]*first).sum(axis=1)-target))<4e-12)
            check(max(abs(np.exp(1j*h[:,None]*second).sum(axis=1)))<3e-12)
            check(abs(np.exp(1j*(sum(first)+sum(second)-sum(t)-sum(te)-c))-1)<3e-12)
            check(min(np.diff(np.r_[first,first[0]+2*np.pi]))>0)
            if prev is not None: check(max(first-prev[0])<0 and min(second-prev[1])>0)
            prev=(first,second);C['nonlinear_full_complex_prefix_and_counterrotation']+=H
# Explicit destructively phased "rest", direct discrete average; omitting k|m is essential.
for n,q,p in ((241,3,8),(653,5,7),(1009,6,9),(1297,7,10)):
    k=q*p; mm=np.arange((5*n+3)//4,7*n//4+1);t=mm/n;w=16*np.maximum(0,1-4*abs(t-1.5))**2
    angles=(2*np.pi*np.arange(q)/q)[:,None]+np.linspace(-n**-3,n**-3,p)[None,:]
    z=np.exp(1j*mm[:,None]*angles.ravel()).sum(axis=1)
    c=-1.05*z+.3*(r.normal(size=len(mm))+1j*r.normal(size=len(mm)))
    phase=2*np.pi*np.arange(k)/k;glob=abs(np.exp(1j*phase[:,None]*mm)*z+c)**2
    good=(mm%q==0)&(mm%k!=0);bad=mm%k==0
    check(max(abs(glob[:,good].mean(axis=0)-abs(c[good])**2-abs(z[good])**2))<5e-8)
    check(max(abs(glob[:,bad].mean(axis=0)-abs(c[bad]+z[bad])**2))<5e-8)
    check(glob[:,0].size==k and np.max(glob@(w/n**2))+1e-8>=np.dot(w[good],abs(z[good])**2)/n**2)
    C['all_placements_genuine_comb_clock_energies']+=glob.size
print(json.dumps(dict(**C,status='PASS'),sort_keys=True,indent=2))
