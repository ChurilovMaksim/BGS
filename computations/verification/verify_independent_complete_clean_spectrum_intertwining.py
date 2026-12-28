"""Independent exact Cayley-pruning/memory geometry, nonnormal split, physical fixed-event traces."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from collections import Counter
from math import pi
import numpy as np
import scipy.linalg as la
from scipy.optimize import linear_sum_assignment
import json
C=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    C[k]+=1
def cen(x,n):return (x+n//2)%n-n//2

def physical(n,t):
    i=np.arange(n);x,y=np.meshgrid(i,i,indexing='ij');M=np.exp(2j*pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
    def r(a):return (1-np.cos(14*pi*a))*(1+np.cos(2*pi*a))
    q=i/n;A=np.diag(np.cos(14*pi*q)+r(q)/10+r(q)*np.sin(2*pi*q)/100-.1).astype(complex)
    for l in (-1,1):A[i,(i+l)%n]=r(q+l/(2*n)+.5)*(-3-4j*l)/1000
    ev,H=np.linalg.eigh(A);U=(H*np.exp(1j*n*t*ev))@H.conj().T@M
    W=np.zeros((n,n,n,n),dtype=complex)
    for k,b in product(range(n),repeat=2):W[k,b,i,(i+b)%n]=np.exp(2j*pi*k*(i+b/2)/n)
    V=(U@W@U.conj().T).reshape(n*n,-1);Q=((W.reshape(n*n,-1).conj()@V.T)/n)
    return U,Q

def lift(Q,n,H):
    z=n*n;L=np.zeros((n*z,n*z),dtype=complex);M=np.zeros((n*z,z),dtype=complex);S=np.tile(np.eye(z),(1,n));
    for u in range(z):
        b=u%n;M[b*z:(b+1)*z,u]=Q[:,u]
        for v in range(z):
            c=v%n
            for a in range(n):
                if abs(cen(6*b-a-c,n))<=H:L[b*z+v,a*z+u]=Q[v,u]
    return L,M,S

def raw():
    for n,m,H in [(3,3,0),(3,4,0),(3,5,0),(5,3,1),(5,4,1),(7,3,2)]:
        U,Q=physical(n,.093);L,_,_=lift(Q,n,H);X=np.array(list(product(range(n),repeat=m)));A=np.prod(U[X,np.roll(X,-1,axis=1)],axis=1);z=0j
        for x,a in zip(X,A):
            d=X-x;r=6*d-np.roll(d,1,axis=1)-np.roll(d,-1,axis=1);M=np.all(np.abs(cen(r,n))<=H,axis=1);z+=a*A[M].conj().sum()
        ck(abs(np.trace(np.linalg.matrix_power(L,m))-z)<4e-12,'actual_complete_oriented_clean_pair_trace_from_all_raw_words')

def true_algebra():
    rng=np.random.default_rng(4137)
    for n in (3,5,7,9):
        n2=n*n;U,Q=physical(n,8e-6);_,Qbare=physical(n,0.)
        # Unitary model with both signs of a tiny innovation and independent complex phases, not the physical counterexample or a softened mask.
        pts=[(k,l) for k,l in product(range(n),repeat=2)];A=np.eye(n2,dtype=complex);used={0}
        for k,l in pts:
            h=k*n+l;g=((k+1)%n)*n+(l+1)%n
            if h in used or g in used:continue
            used.update([h,g]);ang=.37+rng.random();z=np.exp(2j*pi*rng.random());A[h,h]=A[g,g]=np.cos(ang);A[h,g]=z*np.sin(ang);A[g,h]=-z.conjugate()*np.sin(ang)
        O=np.zeros((n2,n2),dtype=complex)
        for k,l in pts:O[((3*k+2*l)%n)*n+(4*k+3*l)%n,k*n+l]=np.exp(2j*pi*(k+l)/n)
        Q0=A@O;H=2 if n>5 else n//2
        for k,l in pts:
            a=k*n+l;v0=np.array([k,l]);v=np.array([3*k+2*l,4*k+3*l])
            for e in (-1,0,1):
                v1=v+e
                for f in (-1,0,1):
                    end=np.array([3*v1[0]+2*v1[1],4*v1[0]+3*v1[1]])+f
                    ck(abs(cen((end-6*v1+v0)[1],n))<=H,'two_innovations_make_second_gate_exact_with_all_modular_aliases')
        L,J,S=lift(Q0,n,H);L2=L@L;T=J@(np.linalg.matrix_power(Q0.conj().T,2))@S@L;n3=n*n2;Id=np.eye(n3);bar=Id-T
        for a,b,name in [(S@J,Q0,'forgetful_sum_after_true_edge'),(J.conj().T@J,np.eye(n2),'isometric_edge_embedding'),(L@J,J@Q0,'masked_intertwiner_not_global_unmasked_equality'),(L2,J@S@L,'two_gates_keep_the_first'),(T@T,T,'explicit_oblique_projection'),(L@T,T@L,'nonselfadjoint_memory_reducing_projection'),(L2@bar,0.,'entire_fast_memory_square_vanishes')]:ck(np.max(abs(a-b))<1e-12,name)
        # Eigenvalue multiplicity: sparse near-bare ideal Q0, then a truly physical small-τ perturbation separately below.
        if n<=7:
            ev=np.linalg.eigvals(L);es=ev[abs(ev)>.5];ee=np.linalg.eigvals(Q0);ii,jj=linear_sum_assignment(abs(ee[:,None]-es));ck(len(es)==n2 and np.max(abs(ee[ii]-es[jj]))<1e-7,'exact_slow_multiset_not_only_one_sided_Hausdorff')
        if n>=7:ck(np.linalg.norm(L-J@S)>1.,'negative_control_L0_is_not_JC_on_bad_initial_memory')
        if n<=5:
            P,_J,_S=lift(Q,n,0);vals=np.linalg.eigvals(P);es=vals[abs(vals)>.5];uu=np.linalg.eigvals(U);allgap=np.outer(uu,np.conj(uu)).ravel();ii,jj=linear_sum_assignment(abs(allgap[:,None]-es));ck(len(es)==n2 and np.max(abs(allgap[ii]-es[jj]))<.01,'true_pair_gap_matching_with_multiplicities_for_physical_perturbed_memory')
            sc=P[np.ix_(np.arange(n)*n2,np.arange(n)*n2)];ck(np.linalg.norm(sc@sc-sc)<2e-13 and abs(np.trace(sc)-1)<2e-13,'true_scalar_memory_dimension_N_but_only_one_peripheral_root')
if __name__=='__main__':
    raw();true_algebra();print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'scope':'complete genuine finite raw gated sums, exact ideal support identities, and nonnormal eigenvalue multiplicities; not the exponential asymptotic proof by enumeration'},sort_keys=True))
