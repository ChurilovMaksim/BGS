"""Exact finite character/variance controls, true unitary Weyl-frame reads, and fail-closed Bernstein checks."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product, permutations
from collections import Counter
from fractions import Fraction as F
from math import pi, exp
import hashlib, json
import numpy as np
import scipy.linalg as la
checks=Counter()
def ck(b,k):
    if not b: raise RuntimeError(k)
    checks[k]+=1
def cen(x,n):return (x+n//2)%n-n//2

def physical(n,t):
    X=np.arange(n);i,j=np.meshgrid(X,X,indexing='ij');M=np.exp(2j*pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
    def r(a):return (1-np.cos(14*pi*a))*(1+np.cos(2*pi*a))
    q=X/n;A=np.diag(np.cos(14*pi*q)+r(q)/10+r(q)*np.sin(2*pi*q)/100-.1).astype(complex)
    for ell in (-1,1):A[X,(X+ell)%n]=r(q+ell/(2*n)+.5)*(-3-4j*ell)/1000
    W=np.zeros((n*n,n,n),complex)
    for k,l in product(range(n),repeat=2):W[k*n+l,X,(X+l)%n]=np.exp(2j*pi*k*(X+l/2)/n)
    return la.expm(1j*n*t*A)@M,W

def actual():
    for n,t in [(3,.217),(5,-.106),(7,.191),(9,.072),(11,.137)]:
        U,W=physical(n,t);rng=range(n);z=n*n;X=np.arange(z);k,l=X//n,X%n;chars=np.exp(2j*pi*(k[:,None]*l[None,:]-l[:,None]*k[None,:])/n)
        V=np.eye(n,dtype=complex);vals=[];energies=[];vars=[]
        for m in range(0,2*n+1):
            if m:V=V@U
            u=W.conj().reshape(z,z)@V.ravel()/n;u2=abs(u)**2;square=V@W@V.conj().T;c=np.einsum('sij,sij->s',W.conj(),square)/n
            ck(min(np.max(abs(c-chars@u2)),np.max(abs(c-chars.conj()@u2)))<3e-13,'true_native_weyl_echo_is_positive_energy_characteristic_function');ck(abs(c.mean()-abs(np.trace(V)/n)**2)<2e-13,'uniform_single_tag_reads_exact_full_scalar_average');v=np.mean(abs(c-c.mean())**2);ck(abs(v-np.sum(u2[1:]**2))<3e-13,'true_single_tag_complex_variance_exactly_nonidentity_fourth_mass');v2=np.mean((c.real-c.mean().real)**2);ck(v2<v+2e-13,'positive_real_tag_weights_contract_variance')
            vals.append(c.real.copy());energies.append(u2.copy());vars.append(v2)
        # True commutant overlap and Fejer majorants at every native eigenphase; multiplicities need not be separated in the proof.
        zEval,vectors=np.linalg.eig(U);qq,rr=np.linalg.qr(vectors);Vg=U@qq;ck(np.max(abs(qq.conj().T@Vg-np.diag(np.diag(qq.conj().T@Vg))))<3e-11,'genuine_perturbed_unitary_eigenbasis');allb=[]
        for s in range(z):
            wm=qq.conj().T@W[s]@qq;b=np.sum(abs(wm.diagonal())**2)/n;allb.append(b)
            ck(max(row[s] for row in energies)<=b+2e-11,'actual_all_sampled_power_coefficients_bounded_by_stationary_projector');
            for T in (2,4,7):
                x=la.eigvals(U);unit=x[:,None]*x.conj()[None,:];K=abs(sum(unit**j for j in range(T))/T)**2;a=np.sum(abs(wm)**2*K)/n
                # eigenvalue ordering by actual basis; only this inequality should depend on stationary mass.
                ck(b<=a+2e-11,'fejer_majorization_of_actual_stationary_spectral_atom')
        ck(abs(sum(allb)-n)<3e-11,'entire_commutant_exact_rank_one_per_eigenvalue');
        # Small-dimensional independent-vs-one global tag control by exhaustive Cartesian readings, no Monte Carlo tolerance.
        a,b,c=1,n,n+1;D=np.array([vals[a],-.8*vals[b],.5*vals[c]]);target=np.sum(D.mean(axis=1));samples=(D[0,:,None,None]+D[1,None,:,None]+D[2,None,None,:]);vm=np.mean((samples-target)**2);vv=vars[a]+.8**2*vars[b]+.5**2*vars[c];ck(abs(vm-vv)<1e-12,'independent_three_clock_errors_add_as_variances');common=D.sum(axis=0);ck(abs(np.var(common)-vv)>1e-9,'wrong_global_tag_seed_covariance_not_zero')

def affine():
    for n,q in [(9,3),(25,5)]:
        # Exact two-dimensional primitive-character convention for Fejer boxes on two finite square prime powers.
        p=q;coords=list(product(range(n),repeat=2));idx=np.arange(n);f=abs(np.mean(np.exp(2j*pi*np.arange(q)[:,None]*idx/n),axis=0))**2;F2=f[:,None]*f[None,:];
        for order in (p,n):
            v=[F2[x,y] for x,y in coords if (max(n//np.gcd(n,x),n//np.gcd(n,y))==order)];ck(abs(np.mean(v)-(0 if order<=q else 1/q**2))<4e-15 and np.mean(np.square(v))<=1/q**2+4e-15,'all_order_sectors_exact_mean_bound_used_for_affine_variance')
        U,W=physical(n,.023);V=np.linalg.matrix_power(U,n+2);u=abs(W.conj().reshape(n*n,-1)@V.ravel()/n)**2
        for k in (0,1,2,3,7):
            multip=np.array([F2[(x-k*y)%n,y] for x,y in coords]);Z=np.array([sum(multip[i]*u[i]*np.cos(2*pi*(x*yy-z*y)/n) for i,(x,y) in enumerate(coords)) for z,yy in coords]);ck(abs(Z.mean()-u[0])<2e-14 and np.var(Z)<=sum((multip[1:]*u[1:])**2)+2e-13,'all_actual_affine_translations_unbiased_real_without_assumed_positivity')

def integers():
    for M in range(1,205):
        for B in (M,M+1,2*M,3*M):
            for j in (0,1,B//6,2*B//9,max(0,2*B//9-1),2*B//9+1):
                if 6*M+9*j>8*B:ck(9*j>2*B,'centered_escape_requires_the_charged_growing_number_of_insertions');
    for n in (41,1681,68921):
        for k,c in product(range(-19,20),repeat=2):
            if not(k or c):continue
            M=abs(k)+abs(c)/np.sqrt(2);u=k+c/np.sqrt(2);s=k-c/np.sqrt(2);kk=3*k+2*c;cc=4*k+3*c;ck(abs(kk+cc/np.sqrt(2)-(3+2*np.sqrt(2))*u)<1e-11 and abs(kk-cc/np.sqrt(2)-(3-2*np.sqrt(2))*s)<1e-11,'true_ordinary_hyperbolic_weight_action_not_a_reversed_horizontal_label');
    for p0 in (F(1,4),F(2,7),F(7,8)):
        q0=1-p0;B=F(1);v=p0*q0
        for a in (F(1,10),F(1,3),F(1),F(2)):
            lhs=float(p0)*exp(float(a*q0))+float(q0)*exp(-float(a*p0));z=a*a*v/(2*(1-a*B/3));ck(lhs<=exp(float(z))+1e-15,'bounded_increment_exponential_supermartingale_sign_and_denominator')
actual();affine();integers();print(json.dumps({'status':'PASS','checks':dict(sorted(checks.items())),'scope':'unmasked native real echo, exact nonidentity variance, differing sampling covariance, spectral majorants, affine-tag translations, cutoff tariffs; finite controls do not establish the analytic logarithmic limit or evaluate the pin'},sort_keys=True))
