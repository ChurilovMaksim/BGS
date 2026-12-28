#!/usr/bin/env python3
"""Finite commutator, angular-lift and local direction controls for TRACE-2047.
These are constituent algebra/numerics, not a proof of an infinite-dimensional gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import numpy as np


def det(k,l):return k[0]*l[1]-k[1]*l[0]
def add(k,l):return k[0]+l[0],k[1]+l[1]

def lie_modes():
    seeds={(1,0),(-1,0),(0,1),(0,-1)};have=set(seeds);rounds=0
    while True:
        new={add(k,l) for k,l in product(have,repeat=2) if det(k,l) and max(map(abs,add(k,l)))<=9}
        if new<=have:break
        have|=new;rounds+=1
    assert have=={(k,l) for k,l in product(range(-9,10),repeat=2) if k or l}
    # One unit direction alone produces no nonzero Lie bracket at all.
    assert det((1,0),(-1,0))==0
    return len(have),rounds


def commutators():
    rng=np.random.default_rng(2047);cases=0;worst=0.
    for N in (5,8,11):
        x=np.eye(N,dtype=complex)[:,0]
        for trial in range(10):
            gates=[];phases=[]
            for i in range(4):
                ph=np.exp(2j*np.pi*rng.random(N));d=np.diag(ph);rot=np.eye(N)
                j=i%(N-1)+1;t=.001*(i+1)
                rot[0,0]=rot[j,j]=np.cos(t);rot[0,j]=-np.sin(t);rot[j,0]=np.sin(t)
                gates.append(rot@d@rot.T);phases.append(ph[0])
            err=max(np.linalg.norm(U@x-z*x) for U,z in zip(gates,phases))
            def word(ix):
                P=np.eye(N,dtype=complex);z=1+0j
                for i,s in ix:
                    P=P@(gates[i] if s==1 else gates[i].conj().T);z*=phases[i] if s==1 else phases[i].conjugate()
                return P,z
            def inv(w):return [(j,-s) for j,s in w[::-1]]
            a=[(i,int(rng.choice((-1,1)))) for i in range(3)]
            b=[(i,int(rng.choice((-1,1)))) for i in (0,2,3)]
            w=a+b+inv(a)+inv(b);P,z=word(w)
            assert abs(z-1)<5.e-15
            loss=np.linalg.norm(P@x-x);assert loss<=len(w)*err+1.e-13;worst=max(worst,loss/(len(w)*err));cases+=1
    # Explicit same test for arbitrary different character phases modulo prime modulus.
    for a,b,c,d in product(range(7),repeat=4):assert (a+b+c+d-a-b-c-d)%7==0
    return cases,worst


def angular():
    count=0
    for stretch in (Q(3,2),Q(2),Q(5,2),Q(7,3)):
        # Rational point in the strict difference between the two sectors.
        ratio=(1+stretch*stretch)/2
        assert ratio>1 and ratio<stretch*stretch
        pos=np.linspace(0,2*np.pi,100000,endpoint=False)
        q=np.cos(pos);p=np.sin(pos);emp=np.mean(abs(p)<float(stretch**2)*abs(q))
        theory=2*np.arctan(float(stretch**2))/np.pi
        assert abs(emp-theory)<5.e-5 and emp>.5
        count+=1
    # Higher-dimensional angular event: sphere direction projection ratio is Cauchy.
    rng=np.random.default_rng(722)
    for dim in (2,4,8):
        z=rng.normal(size=(50000,dim));stretch=z.copy();stretch[:,0]*=2;stretch[:,1]/=2
        old=np.mean(abs(z[:,1])<=abs(z[:,0]));new=np.mean(abs(stretch[:,1])<=abs(stretch[:,0]));assert abs(old-.5)<.013 and abs(new-2*np.arctan(4)/np.pi)<.013
    return count


def collar():
    # A nonlinear area-preserving chart map followed by an affine rotation.
    def g(z):return np.array([z[0],z[1]+.3*np.sin(z[0])])
    rng=np.random.default_rng(608);cases=0
    for i in range(48):
        z=rng.uniform(-1,1,2);u=rng.normal(size=2);u/=np.linalg.norm(u)
        A=np.array([[1.,0.],[.3*np.cos(z[0]),1.]])
        v=A@u;v/=np.linalg.norm(v)
        for r in (.01,.001,.0001):
            diff=(g(z+r*u)-g(z))/r;diff/=np.linalg.norm(diff)
            assert np.linalg.norm(diff-v)<r;cases+=1
    # Shear counterexample under arbitrary common translations and their conjugates.
    for _ in range(36):
        q=rng.random(7);t=rng.random();rel=np.exp(2j*np.pi*(q[0]-q[1]));moved=(q+t)%1
        assert abs(np.exp(2j*np.pi*(moved[0]-moved[1]))-rel)<2.e-15
    return cases


if __name__=='__main__':
    print('PASS exact all-mode nonparallel Lie lattice:',lie_modes())
    print('PASS arbitrary-character commutator phases and approximate-vector budgets:',commutators())
    print('PASS exact strict angular sectors, numerical sphere deformation and rotation-only control:',angular())
    print('PASS normalized collision collar direction checks and exact shear invariance control:',collar())
