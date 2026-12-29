"""Independent finite exact offset/Mobius and cyclotomic center sums.
No claim of a physical fixed-map V evaluation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import random,itertools,collections,json
from sympy import symbols, cyclotomic_poly, Poly, rem, mobius, divisors
x=symbols('x');rng=random.Random(3012)
counts=collections.Counter()
def rot(a,b):return tuple(a[(i+b)%len(a)] for i in range(len(a)))
for q in range(1,33):
    for _ in range(20):
        d=rng.choice(divisors(q));pat=tuple(rng.randrange(4) for _ in range(d));F=pat*(q//d)
        G=rot(F,rng.randrange(q)) if rng.randrange(3) else tuple(rng.randrange(4) for _ in range(q))
        L={b for b in range(q) if F==rot(G,b)}
        H={b for b in range(q) if F==rot(F,b)}
        if L:
            b=min(L);assert L=={(b+h)%q for h in H}
        for h in divisors(q):
            a=sum(int(mobius(j//h))*int(all(rot(F,k*q//j)==F for k in range(j))) for j in divisors(q) if j%h==0)
            assert a==int(len(H)==h)
            counts["exact_stabilizer_mobius"]+=1
        counts["record_coset"]+=1
# Exact cyclotomic coefficients from *direct rooted paths*, centered by sum
# of labels and phase exponent. Then pair convolution, not Fourier inversion
# of known traces, to calculate the center law.
for n,ms in [(3,(1,2,3,4,5)),(5,(1,2,3)),(9,(1,2))]:
    d=n*n;G=list(itertools.product(range(n),repeat=2));idx={a:i for i,a in enumerate(G)}
    def om(a,b):return (a[0]*b[1]-a[1]*b[0])%n
    phi=Poly(cyclotomic_poly(n,x),x)
    def modpoly(co):return rem(Poly(sum(int(v)*x**j for j,v in enumerate(co)),x),phi)
    for m in ms:
        z=[[0]*n for _ in G]
        for word in itertools.product(G,repeat=m):
            center=(sum(a[0] for a in word)%n,sum(a[1] for a in word)%n)
            ph=sum(om(word[(j+1)%m],word[j]) for j in range(m))%n
            z[idx[center]][ph]+=1
            counts["direct_root_words"]+=1
        r=m//2 if m%2==0 else m
        ker=[v for v in G if all((r*a)%n==0 for a in v)]
        for Q in G:
            out=[0]*n
            for b in G:
                a=((b[0]+Q[0])%n,(b[1]+Q[1])%n)
                for i,ai in enumerate(z[idx[a]]):
                    if ai:
                        for j,bj in enumerate(z[idx[b]]):
                            out[(i-j)%n]+=ai*bj
            exp=(d if m%2==0 else 1)*len(ker)*int(all(om(v,Q)==0 for v in ker))*n**(2*m)
            assert modpoly(out)==Poly(exp,x),(n,m,Q,modpoly(out),exp)
            counts["exact_signed_center"]+=1
        # physical trace at each row character from same direct word table.
        for v in G:
            out=[0]*n
            for a in G:
                for i,u in enumerate(z[idx[a]]):
                    out[(i+om(v,a))%n]+=u
            exp=(d*int(all((r*b)%n==0 for b in v)) if m%2==0 else n*int(all((m*b)%n==0 for b in v)))*n**m
            assert modpoly(out)==Poly(exp,x),(n,m,v)
            counts["exact_twisted_trace"]+=1
print(json.dumps({"checks":dict(counts),"scope":"finite exact controls only"},sort_keys=True))
