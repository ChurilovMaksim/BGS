if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, factorial, comb
# independently exact defect telescope with arbitrary rational chart data
ncase=0
for k in range(2,7):
    U=lambda u,s:F((u+1)**2*(s+3),7)
    S=lambda u,s:F((s+1)**3-u*(u+4),11)
    T=lambda u,s:U(u,s)+S(u,s)
    for p in permutations(range(k)):
        a=sum(U(p[i],i)-U(i,i)+S(p[i],i)-S(p[i],p[i]) for i in range(k))
        b=sum(T(p[i],i)-T(i,i) for i in range(k))
        assert a==b
        ncase+=1
print('exact arbitrary-potential defect telescopes',ncase)
# Direct group kernel/image and Bezout at small integral torus grids.
A=((3,4),(2,3))
def act(v,N):return tuple(sum(a*b for a,b in zip(row,v))%N for row in A)
count=0
for N in range(2,21):
    vs=list(product(range(N),repeat=2)); fixed={}
    for m in range(1,13):
        fix=set()
        for v in vs:
            w=v
            for _ in range(m):w=act(w,N)
            if w==v:fix.add(v)
        fixed[m]=fix
        for h in range(1,m):
            image=set()
            for v in fix:
                w=v
                for _ in range(h): w=act(w,N)
                image.add(tuple((x-y)%N for x,y in zip(w,v)))
            assert len(image)*len(fixed[gcd(m,h)])==len(fix)
            count+=1
print('finite torus image/kernel checks',count)
# precision/covariance margins; compare different actual metric and intrinsic metrics
seam=F(98,100)**2
inter=F(102,100)**2/F(98,100)*F(402,100)/5
aniso=F(102,98)**2*F(402,100)/5
assert seam>F(96,100) and inter<F(855,1000)
assert F(98,102)*F(98,100)>F(94,100)
assert aniso<F(872,1000)
# Exact critical entropy based on all compositions times lower cycles and 25 colors.
assert 25*F(17,2500)*F(7,4)==F(119,400)
assert F(17,50)>1/(F(314,100)*F(49,50))
# strict power budget independently over many smaller cases
n=0
for l in range(2,81):
    for h in range(2*l+1):
        if h>=l:
            assert F(36,100)*(2*l-h)+F(70,100)*h>=F(1001,1000)*l
            n+=1
        else:
            for j in range(l-h+1):
                if 10*(h+j)>=l:
                    exp=l+F(6,100)*h+F(2,100)*j
                else:
                    good=l-2*(h+j); sel=(good+2)//3
                    assert sel>=F(l,4)
                    exp=l-F(3,10)*h+F(2,100)*j+F(7,10)*sel
                assert exp>=F(1001,1000)*l
                n+=1
print('strict cycle exponent cases',n,'seam/interior/entropy margins exact PASS')
# same-duration comparison combinatorial removal: 2 loops disjoint; two source arcs
n=0
for m in range(45,201,2):
    for r in range(1,m//15+1,2):
        d=(m-r)//2
        for rp in range(1,m//15+1,2):
            if r==rp:continue
            dp=(m-rp)//2
            bad=set(range(2*d,m)); bad|={(x-dp)%m for x in bad}
            assert len(bad)==2*r
            for start in (0,1,d-1,d,2*d,m-1):
                word=[(start+j)%m not in bad for j in range(dp)]
                runs=[];t=0
                for good in word+[False]:
                    if good:t+=1
                    elif t:runs.append(t);t=0
                assert max(runs)>=F(dp-2*r,2)
                n+=1
print('cross-duration two-loop track controls',n)
