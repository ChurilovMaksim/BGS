#!/usr/bin/env python3
"""Independent exact rational path-vs-fold audit for TRACE2063 (not native gap verification)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from math import gcd
import numpy as np
import json
def main():
    N=3; D=9
    v=np.array([1,2,2],dtype=np.int64)
    # Intentionally nonsymmetric orthogonal rational U=A/D.
    A=(D*np.eye(N,dtype=np.int64)-2*np.outer(v,v))[[2,0,1],:]
    assert np.array_equal(A@A.T,D**2*np.eye(N,dtype=np.int64))
    Q=np.kron(A,A)
    chars=np.array([(a-b)%N for a,b in product(range(N),repeat=2)])
    Ivec=(np.eye(N,dtype=np.int64)).reshape(-1)
    W0=np.outer(Ivec,Ivec); Wstar=N*np.eye(N*N,dtype=np.int64)-W0
    assert np.array_equal(Q@W0,D**2*W0)

    # First independently calculate the path amplitude array, then C via path-variable sum.
    def all_C(m):
        g=list(product(range(N),repeat=m))
        f=np.empty((N,)*m,dtype=np.int64)
        for x in g:
            val=1
            for j in range(m): val*=int(A[x[j],x[(j+1)%m]])
            f[x]=val
        C={d:sum(map(int,(f*np.roll(f,tuple(-u for u in d),axis=tuple(range(m)))).flat)) for d in g}
        assert sum(C.values())==int(np.trace(np.linalg.matrix_power(A,m)))**2
        return C

    def kron_all(Ms):
        M=np.array([[1]],dtype=np.int64)
        for B in Ms:M=np.kron(M,B)
        return M

    def fold(r,p,Qr,Es,right=False):
        states=list(product(range(N*N),repeat=r))
        ids={s:i for i,s in enumerate(states)}
        mask=[np.array([i for i,x in enumerate(states) if tuple((-int(chars[t]))%N for t in x) in E],dtype=np.int64) for E in Es]
        if any(len(ind)==0 for ind in mask):return 0
        rows=mask[0]
        seam=np.array([ids[(states[i][-1],)+states[i][:-1] if right else states[i][1:]+states[i][:1]] for i in rows],dtype=np.int64)
        if p==1:
            return sum(map(int,Qr[rows,seam]))
        P=Qr[np.ix_(rows,mask[1])]
        prev=mask[1]
        for ind in mask[2:]:
            P=P@Qr[np.ix_(prev,ind)];prev=ind
        # Tr S A = sum_y A[y,S y]. Exact integer, not floating trace.
        return sum(map(int,(P*Qr[np.ix_(prev,seam)].T).flat))

    def direct(C,r,p,Es):
        return sum(c for d,c in C.items() if all(tuple(d[i*p+j] for i in range(r)) in Es[j] for j in range(p)))

    rng=np.random.default_rng(20261228)
    checks=0; distinguish=False; sector_checks=0; ie_checks=0
    for r,p in [(2,1),(3,1),(2,2),(2,3),(3,2)]:
        m=r*p; C=all_C(m); Qr=kron_all([Q]*r); tuples=set(product(range(N),repeat=r))
        for trial in range(14):
            G=[]
            for j in range(p):
                b=rng.integers(0,N,r); J=[x for x in range(N) if rng.random()<.75]
                G.append({tuple((int(b_i)+x)%N for b_i in b) for x in J})
            # Includes empty J, asymmetric offsets, exact complements, varied defect schedules.
            for bits in product([0,1],repeat=p):
                Es=[(tuples-G[j] if bits[j] else G[j]) for j in range(p)]
                value=direct(C,r,p,Es)
                assert fold(r,p,Qr,Es)==value,(r,p,trial,bits)
                checks+=1
                if r==3 and fold(r,p,Qr,Es,right=True)!=value:distinguish=True
                # Exact bad-date inclusion–exclusion with unrestricted dates.
                D_bad=[j for j in range(p) if bits[j]]; alt=0
                for J_bits in product([0,1],repeat=len(D_bad)):
                    force_good={D_bad[k] for k,bit in enumerate(J_bits) if bit}
                    sets=[G[j] if not bits[j] or j in force_good else tuples for j in range(p)]
                    alt+=(-1)**len(force_good)*direct(C,r,p,sets)
                assert alt==value;ie_checks+=1
            if r==3 and p==2 and trial<3:
                Es=G
                entire=fold(r,p,Qr,Es); outer=[]
                for T in product([0,1],repeat=r):
                    Qsector=kron_all([Q@(Wstar if t else W0) for t in T])
                    sector=fold(r,p,Qsector,Es)
                    if sum(T) not in (0,r):assert sector==0,(T,sector)
                    if sum(T)==0:
                        assert sector==(D**(2*m)*N**m if all((0,)*r in E for E in Es) else 0)
                    outer.append(sector);sector_checks+=1
                assert sum(outer)==N**m*entire
    assert distinguish, 'left vs right seam orientation was not challenged'
    # Actual divisor lattice signed union from independent C values, m=6.
    C=all_C(6); div=[1,2,3,6]
    period={d:min(q for q in div if all(d[i]==d[(i+q)%6] for i in range(6))) for d in C}
    S=lambda q:sum(c for d,c in C.items() if period[d] and q%period[d]==0)
    assert sum(c for d,c in C.items() if period[d]<6)==S(2)+S(3)-S(1)
    assert min(C.values())<0, 'test must really contain signed terms'
    print(json.dumps({'status':'PASS','exact_path_vs_left_fold':checks,'exact_defect_inclusion_exclusion':ie_checks,'sector_checks':sector_checks,'inverse_seam_witness':distinguish,'signed_mobius_union':True,'m6_negative_C_entries':sum(c<0 for c in C.values())},sort_keys=True))

if __name__ == "__main__":
    main()
