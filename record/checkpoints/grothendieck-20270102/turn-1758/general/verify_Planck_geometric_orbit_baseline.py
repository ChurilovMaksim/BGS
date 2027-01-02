#!/usr/bin/env python3
"""Finite cyclic Markov trace and affine Planck encountered geometric diagonal controls.
No numerical claim about the literal nonlinear signed distinct-orbit residual."""
from fractions import Fraction as F
import itertools,json,math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def equal(k,x,y,tol=2e-10):
    counts[k]=counts.get(k,0)+1
    e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),e)
    if not np.allclose(x,y,atol=tol,rtol=tol): raise RuntimeError((k,e))
def upper(k,x,y,tol=2e-10):
    counts[k]=counts.get(k,0)+1
    if np.any(np.asarray(x)>np.asarray(y)+tol): raise RuntimeError((k,x,y))
# Exact cyclic trace two-window insertion versus enumerating all labeled periodic words.
for nstates in [2,3]:
  for test in range(4):
    a=rng.integers(1,9,size=(nstates,nstates)); P=a/a.sum(axis=1,keepdims=True)
    f=rng.normal(size=(nstates,nstates))
    for m in range(2,8):
      for d in range(1,m):
        direct=0.
        for seq in itertools.product(range(nstates),repeat=m):
          weight=math.prod(P[seq[j],seq[(j+1)%m]] for j in range(m))
          direct+=weight*f[seq[0],seq[d]]
        split=np.sum(f*np.linalg.matrix_power(P,d)*np.linalg.matrix_power(P,m-d).T)
        equal("periodic_two_window_trace",direct,split)
    # Row total variation product convergence for large separated dates
    vals,V=np.linalg.eig(P.T); j=np.argmin(abs(vals-1)); pi=np.real(V[:,j]); pi/=pi.sum()
    for d,e in [(2,3),(7,8),(20,21),(40,47)]:
      A=np.linalg.matrix_power(P,d); B=np.linalg.matrix_power(P,e); prod=pi[:,None]*pi[None,:]
      TVa=np.max(np.sum(abs(A-pi),axis=1)); TVb=np.max(np.sum(abs(B-pi),axis=1))
      upper("cyclic_product_row_TV",np.sum(abs(A*B.T-prod)),nstates*TVa+TVb)
# Finite orbit labels, all repetitions retained; primitive periods vs cyclic shifts.
for m in [2,3,4,6,12]:
  lengths=[p for p in range(1,m+1) if m%p==0]; root=0; orbits=[]
  for p in lengths:
    for _ in range(2):
      orbits.append(list(range(root,root+p)));root+=p
  weights=rng.random(len(orbits))
  vals=rng.normal(size=(root,root))+1j*rng.normal(size=(root,root))
  exact=0j; cyclic=0j; excess=0j
  for orb,w in zip(orbits,weights):
    p=len(orb)
    actual=w*sum(vals[i,j] for i in orb for j in orb)
    exact+=actual
    dup=w*sum(vals[orb[j],orb[(j+d)%p]] for j in range(p) for d in range(m))
    cyclic+=dup; excess+=(m//p-1)*actual
  equal("imprimitive_rotation_excess",cyclic-exact,excess)
# Affine integer covering Fourier character test; all root-group masses uniform by exact determinant.
S=((3,4),(2,3)); I=((1,0),(0,1))
def mm(X,Y): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def trans(X):return ((X[0][0],X[1][0]),(X[0][1],X[1][1]))
def sub(X,Y):return tuple(tuple(X[i][j]-Y[i][j] for j in range(2)) for i in range(2))
def adj(X):return ((X[1][1],-X[0][1]),(-X[1][0],X[0][0]))
def det(X):return X[0][0]*X[1][1]-X[0][1]*X[1][0]
def powm(k):
  X=I
  for _ in range(k): X=mm(S,X)
  return X
def mv(X,k):return (X[0][0]*k[0]+X[0][1]*k[1],X[1][0]*k[0]+X[1][1]*k[1])
rows=[]
for N,m in [(17,13),(31,31),(47,49),(67,75),(101,115)]:
  A=trans(sub(powm(m),I)); adjA=adj(A); den=abs(det(A)); R=math.ceil(4*math.sqrt(N*math.log(N+1)))
  # cut gaussian Fourier series after conservative polynomial-accuracy square.
  coeff=[((k,l),math.exp(-math.pi*(k*k+l*l)/N)/N) for k in range(-R,R+1) for l in range(-R,R+1)]
  zeroshift=sum(a for _,a in coeff)
  exact=zeroshift; maxgap=0.
  for d in range(1,m):
    C=mm(adjA,trans(sub(powm(d),I))); total=0.
    for k,a in coeff:
      v=mv(C,k)
      if v[0]%den==0 and v[1]%den==0: total+=a
    exact+=total;maxgap=max(maxgap,abs(total-1/N))
  expected=1+(m-1)/N
  # Center-overlap factor=N^-1 G, subtract m/N².
  centered=exact/N-m/N**2
  rows.append({"N":N,"m":m,"uncentered_N_times":exact,"baseline_N_times":expected,"centered_N_times":N*centered,"max_nonzero_shift":maxgap})
  upper("affine_exact_orbit_diagonal",abs(exact-expected),.01)
  upper("affine_centered_baseline",abs(N*centered-(1-1/N)),.01)
print(json.dumps({"checks":counts,"maxerr":maxerr,"affine_uniform_root_group":rows},indent=2))
