#!/usr/bin/env python3
"""Source-bound finite controls for 8b385907: actual signed Bloch returns, homoclinic and packing guards. No asymptotic numerical certification."""
import sys
if not __debug__ or sys.flags.optimize:
    raise RuntimeError("Run without -O, -OO or PYTHONOPTIMIZE.")
import cmath,hashlib,itertools,json,math,random
from collections import Counter,deque
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np
import mpmath as mp
C=Counter();rg=random.Random(921305)
def ck(x,s):
    if not x:raise ArithmeticError(s)
    C[s]+=1
# Exact immutable binding; the release manifest authenticates canonical input independently.
MATH_SOURCE="native_full_compatible_scalar_moment_power_saving.md"
SOURCE_SHA256="8b385907b77fa3b7547cabfed97341004cb2ee78c9918078e0352277d975f989"
_root=Path(__file__).resolve().parent
_candidates=[_root/MATH_SOURCE,_root.parent.parent/'mathematics'/'fixed-map'/MATH_SOURCE]
for _in in dict.fromkeys(_candidates):
    if _in.is_file() and hashlib.sha256(_in.read_bytes()).hexdigest()!=SOURCE_SHA256:
        raise ArithmeticError('Frozen theorem source mismatch')
ck(len(SOURCE_SHA256)==64 and all(t in "0123456789abcdef" for t in SOURCE_SHA256),'release_manifest_source_sha_marker')
L=(3,-4,-2,3);T=(3,-2,-4,3);B=(3,2,4,3)
def mv(A,x): a,b,c,d=A;v,w=x;return (a*v+b*w,c*v+d*w)
def mm(X,Y):a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def pw(A,n):
    V=(1,0,0,1)
    for _ in range(n):V=mm(V,A)
    return V
def shift(A,m,l):
    a,b,c,d=pw(A,m);a-=1;d-=1;D=a*d-b*c
    x,y=mv((d,-b,-c,a),l);return (Q(-x,D)%1,Q(-y,D)%1)
def fixed(A,m):
    st=[shift(A,m,(1,0)),shift(A,m,(0,1))];Y={(Q(0),Q(0))};dq=deque(Y)
    while dq:
        x=dq.popleft()
        for u in st:
            z=tuple((a+b)%1 for a,b in zip(x,u))
            if z not in Y:Y.add(z);dq.append(z)
    a,b,c,d=pw(A,m);ck(len(Y)==abs((a-1)*(d-1)-b*c),'exact_compatible_group_size')
    return sorted(Y)
def zpair(x):return tuple(t%1 for t in x)
# (a+b sqrt(2))/4 exact centered quadratic field; no floating point decisions.
def sg(a,b):
    if a==0:return (b>0)-(b<0)
    if b==0 or a*b>0:return (a>0)-(a<0)
    return ((a>0)-(a<0))*((a*a>2*b*b)-(a*a<2*b*b))
def center(v):
    a,b=v
    q=math.isqrt(2*b*b) if b>=0 else -(math.isqrt(2*b*b)+1)
    return (a-4*((a+2+q)//4),b)
def smul(a,b):return 3*a-4*b,3*b-2*a
def orbit(k,t):
    x,y=k
    if t>=0:v=((-2*x,-y),(-2*y,-2*x))
    else:v=((2*x,-y),(2*y,-2*x))
    for _ in range(abs(t)):v=tuple(smul(*u) for u in v)
    return tuple(center(u) for u in v)
def active(w):
    return any(sg(100*a-4,100*b)>=0 or sg(100*a+4,100*b)<=0 for a,b in w)
J=12;words={};active_tot=0;max_j=0
for k in itertools.product(range(-43,44),repeat=2):
    if k==(0,0):continue
    V=[orbit(k,t) for t in range(-J,J+1)];ck(not active(V[0]) and not active(V[-1]),'exact_two_sided_homoclinic_tail_inactive')
    digits=[]
    for t,(x,y) in enumerate(zip(V,V[1:]),start=-J):
        lin=tuple(mv(T,(x[0][j],x[1][j])) for j in (0,1))
        d=[lin[0][i]-y[i][0] for i in (0,1)]
        ck(all(lin[1][i]==y[i][1] and d[i]%4==0 for i in (0,1)),'quadratic_field_integral_jump')
        d=tuple(v//4 for v in d)
        ck(max(map(abs,d))<=4,'fixed_bounded_digit_alphabet')
        if any(d):ck(active(x),'nonzero_jump_requires_active_phase_date');digits.append((t,*d))
        active_tot+=active(x)
    w=tuple(digits);ck(w not in words,'two_sided_digit_word_injective')
    words[w]=k;max_j=max(max_j,len(w))
# Exact discrete analogue of the Gibbs pushforward identity: nonconstant test density, not the native geometric potential.
for m in (3,4):
    G=fixed(L,m);I={x:i for i,x in enumerate(G)};D=len(G);steps=[]
    for x in G:
        a,b=x
        vals=[]
        for _ in range(m):
            vals.append(1+((int(13*a)+2*int(19*b))%5));a,b=zpair(mv(L,(a,b)))
        steps.append(math.prod(vals))
    Z=sum(steps);puls=[shift(L,m,(1,0)),shift(L,m,(0,1))];puls.append(zpair(mv(L,puls[0])))
    for k in ((1,0),(0,1),(-7,3),(4,9)):
        e=np.array([cmath.exp(2j*math.pi*float((k[0]*x+k[1]*y)%1)) for x,y in G]);ft=sum(e[i]*w for i,w in enumerate(steps))/Z;av=0j
        for bits in itertools.product((0,1),repeat=len(puls)):
            v=tuple(sum(bit*puls[j][i] for j,bit in enumerate(bits))%1 for i in (0,1));rho=[Q(steps[I[zpair((x-v[0],y-v[1]))]],steps[i]) for i,(x,y) in enumerate(G)]
            ck(sum(r*w for r,w in zip(rho,steps))==Z,'exact_positive_RN_density_mass')
            z=cmath.exp(-2j*math.pi*float((k[0]*v[0]+k[1]*v[1])%1));val=z*sum(e[i]*float(r*w) for i,(r,w) in enumerate(zip(rho,steps)))/Z
            ck(abs(val-ft)<3e-13,'true_sign_RN_character_translation');av+=val
        ck(abs(av/(2**len(puls))-ft)<3e-13,'subset_average_quasi_invariance')
# Finite pulse cells with actual P_s generators, synthetic smooth potential; tests exact telescoping and geometric tails in (8) separately.
lam=3+math.sqrt(8);Ps=np.array([[.5,1/math.sqrt(2)],[1/(2*math.sqrt(2)),.5]]);Pu=np.eye(2)-Ps
def pulse(i,t):return ((-Ps[:,i] if t>=0 else Pu[:,i])*lam**(-abs(t)))
def pot(x):return .31*math.cos(2*math.pi*x[0])+.19*math.sin(2*math.pi*x[1])+.11*math.cos(2*math.pi*(x[0]+x[1]))
for centers in ((0,6,12,22),(0,10,40,47,63),(-27,-9,0,25)):
    K=len(centers);small=min(b-a for a,b in zip(centers,centers[1:]));I=range(centers[0]-18,centers[-1]+19)
    for bits in itertools.product((0,1),repeat=K):
        by={};direct=0.
        for u in I:
            h=min(range(K),key=lambda j:(abs(u-centers[j]),j));x=np.array([((37*u+93)%331)/331,((u*u+41)%337)/337])
            prev=pot(x)
            p=[bits[j]*pulse(j%2,u-centers[j]) for j in range(K)]
            for r in range(K):
                cur=pot(x-sum((p[j] for j in range(K) if abs(h-j)<=r),np.zeros(2)));by[h,r]=by.get((h,r),0.)+cur-prev;prev=cur
            direct+=pot(x-sum(p,np.zeros(2)))-pot(x)
        ck(abs(sum(by.values())-direct)<3e-13,'exact_telescope_for_isolated_pulses')
        for (h,r),v in by.items():
            if r:ck(abs(v)<35*lam**(-small*(r-.5)) +2e-14,'geometric_boundary_cell_interaction')
# True common-gauge odd full compatible Bloch returns. First-order Taylor for the literal 1e-80 kick has rigorously bounded <1e-150 remainder.
mp.mp.dps=110
@lru_cache(maxsize=400000)
def e(t):return mp.exp(2j*mp.pi*(mp.mpf(t.numerator)/t.denominator))
def E(t):return e(Q(t)%1)
tau=mp.mpf('1e-80')
row={0:Q(1),-1:Q(1,2),1:Q(1,2),-7:Q(-1,2),7:Q(-1,2),-8:Q(-1,4),8:Q(-1,4),-6:Q(-1,4),6:Q(-1,4)}
coef=Counter();coef[7,0]=coef[-7,0]=mp.mpf('.5');coef[0,0]-=mp.mpf('.1')
for k,w in row.items():
    v=mp.mpf(w.numerator)/w.denominator;coef[k,0]+=v/10
    for s in (-1,1):
        coef[k+s,0]+=s*v/(200j);coef[k,s]+=v*((-1)**k)*(-3-4j*s)/1000
@lru_cache(maxsize=250)
def physical(n,tw):
    a,si=tw;ao,so=zpair(mv(B,tw));K=mp.matrix(n);A=mp.matrix(n)
    for i in range(n):
        X=(i+so)/n
        for j in range(n):
            Y=(j+si)/n
            K[i,j]=E(Q(3*n,8))*sum(E(-n*(3*X*X-2*X*(Y+l)+3*(Y+l)**2)/8-a*l) for l in range(4))/(2*mp.sqrt(n))
        for (k,l),c in coef.items():
            A[i,(i+l)%n]+=c*E(k*(X+Q(l,2*n))-ao*((i+l)//n))
    ck(mp.norm(A.H-A)<mp.mpf('1e-95'),'genuine_interfibre_native_kick_Hermitian')
    ck(mp.norm(K.H*K-mp.eye(n))<mp.mpf('1e-95'),'common_gauge_four_image_bare_unitarity')
    ck(sum(abs(x) for x in coef.values())<3,'explicit_uniform_generator_op_cap')
    W=mp.eye(n)+1j*n*tau*A
    ck((3*n*tau)**2*mp.exp(3*n*tau)<mp.mpf('1e-150'),'explicit_bound_on_discarded_literal_exponential_tail')
    return K,W*K
def tr(M):return sum(M[i,i] for i in range(M.rows))
def arr(M):return np.array(M.tolist(),complex)
def frame(matrix,th):
    n=len(matrix);v=np.arange(n);w=np.exp(-np.pi*np.minimum(v,n-v)**2/n);w=w/np.linalg.norm(w)
    slots=[];resolution=np.zeros((n,n),complex)
    for q in range(n):
        X=np.array([np.roll(w,q)*np.exp(2j*np.pi*p*v/n) for p in range(n)])
        resolution+=X.T@X.conj();slots.extend(np.sum(X.conj()*(matrix@X.T).T,axis=1))
    ck(np.max(abs(resolution/n-np.eye(n)))<2e-13,'translated_physical_grid_tight_positive_frame')
    ck(abs(np.mean(slots)-np.trace(matrix)/n)<2e-13,'emitted_zero_frequency_equals_true_scalar')
    ck(max(abs(np.array(slots)))<1+1e-12,'all_actual_frame_amplitudes_at_most_one')
    return np.array(slots)
res=0;spec={}
for n,m in ((5,2),(9,2),(41,1)):
    group=fixed(B,m);ma={};base={}
    for th in group:
        v=mp.eye(n);k0=mp.eye(n);s=th
        for j in range(m):
            K,U=physical(n,s);v=U*v;k0=K*k0;s=zpair(mv(B,s))
        ck(s==th,'actual_ordered_return_in_same_fibre')
        ma[th]=tr(v);base[th]=tr(k0)
        if abs(tr(v)-tr(k0))>mp.mpf('1e-90'):res+=1
        frame(arr(v),th)
    for th in group:
        for i,j in [(-2,1),(3,-1),(0,0),(4,2)]:
            s=zpair(tuple(x+y for x,y in zip(th,shift(B,m,(i,j)))))
            ck(s in ma,'correct_dual_character_neighbour_remains_compatible')
    vals=np.array([complex(x) for x in ma.values()]);spec[str((n,m))]=[float(np.mean(abs(vals)**(2*r))) for r in (1,2,3)]
    ck(all(abs(x)<=n+mp.mpf('1e-95') for x in ma.values()),'native_scalar_unitarity_cap')
ck(res>=8,'literal_nonzero_kick_resolved_well_above_working_roundoff')
# Finite common profile family f_j=e(jx) on a rational graph (not the native law): aliases deliberately dense.
p=137;R=10;J=5;V=list(itertools.product(range(-R,R+1),repeat=2));w=np.zeros(p)
for j in (1,7,9,19,53,71,77,87,115):w[j]=1+(j%4)
w/=sum(w);Y=np.fft.ifft(w)*p;u=lambda h:(h[0]+2*h[1])%p
coef_g={(-2*d,d):(J-abs(d))/J**2 for d in range(1-J,J)}
ck(abs(sum(coef_g.values())-1)<5e-16 and sum(v*v for v in coef_g.values())<.2,'normalized_positive_bandlimited_graph_cutoff_small_cost')
ng=0
for s in (.42,.5,.61,.73):
    Eset=np.abs(Y)>=s;eta=s*s/8;Asets=[];packmax=0
    for j in range(p):
        A=[h for h in V if Eset[(j+u(h))%p]];packed=[]
        for h in A:
            if all(abs(Y[(u(h)-u(l))%p])<=eta for l in packed):packed.append(h)
        n=len(packed);packmax=max(packmax,n)
        ck((s*n)**2<=n+n*(n-1)*eta+2e-12,'complex_Gram_packing_bound')
        ck(all(any((l==h) or (abs(Y[(u(h)-u(l))%p])>eta) for l in packed) for h in A),'maximal_packing_covers_by_large_differences')
        Asets.append(A)
        if Eset[j]:
            y=sum(c*Y[(j+u(h))%p] for h,c in coef_g.items())
            en=sum(abs(Y[(j+u(h))%p])**2 for h in V);den=sum(v*v for v in coef_g.values())
            ck(abs(y-Y[j])<4e-15 and en*den>=s*s-1e-13,'cutoff_enforces_local_energy_for_realized_profiles')
    lhs=sum(sum(abs(Y[(j+u(h))%p])**2 for h in V) for j in range(p) if Eset[j])
    rhs=sum(abs(Y[j])**2*len(Asets[j]) for j in range(p))
    ck(abs(lhs-rhs)<1e-9,'exact_signed_index_double_count_even_when_twist_map_noninjective')
    distinct=sum(abs(Y[j])**2*len(set(u(h) for h in Asets[j])) for j in range(p))
    ck(distinct<.95*lhs,'negative_control_deduplicating_aliases_invalid')
print(json.dumps({'source_sha256':'8b385907b77fa3b7547cabfed97341004cb2ee78c9918078e0352277d975f989','exact_distinct_jump_words':len(words),'individual_active_dates':active_tot,'maximum_nonzero_digits':max_j,'physical_literal_kick_resolved':res,'finite_scalar_moments_not_the_asymptotic':spec,'checks':dict(sorted(C.items())),'scope':'Literal common-gauge finite returns and exact quadratic digits; non-native weighted Gibbs/pulse and packing fixtures are only algebraic controls, not physical asymptotic or canonical BGS evidence.'},sort_keys=True))
