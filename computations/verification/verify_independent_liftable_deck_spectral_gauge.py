"""Independent signed four-sheet trace, missing predecessor gauge and ideal cocycle checks."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from collections import Counter, defaultdict
import json, math, random
import numpy as np
import scipy.sparse as sp
from verify_independent_complete_clean_spectrum_intertwining import physical
checks=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    checks[k]+=1
def cen(x,n):return (x+n//2)%n-n//2

def genuine():
    for n,H,clocks in [(3,0,[1,2,3,4,5]),(3,1,[3,4]),(5,1,[2,3,4]),(5,2,[3]),(7,1,[2,3])]:
        U,_=physical(n,.133);n4=pow(n,-1,4);I=[];J=[];Z=[]
        def idx(a,b,u,w):return ((a*n+b)*n+u)*4+w
        for a,b,l in product(range(n),repeat=3):
            r=cen(6*b-a-l,n)
            if abs(r)>H:continue
            for u,v,w in product(range(n),range(n),range(4)):I.append(idx(b,l,v,(3*w+n4*r)%4));J.append(idx(a,b,u,w));Z.append(U[v,u]*U[(v+l)%n,(u+b)%n].conj())
        D=sp.csc_matrix((Z,(I,J)),shape=(4*n**3,4*n**3));X=sp.eye(D.shape[0],format='csc');
        for m in range(1,max(clocks)+1):
            X=D@X
            if m not in clocks:continue
            h=math.gcd(4,3**m-1);words=np.array(list(product(range(n),repeat=m)));amp=np.prod(U[words,np.roll(words,-1,axis=1)],axis=1);S=0j;rejected=0
            for x,ax in zip(words,amp):
                d=words-x;r=cen(6*d-np.roll(d,1,axis=1)-np.roll(d,-1,axis=1),n);ok=np.all(abs(r)<=H,axis=1);deck=(r@np.array([3**(m-1-j) for j in range(m)]))%h;rev=(r[:,::-1]@np.array([3**(m-1-j) for j in range(m)]))%h;ck(np.array_equal(deck==0,rev==0),'actual_deck_vanishes_independent_of_orientation_even_and_odd');S+=ax*amp[ok&(deck==0)].conj().sum();rejected+=np.count_nonzero(ok&(deck!=0));
            ck(abs(X.diagonal().sum()/h-S)<3e-11,'actual_all_position_paths_vs_four_sheet_liftable_memory_trace');
            if rejected:checks['explicit_actual_clean_nonliftable_pair_rejected']+=int(rejected)
            if h!=4 and abs(S)>.01:ck(abs(X.diagonal().sum()/4-S)>.001,'universal_divide_by_four_is_a_wrong_odd_clock')

def geometry():
    random.seed(73141)
    for n,E in [(311,4),(313,4),(521,6),(523,6)]:
        n4=pow(n,-1,4)
        for rep in range(160):
            a=random.randrange(n);p=random.choice([0,1,n-1,random.randrange(n)]);e1=random.randint(-E,E);e2=random.randint(-E,E);k=(3*p+2*a+e1)%n;b=(4*p+3*a+e2)%n
            valid=[(p0,cen(k-3*p0-2*a,n),cen(b-4*p0-3*a,n)) for p0 in range(n) if abs(cen(k-3*p0-2*a,n))<=E and abs(cen(b-4*p0-3*a,n))<=E]
            ck(len(valid)>0 and all((v[2]-e2)%4==0 for v in valid),'unstored_horizontal_lift_has_unique_mod_four_innovation_even_near_alias');
            if len(valid)>1:checks['genuinely_distinct_permitted_predecessors_tested']+=len(valid)
            for f1,f2 in [(-E,-E),(E,E),(-E,E),(E,-E),(random.randint(-E,E),random.randint(-E,E))]:
                l=(4*k+3*b+f2)%n;r=cen(6*b-a-l,n)
                for _,ee1,ee2 in valid:ck(r==-4*ee1+3*ee2-f2,'actual_centered_force_before_mod_four_not_naive_residue');
                for w in range(4):ck(((3*w+n4*r)+n4*f2)%4==(3*(w+n4*e2))%4,'true_four_register_change_of_coordinates_and_sign')
    V=np.eye(4)[:,[0,3,2,1]];ck(np.sum(np.linalg.eigvalsh(V)>.5)==3 and np.sum(np.linalg.eigvalsh(V)<-.5)==1,'three_positive_one_negative_physical_gap_copies');

def masked_intertwiners():
    rng=np.random.default_rng(413);n=9;z=n*n;z3=n*z;H=2;n4=pow(n,-1,4)
    # Genuine Hilbert unitary support test mixing both signs of (1,1) innovations (independent of physical finite test above).
    U=sp.eye(z,format='lil',dtype=complex);used=set();bare=sp.lil_matrix((z,z),dtype=complex)
    for k,b in product(range(n),repeat=2):
        u=k*n+b;v=((k+1)%n)*n+(b+1)%n;bare[((3*k+2*b)%n)*n+(4*k+3*b)%n,u]=np.exp(2j*np.pi*(k+b)/n)
        if u in used or v in used:continue
        used.update([u,v]);x=.21+rng.random();e=np.exp(2j*np.pi*rng.random());U[u,u]=U[v,v]=np.cos(x);U[u,v]=e*np.sin(x);U[v,u]=-e.conj()*np.sin(x)
    Q=(U.tocsr()@bare.tocsr()).tocoo();phi={};J=sp.lil_matrix((z3,z),dtype=complex)
    for v,u,val in zip(Q.row,Q.col,Q.data):
        kk,bb=divmod(int(u),n);b=u%n;e2=cen(v%n-4*kk-3*bb,n);key=(b,int(v));ck(phi.get(key,n4*e2%4)==(n4*e2)%4,'synthetic_valid_support_residue_well_defined');phi[key]=(n4*e2)%4;J[b*z+v,u]=val
    rows=[];cols=[];vals=[]
    for v,u,val in zip(Q.row,Q.col,Q.data):
        b=u%n;l=v%n
        for a in range(n):
            r=cen(6*b-a-l,n)
            if abs(r)>H:continue
            for w in range(4):
                src=(a*z+u)*4+(w+phi.get((a,int(u)),0))%4;out=(b*z+v)*4+(3*w+n4*r+phi[b,int(v)])%4
                rows.append(out);cols.append(src);vals.append(val)
    D=sp.csc_matrix((vals,(rows,cols)),shape=(4*z3,4*z3));V=sp.csc_matrix(np.eye(4)[:,[0,3,2,1]]);S=sp.hstack([sp.eye(z) for _ in range(n)]);Js=sp.kron(J.tocsc(),sp.eye(4),format='csc');Cs=sp.kron(S,V,format='csc');F=sp.kron(Q,V,format='csc');
    def size(A):return max(abs(A.data),default=0)
    ck(size(D@Js-Js@F)<5e-14 and size(D@D-Js@Cs@D)<5e-14,'full_sparse_signed_four_sheet_intertwiner_and_square_identity');ck(size(D-Js@Cs)>.1,'wrong_first_invalid_memory_removal_fails_after_gauging');P=Js@F.getH()@F.getH()@Cs@D;ck(size(P@P-P)<5e-13 and size(D@D-D@D@P)<5e-13,'full_sparse_wrong_orientation_sensitive_slow_projection')
genuine();geometry();masked_intertwiners();print(json.dumps({'status':'PASS','checks':dict(sorted(checks.items())),'scope':'complete genuine deck-screened signed traces, exact four-sheet geometric reindex, two-edge sparse intertwining and wrong odd normalization; no replacement for large-N spectral proof'},sort_keys=True))
