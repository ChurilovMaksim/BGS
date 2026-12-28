"""Whole two-hole canonical and true reciprocal companion. Exact algebra + resolved literal quantum tests."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import ceil
import json, random
import mpmath as mp
C=Counter()
def ck(ok,name):
    if not ok: raise RuntimeError(name)
    C[name]+=1
def w(n,m):return 16*max(F(0),1-4*abs(F(m,n)-F(3,2)))**2
def polynomial(roots,mod):
    out=[1]
    for z in roots:
        t=[0]*(len(out)+1)
        for k,a in enumerate(out):t[k]=(t[k]-z*a)%mod;t[k+1]=(t[k+1]+a)%mod
        out=t
    return out
def rem(P,K,mod=0):
    n=len(P)-1;norm=(lambda a:a%mod) if mod else (lambda a:a);inv0=pow(P[0],-1,mod) if mod else 1/P[0]
    neg=[norm(-c*inv0) for c in P[1:]];R={0:[1]+[0]*(n-1)}
    for j in range(1,K+1):
        a=R[j-1];b=R[1-j];R[j]=[norm(x-a[-1]*y) for x,y in zip([0]+a[:-1],P[:-1])];R[-j]=[norm(x+b[0]*y) for x,y in zip(b[1:]+[0],neg)]
    return R
def minor(R,n,i,j,m):
    a=n-1-i;b=n-1-j;u=R[a+m];v=R[b-m];return u[a]*v[b]-u[b]*v[a]
def detmod(a,P):
    a=[row[:] for row in a];det=1
    for i in range(len(a)):
        piv=next((k for k in range(i,len(a)) if a[k][i]%P),None)
        if piv is None:return 0
        if piv!=i:a[i],a[piv]=a[piv],a[i];det=-det
        q=a[i][i]%P;det=det*q%P;inv=pow(q,-1,P)
        for k in range(i+1,len(a)):
            h=a[k][i]*inv%P;a[k]=[(x-h*y)%P for x,y in zip(a[k],a[i])]
    return det%P
def finite_algebra():
    random.seed(790219);P=1009
    for n in range(2,14):
        X=random.sample(range(1,P),n);rho=list(range(n-1,-1,-1));den=detmod([[pow(x,u,P) for x in X] for u in rho],P);ck(bool(den),'nondegenerate_exact_modular_alternant');K=4*n+3;R=rem(polynomial(X,P),K,P)
        for k in range(-2*n,3*n):
            for x in X:ck((sum(t*pow(x,l,P) for l,t in enumerate(R[k]))-pow(x,k,P))%P==0,'positive_and_inverse_residues_evaluate_on_all_actual_roots')
        for m in range(n+1,3*n+1):
            tot=0;bad=0;S={}
            for i in range(n):
                for j in range(i+1,n):
                    p=i;q=n-j-1;s=p+q;h=j-i
                    for e,d,sg in [(1,m,1),(-1,m-h,-1)]:
                        u=rho[:];u[i]+=e*m;u[j]-=e*m;perm=sorted(range(n),key=lambda l:-u[l]);v=[u[l] for l in perm];sig=[a-b for a,b in zip(v,rho)];iv=sum(perm[l]>perm[k] for l in range(n) for k in range(l+1,n));
                        ck(sig==[d-p]+[1]*p+[0]*(n-s-2)+[-1]*q+[q-d],'two_moved_rows_have_the_claimed_entire_signature');ck((-1)**iv==sg*(-1)**s,'opposite_signed_orientations_with_internal_zeros');f=minor(R,n,i,j,d)%P
                        if n<=7:
                            z=detmod([[pow(x,t,P) for x in X] for t in v],P)*pow(den,-1,P)%P;ck((f-(-1)**s*z)%P==0,'cauchy_weyl_vs_reciprocal_companion_without_eigenangle_denominator')
                        tot+=sg*f;bad+=f;key=(p,q,d);ck(key not in S,'independent_signature_support_at_one_clock');S[key]=sg
            target=sum(pow(x,m,P) for x in X)*sum(pow(x,-m,P) for x in X)-n;ck((tot-target)%P==0,'complete_exact_positive_times_inverse_native_class_function')
            if (bad-target)%P:C['wrong_same_sign_control_detected']+=1
        for family in range(3):
            frac={m:(w(n,m) if not family else F(random.randrange(-5,7))) for m in range(n+1,2*n+1)}
            b={m:z.numerator*pow(z.denominator,-1,P)%P for m,z in frac.items()};target=sum(z*(sum(pow(x,m,P) for x in X)*sum(pow(x,-m,P) for x in X)-n) for m,z in b.items());sm=0
            for i in range(n):
                for j in range(i+1,n):
                    p=i;q=n-1-j;s=p+q;h=j-i
                    for d in range(s+2,2*n+1):sm+=(b.get(d,0)-b.get(d+h,0))*minor(R,n,i,j,d)
            ck((sm-target)%P==0,'complete_weight_reindex_signed_or_disconnected_band');

def physical(n,t):
    I=mp.j;t=mp.mpf(t);M=mp.matrix(n);A=mp.zeros(n);S=mp.sin;C0=mp.cos;π=mp.pi
    def r(q):return (1-C0(14*π*q))*(1+C0(2*π*q))
    for i in range(n):
        q=mp.mpf(i)/n;A[i,i]=C0(14*π*q)+r(q)/10+r(q)*S(2*π*q)/100-mp.mpf(1)/10
        for l in (-1,1):A[i,(i+l)%n]=r(q+mp.mpf(l)/(2*n)+mp.mpf('.5'))*(-3-4*I*l)/1000
        for j in range(n):M[i,j]=mp.exp((2*I*π/n)*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n))/mp.sqrt(n)
    return mp.expm(I*t*n*A)*M,M,A

def native_exact_window():
    mp.mp.dps=112
    for n,t in [(3,'1e-80'),(5,'1e-80'),(7,'1e-80'),(3,'.037'),(5,'.111'),(7,'-.24'),(9,'.073')]:
        U,M,A=physical(n,t);M0=ceil(F(7*n,4))-1;W={m:mp.mpf(w(n,m).numerator)/w(n,m).denominator for m in range(1,M0+1)};tr={};V=mp.eye(n)
        for m in range(1,max(M0,n)+1):V=V*U;tr[m]=sum(V[i,i] for i in range(n))
        ck(mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-107'),'genuine_unmodified_period_is_unitary');
        if t=='1e-80':ck(mp.norm(U-M)>mp.mpf('1e-81'),'literal_tiny_kick_resolved_not_silently_bare')
        # Newton identity, descending elementary coefficients (-1)^j e_j.
        e=[mp.mpc(1)]
        for k in range(1,n+1):e.append(-sum(e[k-j]*tr[j] for j in range(1,k+1))/k)
        P=e[::-1];R=rem(P,4*n+1);ck(max(abs(e[n-k]-(-1)**n*e[n]*mp.conj((-1)**n*e[k])) for k in range(n+1))<mp.mpf('1e-102'),'full_actual_reciprocal_secular_coefficients')
        target=sum(a*(abs(tr[m])**2-n) for m,a in W.items());H=[0j for _ in range(n-1)];
        for i in range(n):
            for j in range(i+1,n):
                s=i+n-1-j;h=j-i
                for d in range(s+2,M0+1):H[s]+=(W.get(d,0)-W.get(d+h,0))*minor(R,n,i,j,d)
        ck(abs(sum(H)-target)<mp.mpf('1e-97'),'literal_unaveraged_complete_canonical_two_hole_resummation');ck(max(abs(mp.im(x)) for x in H)<mp.mpf('1e-97'),'complete_true_each_h_block_is_real_within_roundoff');
        if t!='1e-80':
            m=M0;rows=mp.matrix([[R[n-1-i+m][n-1-j] for j in range(n)] for i in range(n)]);inv=mp.matrix([[R[n-1-i-m][n-1-j] for j in range(n)] for i in range(n)]);ck(mp.norm(rows*inv-mp.eye(n))<mp.mpf('1e-95') and mp.norm(rows.H-inv)>.01,'companion_inverse_is_not_the_false_euclidean_adjoint')

def ray():
    for n in [5,7,9,13,17,29,41,83]:
        u=sorted([4*n*n*j+j*j for j in range(n)],reverse=True);D=u[0]-u[-1];a=[u[0]-v for v in u[1:-1]];b=[v-u[-1] for v in u[-2:0:-1]];merged=sorted(a+b);upper=ceil(F(7*n,4))-1;last=upper*D+1
        for s in range(n-1):
            costs=[sum(a[:p])+sum(b[:s-p]) for p in range(s+1)];v=min(costs);E=upper*D-v;ck(costs.count(v)==1 and v==sum(merged[:s]),'unique_native_sidon_ray_arm_and_two_ordered_increment_streams');ck(last>E and (s==0 or 2*v<s*D) and 2*E>(2*upper-n+2)*D,'all_h_blocks_outrun_every_low_matrix_bidegree');last=E
        ck(len(set(merged))==len(merged),'intra_and_cross_increment_noncollision_including_duplicate_pair_guard')
    # True literal generator at the first 41-adic size, high-precision Hermitian energies (not a proof of tower Sidon).
    n=41;_,_,A=physical(n,'0');u=sorted(list(mp.eighe(A,eigvals_only=True)),reverse=True);D=u[0]-u[-1];a=[u[0]-z for z in u[1:-1]];b=[z-u[-1] for z in u[-2:0:-1]];E=[]
    for s in range(n-1):
        vals=sorted(sum(a[:p])+sum(b[:s-p]) for p in range(s+1));ck(len(vals)==1 or vals[1]-vals[0]>mp.mpf('1e-80'),'actual_41_adic_generator_unique_first_forty_arm_maximizers');E.append((ceil(F(7*n,4))-1)*D-vals[0]);
    ck(all(E[i]>E[i+1] for i in range(n-2)),'actual_sorted_archimedean_growth_separation_not_a_literal_size_estimate')
finite_algebra();native_exact_window();ray();print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'scope':'complete cross-clock resummation, exact signature/sign and full reciprocal projection; actual tiny kick resolved at 112 digits and actual N=41 toric leading exponents. No estimate of literal canonical asymptotic.'},sort_keys=True))
