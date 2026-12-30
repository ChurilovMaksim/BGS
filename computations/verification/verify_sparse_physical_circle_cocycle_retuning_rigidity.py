#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact tests of insertion matching, graph gauge, and homoclinic periodization.
No test certifies the native asymptotic or W6 inputs. Standard-library only.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import random, json


def blocks(s, radius):
    n=len(s)
    return Counter(tuple(s[(i+j)%n] for j in range(-radius,radius+1)) for i in range(n))


def add(a,b):
    return a+b


def insertion():
    checked=0; nonzero_beyond=0; bound_checks=0
    for k in range(1,5):
        for p in product(range(2),repeat=k):
            for n in range(1,6):
                for rest in product(range(2),repeat=n-1):
                    y=(p[0],)+rest
                    for r in range(4,8):
                        lo=y+p*r; hi=y+p*(r+1)
                        radius=(r//2-1)*k
                        # Equality of all local block counts is stronger than
                        # checking one selected phase or one selected potential.
                        assert blocks(hi,radius)==add(blocks(lo,radius),blocks(p,radius))
                        checked+=1
                        far=radius+2*k+1
                        if blocks(hi,far)!=add(blocks(lo,far),blocks(p,far)):
                            nonzero_beyond+=1
                        # For an arbitrary bounded finite-local potential the
                        # ordinary two-segment splice has <=2q edge sites per
                        # segment outside its radius-q protected interior.
                        q=min(3,radius)
                        lhs=blocks(lo,q); rhs=blocks(y,q)+Counter({b:r*v for b,v in blocks(p,q).items()})
                        assert sum((lhs-rhs).values()) + sum((rhs-lhs).values()) <= 8*q
                        bound_checks+=1
    assert nonzero_beyond>0
    return {'exact_all_block_insertions':checked,'far_radius_nonidentities':nonzero_beyond,'finite_distortion_support':bound_checks}


def bit_path(root,target):
    # Full binary higher-block shift, exact directed path by appending target.
    v=root; edges=[]
    for c in target:
        e=v+(c,); edges.append(e); v=e[1:]
    assert v==target
    return edges


def graph():
    rng=random.Random(310629)
    prime=101; cob=0; witnesses=0
    for k in range(1,8):
        vertices=list(product(range(2),repeat=k)); edges=[v+(c,) for v in vertices for c in range(2)]
        root=vertices[0]
        a={v:rng.randrange(prime) for v in vertices}
        weights={e:(a[e[1:]]-a[e[:-1]])%prime for e in edges}
        def path_sum(path): return sum(weights[e] for e in path)%prime
        for v in vertices:
            av=bit_path(root,v); bv=bit_path(v,root)
            assert len(av)==len(bv)==k and path_sum(av+bv)==0
        for e in edges:
            v,u=e[:-1],e[1:]
            av=bit_path(root,v); au=bit_path(root,u); bu=bit_path(u,root)
            assert len(av+[e]+bu)==2*k+1
            assert path_sum(av+[e]+bu)==path_sum(au+bu)==0
            assert weights[e]==(path_sum(au)-path_sum(av))%prime
            cob+=1
        # Any single-edge corruption has a short loop witness, even if the
        # corrupted edge belongs to one or more root paths as well.
        for e in edges[::max(1,len(edges)//12)]:
            weights[e]=(weights[e]+1)%prime
            evidence=[]
            for f in edges:
                av=bit_path(root,f[:-1]); au=bit_path(root,f[1:]); bu=bit_path(f[1:],root)
                evidence.extend([path_sum(av+[f]+bu),path_sum(au+bu)])
            assert any(evidence)
            witnesses+=1
            weights[e]=(weights[e]-1)%prime
    return {'exact_graph_coboundary_edges':cob,'short_loop_corruption_witnesses':witnesses}


def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def power(A,r):
    z=((1,0),(0,1))
    for _ in range(r): z=mul(z,A)
    return z


def mv(A,x): return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))


def homoclinic():
    S=((3,4),(2,3)); checked=0
    for k in range(1,5):
        A=power(S,k)
        for r in range(2,12):
            Ar=power(A,r); M=((1-Ar[0][0],-Ar[0][1]),(-Ar[1][0],1-Ar[1][1]))
            det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
            assert det
            for b in product(range(-2,3),repeat=2):
                x=(Q(M[1][1]*b[0]-M[0][1]*b[1],det),Q(-M[1][0]*b[0]+M[0][0]*b[1],det))
                assert mv(M,x)==b
                assert tuple(a-z for a,z in zip(mv(Ar,x),x))==tuple(-t for t in b)
                # Exact finite orbit lifts obey the periodic torus action.
                z=x
                for _ in range(r):z=mv(A,z)
                assert all((u-v).denominator==1 for u,v in zip(z,x))
                checked+=1
    return {'exact_homoclinic_periodization_rational_roots':checked}

if __name__=='__main__':
    print(json.dumps(insertion()|graph()|homoclinic(),sort_keys=True))
