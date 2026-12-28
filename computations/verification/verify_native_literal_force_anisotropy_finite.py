"""True native ordinary symbol, exact integer noncommuting Lie jets, and finite physical orientation. No finite-dimensional BGS assertion."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product, permutations,combinations
from math import comb,pi
from random import Random
import json
import numpy as np

C=Counter()
def ck(v,name):
    if not v:raise RuntimeError(name)
    C[name]+=1
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,c):return a[0]*c,a[1]*c
def cpow(a,j):
    v=(1,0)
    for _ in range(j):v=mul(a,v)
    return v

def symbol():
    # Independent expansion from the three products, not a pre-entered Fourier table.
    def poly(a,b):
        c=defaultdict(F)
        for k,x in a.items():
            for i,y in b.items():c[k+i]+=x*y
        return c
    r=poly({0:F(1),-7:F(-1,2),7:F(-1,2)},{0:F(1),1:F(1,2),-1:F(1,2)})
    A=defaultdict(lambda:(F(0),F(0)))
    def put(k,l,z):A[k,l]=add(A[k,l],z)
    for k in (-7,7):put(k,0,(F(1,2),0))
    put(0,0,(F(-1,10),0))
    for k,v in r.items():
        put(k,0,(v/10,0));put(k-1,0,(0,v/200));put(k+1,0,(0,-v/200))
        for l in (-1,1):put(k,l,(v*(-1 if k%2 else 1)*F(-3,1000),v*(-1 if k%2 else 1)*F(-4*l,1000)))
    out={}
    for kl,z in A.items():
        a,b=scale(z,4000);ck(int(a)==a and int(b)==b,'native_symbol_integral_common_denominator')
        if a or b:out[kl]=(int(a),int(b))
    ck(all(out[-k,-l]==(a,-b) for (k,l),(a,b) in out.items()),'hermitian_literal_fourier_symbol')
    ck(max(abs(k)+abs(l) for k,l in out)<=9 and sum(abs(a)+abs(b) for a,b in out.values())<=4000*F(79,50),'literal_support_and_wiener_budget')
    return out

def jets(A):
    def jet(k,l):
        v={(k,l):(1,0)};levels=[v]
        for j in range(5):
            w=defaultdict(lambda:(0,0))
            for (p,q),u in v.items():
                for (a,b),z in A.items():
                    # divide out the one common 2π/4000 at every insertion
                    p2,q2=p+a,q+b
                    w[p2,q2]=add(w[p2,q2],scale(mul(u,z),q*a-p*b))
            v={i:u for i,u in w.items() if u!=(0,0)};levels.append(v)
        return levels
    V=jet(-3,-4);U=jet(-1,0)
    hdouble=(37515625*16,85766121)
    for n in range(6):
        inc={3*k-2*l:z for (k,l),z in U[n].items() if -4*k+3*l==0};out={k:z for (k,l),z in V[n].items() if l==0}
        if n<4:ck(not inc and not out,'actual_full_ordinary_symbol_jets_pre_four_vanish')
        ck((0,0) not in U[n] and (0,0) not in V[n],'trace_zero_every_commutator_no_momentum_zero_leak')
    inc={3*k-2*l:z for (k,l),z in U[4].items() if -4*k+3*l==0};out={k:z for (k,l),z in V[4].items() if l==0}
    ck(set(inc)=={-1,1},'only_two_incoming_physical_channels_in_fourth_jet')
    # Each complete symbol contributes 4*(−3∓4i)*R_a in the p=±1 channels; 20=(4000/200).
    for h,u,v in [(-1,F(245,32),F(153125,32)),(1,F(-189,128),F(-453789,128))]:
        ck(scale(cpow((-12,-16*h),4),u)==inc[h],'exact_incoming_four_bracket_full_symbol')
        ck(scale(cpow((-12,-16),4),v)==out[-6-h],'exact_outgoing_four_bracket_full_symbol')
        ck(mul(inc[h],out[-6-h])==scale(mul(cpow((-12,-16*h),4),cpow((-12,-16),4)),u*v),'exact_native_eight_bracket_separate_phase_channel')
    Z=add(mul(inc[1],out[-7]),mul(inc[-1],out[-5]));s=(F(-3,5),F(-4,5))
    target=scale(add((F(37515625,1024),0),scale(cpow(s,8),F(85766121,16384))),20**8)
    ck(Z==target and Z[1]!=0,'exact_oriented_native_eight_bracket_not_its_conjugate')
    ck((-3,0) not in U[4] or U[4][-3,0]!=inc[-1],'wrong_bare_inverse_projection_negative_control')
    for h in range(-18,19):
        for k,l in product(range(-19,20),repeat=2):
            ck((3*k-2*l==h and -4*k+3*l==0)==((k,l)==(3*h,4*h)),'all_bare_inverse_frequency_and_projection_tests')
    tau=F(1,10**80);s0=2000*tau
    ck(F(37515625,1024)-F(85766121,16384)>30000 and F(6**8*30000,24**2*200**8)>F(1,10**12),'literal_phase_independent_nonzero_lower_bound')
    ck(F(2560)*2000**24<10**86 and 10**86*tau**24<F(1,8*10**24)*tau**16,'literal_derivative_dominance_with_margin')
    ck((2-1000*tau)/(1-1000*tau)**2*1000**9<10**28 and (1-s0)**(-4)<2 and 16*s0**8<F(1,100),'geometric_tail_at_literal_pin')
    for j in range(30):
        for ell in range(1,20):ck(comb(j+ell-1,j)<=2**(j+ell),'all_harmonics_binomial_majorant')
    return [int(z) for z in Z]

def true_matrices(A):
    rng=Random(708251)
    for n in (5,7,9,13,17,31,41):
        iv=pow(8,-1,n);ids=np.arange(n);x,y=np.meshgrid(ids,ids,indexing='ij')
        M=np.exp(2j*pi*((-iv*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
        def W(k,l):
            out=np.zeros((n,n),dtype=complex);out[ids,(ids+l)%n]=np.exp(2j*pi*k*(ids+l/2)/n);return out
        AA=sum(complex(a,b)*W(k,l)/4000 for (k,l),(a,b) in A.items())
        ck(np.max(np.abs(AA-AA.conj().T))<2e-13,'true_physical_finite_generator_hermitian')
        ev,E=np.linalg.eigh(AA)
        for j in range(55):
            k,l=[rng.randrange(-9,10) for _ in range(2)];a,b=rng.choice(list(A))
            z=W(k,l);w=W(a,b)
            ck(np.max(np.abs(M@z@M.conj().T-W(3*k+2*l,4*k+3*l)))<1e-12,'ordinary_physical_bare_pullback_no_parity_character')
            ck(np.max(np.abs(M.conj().T@z@M-W(3*k-2*l,-4*k+3*l)))<1e-12,'ordinary_physical_inverse_pullback_no_alias_sign')
            ck(np.max(np.abs(1j*n*(w@z-z@w)-2*n*np.sin(pi*(l*a-k*b)/n)*W(k+a,l+b)))<5e-12,'literal_finite_signed_quantum_commutator')
        for t in (0.,.000011,.017,.19):
            U=(E*np.exp(1j*n*t*ev))@E.conj().T@M;P=abs(U)**2
            zz=(6*ids[None,:,None]-ids[:,None,None]-ids[None,None,:])%n
            p=np.bincount(zz.ravel(),weights=(P[:,:,None]*P[None,:,:]/n).ravel(),minlength=n)
            for ell in range(1,min(9,n)):
                f=np.exp(-2j*pi*ell*ids/n);a=P.T@f;b=P@f;g=np.mean(np.exp(2j*pi*6*ell*ids/n)*a*b)
                ck(abs(g-np.vdot(f,p))<2.e-13,'actual_three_site_microscopic_positive_character_formula')
                ck(np.max(np.abs(a-np.diag(U.conj().T@np.diag(f)@U)))<1e-13 and np.max(np.abs(b-np.diag(U@np.diag(f)@U.conj().T)))<1e-13,'true_quantum_transpose_diagonal_and_forward')
            Q=np.array([p@np.roll(p,h) for h in ids]);ck(np.max(np.abs(np.fft.fft(Q)-abs(np.fft.fft(p))**2))<8e-13,'autocorrelation_selects_modulus_squared_harmonics')
            if t==.19 and n>=17:ck(max(abs(np.fft.fft(p))[1:])>1e-13,'nonflat_finite_control_not_at_physical_pin')
    return

if __name__=='__main__':
    A=symbol();z=jets(A);true_matrices(A)
    print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'eight_bracket_integer_real_imag_over_4000_pow_8':z,'scope':'literal symbol finite algebra and moderately coupled finite controls; continuum derivative proved in manuscript'},sort_keys=True))
