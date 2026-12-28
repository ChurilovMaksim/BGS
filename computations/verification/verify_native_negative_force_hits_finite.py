"""Finite exact native-force algebra and hit-record inversion; analytic all-date limit separately proved."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations,permutations
from math import gcd,prod,comb
from random import Random
import numpy as np
import json
from verify_native_cyclic_force_codes_finite import I,Z,roots,mats,house,nrm,mul,bar,sm,add,L,shift
ct=Counter()
def check(p,k):
    if not p:raise RuntimeError(k)
    ct[k]+=1
def curv(x,n):return tuple((6*x[j]-x[j-1]-x[(j+1)%len(x)])%n for j in range(len(x)))
def sub(x,y,n):return tuple((a-b)%n for a,b in zip(x,y))
def real_kernel():
    n=3;G=list(range(n));A,d=house((1,2,-1));B,e=house((2,1,-1));D=[[roots[i*i%3] if i==j else Z for j in G] for i in G]
    U=mats(A,mats(D,B));Nrm=(d*e)**2;P=[[nrm(z) for z in a] for a in U]
    w=Counter()
    for a,x,b in product(G,repeat=3):w[(6*x-a-b)%n]+=P[a][x]*P[x][b]
    ww=Counter()
    for a,x,b,c,q,f in product(G,repeat=6):ww[(6*(q-x)-c-f+a+b)%n]+=P[a][x]*P[x][b]*P[c][q]*P[q][f]
    qan={h:sum(w[t]*w[(h+t)%n] for t in G) for h in G}
    check(qan==dict(ww) and sum(ww.values())==(n*Nrm**2)**2,'actual_two_independent_stationary_triple_force_law')
    for l in G:
        g=sm(mul((mw,0),roots[(l*h)%n]) for h,mw in w.items())
        h=sm(mul((v,0),roots[(l*z)%n]) for z,v in ww.items())
        check(h==(nrm(g),0),'positive_micro_curvature_fourier_square')
    for m in (5,6,7):
        X=list(product(G,repeat=m));Ps={x:prod(P[a][b] for a,b in zip(x,shift(x))) for x in X};Z0=sum(Ps.values())
        force={x:curv(x,n) for x in X}
        for s in range(1,m):
            H=[(2*j+1)%n for j in range(m)]; target=Counter();mom=Counter()
            for x,wx in Ps.items():
                c=force[x];r=curv(sub(shift(x,s),x,n),n)
                check(r==sub(shift(c,s),c,n),'true_rotated_word_force_difference_of_curvatures')
                record=sum((r[j]==H[j])<<j for j in range(m));target[record]+=wx
                j=record
                while True:
                    mom[j]+=wx
                    if j==0:break
                    j=(j-1)&record
                if 2*s==m:
                    check(all((r[j]+r[(j+s)%m])%n==0 for j in range(m)),'explicit_half_order_shift_paired_resonance')
            for mask in range(1<<m):
                for L0 in range(m+1):
                    q={b:val for b,val in mom.items() if b&mask==mask}
                    J=sum((-1)**((u^mask).bit_count())*v for u,v in q.items() if (u^mask).bit_count()<=L0)
                    tail=sum(v for u,v in q.items() if (u^mask).bit_count()==L0+1)
                    check(abs(J-target[mask])<=tail,'full_date_signed_janossy_bonferroni_control')
            check(mom[0]==Z0,'normalizing_full_positive_rotation_before_signed_transfer')

def rank(A):
    a=[[F(x) for x in l] for l in A];rows=len(a);h=0
    for j in range(len(a[0])):
        k=next((k for k in range(h,rows) if a[k][j]),None)
        if k is None:continue
        a[h],a[k]=a[k],a[h];t=a[h][j];a[h]=[x/t for x in a[h]]
        for k in range(h+1,rows):
            t=a[k][j]
            if t:a[k]=[x-t*y for x,y in zip(a[k],a[h])]
        h+=1
        if h==rows:break
    return h
def sparse_rows():
    rr=Random(2615596)
    for m in range(4,32):
        for s in range(1,m):
            Rows=[]
            for j in range(m):
                a=[0]*m
                for hop,k in ((-1,-1),(0,6),(1,-1)):
                    a[(j+hop+s)%m]+=k;a[(j+hop)%m]-=k
                Rows.append(a)
            d=gcd(m,s);cycles=[{(j+t*s)%m for t in range(m//d)} for j in range(d)]
            for _ in range(12):
                r=rr.randrange(1,min(7,m));J=rr.sample(range(m),r)
                c=sum(z<=set(J) for z in cycles);t=rank([Rows[i] for i in J])
                check(t==r-c,'every_stencil_row_dependence_is_a_complete_shift_cycle')
                if m//d>r:check(t==r,'all_fixed_order_good_shifts_are_full_rank_even_at_overlaps')
            for ss in range(2,min(m,8)):
                if m//d<=ss:continue
                J=rr.sample(range(m),ss)
                V=sorted(set(k for j in J for k,v in enumerate(Rows[j]) if v))
                check(len(V)<=6*ss and max(abs(Rows[j][v]) for j in J for v in V)<=16,'bounded_minor_support_and_coefficient')
    # Exact small composite-modulus joint-hit bound even without a unit minor.
    for n in (6,9,15):
        for matrix in [((2,0),(0,3)),((3,1),(3,-1)),((0,3),(2,0))]:
            det=abs(matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]);C=Counter(tuple((a*x+b*y)%n for a,b in matrix) for x,y in product(range(n),repeat=2))
            check(C[0,0]>1 and max(C.values())<=det,'nonunit_composite_pivot_system_joint_bound')

def signed_pattern_inverse():
    rr=Random(78976)
    for m in range(2,7):
        for _ in range(8):
            full={x:rr.randrange(-20,21) for x in product(range(3),repeat=m)}
            moments=Counter()
            for x,v in full.items():
                nz=[i for i,z in enumerate(x) if z]
                for mask in range(1<<len(nz)):
                    u=tuple((j,x[j]) for k,j in enumerate(nz) if mask>>k&1);moments[u]+=v
            for x,v in full.items():
                on={ (j,z) for j,z in enumerate(x) if z }
                y=sum((-1)**(len(u)-len(on))*a for u,a in moments.items() if on<=set(u))
                check(y==v,'arbitrary_signed_time_coloured_record_exact_inversion')
            check(sum(abs(x) for x in full.values())<=sum(2**len(u)*abs(w) for u,w in moments.items()),'arbitrary_signed_full_record_l1_intersection_budget')
def smooth_controls():
    ep=.16
    for n in (23,27,41,53):
        xs=np.arange(n)/n;x,y=np.meshgrid(xs,xs,indexing='ij')
        P=(1+ep*np.cos(2*np.pi*(-2*x+y))+ep*np.cos(2*np.pi*(x-4*y)))/n
        check(max(np.max(abs(P.sum(axis=0)-1)),np.max(abs(P.sum(axis=1)-1)))<2e-15,'smooth_stochastic_grid_kernel')
        pi=np.zeros(n)
        for i,j,k in product(range(n),repeat=3):pi[(6*j-i-k)%n]+=P[i,j]*P[j,k]/n
        q=np.array([sum(pi[i]*pi[(j+i)%n] for i in range(n)) for j in range(n)])
        density=1+ep**4/8*np.cos(2*np.pi*xs)
        check(np.max(np.abs(n*q-density))<1e-13,'true_smooth_grid_curvature_density_including_nonuniform_harmonic')
        check(float(np.max(n*q)-np.min(n*q))>1e-5,'reject_automatic_exact_uniform_microscopic_model')
        gs=np.fft.fft(pi)
        bound=(np.linalg.norm(P-np.ones((n,n))/n)**2)*(np.linalg.norm(P-np.ones((n,n))/n,2)**2)
        check(abs(np.max(np.abs(n*q-1)))<=bound+1e-13 and np.max(np.abs(np.delete(gs,[0,1,n-1])))<1e-12,'finite_fourier_operator_tail_estimate')

if __name__=='__main__':
    real_kernel();sparse_rows();signed_pattern_inverse();smooth_controls()
    print(json.dumps({'status':'PASS','checks':dict(sorted(ct.items())),'scope':'finite actual synthetic-unitary hit and signed inversion, exact stencil dependencies, separate smooth test kernel; not a native asymptotic simulation'},sort_keys=True))
