#!/usr/bin/env python3
"""Finite affine mod-N Fejér, Gaussian p2 cutoff, and collective sine-shift remainder."""
import json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def equal(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),err)
    if not np.allclose(x,y,atol=tol,rtol=tol):raise RuntimeError((k,err))
def upper(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;maxerr[k]=max(maxerr.get(k,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol):raise RuntimeError((k,x,y))
S=np.array([[3,2],[4,3]],dtype=np.int64)
Si=np.array([[3,-2],[-4,3]],dtype=np.int64)
H=math.log(3+2*math.sqrt(2))
def term(d):return 1/math.sqrt(4+4.5*math.sinh(abs(d)*H)**2)
def center(v,N):return (v+N//2)%N-N//2
rows=[]
for N in [41,81,121,201,321,501,701,1001]:
    rr=np.arange(-N//2+1,N//2+1) if N%2 else np.arange(-N//2,N//2)
    # exact centered range for odd N
    rr=np.arange(-(N//2),N//2+1)
    x,y=np.meshgrid(rr,rr,indexing='ij')
    ks=np.column_stack([x.ravel(),y.ravel()])
    ids=np.arange(len(ks)); origin=np.where((ks==0).all(axis=1))[0][0]
    W=np.exp(-np.pi*np.sum(ks.astype(float)**2,axis=1)/N);W[origin]=0.
    L=3; mats={0:np.eye(2,dtype=np.int64)}
    for d in range(1,L+1):mats[d]=S@mats[d-1];mats[-d]=Si@mats[-d+1]
    T={}
    for d,A in mats.items():
        out=center(ks@A.T,N)
        T[d]=(out[:,0]+N//2)*N+(out[:,1]+N//2)
        equal("weyl_permutation_bijection",np.sort(T[d]),ids)
    coeff={d:1-abs(d)/(L+1) for d in T}
    # trace and positive HS² exact sparse overlap of duplicated d modulo periods
    tr=sum(coeff[d]*W[T[d]==ids].sum() for d in T)
    mom2=0.
    for d,a in coeff.items():
        for e,b in coeff.items():
            same=T[d]==T[e]
            mom2+=a*b*np.sum(W[same]*W[T[d][same]])
    limit2=sum(coeff[d]**2*term(d) for d in T)
    if N>=701:
        upper("affine_trace_limit",abs(tr/N-1),.012)
        upper("affine_square_limit",abs(mom2/N-limit2),.012)
    rows.append({"N":N,"trace_over_N":float(tr/N),"square_over_N":float(mom2/N),"finite_L_p2_reference":limit2})
# Collective finite Fourier sine minus linear bound for arbitrary random symbols:
# multiplier N*(2sin(π ω/N)-2π ω/N), shift by finite seed a.
for N in [41,101,401,1601,6401]:
  R=max(2,int(np.sqrt(N)))
  points=np.array([(i,j) for i in range(-R,R+1) for j in range(-R,R+1)])
  seeds=[(1,0),(0,1),(3,-2),(-2,3)]
  v=rng.normal(size=len(points))+1j*rng.normal(size=len(points)); v/=np.linalg.norm(v)
  coeff=np.zeros((2*R+9,2*R+9),complex)
  bound=0.
  for a,b in seeds:
    omega=a*points[:,1]-b*points[:,0]
    rem=2*N*(np.sin(np.pi*omega/N)-np.pi*omega/N)
    lim=(np.pi**3/3)*np.max(abs(omega))**3/N**2
    upper("scalar_sine_remainder",np.max(abs(rem)),lim)
    shifted=points+np.array([a,b])+R+4
    np.add.at(coeff,(shifted[:,0],shifted[:,1]),rem*v)
    bound+=lim
  upper("collective_sine_operator",np.linalg.norm(coeff),bound)
print(json.dumps({"checks":counts,"maxerr":maxerr,"affine_quantum_short_Fejer":rows},indent=2))
