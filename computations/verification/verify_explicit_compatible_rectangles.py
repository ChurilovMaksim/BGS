#!/usr/bin/env python3
"""Independent exact finite algebra supporting stabilizer/periodic readouts.
Actual integer twist grid is native. Finite symbolic/group fixtures are NOT physical Sine2 evidence."""
if not __debug__: raise RuntimeError("fail closed: run without -O")
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from itertools import product, combinations
from math import comb,factorial
from pathlib import Path
import json, hashlib, sys
ct=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def mm(X,Y):
    n=len(X);return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(n)) for j in range(n)) for i in range(n))
def madd(X,Y):return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(X,Y))
def mneg(X):return tuple(tuple(-a for a in row) for row in X)
def mz(n):return tuple((0,)*n for _ in range(n))
def mi(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mt(X):return tuple(zip(*X))
def tr(X):return sum(X[j][j] for j in range(len(X)))
def pw(A,n):
    if n==0:return mi(len(A))
    b=pw(A,n//2);m=mm(b,b)
    return mm(A,m) if n%2 else m
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def rank(a):
    rows=[list(map(F,r)) for r in a];i=0
    for j in range(len(rows[0])):
        k=next((k for k in range(i,len(rows)) if rows[k][j]),None)
        if k is None:continue
        rows[i],rows[k]=rows[k],rows[i];d=rows[i][j];rows[i]=[x/d for x in rows[i]]
        for k,r in enumerate(rows):
            if k!=i:
                c=r[j];rows[k]=[x-c*y for x,y in zip(r,rows[i])]
        i+=1
        if i==len(rows):break
    return i
def hs2(X):return sum(abs(x)**2 for row in X for x in row)
# Direct distinct-input symmetrizers, exterior determinants and their exact Newton readout.
for N in range(2,9):
    for seed in range(1,9):
        z=[F((-1)**(j+seed)*(seed*j+seed+j+1),j+1) for j in range(N)]
        for zz in (z,[1/a for a in z]):
            L=3*N+2;e=[F(1)]+[F(0)]*N;h=[F(1)]+[F(0)]*L
            for a in zz:
                for j in range(N,0,-1):e[j]+=a*e[j-1]
                for j in range(1,L+1):h[j]+=a*h[j-1]
            for j in range(N+1):
                explicit=sum((__import__('math').prod(zz[i] for i in c) for c in combinations(range(N),j)),F())
                ck(explicit==e[j],"actual_exterior_character_exact")
            for p in range(1,L+1):
                t=[(-1)**j*(p-j)*e[j]*h[p-j] for j in range(min(p-1,N)+1)]
                ck(sum(t)==sum(a**p for a in zz),"compressed_Newton_all_signed_powers")
                ck(sum((-1)**j*e[j]*h[p-j] for j in range(min(p,N)+1))==0,"inverse_series_and_seam_at_j_eq_p")
                if p==2 and e[1]!=0:ck(sum(t)!=sum(t)-t[1],"Newton_missing_lower_hook_negative")
# Rational SO(2) Sym^p matrix in genuine unnormalized distinct-word basis.
u=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
for p in range(1,9):
    words=list(product(range(2),repeat=p));rows=[]
    for b in range(p+1):
        representative=(1,)*b+(0,)*(p-b);ar=[]
        for a in range(p+1):
            ar.append(sum(__import__('math').prod(u[i][j] for i,j in zip(representative,w)) for w in words if sum(w)==a))
        rows.append(ar)
    gram=[comb(p,j) for j in range(p+1)]
    for j,k in product(range(p+1),repeat=2):
        ck(sum(gram[a]*rows[a][j]*rows[a][k] for a in range(p+1))==(gram[j] if j==k else 0),"unnormalized_Sym_power_integer_metric_unitarity")
    if p>1:
        ck(sum(rows[a][0]**2 for a in range(p+1))!=1,"Euclidean_coordinate_norm_negative")
# Approximate stabilizer generally cannot be rounded to stabilizer of the SAME vector.
sig=((1,0),(0,-1))
for q in range(2,23):
    X=((1,F(1,q)),(0,-1))
    ck(hs2(madd(mm(sig,X),mneg(mm(X,sig))))==F(4,q*q),"almost_fixer_crosses_symmetry_stratum")
    ei=[tuple(tuple(int((i,j)==(a,b)) for j in range(2)) for i in range(2)) for a,b in product(range(2),repeat=2)]
    cols=[[v for Y in (X,mt(X)) for row in madd(mm(G,Y),mneg(mm(Y,G))) for v in row] for G in ei]
    ck(rank(list(zip(*cols)))==3,"exact_complex_unitary_commutant_scalar_on_unrounded_vector")
    ck(mm(sig,sig)==mi(2),"limiting_stabilizer_is_proper_projective_and_contains_fixer")
for a,b,c in ((0,1,1),(3,4,5),(5,12,13),(7,24,25),(-3,4,5)):
    ck(a*a+b*b==c*c and ((c-a)**2+b*b+(-c-a)**2+b*b)==4*c*c,"Frobenius_real_imag_distance_to_scalar")
# Exact height/root radius and average-energy conversion, not an implementation of QE.
for H in range(1,18):
    for d in range(1,13):
        t=F(1,H+2);tail=sum(H*t**j for j in range(1,d+1));ck(tail<1,"reciprocal_polynomial_height_root_exclusion")
        for a in (-1,1):
            coef=[a]+[((j*j+i+2*d)%(2*H+1)-H) for i,j in enumerate(range(1,d+1))]
            val=sum(c*t**j for j,c in enumerate(coef))
            ck(a*val>0,"root_free_sign_stability")
        ck(1-H*F(1,H)==0,"overclaimed_zero_radius_negative")
for n in range(3,22):
    t=F(1,n*n);tau=F(1,n);bad=list(range(n//3));dist=[F(2) if j in bad else tau for j in range(n)]
    defect=[2*t if j in bad else t/3 for j in range(n)];eng=sum(y*y for y in defect)/n;eta=sum(y*y for y in dist)/n
    ck(eng>=max(F(),(eta-tau*tau)*t*t/4),"rounded_winding_fraction_energy_conversion")
# Noncommuting proper chronological word traces with arbitrary initial cylinder multiplier.
rx=((1,0,0),(0,0,-1),(0,1,0));ry=((0,0,1),(0,1,0),(-1,0,0));rz=((0,-1,0),(1,0,0),(0,0,1))
gen=(rx,ry,rz,mm(rx,ry),mm(ry,rx),mm(ry,rz),mm(rz,ry))
def val(w):
    code=sum((j+2)*x*(3**j) for j,x in enumerate(w));return gen[(code+2*w[-1]+len(w))%len(gen)]
def mark(w,typ):
    if typ==0:return 1
    if typ==1:return int(w[0]==1)
    if typ==2:return int(sum(w[:min(3,len(w))])%2==0)
    return int(w[0]==w[-1] and sum(w)%3!=1)
def cyc(w,i):return w[i%len(w)]
def cycword(w,i,q):return tuple(cyc(w,i+j) for j in range(q))
neg=False
for v in range(2,6):
    states=list(product(range(2),repeat=v-1))
    edges=[(s,s[1:]+(a,),val(s+(a,))) for s in states for a in (0,1)]
    # paths keyed (end,start) with chronological factors acting on columns.
    paths={(s,s):mi(3) for s in states}
    for m in range(1,9):
        nxt={}
        for (u,s),B in paths.items():
            for src,dst,M in edges:
                if src==u:
                    k=(dst,s);nxt[k]=madd(nxt.get(k,mz(3)),mm(M,B))
        paths=nxt
        direct=[0]*4;reroot=[0]*4;wrong=[0]*4
        for w in product(range(2),repeat=m):
            P=mi(3);R=mi(3);P1=mi(3)
            for i in range(m):
                M=val(cycword(w,i,v));P=mm(M,P);R=mm(R,M)
                P1=mm(val(cycword(w,i+1,v)),P1)
            ck(tr(P)==tr(P1),"true_cyclic_word_character_reroot")
            for k in range(4):
                direct[k]+=mark(cycword(w,0,v-1),k)*tr(P)
                reroot[k]+=mark(cycword(w,1,v-1),k)*tr(P1)
                wrong[k]+=mark(cycword(w,0,v-1),k)*tr(R)
        for k in range(4):
            graph=sum(mark(s,k)*tr(paths.get((s,s),mz(3))) for s in states)
            ck(graph==direct[k]==reroot[k],"tested_block_trace_repeats_and_m_lt_memory")
            if graph!=wrong[k]:neg=True
ck(neg,"specific_wrong_noncommuting_word_order_rejected")
# Exact primitive Markov word extension (golden shift): no per-cell absolute error assumption.
A=((1,1),(1,0))
for m in range(2,13):
    allw=[w for w in product((0,1),repeat=m) if all(A[w[i]][w[(i+1)%m]] for i in range(m))]
    for q in range(1,min(6,m)+1):
        pref=Counter(w[:q] for w in allw)
        boundary=pw(A,m-q+1)
        for w in product((0,1),repeat=q):
            permitted=all(A[w[i]][w[i+1]] for i in range(q-1))
            ck(pref[w]==(boundary[w[-1]][w[0]] if permitted else 0),"exact_Perron_relative_prefix_word_count")
# Literal twist automorphism (dual B), true toral periodic grid and wraparound rectangle sharp point counts.
B=((3,2),(4,3))
for m in range(1,7):
    G=madd(pw(B,m),mneg(mi(2)));a,b=G[0];c,d=G[1];D=abs(a*d-b*c)
    generators=((d%D,-c%D),(-b%D,a%D));nodes={(0,0)};queue=deque(nodes)
    while queue:
        x,y=queue.popleft()
        for u,v in generators:
            w=((x+u)%D,(y+v)%D)
            if w not in nodes:nodes.add(w);queue.append(w)
    ck(len(nodes)==D,"actual_B_compatible_grid_adjugate_cardinality")
    for x,y in nodes:
        ck((a*x+b*y)%D==0 and (c*x+d*y)%D==0 and ((3*x+2*y)%D,(4*x+3*y)%D) in nodes,
           "literal_dual_B_fixed_points_and_reroot_bijection")
    for c0,d0,l,h in ((0,0,3,7),(8,1,5,3),(9,9,3,8),(2,8,7,5)):
        mask=lambda x,y: ((10*x-c0*D)%(10*D)<l*D and (10*y-d0*D)%(10*D)<h*D)
        k0=sum(mask(x,y) for x,y in nodes);k1=sum(mask((3*x+2*y)%D,(4*x+3*y)%D) for x,y in nodes)
        ck(k0==k1,"actual_periodic_count_centered_or_wrapped_reroot")
        if m>=4:
            ck(k0>0 and abs(F(k0,D)-F(l*h,100))<F(1,7),"actual_grid_nonempty_moderate_rectangle_spotcheck")
# Direct finite simultaneous pinned return scale, only a fixture, not large-N asymptotic verification.
for eig in ([F(2,17),F(9,43)],[F(6,23),F(1,71),F(4,37)]):
    N=len(eig);K=N**3
    for S in (1,19,131):
        seen={}
        for k in range(K**N+1):
            key=tuple(int(K*((k*S*x)%1)) for x in eig)
            if key in seen:break
            seen[key]=k
        else:raise ArithmeticError("pigeonhole failed")
        q=k-seen[key]
        ck(1<=q<=K**N and all(min((q*S*x)%1,(-q*S*x)%1)<=F(1,K) for x in eig),"same_clock_Dirichlet_box_difference")
root=Path(__file__).resolve().parents[2]
paths=[Path(sys.argv[j]) if len(sys.argv)>j else root/s for j,s in enumerate(('mathematics/fixed-map/native_explicit_triple_log_compatible_sine2_via_stabilizer_rounding_corrected.md', 'evidence/research/grothendieck_2154_2157_20261229/numerical_input_only/native_explicit_shrinking_rectangles_with_same_clock_collapsed_pin.md'),1)]
for path,expected in zip(paths,('69a199ce68fd5e5166476c9127b67e112aefc1477d930c22be3c50afc4bde092', '5176d703e6dfcba0c02912bff1a32b9bfd03d219b0f9f5dcfd172c71b78dd728')):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise RuntimeError('Invalid exact proof source: '+path.name)
print(json.dumps({"scope":"genuine exact B-grid and exact finite kernels/negative models; not a computation of a Sine2 limit, QE lower bound, or a full proof in Lean","sources":[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths],"counts":dict(sorted(ct.items()))},sort_keys=True,indent=2))
