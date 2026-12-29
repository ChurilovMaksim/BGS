"""Independent finite exact/rank replay of 9224132a and 8b82c014; no asymptotic inference."""
if not __debug__:
    raise RuntimeError("Optimized interpreter forbidden")
from fractions import Fraction as F
from collections import Counter
import math,json
import numpy as np
rng=np.random.default_rng(4132026)
C=Counter()
def ck(v,s):
    if not v: raise RuntimeError(s)
    C[s]+=1
def centered(v,cut=F(1,2)):return v-math.floor(v-cut)-1 if v-cut==math.floor(v-cut) else v-math.ceil(v-cut)
def op(x):return np.linalg.norm(x,2)
def unit(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    d=np.diag(r);return q*np.where(abs(d)>0,d/abs(d),1)
# Exact bare native commutator on ordinary actual finite Weyl labels: common
# phase from the action of the two integer modulations/shifts on every basis vector.
for N in (41,1681,68921,2825761):
    for k,l in [((1,0),(0,1)),((4,1),(3,5)),((-3,2),(2,-5)),((8,-3),(4,7))]:
        a,b=k;c,d=l
        for x in (0,1,N//2,N-1):
            # T(a,b)|x> = e(a(x+b/2)/N)|x+b>, exact exponents in Q/Z.
            pos=x;ph=F(0)
            for u,v in ((-c,-d),(-a,-b),(c,d),(a,b)):
                ph+=F(u*(2*pos+v),2*N);pos=(pos+v)%N
            ck(pos==x and (ph-F(a*d-b*c,N)).denominator==1,'bare_physical_weyl_commutator_exact')
for g in (41,1681,68921,2825761,115856201):
    t=(g-1)//2;q=math.isqrt(t);j=(t+q-1)//q;k=(q,1);l=(q*j-t,j)
    ck(k[0]*l[1]-k[1]*l[0]==t and min(t,g-t)>=g/3,'half_divisor_amplified_flux_exact')
    ck(max(*map(abs,k),*map(abs,l))<=math.ceil(math.sqrt(g))+2,'quarter_power_winding_coordinates')
    for R in (10*math.isqrt(g)+30,20*math.isqrt(g)+40):
        inside=(2*R+1-(max(0,k[0],l[0])-min(0,k[0],l[0])))*(2*R+1-(max(0,k[1],l[1])-min(0,k[1],l[1])))
        ck(inside>=F(4,5)*(2*R+1)**2,'sliding_triple_interior_fraction')
# Exact product factor phases, all determinant-one, with adversarial exceptional entries.
# Turn units are rational; a cut near pi is sufficient. There is NO assertion
# these random spectral fixtures themselves come from native holonomy.
for a,b in [(3,5),(5,7),(9,9),(13,17),(41,41),(41,123)]:
    for trial in range(70):
        # Majority good phases near compensating scalars; exact integer phase sum.
        x0=F(int(rng.integers(-100,101)),100)
        A=[x0+F(int(rng.integers(-2,3)),2000) for _ in range(a-1)]
        B=[-x0+F(int(rng.integers(-2,3)),2000) for _ in range(b-1)]
        A.append(-sum(A)); B.append(-sum(B))
        for _ in range(trial%5):
            i,j=map(int,rng.integers(0,a,2));v=F(int(rng.integers(-25,26)),100);A[i]+=v;A[j]-=v
            i,j=map(int,rng.integers(0,b,2));v=F(int(rng.integers(-25,26)),100);B[i]+=v;B[j]-=v
        # |angle|<1/4 accommodated by stricter rational turn threshold 1/30.
        cut=F(503,1000);M=[[centered(x+y,cut) for y in B] for x in A]
        good=[[abs(t)<F(1,30) for t in row] for row in M]
        q=sum(not x for row in good for x in row);f=F(q,a*b)
        T=sum(map(sum,M))
        ck(T.denominator==1,'determinant_one_cut_sum_integral')
        if f>=F(1,10):continue
        i0=min(range(a),key=lambda i:sum(not x for x in good[i]))
        j0=next(j for j in range(b) if good[i0][j] and sum(not row[j] for row in good)<=2*f*a)
        AA=[centered(x+B[j0],F(1,2))-B[j0] for x in A]
        # Correct lifts relative to *the same* selected row and column.
        BB=[centered(y+A[i0],F(1,2))-A[i0] for y in B]
        AA=[centered(x+BB[j0],F(1,2))-BB[j0] for x in A]
        ck(AA[i0]==A[i0],'majority_anchor_common_real_lift')
        ex=0
        for i in range(a):
          for j in range(b):
            if good[i][j0] and good[i0][j]:
                ck(AA[i]+BB[j]==M[i][j],'exact_majority_real_sum_no_wrap')
            else:ex+=1
        ck(ex<=3*q,'exceptional_pair_count_3q')
        S=b*sum(AA)+a*sum(BB);g=math.gcd(a,b)
        ck(S.denominator==1 and S%g==0 and abs(S-T)<=2*ex,'exact_tensor_divisibility_with_exceptions')
# Independent Cayley rank interlacing: a unitary rank-r change, full spectral
# counts and angle sum on a common cut. Random unitary factors are fixtures.
for n in (5,9,16,25):
  for r in (1,2,3):
    for trial in range(8):
        A=unit(n);ang=rng.uniform(-.05,.05,n);A=(A*np.exp(1j*ang)[None,:])@A.conj().T
        Q=unit(n)[:,:r];rot=np.exp(1j*rng.uniform(-3.1,3.1,r));B=(np.eye(n)+(Q*(rot-1)[None,:])@Q.conj().T)@A
        cut=math.pi+.037;pole=np.exp(1j*cut)
        def angles(U):
            x=np.angle(np.linalg.eigvals(U));return np.sort((x-cut)%(2*np.pi)+cut-2*np.pi)
        def cay(U):
            V=-U/pole
            H=1j*np.linalg.solve(np.eye(n)+V,np.eye(n)-V)
            return (H+H.conj().T)/2
        HA,HB=cay(A),cay(B)
        ck(np.linalg.matrix_rank(B-A,tol=1e-8)<=r and np.linalg.matrix_rank(HB-HA,tol=1e-7)<=r,'cayley_rank_resolvent_identity')
        x,y=angles(A),angles(B)
        for t in np.r_[x+1e-7,y+1e-7]:
            ck(abs(sum(x<t)-sum(y<t))<=r,'all_threshold_rank_interlacing')
        ck(abs(sum(x)-sum(y))<=2*np.pi*r+1e-8,'angle_sum_integrated_count_bound')
        ck(sum(abs(y)>.25)<=2*r,'outside_small_arc_exception_cap')
# Direct operator Schmidt partial swap identities with nonseparable unitaries.
for a,b in ((2,2),(2,3),(3,3),(3,4)):
    n=a*b
    idx=np.arange(n*n).reshape(a,b,a,b).transpose(2,1,0,3).ravel()
    S=np.eye(n*n)[idx]
    for j in range(12):
        W=unit(n) if j%2==0 else np.kron(unit(a),unit(b))
        U=np.kron(W,W)
        overlap=np.trace(S@U@S@U.conj().T).real/n**2
        coeff=W.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b)/math.sqrt(n)
        p=np.linalg.svd(coeff,compute_uv=False)**2
        ck(abs(overlap-sum(p*p))<1e-10,'two_copy_partial_swap_true_schmidt_purity')
        ck(abs(np.linalg.norm(U@S@U.conj().T-S,'fro')**2/n**2-2*(1-overlap))<1e-10,'true_normalized_partial_swap_defect')
        if j%2==1:ck(abs(overlap-1)<1e-10,'exact_product_swap_fixed')
print(json.dumps({'exact_proof_sha256':['9224132a45b2a28dd3c65619a08b23ef4de617719321d18db1aeddf524e21563','8b82c014d41a1404e0bdd76dd7737a8f37fe85281e5cefd5d699f2b9481bf112'],'counts':dict(C),'scope':'bare physical finite Weyl phases; exact rational majority lifts and determinant; finite arbitrary unitary rank/Cayley and Schmidt swap fixtures, not a numerical native asymptotic'},sort_keys=True))
