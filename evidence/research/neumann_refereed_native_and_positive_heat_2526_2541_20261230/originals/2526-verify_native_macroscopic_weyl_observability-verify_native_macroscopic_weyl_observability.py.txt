#!/usr/bin/env python3
"""Actual finite Weyl observation, tested chronology and folded analytic speed."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from fractions import Fraction as R
import itertools,math,json,mpmath as mp
def req(b,t):
    if not b:raise RuntimeError(t)
def coef():
    r={0:R(1),1:R(1,2),-1:R(1,2),6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4),7:R(-1,2),-7:R(-1,2)}
    get=lambda k:r.get(k,R(0));co={}
    for k in range(-9,10):
        co[k,0]=(R(int(abs(k)==7),2)+get(k)/10-R(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in r:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(-4,1000));co[k,-1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(4,1000))
    return {d:ab for d,ab in co.items() if any(ab)}
CO=coef()
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*vals
def weyl(n,u,l):
    j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=np.exp(2j*np.pi*u*(j+l/2)/n);return v
def matrix(n,t):
    if not t:return bare(n)
    js=np.arange(n);row=[];col=[];vals=[]
    for (u,l),(a,b) in CO.items():
        row.extend(js);col.extend((js+l)%n);vals.extend(complex(a,b)*np.exp(2j*np.pi*u*(js+l/2)/n))
    A=coo_matrix((vals,(row,col)),shape=(n,n)).tocsr()
    req(np.max(abs((A-A.conj().T).toarray()))<1e-11,"true real symbol")
    return expm_multiply(1j*t*n*A,bare(n),traceA=1j*t*n*A.diagonal().sum())
from scipy.linalg import schur
def run():
    counts=dict(interaction=0,folded_speed=0,wrong_fixed_radius=0,phase_band=0,nonvacuous_sparse=0,shifted_grids=0,large_bare_allstate=0,wrong_one_date=0,noncommuting=0)
    errs=dict(telescope=0.,speed_max=0.);bare_stats=[]
    for n in (5,7,9,13):
        j=np.arange(n);z=np.minimum(j,n-j);F=(1+np.hypot(z[:,None],z[None,:])).ravel();ds=list(itertools.product(range(n),repeat=2))
        Z=np.array([weyl(n,u,l) for u,l in ds]).reshape(n*n,-1).T/np.sqrt(n)
        for t in (0.,.0013):
            U=matrix(n,t);A=Z.conj().T@np.kron(U,U.conj())@Z;Q=A[1:,1:]
            req(max(abs(A[0,1:]))<1e-11 and np.linalg.norm(Q.conj().T@Q-np.eye(len(Q)))<1e-10,'proper physical traceless invariant')
            for sig in (.015,.075):
                for h in (1,2,3):
                    V=np.linalg.matrix_power(A,h);mat=(np.exp(sig*F/(12.**h))[:,None]*V)*np.exp(-sig*F)[None,:]
                    vv=np.linalg.norm(mat,2);req(vv<1+1e-10,'true analytic shrinking modular weights');errs['speed_max']=max(errs['speed_max'],vv);counts['folded_speed']+=1
                counts['wrong_fixed_radius']+=int(np.linalg.norm((np.exp(sig*F)[:,None]*A)*np.exp(-sig*F)[None,:],2)>1.005)
            T,S=schur(Q,output='complex');angles=np.angle(np.diag(T))
            for R in (1.45,.22*n):
                hmask=np.diag((F[1:]-1<=R).astype(float));outside=np.eye(len(Q))-hmask
                for h,J in ((1,4),(1,8),(2,5),(3,4)):
                    step=np.linalg.matrix_power(Q,h); M=np.linalg.matrix_power(step@hmask,J);a=np.linalg.norm(M,2)
                    v=np.eye(len(Q));obs=np.zeros_like(Q);left=np.eye(len(Q),dtype=complex)
                    for i in range(J):
                        obs+=v.conj().T@outside@v;left=(v.conj().T@hmask@v)@left;v=step@v
                    err=np.linalg.norm(v@left-M);errs['telescope']=max(errs['telescope'],float(err));req(err<2e-10,'product chronology exact');counts['interaction']+=1
                    lo=np.linalg.eigvalsh((obs+obs.conj().T)/2)[0];req(lo+1e-9>=(1-a)/(1+a),'uniform union estimate independent of J')
                    counts['nonvacuous_sparse']+=int(a<.8);counts['noncommuting']+=int(t>0 and np.linalg.norm(step@hmask-hmask@step)>.02)
                    # Compare all shifts in the residue partition as an operator identity.
                    vv=np.eye(len(Q));total=np.zeros_like(Q)
                    for j0 in range(h*J):total+=vv.conj().T@outside@vv;vv=Q@vv
                    shifted=sum(np.linalg.matrix_power(Q,k).conj().T@obs@np.linalg.matrix_power(Q,k) for k in range(h))
                    req(np.linalg.norm(total-shifted)<2e-9,'all-time residue grid');counts['shifted_grids']+=1
                    lam=max(0,np.linalg.eigvalsh((total+total.conj().T)/2)[0]/(h*J));counts['wrong_one_date']+=int(lam>.1 and np.linalg.eigvalsh(outside)[0]==0)
                    for angle in (0.,.7,-1.7):
                        dd=.05;inds=abs(np.angle(np.exp(1j*(angles-angle))))<=dd
                        if np.any(inds):
                            E=S[:,inds];f=max(0,np.linalg.eigvalsh(E.conj().T@outside@E)[0]);req(np.sqrt(f)+dd*h*J+1e-8>=np.sqrt(lam),'spectral band localization');counts['phase_band']+=1
    for n in (41,77,121,201,289):
        U,V=np.indices((n,n));idx=(((3*U+2*V)%n)*n+(4*U+3*V)%n).ravel()
        radii=np.hypot(np.minimum(U,n-U),np.minimum(V,n-V)).ravel()
        for radius in (.65*np.sqrt(n),1.2*np.sqrt(n),.073*n,.119*n):
            J=int(np.ceil(5*np.log(n)));d=np.arange(1,n*n);visits=np.zeros(n*n-1,int)
            for _ in range(J):visits+=radii[d]>radius;d=idx[d]
            # In a permutation model the unmeasured observability matrix is diagonal:
            # this minimum runs over ALL coherent traceless inputs, not random states.
            req(visits.min()>0 and visits.max()<=J,'all-state bare comparator logarithmic occupation')
            bare_stats.append(dict(n=n,R=float(radius),window=J,min_visits=int(visits.min()),max_visits=int(visits.max())));counts['large_bare_allstate']+=1
    req(counts['nonvacuous_sparse']>12 and counts['wrong_fixed_radius']>6 and counts['wrong_one_date']>25,'separating negative controls')
    return dict(status='PASS',scope='Actual periodized Fresnel dynamics and Weyl coordinates, at bare and explicitly nonliteral stress 0.0013; not an asymptotic proof from finite levels.',counts=counts,errors=errs,all_state_bare=bare_stats)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
