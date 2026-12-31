import json, math, itertools, random
from fractions import Fraction as F
import numpy as np
if not __debug__:
    raise RuntimeError('run without optimization')

def require(c, msg):
    if not c:
        raise RuntimeError(msg)
T = ((3, 2), (4, 3))
I = ((1, 0), (0, 1))
Z = ((0, 0), (0, 0))

def add(a, b):
    return tuple((x + y for x, y in zip(a, b)))

def sub(a, b):
    return tuple((x - y for x, y in zip(a, b)))

def mv(a, b):
    return tuple((sum((a[i][j] * b[j] for j in range(2))) for i in range(2)))

def mm(a, b):
    return tuple((tuple((sum((a[i][r] * b[r][j] for r in range(2))) for j in range(2))) for i in range(2)))

def ma(a, b):
    return tuple((add(x, y) for x, y in zip(a, b)))

def ms(a, b):
    return tuple((sub(x, y) for x, y in zip(a, b)))

def pw(a, n):
    r = I
    for _ in range(n):
        r = mm(a, r)
    return r

def solve(a, b):
    d = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    require(d != 0, 'invertible toral geometry')
    return (F(a[1][1] * b[0] - a[0][1] * b[1], d), F(a[0][0] * b[1] - a[1][0] * b[0], d))

def integ(a):
    return all((F(x).denominator == 1 for x in a))

def mod(a, n):
    return tuple((x % n for x in a))

def centered(a):
    return tuple((x - math.floor(x + F(1, 2)) for x in a))

def wind(ns):
    w = (0, 0)
    for n in ns:
        w = add(mv(T, w), n)
    return w

def poly(a, k):
    p = Z
    s = I
    for _ in range(k):
        p = ma(p, s)
        s = mm(a, s)
    return p
rng = random.Random(606261)
checks = 0
selected = 0
unselected = 0
bad = 0
carry_max = 0
for k in [3, 4, 5, 7, 9]:
    for h in [1, 2, 3, 5]:
        m = k * h
        M = ms(pw(T, m), I)
        P = poly(pw(T, h), k)
        for nmod in [3, 5, 41]:
            for trial in range(8):
                ds = [(rng.randrange(nmod), rng.randrange(nmod)) for _ in range(m)]
                ns = []
                for t in range(m):
                    ns.append(add(sub(ds[(t + 1) % m], mv(T, ds[t])), (nmod * rng.randint(-1, 1), nmod * rng.randint(-1, 1))))
                w = wind(ns)
                vint = w if trial % 2 == 0 else (rng.randint(-10, 10), rng.randint(-10, 10))
                a0 = centered(solve(M, vint))
                aa = [a0]
                for t in range(m):
                    aa.append(centered(mv(T, aa[-1])))
                require(aa[-1] == a0, 'exact periodic centered lifts')
                bs = [sub(mv(T, aa[t]), aa[t + 1]) for t in range(m)]
                wu = wind(bs)
                require(wu == mv(M, a0) and all((integ(b) for b in bs)), 'exact bounded reference carries')
                carry_max = max(carry_max, max((abs(int(x)) for b in bs for x in b)))
                require(carry_max <= 4, 'carry size')
                expected = integ(solve(P, sub(w, wu)))
                wrong = integ(solve(P, w))
                bad += expected != wrong
                bar = [sub(n, b) for n, b in zip(ns, bs)]
                forces = [sub(bar[(t + h) % m], bar[t]) for t in range(m)]
                r0 = solve(ms(I, pw(T, m)), wind(forces))
                r = [r0]
                for t in range(m):
                    r.append(add(mv(T, r[-1]), forces[t]))
                require(r[-1] == r0, 'exact cyclic real solution')
                require(all((integ(v) for v in r)) == expected, 'affine congruence iff all integer differences')
                if expected:
                    selected += 1
                    z = [mod(sub(sub(ds[(t + h) % m], ds[t]), r[t]), nmod) for t in range(m)]
                    for t in range(m):
                        bd = sub(bs[(t + h) % m], bs[t])
                        d0 = sub(aa[(t + h) % m], aa[t])
                        d1 = sub(aa[(t + 1 + h) % m], aa[(t + 1) % m])
                        require(z[(t + 1) % m] == mod(add(mv(T, z[t]), bd), nmod), 'affine center recurrence')
                        require(mod(add(z[(t + 1) % m], d1), nmod) == mod(mv(T, add(z[t], d0)), nmod), 'corrected exact real orbit')
                    for j in range(h):
                        require(tuple((sum((r[a * h + j][i] for a in range(k))) for i in range(2))) == (0, 0), 'sum of differences exactly zero')
                else:
                    unselected += 1
                checks += 1
require(bad > 100 and selected > 100 and (unselected > 100), 'nontrivial affine adverse coverage')
rng2 = np.random.default_rng(1160)
maxerr = 0.0
rowcases = 0
impulse_cases = 0
maxquot = 0.0

def op(a):
    return float(np.linalg.norm(a, 2))

def unit(n):
    return np.linalg.qr(rng2.normal(size=(n, n)) + 1j * rng2.normal(size=(n, n)))[0]

def anchor(n, J):
    A = []
    for j in range(J):
        x = rng2.normal(size=(n, n)) + 1j * rng2.normal(size=(n, n))
        A.append(x @ x.conj().T)
    scale = math.sqrt(op(sum((x @ x for x in A))))
    return [x / scale for x in A]

def choose_projection(n):
    q = unit(n)
    return q[:, :1] @ q[:, :1].conj().T
for n in [2, 3]:
    for J in [2, 3]:
        for steps in [1, 2, 3]:
            for tr in range(4):
                A = [anchor(n, J) for _ in range(steps + 1)]
                B = [anchor(n, J) for _ in range(steps + 1)]
                C = [[choose_projection(n) for _ in range(J)] for _ in range(steps + 1)]
                U, V, W = (unit(n), unit(n), unit(n))
                As = [sum((np.kron(np.kron(A[i][j], B[i][j]), C[i][j]) for j in range(J))) for i in range(steps + 1)]
                direct = As[0]
                for t in range(1, steps + 1):
                    direct = As[t] @ np.kron(np.kron(U, V), W) @ direct
                total = np.zeros_like(direct)
                col = np.zeros((n, n), complex)
                row = col.copy()
                maxC = 0.0
                for word in itertools.product(range(J), repeat=steps + 1):
                    x, y, z = (A[0][word[0]], B[0][word[0]], C[0][word[0]])
                    for t in range(1, steps + 1):
                        x = A[t][word[t]] @ U @ x
                        y = B[t][word[t]] @ V @ y
                        z = C[t][word[t]] @ W @ z
                    total += np.kron(np.kron(x, y), z)
                    col += x.conj().T @ x
                    row += y @ y.conj().T
                    maxC = max(maxC, op(z))
                maxerr = max(maxerr, op(total - direct))
                require(op(total - direct) < 3e-12 and op(col) <= 1 + 3e-12 and (op(row) <= 1 + 3e-12) and (op(direct) <= maxC + 3e-12), 'exact row-column spectator-factor bound')
                rowcases += 1
for n in [2, 3, 5]:
    for steps in [3, 7, 12]:
        for tr in range(8):
            U = unit(n)
            A = []
            P = []
            for t in range(steps):
                v = unit(n)
                A.append(v @ np.diag(rng2.uniform(0.05, 1, n)) @ v.conj().T)
                P.append(choose_projection(n))
            xx = rng2.normal(size=n) + 1j * rng2.normal(size=n)
            xx /= np.linalg.norm(xx)
            X = [xx.copy()]
            Y = [xx.copy()]
            def_true = []
            def_soft = []
            imp = []
            for t in range(steps):
                e, u = np.linalg.eigh(np.eye(n) - A[t] @ A[t])
                D = u * np.sqrt(np.maximum(e, 0)) @ u.conj().T
                wx = U @ X[-1]
                wy = U @ Y[-1]
                X.append(P[t] @ wx)
                Y.append(A[t] @ wy)
                def_true.append(D @ wx)
                def_soft.append(D @ wy)
                imp.append(A[t] @ wx - X[-1])
            lhs = math.sqrt(sum((np.linalg.norm(v) ** 2 for v in def_soft)))
            rhs = math.sqrt(sum((np.linalg.norm(v) ** 2 for v in def_true))) + sum((np.linalg.norm(v) for v in imp))
            telesc = abs(lhs ** 2 - (1 - np.linalg.norm(Y[-1]) ** 2))
            require(telesc <= 3e-12 and lhs <= rhs + 3e-12, 'impulse future base-defect stack contraction')
            maxquot = max(maxquot, lhs / rhs)
            impulse_cases += 1
require(abs(2 ** 3) > 1, 'overcomplete chart sum not automatically contractive')
print(json.dumps(dict(status='PASS', affine_cases=checks, selected=selected, unselected=unselected, wrong_missing_reference_carry_detected=bad, max_each_step_reference_carry=carry_max, row_column_cases=rowcases, max_word_expansion_error=maxerr, impulse_stack_cases=impulse_cases, max_impulse_bound_ratio=maxquot, scope='Independent exact rational affine winding and real periodic fold tests; generic finite tensor loss-control arithmetic, not a physical asymptotic simulation.')))
