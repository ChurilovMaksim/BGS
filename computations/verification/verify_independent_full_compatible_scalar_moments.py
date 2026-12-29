"""Finite exact-structure guards for the full-compatible scalar proof, not an asymptotic test."""
if not __debug__:raise RuntimeError('Verification requires standard Python without optimization.')
from collections import Counter
from itertools import product,combinations
from math import pi
import cmath,json,decimal
import numpy as np
from random import Random
C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def ch(x):return np.exp(2j*pi*np.remainder(x,1))
def model(n,rad,sites,kernel):
    # All n^2 characters on the same finite group. No independent fibre phases.
    X=np.array(list(product(range(n),repeat=2))); phase=ch(X@X.T/n)
    Q=np.array(list(product(range(-rad,rad+1),repeat=2)))
    ix=lambda a: (int(a[0])%n)*n+(int(a[1])%n)
    z=[ix(a) for a in sites]
    mu=np.zeros(n*n);mu[z]=np.array([j+2 for j in range(len(z))],float)
    mu/=mu.sum()
    f=np.array([cmath.exp(2j*pi*(int(x[0])+int(x[1])**2)/(n+4))*(.8+.2*np.cos(2*pi*x[1]/n)) for x in X])
    y=phase@(mu*f)
    if kernel=='physical-support':
        g=np.sign(mu);cf=(phase.conj()@g)/(n*n)
    else:
        # Positive bandlimited Fejer-type bump centered on a physically occupied cell.
        d=(X-X[z[0]])/n
        bump=[abs(np.mean(ch(d[:,j,None]*np.arange(rad+1)[None,:]),axis=1))**2 for j in (0,1)]
        g=bump[0]*bump[1];cf=(phase.conj()@g)/(n*n)
    qix=[ix(l) for l in Q]
    C2=sum(abs(cf[qix])**2);err=np.dot(mu,1-g)
    ck(abs(C2-np.mean(g*g))<5e-14,'all_true_signed_cutoff_coefficients_parseval')
    neigh=np.array([[ix(x+l) for l in Q] for x in X])
    Gram=phase@mu
    for xi,x in enumerate(X):
        local=phase[qix]@(mu*f*phase[xi]);v=np.array([y[i] for i in neigh[xi]])
        ck(np.max(abs(local-v))<3e-13,'one_global_phase_field_actual_neighborhood')
        rec=np.dot(cf[qix],v)
        ck(abs(y[xi]-rec)<=err+5e-13,'complex_cutoff_reconstruction_no_phase_drop')
        ck(sum(abs(v)**2)*C2+5e-13>=max(0,abs(y[xi])-err)**2,'arbitrary_center_energy_emission')
    for s in (.05,.18,.32,.54):
        strong=abs(y)>=s;packed=[];top=0;bad={ix(a) for a in X if abs(Gram[ix(a)])>s*s/8}
        for xi,x in enumerate(X):
            active=[l for j,l in enumerate(Q) if strong[neigh[xi,j]]]
            P=[]
            for l in active:
                if all(ix(l-p) not in bad for p in P):P.append(l)
            ck(all(any(ix(l-p) in bad for p in P) for l in active),'all_large_neighbor_indices_covered')
            ck(len(P)<=8/s**2 and len(active)<=len(bad)*len(P),'complex_gram_packing_bound_and_cover')
            ck(sum(abs(y[ix(x+l)]) for l in P)**2<=len(P)+(len(P)*(len(P)-1))*s*s/8+1e-10,'phase_aligned_gram_direct')
            top=max(len(active),top)
        A=np.sum((abs(y[neigh[strong,:]]))**2)
        B=sum(abs(y[j])**2*sum(strong[ix(x-l)] for l in Q) for j,x in enumerate(X))
        ck(abs(A-B)<2e-10 and A<=top*sum(abs(y)**2)+2e-10,'translation_double_count_before_global_cap')
        if s>2*err:
            ck(np.mean(strong)*s*s/(4*C2)<=np.mean(abs(y)**2)*top+1e-10,'true_spreading_and_packing_joint')
    ck(np.max(np.abs(mu-f*mu))>.02,'phase_free_replacement_is_not_exact')
for n in (7,11,13):
    sites=[(0,0),(1,3),(2,2),(4,1),(3,3),(0,4),(1,5),(5,5)]
    model(n,(n-1)//2,sites,'physical-support')
    model(n,2,sites,'finite-fejer')
# Test entire interaction-interval expansion, including split components and
# exact normalized denominator, against sums over all dependent finite bits.
rng=Random(625)
for K in range(2,10):
    bits=np.array(list(product(range(2),repeat=K)))
    for trial in range(19):
        one=rng.uniform(-.45,.45)*np.arange(1,K+1)/K
        base=np.exp(bits@one);freq=np.array([rng.uniform(.20,.80) for _ in range(K)])
        single=[abs((1+np.exp(one[j])*ch(freq[j]))/(1+np.exp(one[j]))) for j in range(K)]
        q=max(max(single),.2);total_log=0;factor=1;VS=np.zeros(len(bits))
        for h in range(K):
            for r in (1,2,3):
                S=list(range(max(0,h-r),min(K,h+r+1)))
                powc=2e-3*(.19**(r-1))*rng.uniform(-1,1)
                term=powc*np.prod(1-2*bits[:,S],axis=1);VS+=term;d=max(abs(term))
                total_log+=d;factor*=1+q**(-len(S))*np.expm1(d)
        weights=base*np.exp(VS);obs=abs(np.dot(weights,ch(bits@freq)))/sum(weights)
        ck(obs<=q**K*np.exp(total_log)*factor+4e-15,'all_dependent_pulse_denominator_and_supports')
        nointeraction=abs(np.dot(base,ch(bits@freq)))/sum(base)
        ck(abs(nointeraction-np.prod(single))<3e-15,'untouched_pulse_factors_are_exact')
# Real hyperbolic, irrational homoclinic labels, including both centered-lift tails.
from decimal import Decimal as D
decimal.getcontext().prec=66
L=((D(3),D(-2)),(D(-4),D(3))) # L^T (physical L has rows (3,-4),(-2,3))
lam=D(3)+2*D(2).sqrt();g0=D(1)/lam
def mv(a):return tuple(row[0]*a[0]+row[1]*a[1] for row in L)
def ctr(x):return x-(x+D('.5')).to_integral_value(rounding=decimal.ROUND_FLOOR)
words={}
for a in product(range(-13,14),repeat=2):
    if not any(a):continue
    k=tuple(map(D,a));t=mv(k);s=tuple((lam*k[j]-t[j])/(lam-g0) for j in range(2));u=tuple(k[j]-s[j] for j in range(2))
    seq=[]
    for j in range(-13,14):
        scale=lam**(-abs(j));ww=u if j<0 else tuple(-g for g in s)
        seq.append(tuple(ctr(x*scale) for x in ww))
    word=[]
    for z,b in zip(seq,seq[1:]):
        r=tuple(mv(z)[i]-b[i] for i in range(2));d=tuple(int(x.to_integral_value()) for x in r)
        ck(max(abs(x-i) for x,i in zip(r,d))<D('1e-50'),'genuine_quadratic_irrational_jump_integrality')
        if max(map(abs,z))<D('.04'):ck(d==(0,0),'inactive_dates_have_zero_jumps')
        word.append(d)
    ck(tuple(word) not in words,'finite_two_sided_jump_word_injective')
    words[tuple(word)]=a
print(json.dumps({'scope':'Finite dependent pulses, exact Fourier model and native hyperbolic jumps; not fixed-coupling high moment asymptotics','checks':C},sort_keys=True,indent=2))
