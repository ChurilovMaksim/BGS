"""Finite GT interlacing / actual unitary completion fibres and subgroup projection."""
import itertools, json, math, sys
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre
rng=np.random.default_rng(20270102)
counts={}; maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
@lru_cache(None)
def descendants(l,r):
 if len(l)==r:return {l:1}
 out={}
 for m in itertools.product(*(range(l[i+1],l[i]+1) for i in range(len(l)-1))):
  for row,c in descendants(m,r).items():out[row]=out.get(row,0)+c
 return out
for n in range(2,8):
 for base in itertools.combinations_with_replacement(range(-2,3),n):
  l=tuple(reversed(base))
  for r in range(1,n):
   rows=descendants(l,r)
   h=rows.get((0,)*r,0)
   h0=sum(v for row,v in rows.items() if len(set(row))==1)
   check("U_r_invariant_criterion",int(h>0)-int(l[r-1]>=0>=l[n-r]))
   check("SU_r_invariant_criterion",int(h0>0)-int(l[r-1]>=l[n-r]))
   for c in range(-2,3):
    exists=l[r-1]>=c>=l[n-r]
    check("constant_row_exact",int(rows.get((c,)*r,0)>0)-int(exists))
    if exists:
     row=l
     while len(row)>r:
      s=len(row); new=tuple(max(row[j+1],min(row[j],c)) for j in range(s-1))
      check("clamp_order",int(any(new[j]<new[j+1] for j in range(len(new)-1))))
      check("clamp_interlacing",int(any(not(row[j]>=new[j]>=row[j+1]) for j in range(len(new)))))
      check("clamp_propagates",int(not(new[r-1]>=c>=new[s-r-1])))
      row=new
     check("clamp_constant",sum(abs(a-c) for a in row))
   if sum(l)==0:
    k=sum(max(0,x) for x in l)
    if k<=n-r:check("degree_threshold_no_blind",int(h==0))
    if r<=(n+1)//2: check("determinant_calibration_balanced",int(h0==0))
for n in range(3,60):
 for r in range(2,n):
  k=n-r+1;l=(k,)+(0,)*(r-2)+(-1,)*k
  check("blind_sharp_length",len(l)-n)
  check("blind_sharp_balance",sum(l))
  check("blind_sharp_degree",sum(max(0,x) for x in l)-k)
  check("blind_sharp_weight",int(l[r-1]>=0>=l[n-r]))
def haar(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 q,r=np.linalg.qr(x);d=np.diag(r);return q*np.conj(d/abs(d))[None,:]
for n in range(3,13):
 for r in range(1,n):
  for defect in range(min(r,n-r)+1):
   ell=haar(r); rr=haar(r); H=np.eye(n,dtype=complex); J=H.copy();H[:r,:r]=ell;J[:r,:r]=rr
   U=np.eye(n,dtype=complex)
   for j in range(defect):
    t=rng.uniform(.13,1.3);i=j; z=r+j;U[i,i]=np.cos(t);U[z,z]=np.cos(t);U[i,z]=-np.sin(t);U[z,i]=np.sin(t)
   L0=np.eye(n,dtype=complex);R0=L0.copy();L0[:r,:r]=haar(r);R0[:r,:r]=haar(r)
   U=L0@U@R0
   U2=H@U@J; B=U[:r,r:];Bp=U2[:r,r:]
   check("exact_fibre_D",np.max(abs(U2[r:,r:]-U[r:,r:])),1e-12)
   check("exact_gram",np.max(abs(B.conj().T@B-Bp.conj().T@Bp)),1e-12)
   # Find a unitary alignment directly by polar Procrustes, including singular zero defects.
   aa,ss,bb=np.linalg.svd(Bp@B.conj().T);L=aa@bb
   check("true_B_alignment",np.max(abs(L@B-Bp)),1e-12)
   M=np.eye(n,dtype=complex);M[:r,:r]=L
   R=(M@U).conj().T@U2
   check("right_complement_fibre",np.max(abs(R[r:,:]-np.eye(n)[r:,:])),1e-12)
   # Cyclic spectrum equality via traces, avoids root matching.
   Rl=np.eye(n,dtype=complex);Rl[:r,:r]=R[:r,:r]@L
   for m in [1,2,3,n]:
    check("same_compatible_spectra",np.trace(np.linalg.matrix_power(U2,m))-np.trace(np.linalg.matrix_power(Rl@U,m)),2e-10)
   Rdet=J.copy();Rdet[0,0]=Rdet[0,0] # apply scalar phase to first row, making HR determinant one
   Rdet[0,:]*=1/np.linalg.det(H@J)
   U3=H@U@Rdet
   check("same_determinant_fibre",np.linalg.det(U3)-np.linalg.det(U),2e-12)
   check("calibrated_SU_product",np.linalg.det(Rdet@H)-1,2e-12)
# Genuine SU(2) phase averages via exact polynomial quadrature, N=3 invisible lambda=(2,-1,-1).
def ch(U):
 p1=np.trace(U);p2=np.trace(U@U);p3=np.trace(U@U@U)
 return (p1**3+3*p1*p2+2*p3)/(6*np.linalg.det(U))
nodes,w=roots_legendre(4); nodes=(nodes+1)/2;w=w/2
ph=np.exp(2j*np.pi*np.arange(9)/9)
rot=[]
for t,ww in zip(nodes,w):
 for a in ph:
  for b in ph:
   alpha=np.sqrt(t)*a;beta=np.sqrt(1-t)*b
   G=np.eye(3,dtype=complex);G[:2,:2]=[[alpha,beta],[-beta.conjugate(),alpha.conjugate()]]
   rot.append((G,ww/81))
def su_average(U):return sum(w*ch(G@U) for G,w in rot)
def u_average(U):
 return sum(w*ch(np.diag([a,a,1])@G@U)/len(ph) for G,w in rot for a in ph)
check("SU_invariant_dimension",su_average(np.eye(3,dtype=complex))-1,2e-12)
check("U_invisible_dimension",u_average(np.eye(3,dtype=complex)),2e-12)
for j in range(8):
 U=haar(3); L=np.eye(3,dtype=complex);R=L.copy();L[:2,:2]=haar(2);R[:2,:2]=haar(2)
 R[0,:]*=1/np.linalg.det(R@L)
 U2=L@U@R
 check("invisible_U_phase_average",u_average(U),3e-12)
 check("calibrated_SU_fibre_average",su_average(U)-su_average(U2),5e-12)
if "--bad" in sys.argv: check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
