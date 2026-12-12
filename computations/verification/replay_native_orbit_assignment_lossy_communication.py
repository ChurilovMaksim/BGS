"""Exact finite combinatorics for deletion-robust communication (Part VI).
Enumerate full permutations modulo target rotation and all nonempty survivor sets.
This is not a test of the Gibbs law, the analytic asymptotics, or signed sums.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations
from collections import Counter
from hashlib import sha256

def cycle(seq):
    return dict(zip(seq,seq[1:]+seq[:1]))

def path_code(P):
    seen=set()
    code=[]
    cycles=0
    for v in sorted(P):
        if v in seen:
            continue
        cycles+=1
        a=v
        while P[a]!=v:
            assert a not in seen
            seen.add(a)
            code.append((a,P[a]))
            a=P[a]
        assert a not in seen
        seen.add(a)
    assert len(code)==len(P)-cycles
    return code

def recover(S,arrows):
    A=dict(arrows)
    assert len(A)==len(arrows)
    incoming=set(A.values())
    assert len(incoming)==len(A)
    out=A.copy()
    for v in S:
        if v in incoming:
            continue
        u=v
        while u in A: u=A[u]
        out[u]=v
    return out

def replay(up_to=7):
    stats=Counter()
    digest=sha256()
    for m in range(1,up_to+1):
        labels=tuple(range(m))
        K=max(1,m.bit_length()-1)
        # One deliberately chosen atypical source label; shifts wrap.
        bad={m-1}
        exceptional_i={i for i in labels if any((i+k)%m in bad for k in range(1,K+1))}
        assert len(exceptional_i)<=K*len(bad)
        for tail in permutations(labels[1:]):
            sig=(0,)+tail
            pos={v:t for t,v in enumerate(sig)}
            B=cycle(sig)
            Pfull={(i+1)%m:B[i] for i in labels}
            E=len(path_code(Pfull))
            n=sum(i!=p for i,p in Pfull.items())
            for mask in range(1,1<<m):
                S=tuple(i for i in labels if mask>>i&1)
                T=tuple(a for a in labels if mask>>sig[a]&1)
                j=m-len(S)
                A=cycle(S)
                C=cycle(T)
                Bsub=cycle(tuple(sig[a] for a in T))
                P={A[i]:Bsub[i] for i in S}
                assert P=={A[i]:sig[C[pos[i]]] for i in S}
                gaps={i:(C[pos[i]]-pos[i]-1)%m+1 for i in S}
                assert sum(k-1 for k in gaps.values())==j
                for k0 in range(1,m+1):
                    assert sum(k>k0 for k in gaps.values())<=j//k0
                exc={A[i] for i,k in gaps.items() if k>K or i in exceptional_i}
                assert len(exc)<=K*len(bad)+j//K
                for i,k in gaps.items():
                    assert P[A[i]]==sig[(pos[i]+k)%m]
                    if A[i] not in exc:
                        assert k<=K and (i+k)%m not in bad
                code=path_code(P)
                normal=frozenset((i,y) for i,y in code if i not in exc)
                special=frozenset((i,y) for i,y in code if i in exc)
                assert len(special)<=len(exc)
                decoded=recover(S,normal|special)
                assert decoded==P
                # One target start image recovers the restricted bijection exactly.
                v=sig[T[0]]
                for a in T:
                    assert v==sig[a]
                    v=decoded[A[v]]
                assert v==sig[T[0]]
                e=len(code)
                nn=sum(i!=p for i,p in P.items())
                assert e<=nn<=n and nn<=2*e and 0<=E-e<=2*j and (E-e)%2==0
                if j==1:
                    assert E-e in (0,2)
                    stats['single_E_loss_'+str(E-e)]+=1
                stats['compressed_cases']+=1
                stats['extensions_including_rotations']+=m
                stats['long_gaps']+=sum(k>K for k in gaps.values())
                stats['distinct_ordinary_compressed_successors']+=sum((i+k)%m!=A[i] for i,k in gaps.items())
                stats['special_retained_arrows']+=len(special)
                digest.update(bytes((m,mask,E,e,n,nn,len(special))))
    print(sorted(stats.items()))
    print('case SHA256:',digest.hexdigest())

if __name__=='__main__':
    replay()
