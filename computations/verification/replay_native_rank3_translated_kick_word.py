"""Literal translated kick words versus the full charged unitary; finite check only."""
import mpmath as mp
from replay_native_cyclic_heisenberg_physical import physical, require


def run(n):
    inv2, inv8 = pow(2, -1, n), pow(8, -1, n)
    roots = [mp.expjpi(mp.mpf(2 * k) / n) for k in range(n)]
    def weyl(x, y):
        out = mp.zeros(n)
        for t in range(n):
            out[t, (t + x) % n] = roots[(y * (t + inv2 * x)) % n]
        return out
    m = mp.matrix([[roots[(-inv8 * (3*i*i-2*i*j+3*j*j)) % n] / mp.sqrt(n)
                    for j in range(n)] for i in range(n)])
    u = physical(n)
    kicks = [u * m.H]
    for _ in range(4):
        kicks.append(m * kicks[-1] * m.H)
    labels = [(0, 1)]
    for _ in range(5):
        x, y = labels[-1]
        labels.append(((3*x + 4*y) % n, (2*x + 3*y) % n))
    for x, y in ((1, 0), (0, 1), (-2, 3)):
        require(mp.norm(m * weyl(x,y) * m.H - weyl(3*x+4*y, 2*x+3*y))
                < mp.mpf("1e-134"), "Egorov chart")
    # Fourfold, triple plus pair, non-mirror pairs and two mirror assignments.
    patterns = [((0,0,0,0), (1,2,-4,1)), ((0,1,1,0,0), (1,-2,2,2,-3)),
                ((0,1,0,2,1,2), (1,2,-1,3,-2,-3)),
                ((0,1,2,2,1,0), (1,2,3,-3,-2,-1)),
                ((0,1,2,2,1,0), (1,-5,-6,6,5,-1))]
    error = mp.mpf(0)
    untranslated = mp.mpf(0)
    for pattern, eta in patterns:
        for c in set(pattern):
            require(sum(k for a,k in zip(pattern,eta) if a == c) == 0, "balance")
        s = len(eta) - 1
        direct = weyl(0,eta[0])
        for k in eta[1:]:
            direct = weyl(0,k) * u * direct
        direct = direct * (u.H ** s)
        # Accumulate suffix labels by starting at the earliest date.
        dx = dy = phase = 0
        translated, original = mp.eye(n), mp.eye(n)
        for i,k in enumerate(eta):
            h = s-i
            if i:
                suffix = weyl(dx,dy)
                translated = suffix.H * kicks[h] * suffix * translated
                original = kicks[h] * original
            x, y = (k*v for v in labels[h])
            phase = (phase + inv2 * (x*dy-y*dx)) % n
            dx, dy = (dx+x) % n, (dy+y) % n
        lhs = roots[phase] * weyl(dx,dy)
        if eta == patterns[-1][1]:
            require((dx,dy) == (0,0), "mirror zero defect")
            mean = mp.fsum(direct[j,j] for j in range(n)) / n
            zero_error = mp.norm(direct - mean * mp.eye(n))
        error = max(error, mp.norm(direct - lhs * translated * original.H))
        untranslated = max(untranslated, mp.norm(direct - lhs))
    require(error < mp.mpf("1e-132"), "translated kick word")
    if n == 7:  # Every q-grid cosine at frequency 7 equals one, so K is scalar.
        require(untranslated < mp.mpf("1e-132"), "scalar-kick control")
    else:
        require(untranslated > mp.mpf("1e-82"), "untranslated negative control")
        require(zero_error > mp.mpf("1e-82"), "zero defect is not a scalar word")
    print(n, len(patterns), mp.nstr(error, 8), mp.nstr(untranslated, 8), mp.nstr(zero_error, 8))


if __name__ == "__main__":
    mp.mp.dps = 145
    for n in (5, 7, 9, 15):
        run(n)
