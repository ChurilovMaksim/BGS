"""Independent exact finite design, moment and decoder-distance controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from collections import defaultdict
from fractions import Fraction as F
from random import Random
import json
from math import sqrt


def moments():
    rng=Random(601); cells=matrices=0;worst=F(0);independent=0
    for n in range(2,8):
        for trial in range(6):
            H=[[0]*n for _ in range(n)]
            for i,j in combinations(range(n),2): H[i][j]=H[j][i]=rng.randrange(-5,6)
            if not any(map(any,H)): H[0][1]=H[1][0]=1
            z=(0,)*n; e={}
            for i,j in permutations(range(n),2):
                k=list(z);k[j]+=1;k[i]-=1;e[tuple(k)]=H[i][j]
            square=defaultdict(int)
            for k,c in e.items():
                for l,d in e.items(): square[tuple(a+b for a,b in zip(k,l))]+=c*d;cells+=1
            v=sum(x*x for row in H for x in row);quart=sum(c*square[tuple(-x for x in e)] for e,c in square.items());assert square[z]==v; assert 0<quart<=48*v*v;worst=max(worst,F(quart,v*v));matrices+=1
            # Exact independent reordering of the directed Eulerian-four-edge sum:
            # every balanced tuple either has a 2-cycle and its complementary
            # 2-cycle, or has an Eulerian 4-cycle traversing all four positions.
            if n<=4 and trial==0:
                edges=list(permutations(range(n),2)); order=[p for p in permutations(range(4)) if p[0]==0]
                for ed in product(edges,repeat=4):
                    if sorted(i for i,j in ed)!=sorted(j for i,j in ed): continue
                    is4=any(all(ed[s[k]][1]==ed[s[(k+1)%4]][0] for k in range(4)) for s in order)
                    is22=any(ed[s[0]]==ed[s[1]][::-1] and ed[s[2]]==ed[s[3]][::-1] for s in order)
                    assert is4 or is22;independent+=1
    return dict(exact_character_square_terms=cells,checked_zero_diagonal_forms=matrices,exact_fourth_to_second_squared_max=str(worst),balanced_directed_quartets=independent)


def discrete():
    # Full exact 4-phase design at one level in a *finite flat-prior* model.
    # This is not a claim that the actual native offsets lie in this grid.
    phases=(1,1j,-1,-1j); lower=F(100);upper=F(0); states=controls=0
    for n in (2,3,4):
        vec=[(1,)+z for z in product(phases,repeat=n-1)]
        # Phase shifts implement all flat sensing vectors; all energies integers.
        zvals=[[round(abs(sum(a*b for a,b in zip(x,t)))**2) for t in vec] for x in vec];states+=len(vec)
        for u,v in combinations(range(len(vec)),2):
            h=sum(a*b.conjugate() for a,b in zip(vec[u],vec[v]));d2=2*n*n-2*round(abs(h)**2);assert d2>0
            emp=F(sum(abs(x-y) for x,y in zip(zvals[u],zvals[v])),len(vec));rel=emp*emp/d2;lower=min(lower,rel);upper=max(upper,rel)
            assert F(1,2000)<rel<=1;controls+=1
        # All scalar rotations have vanishing projector difference; replacing
        # arbitrary amplitudes for the flat prior instead introduces a true ambiguity.
        assert all(abs(q)==1 for q in phases); assert all(abs(t[0])==abs(t[1]) for t in vec)
    return dict(finite_flat_phase_states=states,global_exact_design_pairs=controls,lower_squared_empirical_over_metric=str(lower),upper_squared_empirical_over_metric=str(upper))


def obstruction():
    # Symbolic constant determinant mode for genuinely AFFINE offset classes:
    # clock slopes equal, different, or mixed; shifted cosine/sine coefficients
    # can be arbitrary complex. A zero total frequency kills each determinant
    # term, including oriented edges from different blocks.
    d=2; atom=[(1,0),(0,1),(1,-1)];R=Random(1967);terms=zero=0
    for slopes in ((1,1),(2,3),(1,2)):
        for _ in range(12):
            f=[[(a,b,R.randrange(-8,9),R.randrange(-8,9)) for a,b in atom] for i in range(2)]; p=0
            B=[[R.randrange(-5,6) for i in range(2)] for j in range(2)]
            for x,y in product(*f):
                for s,t in product((-1,1),repeat=2):
                    a,b=s*slopes[0]*x[0],s*slopes[0]*x[1];c,d=t*slopes[1]*y[0],t*slopes[1]*y[1];terms+=1
                    if a+c or b+d:continue
                    rows=[[v*B[0][i]+w*B[1][i] for i in range(2)] for v,w in ((a,b),(c,d))]; dd=rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]; assert dd==0;zero+=1;p+=dd
            assert p==0
    return dict(affine_determinant_frequency_pairs=terms,affine_constant_terms=zero)

if __name__=='__main__':print(json.dumps(dict(moments(),**discrete(),**obstruction()),sort_keys=True))
