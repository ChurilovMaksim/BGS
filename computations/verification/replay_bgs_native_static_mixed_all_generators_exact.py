"""Finite exact static two-lag combinatorics (not an analytic estimate)."""
from itertools import combinations
from math import comb, gcd

def require(test, text):
    if not test:
        raise RuntimeError(text)

def audit(q):
    per_runs = {}
    seen = 0
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    for ones in combinations(range(q), q//2):
        w = [int(j in ones) for j in range(q)]
        r = sum(w[j] == 0 and w[(j+1)%q] == 1 for j in range(q))
        per_runs[r] = per_runs.get(r, 0) + 1
        H = [sum(w[j] != w[(j+b)%q] for j in range(q)) for b in range(q)]
        for t in range(1, q//(2*r)+1):
            require(H[t] >= t, "short shift")
        for L in range(q+1):
            require(sum(c <= L for c in H) <= 10*r*(L+1), "good-shift level set")
        for a in units:
            inverse = pow(a,-1,q)
            om = [w[(inverse*j)%q] for j in range(q)]
            f = [(j + a*om[j])%q for j in range(q)]
            n = [f.count(j) for j in range(q)]
            z = {j for j in range(q) if n[j] == 0}
            require(len(z) == n.count(2) == r, "skip/repeat balance")
            require(all((j+a)%q not in z and (j-a)%q not in z for j in z),"skips interact")
            b = sum((j-1)%q not in z for j in z)
            c = sum(om[j] != om[(j+1)%q] for j in range(q))
            require(c==H[inverse],"physical shift")
            raw = [(f[j], f[(j+1)%q]) for j in range(q) if (f[j]+1)%q==f[(j+1)%q]]
            P = len(set(raw)); R = len(raw)-P
            require(P == q-c-R and R<=r,"paired seam accounting")
            U=2*q-r-b-2*P
            for h in range(4,8):
                require(2*(q-r-P)-U-(h-1)*r-b == -h*r,"rank exponent")
            seen+=1
    for r, count in sorted(per_runs.items()):
        require(r*count==q*comb(q//2-1,r-1)**2,"run entropy")
    return seen

if __name__=="__main__":
    for q in range(2,13,2):
        print(f"q={q}: {audit(q)} exact word/generator cases")
