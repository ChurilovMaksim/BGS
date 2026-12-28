"""Independent exact rational circular-collision and derivative checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    import random
    import math
    rng=random.Random(2071)
    blocks=flows=masses=renyi=deriv=indsets=0

    def amps(vs):
        # Rational stereographic coordinates and exact rational chord lengths.
        xx=[(v-1/v)/2 for v in vs]
        tt=[(v+1/v)/2 for v in vs]
        return [1/math.prod(2*abs(xx[i]-xx[j])/(tt[i]*tt[j])
                            for j in range(len(vs)) if j!=i) for i in range(len(vs))]

    def audit(vs):
        nonlocal blocks,flows,masses,renyi,indsets
        aa=amps(vs)
        n=len(aa)
        assert all(v>0 for v in aa)
        for i in range(n):
            partial=F(0)
            for k in range(n):
                partial+=(-1)**k*aa[(i+k)%n]
                if k%2==0:
                    assert partial>0
                    blocks+=1
                if (n%2==0 and k==n-1):
                    assert partial==0
        if n%2:
            bb=[sum((-1)**k*aa[(i+1+k)%n] for k in range(n))/2 for i in range(n)]
        else:
            d=F(0)
            lower=[F(0)]; upper=[]
            dd=[]
            for i in range(n):
                d=aa[i]-d
                dd.append(d)
                if i%2==0: upper.append(d)
                else: lower.append(-d)
            assert dd[-1]==0
            assert max(lower)<min(upper)
            h=(max(lower)+min(upper))/2
            bb=[d+(-1)**(i+1)*h for i,d in enumerate(dd)]
        assert all(b>0 for b in bb)
        assert all(aa[i]==bb[i-1]+bb[i] for i in range(n))
        flows+=n
        ss=sum(a*a for a in aa); pp=[a*a/ss for a in aa]
        assert max(pp)<F(2,3) and sum(p*p for p in pp)<F(1,2)
        for i in range(n):
            assert pp[i-1]+pp[(i+1)%n]>pp[i]/2
            assert max(pp[i-1],pp[(i+1)%n])>pp[i]/4
        masses+=n
        # Every independent set of this cycle, exactly using one common denominator.
        common=math.lcm(*(a.denominator for a in aa))
        ai=[int(a*common) for a in aa]
        total=sum(ai); square_total=sum(a*a for a in ai)
        full=(1<<n)-1
        for mask in range(1<<n):
            if mask & (((mask<<1)&full)|(mask>>(n-1))):
                continue
            L=[ai[i] for i in range(n) if (mask>>i)&1]
            assert 2*sum(L)<=total
            assert 3*sum(v*v for v in L)<2*square_total
            indsets+=1
        for q in (2,3,4,5,8):
            assert sum(p**q for p in pp)<F(2,3)**q+2*F(1,6)**q
            renyi+=1
        for q in (1.01,1.3,1.9,2.01,2.1,2.5,17.1):
            cap=2**(1-q) if q<2 else (2/3)**q+2*(1/6)**q
            assert sum(float(p)**q for p in pp)<=cap*(1+1e-12)
            renyi+=1

    for n in range(3,13):
        for rep in range(8):
            if rep%4==0:
                vs=sorted(set(F(rng.randint(1,10000),rng.randint(1,10000)) for j in range(n*2)))[:n]
            elif rep%4==1:
                # Hierarchical tightly clustered points near 1.
                vs=sorted(F(1)+F(j+1,10**(2+j)) for j in range(n))
            elif rep%4==2:
                # Very unequal arc gaps including across the stereographic seam.
                vs=sorted(F(10**(j-n//2)) if j>=n//2 else F(1,10**(n//2-j)) for j in range(n))
            else:
                eps=F(1,10**(2+rep))
                vs=sorted([F(1)-eps,F(1),F(1)+eps]+[F(j+2) for j in range(n-3)])
            assert len(vs)==n and len(set(vs))==n
            audit(vs)

    # Integer/rational polynomial derivative recurrence independently verifies (B).
    for n in range(2,42,2):
        for b in (F(-7,3),F(0),F(1,7),F(5),F(103,21)):
            poly={0:F(1)}
            for r in range(n):
                p={}
                def add(deg,coef): p[deg]=p.get(deg,F(0))+coef
                for j,c in poly.items():
                    if j: add(j-1,j*c)
                    add(j+1,(j+n-1-2*r)*c)
                    add(j,b*c)
                poly={j:c for j,c in p.items() if c}
            expected=math.prod(b*b+(2*r-1)**2 for r in range(1,n//2+1))
            assert poly=={0:expected}
            deriv+=1

    # Sharp collision examples: exact arithmetic at fixed N and decreasing eps.
    for n in (3,4,9,16):
        e=F(1,10**40)
        for mode in ('pair','triple'):
            vs=([F(1),F(1)+e]+[F(j+2) for j in range(n-2)] if mode=='pair'
                else [F(1)-e,F(1),F(1)+e]+[F(j+2) for j in range(n-3)])
            yy=amps(vs); ss=sum(y*y for y in yy); pp=sorted([y*y/ss for y in yy],reverse=True)
            reference=([F(1,2),F(1,2)]+[F(0)]*(n-2) if mode=='pair'
                      else [F(2,3),F(1,6),F(1,6)]+[F(0)]*(n-3))
            assert max(abs(p-q) for p,q in zip(pp,reference))<F(1,10**7)
    print(f'PASS rational blocks={blocks}; edge equations={flows}; neighbor mass={masses}; exact/inexact Renyi={renyi}; derivative recurrences={deriv}; collision sharp fixtures=8; independent sets={indsets}')


if __name__ == "__main__":
    main()
