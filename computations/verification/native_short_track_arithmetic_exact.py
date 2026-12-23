"""Exact modular/Boolean replays for native FAR arithmetic mechanisms."""
from itertools import combinations, product
from random import Random
rng = Random(20261223)

def mul(M, x, N):
    return [sum((a * b for a, b in zip(row, x))) % N for row in M]

def rank41(A):
    A = [[a % 41 for a in row] for row in A]
    d = 0
    for j in range(len(A[0])):
        c = next((i for i in range(d, len(A)) if A[i][j]), None)
        if c is None:
            continue
        A[d], A[c] = (A[c], A[d])
        u = pow(A[d][j], -1, 41)
        A[d] = [a * u % 41 for a in A[d]]
        for i in range(d + 1, len(A)):
            u = A[i][j]
            A[i] = [(a - u * b) % 41 for a, b in zip(A[i], A[d])]
        d += 1
    return d

def sqrt2(N):
    s = 17
    mod = 41
    while mod < N:
        s = next((a for a in range(s, 41 * mod, mod) if (a * a - 2) % (41 * mod) == 0))
        mod *= 41
    return s

def pred(k, order, t, diag, N):
    A = [[0] * k for _ in range(k)]
    for i, u in enumerate(order):
        v = order[(i + 1) % k]
        A[v][u] = (t if i == k - 1 else 1) * diag[v] * pow(diag[u], -1, N) % N
    return A

def solve_upper(b, t, N):
    Q = N // 41
    z = sum(b) % N // 41 * pow((t - 1) // 41, -1, Q) % Q
    return [(z + sum(b[i + 1:])) % N for i in range(len(b))]

def phase(order, a, b, t, N):
    na = sum(a) % N
    nb = sum(b) % N
    Q = N // 41
    half = pow(2, -1, N)
    if not na % 41 == nb % 41 == 0:
        raise AssertionError('exact modular check at original line 58')
    x = na // 41 * pow((t - 1) // 41, -1, Q) % Q
    area = sum((a[i] * b[j] - b[i] * a[j] for d, i in enumerate(order) for j in order[d + 1:]))
    return (area * half + nb * (x + na * half)) % N

def generic_replay():
    N = 41 ** 2
    lam = (3 + 2 * sqrt2(N)) % N
    for count in range(60):
        k = 6 + count % 7
        lens = [rng.randrange(1, 111) for _ in range(k)]
        lens[-1] += -sum(lens) % 5
        if sum(lens) % 41 == 0:
            lens[-1] += 5
        m = sum(lens)
        t = pow(lam, m, N)
        if not (t % 41 == 1 and t != 1):
            raise AssertionError('exact modular check at original line 76')
        alpha = tuple(range(k))
        beta = list(alpha)
        rng.shuffle(beta)
        beta = tuple(beta)
        p = [sum(lens[:i]) for i in range(k)]
        q = [sum((lens[j] for j in beta[:beta.index(i)])) for i in range(k)]
        D = [pow(lam, q[i] - p[i], N) for i in range(k)]
        P = pred(k, alpha, t, [1] * k, N)
        PP = pred(k, beta, t, D, N)
        rho = {u: beta[(d + 1) % k] for d, u in enumerate(beta)}
        pi = {i: (rho[i] - 1) % k for i in range(k)}
        unseen = set(alpha)
        c = 0
        while unseen:
            c += 1
            i = min(unseen)
            while i in unseen:
                unseen.remove(i)
                i = pi[i]
        if not rank41([[a - b for a, b in zip(v, w)] for v, w in zip(P, PP)]) == k - c:
            raise AssertionError('exact modular check at original line 96')
        while True:
            fp = [rng.randrange(N) for _ in range(k)]
            B = [(x - y) % N for x, y in zip(mul(PP, fp, N), fp)]
            if sum(B) % 41 == 0:
                break
        f = solve_upper(B, t, N)
        if not [(x - y) % N for x, y in zip(mul(P, f, N), f)] == B:
            raise AssertionError('exact modular check at original line 103')
        while True:
            A = [rng.randrange(N) for _ in range(k)]
            lo = [a * d % N for a, d in zip(A, D)]
            if sum(A) % 41 == sum(lo) % 41 == 0:
                break
        low = [b * pow(d, -1, N) % N for b, d in zip(B, D)]
        observed = phase(alpha, A, B, t, N) - phase(beta, lo, low, t, N)
        expected = sum((a * (x - y) for a, x, y in zip(A, f, fp)))
        if not (observed - expected) % N == 0:
            raise AssertionError('exact modular check at original line 112')
    print('PASS 60 exact generic modular phase and predecessor-rank cases')

def short_replay():
    N = 41 ** 3
    lift = 41 * N
    lam = (3 + 2 * sqrt2(lift)) % lift
    for count in range(48):
        k = 6 + 2 * (count % 5)
        b = 40
        t = pow(lam, b * k, lift)
        if not ((t - 1) % 41 == 0 and (t - 1) % 41 ** 2 != 0):
            raise AssertionError('exact modular check at original line 124')
        alpha = tuple(range(k))
        beta = list(alpha)
        active = []
        for i in range(0, k, 2):
            if rng.randrange(3):
                beta[i], beta[i + 1] = (beta[i + 1], beta[i])
                active.append(i)
        beta = tuple(beta)
        D = [pow(lam, b * (beta.index(i) - i), lift) for i in range(k)]
        if not all((x % 41 == 1 for x in D)):
            raise AssertionError('exact modular check at original line 134')
        half = pow(2, -1, N)
        v = (t + 1) * half * pow((t - 1) // 41, -1, N) % N
        C, R = ([], [])
        for i in range(k):
            crow, rrow = ([], [])
            for j in range(k):
                eps = (i < j) - (i > j)
                e = (beta.index(i) < beta.index(j)) - (beta.index(i) > beta.index(j))
                ratio = D[i] * pow(D[j], -1, lift) % lift
                if not (1 - ratio) % 41 == 0:
                    raise AssertionError('exact modular check at original line 144')
                crow.append((eps - e * ratio) * half % N)
                rrow.append(v * ((1 - ratio) // 41) % N)
            C.append(crow)
            R.append(rrow)
        if not rank41(R) <= 2:
            raise AssertionError('exact modular check at original line 149')
        B = [[(c + r) % N for c, r in zip(x, y)] for x, y in zip(C, R)]
        if not rank41([[B[i][j + 1] for j in active] for i in active]) >= len(active) - 2:
            raise AssertionError('exact modular check at original line 151')
        if not rank41([[B[i + 1][j] for j in active] for i in active]) >= len(active) - 2:
            raise AssertionError('exact modular check at original line 152')

        def residue_support():
            a = [rng.randrange(41) for _ in range(k - 1)]
            a.append(-sum(a) % 41)
            return [x + 41 * rng.randrange(N // 41) for x in a]
        A, Z = (residue_support(), residue_support())
        a1, b1, a2, b2 = [[rng.randrange(41) if i in chosen else 0 for i in alpha] for chosen in (active, active, [i + 1 for i in active], [i + 1 for i in active])]

        def exact(a, z):
            a = [x % N for x in a]
            z = [x % N for x in z]
            lo = [x * d % N for x, d in zip(a, D)]
            low = [x * pow(d, -1, N) % N for x, d in zip(z, D)]
            return (phase(alpha, a, z, t % N, N) - phase(beta, lo, low, t % N, N)) % N

        def add(*parts):
            return [sum(t) for t in zip(*parts)]
        W1, W2, W3, W4 = [[41 * x for x in p] for p in (a1, b1, a2, b2)]
        mixed = (exact(add(A, W1, W3), add(Z, W2, W4)) - exact(add(A, W1), add(Z, W2)) - exact(add(A, W3), add(Z, W4)) + exact(A, Z)) % N
        predicted = 41 ** 2 * sum((a1[i] * B[i][j] * b2[j] + a2[i] * B[i][j] * b1[j] for i in range(k) for j in range(k)))
        if not (mixed - predicted) % N == 0:
            raise AssertionError('exact modular check at original line 178')
    print('PASS 48 exact short-track terminal rank correction and digit finite differences')

def distinctness_replay():
    T = tuple(product(range(2), repeat=2))
    n = 3
    seen = set()
    for u in product(T, repeat=2 * n):
        good = all((u[2 * i] != u[2 * i + 1] for i in range(n)))
        for mask in range(1 << n):
            v = list(u)
            for i in range(n):
                if mask >> i & 1:
                    v[2 * i], v[2 * i + 1] = (v[2 * i + 1], v[2 * i])
            v = tuple(v)
            e = [i for i in range(n) if u[2 * i] == u[2 * i + 1]]
            ie = sum(((-1) ** len(S) for k in range(len(e) + 1) for S in combinations(e, k)))
            if not ie == good:
                raise AssertionError('exact modular check at original line 197')
            if good:
                if not (u, v) not in seen:
                    raise AssertionError('exact modular check at original line 199')
                seen.add((u, v))
    if not len(seen) == (len(T) * (len(T) - 1) * 2) ** n:
        raise AssertionError('exact modular check at original line 201')
    print('PASS exact pair-distinctness expansion and disjoint mask count:', len(seen))
if __name__ == '__main__':
    generic_replay()
    short_replay()
    distinctness_replay()

# Exact partition-lattice once count for arbitrary libraries of rooted maps.
from itertools import permutations
from math import factorial
def partitions(n):
    def go(a):
        if len(a)==n:
            yield tuple(a);return
        for x in range(max(a)+2 if a else 1):
            yield from go(a+[x])
    yield from go([])
def refines(a,b):
    return all(a[i]!=a[j] or b[i]==b[j] for i in range(len(a)) for j in range(len(a)))
def mobius(a,b):
    if not refines(a,b):return 0
    ans=1
    for v in set(b):
        s=len({a[i] for i in range(len(a)) if b[i]==v})
        ans*=(-1)**(s-1)*factorial(s-1)
    return ans
def exact_partition(w):
    seen={};out=[]
    for v in w:
        if v not in seen:seen[v]=len(seen)
        out.append(seen[v])
    return tuple(out)
def classify_library(n,lib,parts):
    out={}
    for pi in parts:
        seen=set();reps=[]
        for perm in lib:
            v=tuple(pi[i] for i in perm)
            if v not in seen:seen.add(v);reps.append(perm)
        out[pi]=reps
    return out
def once_count_replay():
    n=5;parts=list(partitions(n));lib=[]
    for order in permutations(range(n)):
        if order[0]!=0:continue
        pos={x:i for i,x in enumerate(order)}
        if any((pos[(i+1)%n]-pos[i])%n==1 for i in range(n)):continue
        lib.append(order)
    libs=(lib,lib[::2],lib[1::3],list(reversed(lib)))
    factors={(pi,true):sum(mobius(pi,sigma) for sigma in parts if refines(pi,sigma) and refines(sigma,true)) for pi in parts for true in parts}
    cnt=0
    for library in libs:
        reps=classify_library(n,library,parts)
        for w in product(range(3),repeat=n):
            true=exact_partition(w)
            def score(v):
                return sum((i+1)*(w[i]+2*v[i]) for i in range(n))-17
            direct=sum(score(v) for v in {tuple(w[i] for i in perm) for perm in library})
            via=0
            for pi in parts:
                # Mobius reconstructs exact pi from constraints sigma >= pi.
                factor=factors[pi,true]
                via+=factor*sum(score(tuple(w[i] for i in perm)) for perm in reps[pi])
            if direct!=via:raise ArithmeticError('partition lattice Boolean union')
            cnt+=1
    print('PASS: exact rooted partition-lattice once count',cnt)
if __name__=='__main__':once_count_replay()

def partial_replay():
    # 3 upper and 3 lower tuple positions; libraries of two prescribed matches.
    r=3;parts=list(partitions(2*r))
    relation={(a,b):refines(a,b) for a in parts for b in parts}
    mu={(a,b):mobius(a,b) for a in parts for b in parts if relation[a,b]}
    maps=[]
    for I in combinations(range(r),2):
        for J in permutations(range(r,2*r),2):
            maps.append(tuple(zip(I,J)))
    def good(pi,library,no_common,different_hist):
        if not any(all(pi[i]==pi[j] for i,j in raw) for raw in library):return 0
        if no_common and any(all(pi[(i+d)%r]==pi[r+(j+d)%r] for d in range(2)) for i in range(r) for j in range(r)):return 0
        if different_hist and sorted(pi[:r])==sorted(pi[r:]):return 0
        return 1
    cnt=0
    for library in (maps,maps[::2],maps[1::3],list(reversed(maps))):
        for nc,dh in product((False,True),repeat=2):
            co={sigma:sum(good(pi,library,nc,dh)*mu[pi,sigma] for pi in parts if relation[pi,sigma]) for sigma in parts}
            for true in parts:
                v=sum(co[sigma] for sigma in parts if relation[sigma,true])
                if v!=good(true,library,nc,dh):raise ArithmeticError('partial exact partition selector')
                cnt+=1
    print('PASS: partial matching partition selectors',cnt)
    for n in range(1,6):
        ps=list(partitions(n))
        lhs=sum(abs(mobius(a,b)) for a in ps for b in ps if refines(a,b))
        rhs=sum(factorial(len(set(a))) for a in ps)
        if lhs!=rhs:raise ArithmeticError('pure-free ordered Bell interval identity')
    print('PASS: pure-free interval Mobius enumeration')
if __name__=='__main__':partial_replay()
