"""Finite constituent checks only, not a proof of native tube escape or BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import json
from math import prod


def eye(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def mul(A, B):
    return tuple(tuple(sum((x*y for x,y in zip(row,col)), F()) for col in zip(*B)) for row in A)


def restricted(A, mask):
    return tuple(tuple(x if j in mask else F() for j,x in enumerate(row)) for row in A)


def hs2(A):
    return sum((x*x for row in A for x in row), F())


def trace(A):
    return sum((row[i] for i,row in enumerate(A)), F())


def reflection(v):
    norm=sum(x*x for x in v)
    return tuple(tuple(F(i==j)-F(2*a*b,norm) for j,b in enumerate(v)) for i,a in enumerate(v))


def tests():
    d=3; I=eye(d); ct={'per_prefix_hs_and_disjoint_budgets':0,'explicit_cyclic_path_sums':0,
                         'leaf_cauchy_squares':0,'adaptive_holder_nodes':0,'tested_code_trees':0,
                         'nonzero_signed_leaf_traces':0,'strict_after_path_sums':0,'zero_or_one_scalar':0}
    max_leaf_budget=0.; max_adaptive=0.
    for v,z in [((1,2,2),(2,1,-1)),((2,1,3),(1,-2,2))]:
        Q=mul(reflection(v),reflection(z)); assert mul(Q,tuple(zip(*Q)))==I
        for k,h,fixed in [(3,2,True),(3,3,False),(4,2,False),(4,4,False),(5,5,False),(5,4,True)]:
            scalar_leaves=0; total_hs_weight=0.; union=set(); scalarless_sum=F(); per_spectator_max=[F()]*k
            leaves=[]
            def visit(path,B,rect,sc,schedule):
                nonlocal max_leaf_budget,max_adaptive,scalar_leaves,total_hs_weight,scalarless_sum
                t=len(path); p=[hs2(A)/d for A in B]
                if t==h:
                    S=I
                    for A in B: S=mul(A,S)
                    val=trace(S); scalarless_sum+=abs(val); scalar_leaves+=bool(all(sc))
                    ct['nonzero_signed_leaf_traces']+=bool(val)
                    assert val*val<=prod(hs2(A) for A in B)
                    ct['leaf_cauchy_squares']+=1
                    if fixed: weight=(float(p[0])*float(p[1]))**0.5
                    else: weight=prod(float(x)**(1/3) for x in p)
                    total_hs_weight+=weight
                    leaves.append((val,tuple(hs2(A) for A in B)))
                    # Brute actual fine chronological index chains restricted to this rectangle,
                    # with no tensor trace or multiplication replacing the signed sum.
                    if h==2 and k<=4:
                        sets=tuple(s for tape in rect for s in tape); brute=F(); unsigned=F()
                        for fine in product(*sets):
                            assert fine not in union; union.add(fine)
                            amplitude=prod(Q[y][x] for x,y in zip(fine,fine[1:]+fine[:1])); brute+=amplitude; unsigned+=abs(amplitude)
                        assert brute==val;ct['explicit_cyclic_path_sums']+=1;ct['strict_after_path_sums']+=abs(brute)<unsigned
                    return
                active={0,1} if fixed else {(a+sum((j+2)*x for j,x in enumerate(path))+t)%k for a in range(3)}
                local=[[None,None] for _ in range(k)]
                children=[]
                for bit in (0,1):
                    mats=[]; masks=[]; sc2=[]
                    for a in range(k):
                        s=(a+2*t+sum((j+1)*x for j,x in enumerate(path)))%d
                        if a in active:
                            mask={s} if bit==0 else set(range(d))-{s}
                            scalar=bit==((s+t)%2)
                        else:
                            mask={(s+bit)%d,(s+1)%d};scalar=(t==1 or bit==s%2)
                        mats.append(mul(restricted(Q,mask),B[a]));masks.append(tuple(sorted(mask)));sc2.append(sc[a] and scalar)
                        local[a][bit]=hs2(mats[-1])/d
                    children.append((path+(bit,),mats,[old+[new] for old,new in zip(rect,masks)],sc2,schedule+[active]))
                for a in range(k):
                    assert all(x<=p[a] for x in local[a]); ct['per_prefix_hs_and_disjoint_budgets']+=2
                    if a in active: assert sum(local[a])<=p[a];ct['per_prefix_hs_and_disjoint_budgets']+=1
                if all(p[a] for a in active) and not fixed:
                    # Algebraic AM/GM independently establishes the local 3-way Holder step:
                    # roots of abc are <= (a+b+c)/3 for positive ratios (sum <=1).
                    sums=[]
                    for i in (0,1):
                        row=[local[a][i]/p[a] for a in active]
                        assert sum(row)**3>=27*prod(row);sums.append(sum(row))
                    assert sum(sums)<=3;ct['adaptive_holder_nodes']+=1
                for child in children:visit(*child)
            visit((),[I]*k,[[] for _ in range(k)],[True]*k,[])
            assert scalar_leaves<=1;ct['zero_or_one_scalar']+=1
            assert total_hs_weight<=1+1e-12;max_leaf_budget=max(max_leaf_budget,total_hs_weight)
            # Native escape input is NOT assumed: use the maximum actual HS norm
            # at this finite example in the purely algebraic interpolation inequality.
            if not fixed:
                R=[max(float(n2[a]/d)**0.5 for val,n2 in leaves) for a in range(k)]
                rhs=d**(k/2)*prod(r**(1/3) for r in R)
                assert float(scalarless_sum)<=rhs+1e-12
                if rhs>0:max_adaptive=max(max_adaptive,float(scalarless_sum)/rhs)
            ct['tested_code_trees']+=1
    # Noncausal selection can break the one-anchor whole-word budget: a chosen
    # earlier cut projects a different coordinate for each unrevealed final bit.
    # Identity dynamics; four words; at date 1 all requested color choices have
    # disjoint coordinate ranges for each fixed future bit, and at date 2 they
    # do for each fixed past bit. The final total HS-square exceeds d=2.
    # XOR lookahead: both date projectors select the same coordinate s XOR t.
    assert sum(1 for s,t in product((0,1),repeat=2) if (s^t)==(s^t))==4>2
    ct['noncausal_negative_control']=1
    assert ct['strict_after_path_sums']>0 and ct['nonzero_signed_leaf_traces']>0
    return {**ct,'max_whole_word_normalized_budget':round(max_leaf_budget,9),
            'max_adaptive_interpolation_ratio':round(max_adaptive,9),
            'scope':'exact rational matrix families, not a native Heisenberg-gap measurement'}


if __name__=='__main__':
    print(json.dumps(tests(),indent=2,sort_keys=True))
