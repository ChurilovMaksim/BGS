#!/usr/bin/env python3
"""Independent source-specific controls for 21969cae and b102752b, including literal large-tower conic submatrices."""
import sys
if not __debug__ or sys.flags.optimize:raise RuntimeError('Unoptimized Python is required.')
import math,cmath,itertools,json,random
from collections import Counter,defaultdict
import numpy as np
from scipy.linalg import expm
chk=Counter();rng=random.Random(63118)
def ck(test,s):
    if not test:raise ArithmeticError(s)
    chk[s]+=1
def centered(v,n):return (v+n//2)%n-n//2
R={0:1,7:-.5,-7:-.5};P=defaultdict(float)
for k,x in R.items():
    for j,w in ((-1,.5),(1,.5),(0,1)):P[k+j]+=w*x
A=defaultdict(complex);A[0,0]=-.1;A[7,0]=A[-7,0]=.5
for k,x in P.items():
    A[k,0]+=x/10;A[k+1,0]+=x/(200j);A[k-1,0]-=x/(200j)
    A[k,1]+=x*(-3-4j)/1000;A[k,-1]+=x*(-3+4j)/1000
A={k:x for k,x in A.items() if abs(x)>1e-16};ck(sum(map(abs,A.values()))<3,'physical_generator_absolute_cap')
frame={}
for n,tau in ((5,.009),(9,.004),(15,.003),(41,1e-80)):
    h=pow(2,-1,n);i8=pow(8,-1,n);v=np.arange(n);z=np.exp(2j*np.pi*v/n);H=np.zeros((n,n),complex)
    for (k,c),a in A.items():H[v,(v+c)%n]+=a*z[(k*(v+h*c))%n]
    K=z[(-i8*(3*v[:,None]**2-2*v[:,None]*v+3*v**2))%n]/math.sqrt(n);U=expm(1j*n*tau*H)@K
    ck(np.max(abs(H-H.conj().T))<4e-15 and np.max(abs(U@U.conj().T-np.eye(n)))<2e-14,'literal_or_stress_ordinary_unitary_without_fibre_rephase')
    for m in ((1,5,11) if n==41 else (1,2,7)):
        V=np.linalg.matrix_power(U,m);mass=np.array([[abs(sum(z[(-k*(v+h*c))%n]*V[v,(v+c)%n])/n)**2 for c in range(n)] for k in range(n)])
        ck(abs(mass.sum()-1)<2e-13,'true_full_Weyl_parseval_all_clock')
        raw=[];exp=[]
        for a,b in itertools.product(range(n),repeat=2):
            act=(V*V[(v[:,None]+b)%n,(v+b)%n].conj()*z[(a*(v-v[:,None]))%n]).sum()/n
            pred=(mass*z[(a*v-b*v[:,None])%n]).sum()
            ck(abs(act-pred)<2e-13,'actual_raw_echo_equals_signed_Weyl_mass_transform');raw.append(act);exp.append(pred)
        raw=np.array(raw);p0=abs(np.trace(V)/n)**2
        ck(abs(raw.mean()-p0)<3e-13,'unbiased_true_pinned_mean_no_offset')
        ck(abs(np.mean(abs(raw-p0)**2)-(np.sum(mass*mass)-p0**2))<5e-13,'exact_complex_variance_equals_nonidentity_fourth_mass')
        ck(np.var(raw.real)<=np.mean(abs(raw-p0)**2)+1e-13,'real_readout_variance_contracts')
        if n==41 and m==5:ck(p0>.99999999 and np.sum(mass[1:,:]**2)<1e-18,'negative_scalar_must_never_be_included_in_nonidentity_front')
    if n==41:continue
    ev,Z=np.linalg.eig(U);X=Z.conj().T@Z
    ck(np.max(abs(X-np.eye(n)))<1e-10,'simple_stress_eigenbasis_valid')
    gaps=np.angle(ev[:,None]/ev);J=9;S=[(1,0),(0,1),(1,1)]
    Hmat=[]
    for k,c in S:
        W=np.zeros((n,n),complex);W[v,(v+c)%n]=z[(k*(v+h*c))%n];Hmat.append((Z.conj().T@W@Z).flatten()/math.sqrt(n))
    F=np.array(Hmat).T
    for theta in (0.,.24,1.4,-2.1):
        diff=np.angle(np.exp(1j*(gaps-theta))).flatten();filt=abs(sum(np.exp(1j*j*diff) for j in range(J))/J)**2;arc=(abs(diff)<=1/J)
        E=F.conj().T@(arc[:,None]*F);M=F.conj().T@(filt[:,None]*F)
        # Fejer is >= .9 over angle 1/J, and compressions preserve order.
        ck(np.linalg.eigvalsh(M-.90*E).min()>-1e-12,'positive_Fejer_compressed_arc_operator_comparison')
        direct=np.eye(len(S),dtype=complex)/J
        for j in range(1,J):
            mat=F.conj().T@(np.exp(1j*j*diff)[:,None]*F);direct+=(1-j/J)*(mat+mat.conj().T)/J
        ck(np.max(abs(M-direct))<4e-11,'unmonitored_two_sided_Fejer_lags_after_projection')
def mass(x):k,c=x;return abs(k)+abs(c)/math.sqrt(2)
def cone(x):
    k,c=x;u=k+c/math.sqrt(2);s=k-c/math.sqrt(2)
    return 1 if abs(s)>=2*abs(u) else -1 if abs(s)<=abs(u)/2 else 0
def weight(x):return (1+mass(x))**(24*cone(x))
def lin(x):k,c=x;return (3*k+2*c,4*k+3*c)
geom={}
for n,radius in ((463,4),(1681,15),(41**3,16)):
    I=[x for x in itertools.product(range(-radius,radius+1),range(-2*radius,2*radius+1)) if 0<mass(x)<=radius and mass(x)<=n/100];idx={x:i for i,x in enumerate(I)};h=pow(2,-1,n)
    # First-order genuine finite commutator; normalized operator remainder <= (6N tau)^2 exp(6Ntau), times exactly one condition number.
    mat=np.zeros((len(I),len(I)),complex);active=0
    for i,x in enumerate(I):
        p=lin(x)
        if p in idx:mat[idx[p],i]+=weight(p)/weight(x)
        for (u,v),coef in A.items():
            dest=tuple(centered(q,n) for q in (p[0]+u,p[1]+v))
            if dest not in idx:continue
            val=-2j*math.sin(2*math.pi*((h*(u*p[1]-v*p[0]))%n)/n)
            mat[idx[dest],i]+=weight(dest)/weight(x)*1j*n*1e-80*coef*val
            active+=abs(val)>.00001
    ck(active>0,'nonzero_true_finite_sine_perturbation_retained')
    sigma=np.linalg.svd(mat,compute_uv=False)[0];cond=max(map(weight,I))/min(map(weight,I));tail=cond*(6*n*1e-80)**2*1.001
    ck(sigma+tail<.25,'true_finite_complete_mask_polyweight_operator_bound_with_analytic_kick_remainder')
    geom[n]={'labels':len(I),'signed_weighted_compression_sigma':float(sigma),'discarded_weighted_norm_upper':tail}
# All block ratios checked at the shell's extremal endpoints rather than witness alone.
X=[x for x in itertools.product(range(-43,44),range(-55,56)) if 0<mass(x)<=40]
shell=lambda x:(math.floor(math.log(2*mass(x))/math.log(1.1)),cone(x))
B=defaultdict(list)
for x in X:B[shell(x)].append(x)
G=set()
for x in X:
    p=lin(x);h=int(mass(x)/10)+1
    for a,b in itertools.product(range(-h,h+1),range(-2*h,2*h+1)):
        y=(p[0]+a,p[1]+b)
        if y!=(0,0) and mass(y)<=40 and mass((a,b))<=mass(x)/10 and shell(y) in B:G.add((shell(x),shell(y)))
for g,h in G:ck(max(map(weight,B[h]))/min(map(weight,B[g]))<=(.75)**24*(1+1e-12),'entire_good_shell_extreme_weight_ratio')
for i in B:
    ck(sum(g==i for g,h in G)<=180 and sum(h==i for g,h in G)<=180,'both_good_neighbor_degrees')
print(json.dumps({'checks':dict(sorted(chk.items())),'actual_conic_remainder_bound':geom,'source_bindings':['21969caecd0e260120e794051a1dde7074a984d84373b9ebe932a6c058d6e0ff','b102752b6b4721fcc07f6049464d01a3ab440d8b1cd4072c514d4775feb0121b'],'scope':'Finite literal-vs-stress source-specific checks; no complete-pin or asymptotic claimed.'},sort_keys=True))
