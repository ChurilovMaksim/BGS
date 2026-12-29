#!/usr/bin/env python3
"""Finite constituent checks: composite rank, original IE, weighted atom/seam. No native gap assertion."""
from collections import Counter
from itertools import product, permutations, combinations
from math import gcd, prod
from cmath import exp
from random import Random
import json

if not __debug__:
    raise RuntimeError("Scientific verification requires Python without -O")

def check(ok, label):
    if not ok:
        raise AssertionError(label)

def rowval(rs,ks,x):
    return tuple(sum(a*b for a,b in zip(row,x)) % k for row,k in zip(rs,ks))

def exact_ranks(N,rs,ks):
    r=len(rs[0]); counting=Counter(); labels=Counter()
    for x in product(range(N), repeat=r):
        c=rowval(rs,ks,x)
        counting[c]+=prod(N-(b==0) for b in x); labels[c]+=1
    check(sum(counting.values())==(N*N-1)**r,'total traceless rank')
    check(len(set(labels.values()))==1,'actual joint fiber sizes')
    predicted=Counter(); single=Counter()
    for fm in range(1<<r):
        j=[i for i in range(r) if fm & (1<<i)==0]; sj=len(j); sign=(-1)**fm.bit_count()
        im=set()
        for xs in product(range(N),repeat=sj):
            v=[0]*r
            for i,b in zip(j,xs): v[i]=b
            im.add(rowval(rs,ks,v))
        q,rem=divmod(N**(2*sj),len(im)); check(not rem,'mixed image divisibility')
        for c in im: predicted[c]+=sign*q
        if len(ks)==1:
            g=gcd(ks[0],*(rs[0][i] for i in j)); k=ks[0]
            for c in range(k):
                if c%g==0: single[(c,)]+=sign*(g*N**(2*sj)//k)
    for c in product(*(range(k) for k in ks)):
        check(counting[c]==predicted[c],('mixed image rank',N,rs,ks,c))
        if len(ks)==1: check(counting[c]==single[c],('single gcd rank',N,rs,ks,c))
    return len(counting)

def row_atoms(rs):
    signatures=list(zip(*rs)); return tuple(tuple(i for i,s2 in enumerate(signatures) if s2==s) for s in dict.fromkeys(signatures))

def event_rows(r):
    eye=[tuple(int(i==j) for i in range(r)) for j in range(r)]
    ev=[('zero',(i,),eye[i]) for i in range(r)]
    for i,j in combinations(range(r),2):
        ev.append(('same',(i,j),tuple(x-y for x,y in zip(eye[i],eye[j]))))
        ev.append(('opp',(i,j),tuple(x+y for x,y in zip(eye[i],eye[j]))))
    return ev

def rank_atoms(at):
    d=[1,0]
    for i in range(2,1+max(map(len,at))): d.append((i-1)*(d[-1]+d[-2]))
    return prod(d[len(a)] for a in at)

def test_atoms(r,rs,rng):
    ev=event_rows(r); base=row_atoms(rs); pp=list(permutations(range(r)))
    ds=[p for p in pp if all(i!=p[i] for i in range(r))]
    def preserves(p, rows): return all(all(row[p[i]]==row[i] for i in range(r)) for row in rows)
    check(sum(preserves(p,rs) for p in ds)==rank_atoms(base),'derangement atom rank')
    choices=range(1<<len(ev)) if r<=3 else [rng.randrange(1<<len(ev)) for _ in range(190)]+[0]+[1<<e for e in range(len(ev))]
    count=0
    for mask in choices:
        picked=[e for j,e in enumerate(ev) if mask&(1<<j)]; more=[e[2] for e in picked]; aug=rs+more; ar=row_atoms(aug)
        edges=[e[1] for e in picked if e[0]=='opp']; disjoint=len({i for edge in edges for i in edge})==2*len(edges)
        bad=any(e[0]!='opp' for e in picked) or not disjoint or any(not any(i in a and j in a for a in base) for i,j in edges)
        if bad: check(any(len(a)==1 for a in ar),'refined singleton')
        if r<=4 or mask==0:
            check(rank_atoms(ar)==sum(preserves(p,aug) for p in ds),'augmented derangement count')
        count+=1
    for p in ds:
        allowed=tuple(j for j,e in enumerate(ev) if preserves(p,[e[2]]))
        check(all(ev[j][0]=='opp' and p[ev[j][1][0]]==ev[j][1][1] for j in allowed),'individual IE-permutation predicate')
        coeff=sum((-1)**m.bit_count() for m in range(1<<len(allowed))) if preserves(p,rs) else 0
        wanted=int(preserves(p,rs) and all(p[p[i]]!=i for i in range(r)))
        check(coeff==wanted,'matching signed IE eliminates exactly all two-cycles')
    return count

def test_whole_records(N,K,d,r):
    alphabet=list(product(range(N),repeat=d)); ev=event_rows(r); n=coarse_diff=0; raw_mass=ie_mass=0
    for records in product(alphabet,repeat=r):
        def exact_event(e): return all(sum(a*records[i][t] for i,a in enumerate(e[2]))%N==0 for t in range(d))
        actual=[e for e in ev if exact_event(e)]; wanted=not any(all(x==0 for x in w) for w in records) and all(not all((u[t]-s*v[t])%N==0 for t in range(d)) for u,v in combinations(records,2) for s in (-1,1))
        coeff=sum((-1)**m.bit_count() for m in range(1<<len(actual)))
        check(coeff==int(wanted),'full-record sign IE')
        cwanted=not any(all(sum(a*records[i][t] for i,a in enumerate(e[2]))%K==0 for t in range(d)) for e in ev)
        coarse_diff+=cwanted!=wanted
        weight=(1+sum(sum(w) for w in records))*(-1)**sum((i+1)*sum(w) for i,w in enumerate(records))
        raw_mass+=int(wanted)*weight; ie_mass+=coeff*weight; n+=1
    check(raw_mass==ie_mass,'signed weighted IE'); return n,coarse_diff

def inv(p): return tuple(p.index(i) for i in range(len(p)))
def act(p,x): return tuple(x[j] for j in inv(p))
def comp(p,q): return tuple(p[q[i]] for i in range(len(p)))

def test_seam(N,r):
    # Full matrix-unit permutation overlap; generic unequal seams and unit-modulus eigenvalues.
    phase=tuple(exp(1j*(0.173*j*j+0.00117*j**3)) for j in range(N)); seams=[0,3,7,2,9][:r]
    sigma=tuple((i+1)%r for i in range(r)); si=inv(sigma); maxerr=0.; maxoff=0.; count=0
    indices=list(product(range(N),repeat=r))
    for p in permutations(range(r)):
        ip=inv(p); diag=0j
        for x in indices:
            a=act(si,x); b=act(p,a); y=act(ip,act(sigma,b))
            if y==x: diag+=prod((phase[v]/phase[u])**s for u,v,s in zip(a,b,seams))
        val=diag/(N**r)
        if comp(p,sigma)==comp(sigma,p):
            want=prod(sum(z**(seams[p[i]]-seams[i]) for z in phase)/N for i in range(r))
            maxerr=max(maxerr,abs(val-want)); check(abs(val-want)<2e-12,'chronological rotation seam')
        else:
            maxoff=max(maxoff,abs(val)); check(abs(val)<=1/N+2e-12,'noncommuting seam suppressed')
        count+=1
    return count,maxerr,maxoff

def main():
    rng=Random(708581); tests=0; images=0
    fixed=[(9,[(3,0,-6)],[3]),(15,[(5,-10,0),(0,3,3),(5,-10,0)],[5,15,3]),(9,[(3,-6),(3,-6),(0,3)],[3,9,3]),(9,[(3,0),(3,0)],[3,9]),(135,[(9,)],[15]),(9,[(0,0)],[3])]
    for N in (3,5,9,15):
        ds=[k for k in range(1,N+1) if N%k==0]
        for _ in range(7):
            r=rng.randint(1,3); s=rng.randint(1,3)
            rs=[tuple(rng.randint(-6,6) for _ in range(r)) for j in range(s)]; ks=[rng.choice(ds) for j in range(s)]
            fixed.append((N,rs,ks))
    for N,rs,ks in fixed: images+=exact_ranks(N,rs,ks); tests+=1
    fiber_cases=0
    for N in (9,15,21,27,45,81,135):
        for k in range(1,N+1):
            if N%k: continue
            for a in (2,3,6,9,15,-18,27,41,0):
                gn=gcd(N,a); gk=gcd(k,a); xs={a*b%N for b in range(N)}; hist=Counter(s%k for s in xs)
                cert=N//k*gk; check(cert%gn==0 and set(hist.values())=={cert//gn} and set(hist)==set(range(0,k,gk)),'nonunit lifting')
                fiber_cases+=1
    check({(9*b)%135 for b in range(135)}==set(range(0,135,9)) and 9*3//9==3,'specific nonunit lift differs from h')
    atomtests=0
    for r,rs in ((2,[(2,2)]),(3,[(2,2,2)]),(3,[(-2,3,-2),(0,5,0)]),(4,[(1,2,1,2)]),(5,[(0,2,0,2,3),(3,0,3,0,1)])):
        atomtests+=test_atoms(r,rs,rng)
    n,diff=test_whole_records(9,3,2,2); n2,diff2=test_whole_records(5,5,1,3)
    check(diff>0 and diff2==0,'coarse IE is not full IE')
    ss=[test_seam(5,3),test_seam(5,4)]
    print(json.dumps({'scope':'finite weighted-rank, full-record sign IE, atom and exact chronological-seam constituents; no asymptotic gap or unmarked trace', 'mixed_rank_systems':tests,'joint_images_counted':images,'nonunit_fiber_cases':fiber_cases,'augmented_atom_systems':atomtests,'full_arrays_checked':n+n2,'coarse_IE_disagreements':diff,'seam_permutations':sum(z[0] for z in ss),'max_rotation_error':round(max(z[1] for z in ss),14),'max_noncommuting_seam':round(max(z[2] for z in ss),12),'status':'PASS'},sort_keys=True))

if __name__=='__main__': main()
