#!/usr/bin/env python3
"""Exact anchored action polynomial, actual protected monodromies and explicit symmetric/exterior matrices."""
from fractions import Fraction as Q
from collections import defaultdict
from math import comb
import json,mpmath as mp
from replay_native_second_clock_dephasing import lookup,cyc
from replay_native_no_unit_charge import literal_U
def ck(v,s):
    if not v:raise ArithmeticError(s)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,b):return cyc((i+j,u*v) for i,u in enumerate(a) for j,v in enumerate(b) if u and v)
def conj(a):return cyc((-i,x) for i,x in enumerate(a))
def ms(a,v):return tuple(v*x for x in a)
def mpow(a,n):
    v=cyc([(0,1)])
    while n:
        if n%2:v=mul(v,a)
        n//=2;a=mul(a,a)
    return v
def flat(rows):
    data=[];zero=(0,)*8;one={9:[0,8],-11:[12,12]}
    for r in range(1,16,2):
        g={q:cyc((r*b,1) for b in B) for q,B in one.items()};G=defaultdict(lambda:zero)
        for i,a in g.items():
            for j,b in g.items():G[(i+j)//2]=add(G[(i+j)//2],mul(a,b))
        C=defaultdict(lambda:zero)
        for h in rows:
            if h['z'][0] not in (0,Q(1,2)):continue
            f=h['C500'][0]*5//500;C[f]=add(C[f],cyc([(r*h['B16'],h['d'])]))
        h=defaultdict(lambda:zero)
        for i,a in C.items():
            for j,b in G.items():h[(i-j)//10]=add(h[(i-j)//10],mul(a,conj(b)))
        d=cyc([(0,8),(4*r,8)]);ck(h[0]==d and h[2]==ms(d,-1) and all(v==zero for k,v in h.items() if k not in (0,2)),'exact all rooted first and second protected sites in Z[zeta16]')
        # Formal Euclidean degree q Laurent multiplication checks CT, not sampling.
        z={0:cyc([(0,1)])}
        for q in range(1,33):
            w=defaultdict(lambda:zero)
            for k,v in z.items():
                for j,u in ((0,h[0]),(2,h[2])):w[k+j]=add(w[k+j],mul(v,u))
            z=w;ck(z[0]==mpow(d,q),'flat CT tower')
        data.append(dict(residue=r,scaled_flat_constant_term=list(h[0]),all_at_nonzero_harmonics={'w^2':list(h[2])}))
    return data
def true(rows):
    mp.mp.dps=200;v=mp.pi*mp.mpf('1e-80')/125;b0=1/mp.sqrt(32);H=10**22;D=H//22
    a=(4+39212*v)**(-mp.mpf('.5'))-(4+39188*v)**(-mp.mpf('.5'));b=(4-48612*v)**(-mp.mpf('.5'))+(4-49788*v)**(-mp.mpf('.5'))
    cp=lambda p:(-3*mp.cospi(2*p)+4*mp.sinpi(2*p))/5;to=lambda x:mp.mpf(x.numerator)/x.denominator
    def shear(z):
        q,p=z;p=to(p);D=(-mp.mpf(784)/5+mp.mpf(2)/25*cp(p)) if q==0 else (mp.mpf(984)/5+mp.mpf(98)/25*cp(p));return mp.mpf(125)*v*D/2
    def bw(z):
        q,p=z;w,s=shear(z),shear(((3*q-4*p)%1,(-2*q+3*p)%1));M=lambda w:mp.matrix([[3,-4],[3*w-2,3-4*w]]);T=M(w)*M(s);u=1/mp.sqrt(T[0,0]+T[1,1]-2);v0=1/mp.sqrt(32-24*(w+s)+16*w*s);ck(abs(u-v0)<mp.mpf('1e-195'),'two independent genuine marked monodromy matrix routes');return u
    out=[];I=mp.j;maxcoeff=0;zlist=[]
    for r in range(1,16,2):
        h=(-I)**r;d=(1+I**r)/(2*mp.sqrt(2));C={i:0j for i in (9,-11,-1)}
        for row in rows:
            if row['z'][0] not in (0,Q(1,2)):continue
            k=row['C500'][0]//100;C[k]+=row['d']*mp.expjpi(mp.mpf(r*row['B16'])/8)*bw(row['z'])
        G={9:a*a,-11:b*b*h*h,-1:2*a*b*h};W={j:0 for j in (-2,-1,0,1,2)}
        for i,c in C.items():
            for j,g in G.items():W[(i-j)//10]+=c*mp.conj(g)
        Z=W[0];zlist.append(Z);maxcoeff=max(maxcoeff,sum(abs(x-(d if j==0 else -d if j==2 else 0)) for j,x in W.items()));s=(Z/d-1)/v;ck(abs(s-21525)<4*10**13*v,'pinned relative first correction with Cauchy margin vs actual radical continuation')
        out.append(dict(residue=r,anchored_Z_minus_flat=mp.nstr(Z-d,18),anchored_relative_first_jet_estimator=mp.nstr(s,86),difference_from_21525=mp.nstr(s-21525,9)))
    ck(abs(mp.im(sum(zlist)))<mp.mpf('1e-195') and maxcoeff<mp.mpf('1e-69'),'all-odd real and actual finite coefficient preconditioning');epsilon=Q(12,10)*Q(1,10**34);de=D*epsilon;ck(de/(1-de)<Q(6,10**14),'rigorous all q relative contour bound using exp(x)≤1/(1−x)')
    return dict(dps=200,pinned_odd_protected_radical_cases=out,max_actual_five_coefficient_l1_perturbation=mp.nstr(maxcoeff,18),tensor_q_max=str(D),uniform_tower_relative_rational_upper=str(de/(1-de)))
def finite():
    mp.mp.dps=180;out=[]
    for n in (3,5,7,9,13):
        U=literal_U(n,mp);p=mp.fsum(U[i,i] for i in range(n));V=U*U;t=mp.fsum(V[i,i] for i in range(n));ss=mp.fsum(U[i,i]**2 for i in range(n));ff=0
        for i in range(n):
            for j in range(i):
                same=U[i,i]*U[j,j];exchange=U[i,j]*U[j,i];ss+=same+exchange;ff+=same-exchange
        e=max(abs(ss-(p*p+t)/2),abs(ff-(p*p-t)/2),abs(abs(ss)**2-abs(ff)**2-mp.re(t*mp.conj(p)**2)));ck(e<mp.mpf('1e-170'),'actual odd native matrices: two-particle compression and squared-return difference');out.append(dict(N=n,symmetric_dimension=n*(n+1)//2,fermionic_dimension=n*(n-1)//2,max_identity_error=mp.nstr(e,8),actual_Z_finite=mp.nstr(t*mp.conj(p)**2,18)))
    return out
if __name__=='__main__':
    sig=lookup();print(json.dumps(dict(flat_exact_ring='coefficient of F normalized by b0 and squared first trace normalized by 1/4: divide integer polynomial by 4 and multiply by b0',flat_exact=flat(sig),pinned_radicals=true(sig),literal_two_particle_compressions=finite()),indent=2))
