"""Exact guard for raw_boolean_block_permutations (B1–B8).

The rational 4-letter unitary below is a finite comparison. This checks
Boolean deduplication, the full signed cumulant expansion, its uniform
pairing term and arc compression. It is not a numerical onset estimate.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, prod



D=range(4)
def neg(a):
    return a^2
Q=[[ (4,-2,1,2)[(a-b)%4] for b in D] for a in D]  # denominator 5
for a,b in product(D,repeat=2):
    assert Q[neg(a)][neg(b)]==Q[a][b]
    assert sum(Q[c][a]*Q[c][b] for c in D)==25*int(a==b)


def matchings(k):
    p=[None]*k
    def step():
        if None not in p:
            yield tuple(p)
            return
        i=p.index(None)
        for j in range(i+1,k):
            if p[j] is not None:continue
            p[i],p[j]=j,i
            yield from step()
            p[i]=p[j]=None
    yield from step()


def component_count(pi):
    k=len(pi)
    seen=set()
    count=0
    for i in range(k):
        if i in seen:continue
        count+=1
        stack=[i]
        while stack:
            j=stack.pop()
            if j in seen:continue
            seen.add(j)
            stack.extend((pi[j],(pi[j-1]+1)%k))
    return count


def compress(pi):
    k=len(pi)
    cuts=[i for i in range(k) if (pi[i-1]+1)%k!=pi[i]]
    if not cuts:
        assert all(pi[i]==(i+k//2)%k for i in range(k))
        return (),()
    q=tuple(cuts.index(pi[i]) for i in cuts)
    length=tuple((cuts[i]-cuts[i-1])%k for i in range(len(cuts)))
    length=length[1:]+length[:1]
    assert all(length[i]==length[j] and q[j]==i and i!=j
               for i,j in enumerate(q))
    return q,length


def counts():
    total=0
    reduced=Counter()
    for h in range(1,8):
        reduced[h]=sum(1 for p in matchings(2*h)
                         if len(compress(p)[0])==2*h)
    for H in range(1,8):
        count=Counter()
        powers=Counter()
        for p in matchings(2*H):
            total+=1
            q,length=compress(p)
            h=len(q)//2
            c=component_count(p)
            c0=component_count(q)
            count[h]+=1
            powers[H-c]+=1
            assert c==H-h+c0 and c0<=h//2
            assert h==0 or sum(length)==2*H
        coeff=[1]
        for j in range(1,H):
            coeff=[a+2*j*b for a,b in zip(coeff+[0],[0]+coeff)]
        assert [powers[i] for i in range(H)]==coeff
        assert count[0]==powers[0]==1
        assert count[2]==powers[1]==H*(H-1)
        for h in range(1,H+1):
            assert h*count[h]==H*reduced[h]*comb(H-1,h-1)
            assert count[h]<=(2*H)**h
    print("all pairings through 14 blocks / defect coefficients at 14",
          total,sorted(powers.items()))


# The cumulant on a balanced sign class of size 2q, computed by splitting
# off the part containing a distinguished positive position.
kappa=[0]
for q in range(1,11):
    kappa.append(1-sum(comb(q-1,i-1)*comb(q,i)*kappa[i] for i in range(1,q)))
    assert abs(kappa[q])<=(2*q)**(4*q)
assert kappa[1:5]==[1,-1,4,-33]


def partitions(lengths,sites):
    if not sites:
        yield ()
        return
    first=sites[0]
    eligible=[x for x in sites[1:] if lengths[x]==lengths[first]]
    for q in range(1,(len(eligible)+1)//2+1):
        for subset in combinations(eligible,2*q-1):
            rem=tuple(x for x in sites[1:] if x not in subset)
            for plus in combinations(subset,q-1):
                minus=tuple(x for x in subset if x not in plus)
                head=((first,)+plus,minus)
                for tail in partitions(lengths,rem):
                    yield (head,)+tail


def complete_partition(parts):
    p={}
    for aa,bb in parts:
        for i,j in zip(aa,bb):
            p[i]=j
            p[j]=i
    return tuple(p[i] for i in range(len(p)))


def words(parts,lengths):
    width=sum(lengths[aa[0]] for aa,_ in parts)
    for dig in product(D,repeat=width):
        z=[None]*len(lengths)
        start=0
        for aa,bb in parts:
            end=start+lengths[aa[0]]
            a=dig[start:end]
            b=tuple(map(neg,a))
            for i,j in zip(aa,bb):
                z[i]=a
                z[j]=b
            start=end
        yield tuple(z)


def weight(word):
    u=sum(word,())
    return prod(Q[u[i]][u[i-1]] for i in range(len(u)))


def check(lengths):
    R=len(lengths)
    H=R//2
    assigned=Counter()
    distinct=set()
    terms=raw=naive=signed=lead=rank=0
    for parts in partitions(lengths,tuple(range(R))):
        terms+=1
        pi=complete_partition(parts)
        coeff=prod(kappa[len(aa)] for aa,_ in parts)
        only_pairs=len(parts)==H
        local=0
        for word in words(parts,lengths):
            z=weight(word)
            local+=z
            assigned[word]+=coeff
            if only_pairs:
                distinct.add(word)
                raw+=1
                naive+=z
        signed+=coeff*local
        # Independent contraction over just endpoints, clearing all 5's.
        matrices=[]
        for aa,_ in parts:
            q=len(aa)
            K=[[int(a==b) for b in D] for a in D]
            for _ in range(lengths[aa[0]]-1):
                K=[[sum(Q[a][c]**(2*q)*K[c][b] for c in D)
                    for b in D] for a in D]
            matrices.append(K)
        comp=seam=0
        for ep in words(parts,(2,)*R):
            wall=prod(Q[ep[i][0]][ep[i-1][1]] for i in range(R))
            seam+=wall
            comp+=wall*prod(M[ep[aa[0]][1]][ep[aa[0]][0]]
                              for M,(aa,_) in zip(matrices,parts))
        assert comp==local
        if only_pairs:
            lead+=seam
            rank+=4**component_count(pi)
            assert seam==5**R*4**component_count(pi)
    assert lead==5**R*rank
    assert set(assigned)==distinct and all(z==1 for z in assigned.values())
    assert signed==sum(weight(w) for w in distinct)
    if lengths==(2,)*6:
        assert raw>len(distinct) and signed!=naive
    print("lengths / terms / raw incidences / Boolean words / signed numerator",
          lengths,terms,raw,len(distinct),signed)
    return raw,len(distinct),terms


def conditional_cycle():
    total=0
    for H in range(1,5):
        k=2*H
        whole=Counter()
        single=Counter()
        for s in permutations(range(k)):
            image=[None]*k
            for i in range(k):
                image[s[i]]=s[i^1]
            key=tuple(image)
            whole[key]+=1
            x=0
            for length in range(1,k+1):
                x=s[x]
                if x==0:break
            if length==k:single[key]+=1
            total+=1
        assert set(whole)==set(matchings(k))
        assert all(whole[key]==k*single[key] for key in whole)
    print("conditional full-cycle permutations through 8",total)


counts()
conditional_cycle()
results=[check(lengths) for lengths in
         ((2,)*4,(2,3,2,3),(2,2,3,3),(2,3,2,4),(3,)*4,(2,)*6)]
print("total incidences / words / terms",tuple(map(sum,zip(*results))))


def colored_clocks():
    # Four equal-length (two-site) blocks in every succession permutation.
    # Here seam summation is exact at finite size; the leading comparison
    # is checked independently by Wick and independent-entry moments.
    R=4
    lengths=(2,)*R
    checked=avail=incidences=0
    for sigma in permutations(range(R)):
        def shifted_components(pi):
            rho=[None]*R
            for i in range(R):
                rho[sigma[i]]=sigma[pi[i]]
            return sum(1 for vals in product(D,repeat=R)
                       if all(vals[i]==vals[pi[i]]==vals[rho[i]]
                              for i in range(R)))
        for color in product((0,1),repeat=R):
            checked+=1
            coeffs=Counter()
            selected=set()
            rank=exact=wick=0
            for parts in partitions(color,tuple(range(R))):
                pi=complete_partition(parts)
                paired=len(parts)==2
                factor=prod(kappa[len(aa)] for aa,_ in parts)
                for w in words(parts,lengths):
                    incidences+=1
                    coeffs[w]+=factor
                    wall=prod(Q[w[sigma[i]][0]][w[i][1]] for i in range(R))
                    exact+=factor*wall*prod(Q[y][x] for x,y in w)
                    if paired:
                        selected.add(w)
                        rank+=wall
                if paired:
                    wick+=shifted_components(pi)
            assert set(coeffs)==selected and all(a==1 for a in coeffs.values())
            assert exact==sum(prod(Q[w[sigma[i]][0]][w[i][1]]*
                                    Q[w[i][1]][w[i][0]] for i in range(R))
                              for w in selected)
            direct=0
            for indices in product(D,repeat=R):
                order=Counter((color[i],indices[i],indices[sigma[i]])
                              for i in range(R))
                if all(d%2==0 for d in order.values()):
                    direct+=prod(prod(range(1,d,2)) for d in order.values())
            assert rank==5**R*wick and wick==direct
            avail+=int(bool(selected))
    print("colored clock layouts / feasible / signed incidences",
          checked,avail,incidences)


colored_clocks()
