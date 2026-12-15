"""Finite exact replay of slab escape constants and cyclic-run algebra."""
from fractions import Fraction as Q
from itertools import combinations, product
from replay_native_pinned_return_channels import require, eye, mul, tr, rotation

def pivots():
    p=Q(149,100)
    for k in range(1,501):
        require(p >= Q(144,100),('pivot margin',k))
        p=Q(149,100)-1/(16*p)
    require(Q(1001,1000)/Q(6,5) < Q(84,100),'amplitude margin')
    return 500

def check_images():
    num=0
    for a0 in range(-27,28):
      for drift in (-11,-3,1,7,13):
        for R in range(2,7):
          aa=[Q(a0+drift*j,13) for j in range(R-1)]
          sets=[tuple(v for v in range(a.numerator//a.denominator-2,
                                      a.numerator//a.denominator+3)
                      if abs(v-a)<=Q(4,5)) for a in aa]
          require(max(map(len,sets))<=2,'valid branch count')
          for ds in product(*sets):
            for start in range(4):
              ell=start
              for d in ds:
                new=(3*(ell-d))%4
                k=(ell-3*new-d)//4
                require(ell-3*new-4*k==d,'unique image')
                require(sum((ell-3*b-d)%4==0 for b in range(4))==1,'residue uniqueness')
                ell=new
                num+=1
    return num

def direct(n,m,r):
    A=eye(n)
    for i in range(n-1): A=mul(rotation(n,i,i+1),A)
    A=mul(A,rotation(n,0,n-1))
    # Three disjoint slabs, with nontrivial exact matrix amplitudes.
    labels=tuple(min(2,3*x//n) for x in range(n))
    filtered=0
    for xx in product(range(n),repeat=m):
        y=[labels[x] for x in xx]
        if not any(all(y[(j+u)%m]==y[j] for u in range(r)) for j in range(m)):
            continue
        p=1
        for j in range(m):p*=A[xx[(j+1)%m]][xx[j]]
        filtered+=p
    def masked(sets):
        F=eye(n)
        for S in sets:
            B=[row if i in S else [0]*n for i,row in enumerate(A)]
            F=mul(B,F)
        return tr(F)
    U=set(range(n)); slabs=[{x for x in U if labels[x]==a} for a in range(3)]
    evs=[(j,a) for j in range(m) for a in range(3)]
    special=sum(masked([S]*m) for S in slabs)
    count=0
    for t in range(1,m//r+1):
      for E in combinations(evs,t):
        rows=[None]*m
        ok=True
        for j,a in E:
            for u in range(r):
                i=(j+u)%m
                if rows[i] is not None:ok=False;break
                rows[i]=a
            if not ok:break
        if not ok:
            # Distinct markers at overlapping starts cannot be simultaneously true.
            require(not any(all(
                yy[(j-1)%m]!=a and all(yy[(j+i)%m]==a for i in range(r))
                for j,a in E) for yy in product(range(3),repeat=m)),
                ('overlap incompatible',n,m,r,E))
            continue
        sets=[U.copy() if a is None else slabs[a].copy() for a in rows]
        for j,a in E:
            i=(j-1)%m
            if rows[i] is not None and rows[i]!=a:
                require(sets[i].isdisjoint(slabs[a]),'redundant preceding marker')
            sets[i]-=slabs[a]
        if not all(sets):continue
        special+=(-1)**(t+1)*masked(sets)
        count+=1
    require(filtered==special,('run inclusion–exclusion',n,m,r))
    return count

if __name__=='__main__':
    print('exact consecutive Dirichlet pivot margins',pivots())
    print('exact grid-image assignments',check_images())
    cases=[(3,m,r) for m in range(3,7) for r in range(2,m+1)]+[(5,5,2),(5,5,3)]
    print('exact cyclic union cases',len(cases),'compatible marked terms',sum(direct(*c) for c in cases))
