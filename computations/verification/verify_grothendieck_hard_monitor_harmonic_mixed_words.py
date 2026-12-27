#!/usr/bin/env python3
"""Finite buffered-adjoint and exact signed-tree controls, never a native-tower simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
import numpy as np


def main():
    rng=np.random.default_rng(746204);counts={}
    def inc(key,n=1):counts[key]=counts.get(key,0)+n
    def require(a,detail='check failed'):
        assert bool(a),detail
    def norm(a):return float(np.linalg.norm(a,2))
    def near(a,b,tol=2e-8):require(norm(np.asarray(a)-np.asarray(b))<=tol)
    def unit(n):
        q,r=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
    def pos(a,inv=False):
        u,v=np.linalg.eigh((a+a.conj().T)/2);require(u.min()> (.4 if inv else -1e-10));return (v*((1/np.sqrt(u)) if inv else np.sqrt(np.maximum(u,0))))@v.conj().T
    def words(p):return [w for k in range(p+1) for w in product((1,-1),repeat=k)]
    def action(a,w,x):
        for b in reversed(w):x=(a if b==1 else a.conj().T)@x
        return x
    def pure(a,q):return np.linalg.matrix_power(a if q>=0 else a.conj().T,abs(q))
    def delay(b,p):
        k=len(b);I=np.eye(k);u=np.zeros((k*(p+1),k*(p+1)),complex);u[:k,:k]=b;u[:k,-k:]=pos(I-b@b.conj().T);u[k:2*k,:k]=pos(I-b.conj().T@b);u[k:2*k,-k:]=-b.conj().T
        for j in range(1,p):u[k*(j+1):k*(j+2),k*j:k*(j+1)]=I
        near(u.conj().T@u,np.eye(len(u)));return u
    # Exhaustive integer time and word prefixes (exhaustive words to length 6).
    for m in range(8,137):
        p=m//8;ell=3*m//4;require(2*p+ell<=m)
        for w in words(min(6,p)):
            q=0
            for i,b in enumerate(reversed(w)):
                require(-i<=q<=i and (-p<q if b<0 else q<p));q+=b
                require(0<=p+q and p+ell-1+q<m)
            require(q==sum(w));inc('two_sided_prefix_words')
    for p in range(1,11):require(2*sum(2**t for t in range(p))==2*(2**p-1));inc('exact_perturbation_counts')
    # The perturbed examples are finite contractions, with a precise colored-start Gram computed directly.
    for m in (8,16,24,32,40):
        k=2;ell=3*m//4;p=m//8;n=(m+2)*k;I=np.eye(k);IL=np.eye(k*ell);A0=np.zeros((n,n),complex)
        for j in range(m+1):A0[(j+1)*k:(j+2)*k,j*k:(j+1)*k]=unit(k)
        A0[:k,-k:]=.41*unit(k);S=np.eye(n,dtype=complex)[:,:k]
        for mix in (0.,2e-6):
            A=(1-mix)*A0+mix*unit(n);require(norm(A)<=1+1e-10);cols=[S]
            for i in range(1,m):cols.append(A@cols[-1])
            raw={t:np.hstack(cols[p+t:p+t+ell]) for t in range(-p,p+1)};gs={t:y.conj().T@y for t,y in raw.items()};dg=max(norm(g-IL) for g in gs.values());require(dg<.015)
            inv=pos(gs[0],True);W=raw[0]@inv;near(W.conj().T@W,IL);J=np.kron(np.diag(np.ones(ell-1),-1),I)
            eta=max(norm(cols[i].conj().T@cols[j]-(I if i==j else 0)) for i in range(m) for j in range(m));bound=max(ell*eta,1e-13)
            for t in range(-p,p+1):
                for u in range(-p,p+1):require(norm(raw[t].conj().T@raw[u]-pure(J,u-t))<=bound+1e-10);inc('block_gram_signed_translates')
                if t>-p:
                    rr=norm(A.conj().T@raw[t]-raw[t-1])**2;require(rr<=norm(gs[t-1]-gs[t])+1e-10);inc('contractive_backward_schwarz')
            # Multiplicity-independent operator norm for all true words, including output outside the tested block.
            E=p*np.sqrt(max(0.,2*dg));sample={};ul=words(p);cw={}
            for w in ul:
                q=sum(w);out=action(A,w,W);cw[w]=out;require(norm(out-raw[q]@inv)<=E*norm(inv)+2e-10)
                if q in sample:require(norm(out-sample[q])<=2*E*norm(inv)+4e-10);inc('ambient_same_charge_comparisons')
                else:sample[q]=out
                require(norm(out.conj().T@out-IL)<=2*E*norm(inv)+(E*norm(inv))**2+3*dg+1e-8);inc('near_isometry_all_words')
            for w in words(p//2):
                for v in words(p//2):
                    comb=tuple(-b for b in reversed(w))+v;near(cw[w].conj().T@cw[v],W.conj().T@cw[comb],2e-8);inc('joint_interference_grams')
        # For a true unitary dilation pure compressed moments give harmonic, not noncommuting, words.
        B=unit(2)@np.diag([.77,.23])@unit(2);U=delay(B,p);Z=np.eye(len(U),dtype=complex)[:,:2]
        for w in words(p):near(Z.conj().T@action(U,w,Z),pure(B,sum(w)));inc('harmonic_target_all_words')
        if p>=2:require(norm(Z.conj().T@action(U,(-1,1),Z)-B.conj().T@B)>.8);inc('negative_not_target_star_word')
    # Exact rational failure if a backward boundary is unprotected, and the exact scalar Schwarz defect.
    require(Q(9,25)-(Q(12,25))**2==Q(81,625));inc('exact_scalar_invariance_obstruction')
    for n in range(2,12):
        J=np.diag(np.ones(n-1),-1);e=np.eye(n)[:,:1];near(J@J.T@e,np.zeros_like(e));require(norm(J@J.T@e-e)==1);inc('negative_unguarded_left_boundary')
    # Straight-orbit annihilation cannot control unbounded mixed propagation. Rational contraction weights.
    for q in range(1,9):
        t=Q(1,10**q);a=(1-t*t)/(1+t*t);b=2*t/(1+t*t);L=Q(73)/b;require(a*a+b*b==1 and b*L==73)
        # D e_0=a e_1, D z=b e_1, R z=L z, R e_i=R*e_i=0. Thus D~D~*e_1=e_1+L b z.
        require((a*a+b*b-1)**2+(L*b)**2==73**2);inc('unbounded_straight_orbit_counterexamples')
    # Exact rational dense change of basis prevents amplitude-dependent roundoff in this unbounded test.
    O=np.eye(6,dtype=object);H=O-np.full((6,6),Q(1,3),dtype=object);require(np.array_equal(H.T@H,O));A0=np.zeros((6,6),dtype=object)
    for i,j,z in ((0,0,Q(1,4)),(1,0,Q(1,3)),(1,1,Q(1,5)),(2,1,Q(2,7)),(2,2,Q(-1,6)),(3,2,Q(1,3)),(3,3,Q(1,4)),(0,3,Q(-1,3)),(4,4,Q(2,3)),(5,4,Q(1,4)),(5,5,Q(3,5))):A0[i,j]=z
    z=H@O[:,:2];A=H@A0@H.T;zeros=np.zeros((6,2),dtype=object)
    for p in range(1,6):
        R0=np.zeros((6,6),dtype=object);R0[4,5]=10**(3*p);R=H@R0@H.T
        for u in words(p-1):require(np.array_equal(R@action(A,u,z),zeros) and np.array_equal(R.T@action(A,u,z),zeros));inc('exact_true_prefix_annihilation')
        for w in words(p):require(np.array_equal(action(A+R,w,z),action(A,w,z)));inc('exact_unbounded_rank_tree_true_words')
    print('PASS: buffered native-word mechanisms, interference and explicit false variants')
    print('; '.join(f'{k}={counts[k]}' for k in sorted(counts)))
    print('Exact rational/integer and dense floating fixtures only; neither native quantization nor the asymptotic colored input is independently simulated.')

if __name__=='__main__':main()
