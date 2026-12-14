"""High-precision literal full-band examples, not bounds on asymptotics."""
from collections import defaultdict
from itertools import product
import mpmath as mp
mp.mp.dps = 140

def require(test, label):
    if not test:
        raise ArithmeticError(label)

def physical(N):
    inv = pow(8,-1,N)
    M = mp.matrix([[mp.expjpi(mp.mpf(2*(-inv*(3*i*i-2*i*j+3*j*j)%N))/N)/mp.sqrt(N)
                    for j in range(N)] for i in range(N)])
    A = mp.zeros(N)
    r = lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q = mp.mpf(j)/N
        A[j,j] = mp.cospi(14*q)+(r(q)-1)/10+r(q)*mp.sinpi(2*q)/100
        h = mp.mpf((j+pow(2,-1,N))%N)/N
        a = mp.mpc(-3,-4)*r(h)/1000
        A[j,(j+1)%N] = a
        A[(j+1)%N,j] = mp.conj(a)
    U = mp.expm(mp.j*N*mp.mpf('1e-80')*A)*M
    require(mp.norm(U-M)>mp.mpf('1e-83'), "literal nonzero perturbation")
    return U

def gaps(t):
    return tuple(i-j for i,j in zip(t,[0]+t))

def run(N,m):
    require(5*N<=4*m<=7*N,"band")
    U = physical(N)
    W = [mp.eye(N)]
    B = [[0]*N]
    for i in range(1,m+1):
        W.append(U*W[-1])
        B.append([W[i][j,j]-sum(B[k][j]*W[i-k][j,j] for k in range(1,i))
                  for j in range(N)])
    tr = lambda Z: sum(Z[j,j] for j in range(N))/N
    totals = defaultdict(mp.mpc)
    hist = defaultdict(mp.mpc)
    au = U.tolist()
    for x in product(range(N), repeat=m):
        y = mp.fprod(au[x[k]][x[k-1]] for k in range(m))/N
        t = [i for i in range(1,m) if x[i]==x[0]]
        f,b = gaps(t),gaps([m-i for i in reversed(t)])
        for p in range(len(t)+1):
            for q in range(len(t)+1-p):
                totals[f[:p],b[:q]] += y
        hist[sum(int(x[i]==x[i-1])<<i for i in range(m))] += y
    errors = [abs(totals[(),()]-tr(W[m])),abs(sum(hist.values())-tr(W[m]))]
    for (f,b),val in totals.items():
        d = sum(f)+sum(b)
        rhs = sum(mp.fprod(B[i][j] for i in f+b)*W[m-d][j,j] for j in range(N))/N
        errors.append(abs(val-rhs))
    for r in range(3,min(m,6)):
        marked = [sum(1<<((i+t)%m) for t in range(r)) for i in range(m)]
        direct = sum(amp for mask,amp in hist.items() if any((mask & g)==g for g in marked))
        C = mp.diag([U[j,j] for j in range(N)])
        by_mask = defaultdict(int)
        for mask in range(1,1<<m):
            required = 0
            for i,g in enumerate(marked):
                if mask>>i & 1:
                    required |= g
            by_mask[required] += 1 if mask.bit_count()%2 else -1
        val = 0
        for req,coeff in by_mask.items():
            R = W[0]
            for i in range(m):
                R = (C if req>>i & 1 else U)*R
            val += coeff*tr(R)
        errors.append(abs(direct-val))
    require(max(errors)<mp.mpf('1e-122'),"literal identities")
    print(N,m,N**m,len(totals),min(m,6)-3,mp.nstr(max(errors),8))

if __name__ == "__main__":
    run(3,5)
    run(5,7)
