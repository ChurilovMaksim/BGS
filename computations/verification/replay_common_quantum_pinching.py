#!/usr/bin/env python3
"""Finite exact offset probability and independent numerical nested pinching checks."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def need(x, name):
    if not x:
        raise ArithmeticError(name)


def exact_offsets():
    # Sorting translates of a unit-width grid on the period-one offset.
    eta = Q(1,2)
    xs = [Q(t,24) for t in range(-27,37,3)]
    hit=0
    for a in xs:
        for b in xs:
            cuts=sorted({Q(0),eta,a % eta,b % eta})
            measured = Q(0)
            for u, v in zip(cuts,cuts[1:]):
                mid=(u+v)/2
                if (a-mid)//eta != (b-mid)//eta:
                    measured += v-u
            need(measured/eta==min(1,abs(b-a)/eta),'exact offset separation')
            hit+=1
    return hit


def hs(A):
    return float(np.linalg.norm(A,"fro")/np.sqrt(A.shape[0]))


def pin(A, axes, bins):
    D=axes.T.conj() @ A @ axes
    for i,bi in enumerate(bins):
        for j,bj in enumerate(bins):
            if bi!=bj:
                D[i,j]=0
    return axes @ D @ axes.T.conj()


def finite_trial(n,k,e,seed):
    rng=np.random.default_rng(seed)
    arr=[]
    for i in range(k):
        D=np.diag(rng.uniform(-.6,.6,n))
        Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        arr.append(D+e*(Z+Z.T.conj())/np.sqrt(n))
    current=list(arr); Qmat=np.eye(n,dtype=complex); groups=[np.arange(n)]
    C=[]; widths=[]; stage_loss=[]
    for k0 in range(k-1):
        active=list(range(k0,k))
        delta=max(hs(current[i]@current[j]-current[j]@current[i])
                  for i in active for j in active)
        eta=max(delta,1e-14)**(1/3)
        eigen=np.zeros(n); refined=np.zeros((n,n),dtype=complex)
        for g in groups:
            old=Qmat[:,g]
            eigen[g],vect=np.linalg.eigh(old.T.conj()@current[k0]@old)
            refined[:,g]=old@vect
        cuts=sorted({0.0,eta,*[float(l % eta) for l in eigen]})
        expected=0.
        stages=[]
        for a,b in zip(cuts,cuts[1:]):
            if b<=a:continue
            u=(a+b)/2
            keys=np.full(n,-1,dtype=int); pointer=0
            have=[]
            for g in groups:
                lab=np.floor((eigen[g]-u)/eta).astype(int)
                for lb in sorted(set(lab)):
                    o=g[lab==lb]; keys[o]=pointer; pointer+=1;have.append(o)
            loss=sum(hs(pin(current[j],refined,keys)-current[j])**2 for j in active[1:])
            expected+=loss*(b-a)/eta
            stages.append((loss,keys,have))
        Qmat=refined
        pos,keys,groups=min(stages,key=lambda x:x[0])
        need(pos<=expected+1e-10,'pigeonhole')
        need(expected<=len(active[1:])*delta/eta+1e-10,'integrated loss')
        stage_loss.append(pos)
        rounded=np.array(eigen)
        for g in groups:rounded[g]=eigen[g[0]]
        C.append((Qmat*rounded)@Qmat.T.conj()); widths.append(eta)
        for j in active[1:]:
            current[j]=pin(current[j],Qmat,keys)
    C.append(current[-1]);widths.append(0.)
    max_comm=max(hs(X@Y-Y@X) for X in C for Y in C)
    need(max_comm<5e-12,'common exact block algebra (floating check)')
    worst_violation=0.
    for i,X in enumerate(C):
        exact_nested=pin(arr[i],Qmat,keys)
        opp=float(np.linalg.norm(X-exact_nested,ord=2))
        need(opp<widths[i]+1e-11,'common final pinch closeness in operator norm')
        worst_violation=max(worst_violation,max(0.,opp-widths[i]))
    for w in rng.normal(size=(12,k)):
        old=sum(x*Z for x,Z in zip(w,arr))
        new=sum(x*Z for x,Z in zip(w,C))
        room=sum(abs(x)*b for x,b in zip(w,widths))
        need(np.linalg.eigvalsh(new)[-1]<=np.linalg.eigvalsh(old)[-1]+room+1e-11,'common upper pencil order')
    return dict(N=n,channels=k,scale=e,max_final_HS=max(hs(A-B) for A,B in zip(arr,C)),
                max_commutation_roundoff=max_comm,
                common_pinch_max_op_bound_violation=worst_violation,
                independently_tested_tilt_directions=12)


if __name__=="__main__":
    entries=[finite_trial(n,k,e,seed) for n, k, e, seed in
             [(12,3,.001,4),(24,4,.001,3),(36,4,.0001,2),(48,5,.00005,1)]]
    print(json.dumps(dict(status='PASS',exact_offset_distribution_controls=exact_offsets(),
                          finite_numerical_nested_pinch=entries,
                          self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          scope='Synthetic finite matrices; no nonlinear quantum asymptotic is tested.'),indent=2))
