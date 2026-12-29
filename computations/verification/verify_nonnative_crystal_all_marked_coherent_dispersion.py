"""Finite structural controls for a nonnative diagnostic obstruction only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from fractions import Fraction as F
from random import Random
from math import factorial, prod, pi, sqrt, cos, acos
import json
from pathlib import Path
import sys
import numpy as np


def compose(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def cycles(a):
    seen=set();out=[]
    for i in range(len(a)):
        if i in seen:continue
        cyc=[];j=i
        while j not in seen:cyc.append(j);seen.add(j);j=a[j]
        out.append(cyc)
    return out

def cycle_controls():
    ncases=0;rows=0
    for m in range(1,8):
        perms=list(permutations(range(m)))
        for n in (m,m+1,2*m+1,41):
            target=prod(n+j for j in range(m));assert sum(n**len(cycles(a)) for a in perms)==target
            assert sum(n**(len(cycles(a))-1) for a in perms)==target//n
            ncases+=1
            for s in perms[:min(5,len(perms))]:
                assert sum(n**len(cycles(compose(inv(s),a))) for a in perms)==target
                rows+=1
    return {'integer_cycle_polynomial_checks':ncases,'exact_gram_row_and_contraction_sum_checks':rows}


def direct_contraction(n,pi0,marks,x,y):
    m=len(pi0);val=0j
    for aa in product(range(n),repeat=m):
        bb=tuple(aa[pi0[i]] for i in range(m))
        z=y[aa[0]].conjugate()*x[bb[-1]]
        for i in range(m-1):z*=marks[i][bb[i],aa[i+1]]
        val+=z
    return val


def by_cycles(n,pi0,marks,x,y):
    # edge from pi(i) to i+1, matrix A_i on that ordered edge.
    m=len(pi0);gamma=tuple((i+1)%m for i in range(m));tau=compose(gamma,inv(pi0));As=[*marks,np.outer(x,y.conjugate())]
    out=1+0j
    for cyc in cycles(tau):
        mat=np.eye(n,dtype=complex)
        for vertex in cyc:mat=mat@As[inv(pi0)[vertex]]
        out*=np.trace(mat)
    return out


def wx(n,a,b):
    j=np.arange(n);M=np.zeros((n,n),complex);M[j,(j+a)%n]=np.exp(2j*pi*(b*j+b*a/2)/n);return M


def contractions():
    rng=np.random.default_rng(20261229);count=0;maxerr=0.
    for n in (2,3,5):
        for m in range(1,5):
            for _ in range(4):
                marks=[wx(n,int(rng.integers(n)),int(rng.integers(n))) for i in range(m-1)]
                x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x)
                y=rng.normal(size=n)+1j*rng.normal(size=n);y/=np.linalg.norm(y)
                gamma=tuple((i+1)%m for i in range(m))
                for perm in permutations(range(m)):
                    exact=direct_contraction(n,perm,marks,x,y);fast=by_cycles(n,perm,marks,x,y)
                    maxerr=max(maxerr,float(abs(exact-fast)));assert abs(exact-fast)<1e-10
                    assert abs(exact)<=n**(len(cycles(compose(gamma,inv(perm))))-1)+1e-10
                    count+=1
    return {'actual_noncommuting_marked_permutation_contractions':count,'max_direct_vs_cycles_error':maxerr}


def cr(n,a):
    l=(n-1)//2;h=n/l;z=np.ravel(np.array([np.arange(l)*h,np.arange(l)*h+a]).T);return np.sort(np.r_[z,a/2])


def pair_defects(n,z):
    # Direct principal differences; all scales unfolded.
    gap=(z[:,None]-z[None,:]+n/2)%n-n/2
    l=n//2
    overlap=(l/n)*np.sinc(l*gap/n)/np.sinc(gap/n)
    full=np.sinc(gap)/np.sinc(gap/n)
    D=np.sum(full**2)/n-1
    B2=overlap**2;np.fill_diagonal(B2,0.)
    c=4*D-2
    E=np.sum(B2*(2*np.cos(2*pi*l*gap/n)-c)**2)/n
    return float(D),float(E)


def reservoir_controls():
    # Numerical exact Newton fit target of synthetic small low-order moments.
    # The manuscript uses the real native prefix and an exact contraction.
    rng=np.random.default_rng(3);count=0;largest=0.;defects=[]
    for N in (81,201,401,801):
        d=.4;a=acos(2*d-1)/pi;z=cr(N,a);original=pair_defects(N,z)
        assert abs(original[0]-d)<C(N)*.2 and original[1]<C(N)*2
        r0=int(N**.65);J=2
        grid=np.arange(r0)*(2*pi/r0);angles=z*2*pi/N
        # nearest cyclic original points
        idx=np.argmin(np.abs((angles[None,:]-grid[:,None]+pi)%(2*pi)-pi),axis=1)
        assert len(set(idx.tolist()))==r0
        angles[idx]=grid
        baseline=np.mean(np.exp(1j*np.arange(1,J+1)[:,None]*angles),axis=1)
        target=baseline+(.1/N)*(rng.normal(size=J)+1j*rng.normal(size=J))
        required=(target-baseline)*N/r0
        def q(x):return np.array([np.ones_like(x),*sum(([-np.sin(h*x),np.cos(h*x)] for h in range(1,J+1)),[])])
        def v(x):return np.array([x,*sum(([np.cos(h*x)/h,np.sin(h*x)/h] for h in range(1,J+1)),[])])
        q0=q(grid);vb=v(grid);c=np.zeros(1+2*J)
        goal=np.array([0,*sum(([required[h-1].real/h,required[h-1].imag/h] for h in range(1,J+1)),[])])
        for _ in range(8):
            x=grid+c@q0;res=np.mean(v(x)-vb,axis=1)-goal
            jac=q(x)@q0.T/r0;c-=np.linalg.solve(jac,res)
        shifts=c@q0;angles[idx]=grid+shifts
        err=max(abs(np.mean(np.exp(1j*np.arange(1,J+1)[:,None]*angles),axis=1)-target))
        assert err<1e-12 and abs(np.sum(shifts))<1e-10
        largest=max(largest,float(err));count+=1
        # Two separated families give bounded unit-bin count (even if close
        # to each other). A moment fit need not imply native F/Egorov.
        ss=np.sort((angles[idx]%(2*pi))/(2*pi)*N);assert np.min(np.diff(np.r_[ss,ss[0]+N]))>N/(2*r0)
        fitted=pair_defects(N,angles*N/(2*pi));defects.append([N,*original,*fitted])
    return {'numeric_separated_reservoir_moment_controls':count,'max_normalized_moment_error':largest,'base_and_fitted_D_E_controls':defects}


def C(n):return 20/n


def main():
    result={'cycles':cycle_controls(),'contractions':contractions(),'reservoir':reservoir_controls(),'status':'PASS (finite controls only)'}
    data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
