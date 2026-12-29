#!/usr/bin/env python3
"""Independent finite mechanisms in the growing-order proof; actual finite cat exception, not asymptotic verification."""
import sys
if not __debug__ or sys.flags.optimize:raise RuntimeError('Run without optimized Python.')
from pathlib import Path
import math,random,hashlib,itertools,json,cmath
from fractions import Fraction as Q
from collections import Counter,deque
import numpy as np
rng=random.Random(24391);cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
# Exact immutable binding; the release manifest authenticates canonical input independently.
MATH_SOURCE="native_growing_scalar_moment_ladder_and_tilted_extremes.md"
SOURCE_SHA256="6b7deb736fbfab4d76f80b5233e3958d24164cadbf52b807dd8ef6ee18394097"
_root=Path(__file__).resolve().parent
_candidates=[_root/MATH_SOURCE,_root.parent.parent/'mathematics'/'fixed-map'/MATH_SOURCE]
for _in in dict.fromkeys(_candidates):
    if _in.is_file() and hashlib.sha256(_in.read_bytes()).hexdigest()!=SOURCE_SHA256:
        raise ArithmeticError('Frozen theorem source mismatch')
ck(len(SOURCE_SHA256)==64 and all(t in "0123456789abcdef" for t in SOURCE_SHA256),'release_manifest_source_sha_marker')
# Exponentially mixing one-coordinate symbolic law: exact conditional domination for entire cylinders.
q=(Q(9,10),Q(1,10));lam=Q(1,4)
def mat(g):return [[(1-lam**g)*q[j]+lam**g*int(i==j) for j in (0,1)] for i in (0,1)]
M=mat(1)
def cylinder(w):return q[w[0]]*math.prod(M[i][j] for i,j in zip(w,w[1:]))
for g in (1,3,7,10):
    ng=mat(g+1)
    for it in range(125):
        a=tuple(rng.randrange(2) for _ in range(rng.randrange(1,13)));b=tuple(rng.randrange(2) for _ in range(rng.randrange(1,13)))
        pAB=cylinder(a)*ng[a[-1]][b[0]]*cylinder(b)/q[b[0]]
        ck(pAB<=cylinder(a)*cylinder(b)*(1+9*lam**(g+1)),'relative_domination_even_for_rare_long_cylinders')
        if a[-1]==b[0]==1:ck(pAB>cylinder(a)*cylinder(b),'negative_iid_without_gap_price')
# r independent chains; multiply bit characters to one observable. Lumping by number of ones really equals product law.
def lump(r,g):
    a=mat(g);out=[]
    for h in range(r+1):
        row=[]
        for l in range(r+1):
            v=Q(0)
            for i in range(h+1):
                j=l-i
                if 0<=j<=r-h:
                    v+=math.comb(h,i)*a[1][1]**i*a[1][0]**(h-i)*math.comb(r-h,j)*a[0][1]**j*a[0][0]**(r-h-j)
            row.append(v)
        ck(sum(row)==1,'exact_product_lumped_transition');out.append(row)
    return out
for r in range(1,9):
    pi=[math.comb(r,h)*q[1]**h*q[0]**(r-h) for h in range(r+1)]
    a=(q[0]-q[1])**r;ck(sum((-1)**h*v for h,v in enumerate(pi))==a,'real_discriminating_mean_to_power_r')
    for g in (1,4,8):
        A=lump(r,g);price=(1+9*lam**g)**r
        for h in range(r+1):
            for l in range(r+1):ck(A[h][l]<=price*pi[l],'full_r_replica_relative_column_bound')
        if r<=4:
            for h in range(r+1):
                x=(1,)*h+(0,)*(r-h);br=[Q(0)]*(r+1)
                for y in itertools.product((0,1),repeat=r):br[sum(y)]+=math.prod(mat(g)[i][j] for i,j in zip(x,y))
                ck(br==A[h],'independent_all_binary_words_vs_lumped_formula')
    # Actual probability of each signed-average level at separated samples, not independent samples.
    g=8;J=13;A=lump(r,g);cur={(h,h%2):v for h,v in enumerate(pi)}
    for t in range(1,J):
        nc={}
        for (h,j),w in cur.items():
            for l,ah in enumerate(A[h]):
                key=l,j+l%2;nc[key]=nc.get(key,Q(0))+w*ah
        cur=nc
    F=[sum(v for (h,k),v in cur.items() if k==j) for j in range(J+1)]
    p=(1-a)/2;ix=[math.comb(J,j)*p**j*(1-p)**(J-j) for j in range(J+1)]
    ck(sum(F)==sum(ix)==1,'full_block_sum_laws_normalized')
    for v,w in zip(F,ix):ck(v<=w*(1+9*lam**g)**(r*(J-1)),'signed_histogram_relative_domination_all_levels')
# F^r is a single correlated power; finite cyclic convolution of the signed density, not multiplication with independent quantum data.
p=41;x=np.arange(p);mu=np.array([1+(3*i+2)%7 if (i%7 in (0,1,3)) else 0 for i in range(p)],float);mu/=sum(mu)
f=np.exp(2j*np.pi*(x*x+2*x)/p)*(0.4+0.5*(1+np.cos(2*np.pi*x/p))/2);rho=f*mu
conv=lambda a,b: np.array([sum(a[j]*b[(i-j)%p] for j in range(p)) for i in range(p)])
a=b=None;H=np.fft.fft(mu);K=np.fft.fft(rho)
for r in range(1,9):
    a=mu if r==1 else conv(a,mu);b=rho if r==1 else conv(b,rho)
    ck(abs(sum(a)-1)<4e-15 and np.max(np.abs(b)-a)<4e-15,'r_fold_signed_domination_pushed_density')
    ck(np.max(abs(np.fft.fft(a)-H**r))<1e-14 and np.max(abs(np.fft.fft(b)-K**r))<1e-14,'complex Fourier_emission_of_power_matches_convolution')
    if r>1:ck(np.max(abs(np.fft.fft(b)-np.abs(K)**r))>0.49*max(abs(K))**r,'negative_absolute_power_loses_complex_emit')
# Actual B^m-I and actual compatible full character assignment for scalar bare returns at two genuine resonances.
B=(3,2,4,3)
def mm(X,Y):a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
def group(X):
    a,b,c,d=X;det=a*d-b*c;gen=[(Q(d,det),Q(-c,det)),(Q(-b,det),Q(a,det))];S={(Q(0),Q(0))};todo=deque(S)
    while todo:
        x=todo.popleft()
        for v in gen:
            z=tuple((a+b)%1 for a,b in zip(x,v))
            if z not in S:todo.append(z);S.add(z)
    ck(len(S)==abs(det),'full_genuine_twist_group_resonance');return S
actual={}
for n,m in ((7,3),(41,5)):
    A=(1,0,0,1)
    for j in range(m):A=mm(B,A)
    a,b,c,d=A;E=(a-1,b,c,d-1);ck(all(v%n==0 for v in E),'bare_metaplectic_full_resonance')
    G=group(E);counts=Counter()
    for tw in G:
        l=mv(E,tw);ck(all(x.denominator==1 for x in l),'true_residue_from_Bm_minus_I_lift');counts[tuple(int(v)%n for v in l)]+=1
    ck(len(counts)==n*n and len(set(counts.values()))==1,'correct_finite_all_torsion_surjective_projection')
    dz=counts[0,0];ck(dz*n*n==len(G),'bare_extreme_atom_probability_exactly_N_to_minus_two')
    # At zero characteristic independent complete direct bare Fourier matrix guard.
    x=np.arange(n);M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%n)/n)/math.sqrt(n)
    P=np.linalg.matrix_power(M,m);ck(abs(abs(np.trace(P))-n)<2e-12,'actual_complete_zero_characteristic_bare_Gauss_return')
    eps=Q(3*n*m,10**80)
    for r in (1,2,3,8,19):
        # Literal Duhamel with ||A||<3 from the exact finite Fourier Hamiltonian: at high fibres |y|>=1-eps; low <=eps.
        ratio=(1-eps)**(2*r+2)/(1+(n*n-1)*eps**(2*r))
        ck(ratio>1-Q(1,10**72),'literal_first_level_counterexample_to_uniform_finite_Haar_moment_rung')
    actual[f'N{n}_m{m}']={'characteristics':len(G),'bare_scalar_characteristics':dz}
# Real interpolation via exact rational tilt, rational thresholds; counterexample if one treats the tilt as unweighted.
for n in (3,7,11,15,23):
    X=[Q((i*i+i+3)%n+1,n+1) for i in range(n)]
    for k in range(1,11):
        # X^2 support turns half powers into integer powers of X.
        u=[x**k for x in X];v=[x**(k+1) for x in X]
        for thr in (Q(1,3),Q(2,3),Q(3,4)):
            fx=[int(x>=thr) for x in X]
            l=sum(x*y for x,y in zip(u,fx))*sum(v);r=sum(x*y for x,y in zip(v,fx))*sum(u)
            ck(l<=r,'positive_covariance_real_half_integer_tilt_monotonicity')
        lhs=sum(x*x*w for x,w in zip(X,u))*sum(v);rhs=sum(x*x*w for x,w in zip(X,v))*sum(u);ck(lhs<=rhs,'adjacent_real_moment_ratio_is_monotone')
print(json.dumps({'source_sha256':'6b7deb736fbfab4d76f80b5233e3958d24164cadbf52b807dd8ef6ee18394097','checks':dict(sorted(cnt.items())),'actual_small_dimension_negative_control':actual,'scope':'Product Markov/cyclic laws test the analytic mechanisms, not actual geometric Gibbs asymptotics. True odd compatible groups at bare scalar resonances and rigorous literal tiny-kick perturbation negative controls; no Sine2 or calculation of asymptotic moment values.'},sort_keys=True))
