#!/usr/bin/env python3
"""Finite support for hereditary all-degree winding and whole-spectrum coupling; no asymptotic simulation."""
if not __debug__: raise RuntimeError("fail closed: run without -O")
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import math, json, hashlib, sys, cmath
import numpy as np
from scipy.linalg import expm
ct=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def order(l):
    pos=[x for x in l if x>0];neg=[x for x in l if x<0];zero=[x for x in l if x==0]
    v=[];tot=0
    while pos or neg:
        x=neg.pop() if (tot>0 and neg) or not pos else pos.pop();v.append(x);tot+=x
    v+=zero;ck(tot==0,"trace_centered")
    t=[0]
    for x in v:t.append(t[-1]+x)
    ck(max(map(abs,t))<=max(map(abs,l)),"greedy_signed_partial_sum_window")
    h=t[:-1].index(min(t));v=v[h:]+v[:h];t=[0]
    for x in v:t.append(t[-1]+x)
    ck(t[0]==t[-1]==0 and 0<=min(t) and max(t)<=2*max(map(abs,l)),"cyclic_rotation_positive_shift_weights")
    return v,t
for N in (2,3,4,5,7,9,13,19,41):
    for seed in range(1,9):
        lam=[((seed+2*j)*(j+seed)*7)%19-9 for j in range(N-1)];lam.append(-sum(lam))
        if not any(lam):continue
        v,t=order(lam);ck(all(v[j]==t[j+1]-t[j] for j in range(N)),"exact_weighted_shift_diagonal_eigenvalues")
        v=np.array(v,dtype=float);t=np.array(t,dtype=float);I=np.eye(N,dtype=complex)
        for h in (.0004,.00009):
            D=np.zeros((N,N),dtype=complex);D[np.arange(N-1),np.arange(1,N)]=np.sqrt(t[1:-1]*h/np.max(np.abs(v)))
            X=D-D.conj().T;Y=1j*(D+D.conj().T)/2;H=np.diag(v*h/np.max(np.abs(v)))
            ck(np.linalg.norm(X@Y-Y@X-1j*H,2)<1e-14,"Lie_commutator_actual_sign")
            ck(max(np.linalg.norm(X,2),np.linalg.norm(Y,2))<=2.84*math.sqrt(h),"dimension_free_balanced_operator_norm")
            A=expm(X);B=expm(Y);C=A@B@A.conj().T@B.conj().T
            ck(np.linalg.norm(C-expm(1j*H),2)<30*h**1.5,"unitary_group_commutator_3_over_2")
            Dp=np.diag(np.exp(1j*np.linspace(-h,h,N)));Ap=A@Dp
            Cp=Ap@B@Ap.conj().T@B.conj().T
            ck(np.linalg.norm(C-Cp,2)<=2*np.linalg.norm(Ap-A,2)*np.linalg.norm(B-I,2)+1e-13,
               "commutator_perturbation_preserves_sqrt_scale")
# The finite tensor-kernel mixture identity after class averaging, in a nonabelian exact group.
# S3 standard real character chi (2,0,-1), normalized; |chi/2|^(2t).
S=list(permutations(range(3)));E=(0,1,2)
def cp(a,b):return tuple(a[b[j]] for j in range(3))
def iv(a):return tuple(a.index(j) for j in range(3))
def cl(a):return sum(i==x for i,x in enumerate(a))
def chr0(a):return 1
def sign(a):return -1 if cl(a)==1 else 1
def std(a):return cl(a)-1
irreps=((chr0,1),(sign,1),(std,2))
for t in range(1,14):
    D=2**(2*t);ch=lambda g:std(g)**(2*t);Imean=F(sum(ch(g) for g in S),6*D)
    mult=[F(sum(ch(g)*c(g) for g in S),6) for c,d in irreps]
    ck(all(ma.denominator==1 and ma>=0 for ma in mult) and sum(ma*d for ma,(c,d) in zip(mult,irreps))==D,
       "dimension_normalized_tensor_character_multiplicities")
    for seed in range(1,6):
        base=[(2*j+seed*j*j+seed)%7+1 for j in range(6)];tot=sum(base)
        central={g:sum(F(base[j],6*tot) for j,h in enumerate(S) for z in S if cp(cp(z,h),iv(z))==g) for g in S}
        ck(sum(central.values())==1,"twirled_exact_finite_probability")
        errs=[sum(central[g]*c(g)/d for g in S) for c,d in irreps]
        for u in S:
            f=sum(central[g]*F(ch(cp(iv(u),g)),D) for g in S)
            rhs=sum(ma*F(c(iv(u)),D)*ev for ma,(c,d),ev in zip(mult,irreps,errs))
            ck(rhs==f and abs(f-Imean)<=max(abs(x) for x in errs[1:]),"Schur_twirling_full_dimension_cancellation")
        smooth={u:sum(central[g]*F(ch(cp(iv(g),u)),6*D*Imean) for g in S) for u in S}
        overlap=sum(min(smooth[g],F(1,6)) for g in S);tv=sum(abs(smooth[g]-F(1,6)) for g in S)/2
        ck(sum(smooth.values())==1 and 1-overlap==tv,"maximal_coupling_and_smoothed_law_exact")
# Deterministic simultaneous spectral matching with degeneracies, non-Haar bases and a common phase.
rng=np.random.default_rng(413371)
for n in (2,3,4,5,6):
    for j in range(5):
        h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(h)
        u=np.array([cmath.exp(2j*math.pi*((x*j+1)%(n+1))/(n+1)) for x in range(n)])
        v=np.array([cmath.exp(2j*math.pi*((x*x+2*j)%(n+2))/(n+2)) for x in range(n)])
        A=np.diag(u);B=q@np.diag(v)@q.conj().T;cost=np.abs(u[:,None]-v[None,:])**2;b=np.abs(q)**2
        frob=np.linalg.norm(A-B,"fro")**2
        ck(abs(np.sum(cost*b)-frob)<1e-10,"spectral_overlap_Hoffman_Wielandt_exact_trace_formula")
        best=min(sum(cost[i,p[i]] for i in range(n)) for p in permutations(range(n)))
        ck(best<=frob+1e-10 and frob<=n*np.linalg.norm(A-B,2)**2+1e-10,"one_full_eigenvalue_permutation_simultaneous")
# No inference of physical eigenvectors from class equality: conjugate fixtures can be op-far.
z=np.diag([1.,-1.]);w=np.array([[0.,1.],[1.,0.]])
ck(np.array_equal(np.sort(np.linalg.eigvals(z)),np.sort(np.linalg.eigvals(w))) and np.linalg.norm(z-w,2)>1,
   "untwirled_frame_negative_control")
root=Path(__file__).resolve().parents[2]
paths=[Path(sys.argv[j]) if len(sys.argv)>j else root/s for j,s in enumerate(('mathematics/fixed-map/native_all_harmonic_polylog_winding_and_chronological_transfer.md', 'mathematics/fixed-map/native_whole_spectrum_cue_coupling_stretched_resolution.md'),1)]
for path,expected in zip(paths,('a246d19e559614d1913ac60c1373fd2310c5d4e08949cc0234cfd66773b1c5de', 'f024263fdfb101ad5abf6085c8145fc436d6b0432669ce4bdcb0436b451675f1')):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise RuntimeError('Invalid exact proof source: '+path.name)
print(json.dumps({"scope":"genuine finite matrix identities; symbolic/class mixture fixtures are not a numerical evaluation of the native limit or actual ultra-late CUE coupling","sources":[hashlib.sha256(z.read_bytes()).hexdigest() for z in paths],"counts":dict(sorted(ct.items()))},sort_keys=True,indent=2))
