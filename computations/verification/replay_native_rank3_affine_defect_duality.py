"""Finite physical check of the signed defect transform, including a site character."""
from itertools import product
import mpmath as mp
from replay_native_cyclic_heisenberg_physical import physical, require


def run(n):
    u = physical(n)
    e = [mp.expjpi(mp.mpf(2*k)/n) for k in range(n)]
    sites = range(n)
    patterns = ((0,0,0,0), (0,1,1,0,0), (0,1,0,0,1),
                (0,1,0,2,1,2), (0,1,1,2,2,0), (0,1,2,2,1,0))
    h = (1, -1, 2)
    maximum = mp.mpf(0)
    for p in patterns:
        s = len(p) - 1
        blocks = range(max(p)+1)
        edges = [(i,p.index(c)) for i,c in enumerate(p) if p.index(c) != i]
        require(len(edges) == 3, "rank")
        z = [(0,1)]
        for _ in range(s):
            a,b = z[-1]
            z.append((3*a+4*b, 2*a+3*b))
        columns = [tuple(z[s-i][j]-z[s-r][j] for j in (0,1)) for i,r in edges]
        d1 = next((x%n,y%n) for x,y in columns if (x%n,y%n) != (0,0))
        weights = {(0,0): mp.mpc(1), d1: mp.j}
        charged = mp.zeros(n)
        for eta in product(sites, repeat=3):
            defect = tuple(sum(a*v[j] for a,v in zip(eta,columns)) % n for j in (0,1))
            if defect not in weights:
                continue
            q = [0]*(s+1)
            for a,(i,r) in zip(eta,edges):
                q[i] += a
                q[r] -= a
            word = mp.diag([e[(q[0]*t)%n] for t in sites])
            for a in q[1:]:
                word = mp.diag([e[(a*t)%n] for t in sites]) * u * word
            charged += weights[defect] * e[sum(a*b for a,b in zip(eta,h))%n] * word
        charged /= n**3
        affine = mp.zeros(n)
        parseval = mp.mpf(0)
        for a,b in product(sites, repeat=2):
            coeff = mp.fsum(w * e[(-a*x-b*y)%n] for (x,y),w in weights.items())/n**2
            parseval += abs(coeff)**2
            shifts = [(a*x+b*y+c)%n for (x,y),c in zip(columns,h)]
            for roots in product(sites, repeat=len(blocks)):
                pos = [roots[g] for g in p]
                for (i,r),shift in zip(edges,shifts):
                    pos[i] = (pos[r]-shift)%n
                affine[pos[-1],pos[0]] += coeff * mp.fprod(u[y,x] for x,y in zip(pos,pos[1:]))
        require(abs(n**2*parseval-2) < mp.mpf('1e-133'), "two-dimensional Parseval")
        discrepancy = mp.norm(charged - affine)
        require(discrepancy < mp.mpf('1e-132'), "affine inversion")
        maximum = max(maximum, discrepancy)
    print(n, len(patterns), mp.nstr(maximum, 8), flush=True)


if __name__ == "__main__":
    mp.mp.dps = 145
    for n in (3, 5, 9):
        run(n)
