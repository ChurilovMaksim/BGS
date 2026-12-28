"""Independent exact controls of TRACE1817–1819 source provenance and finite interfaces.

No asymptotic or Gibbs theorem is inferred from these finite computations.
"""
from fractions import Fraction as F
import hashlib
import itertools
import json
from math import gcd, isqrt
from pathlib import Path
import re
import sys


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


root = Path(sys.argv[1])
folder = root / "mathematics/fixed-map"
rows = [
    ("native-logarithmic-nonpair-packet-filter-high-rank-quasimodes-final.md",
     rb"\*\*Registry:\*\*[^\n]*\n\n",
     "56d221550059732a8681c9869295509c31aef70613b15af22c82d8cabce3a9b2"),
    ("native-logarithmic-packet-filter-uniform-phase-and-purity-companion.md",
     rb"\*\*Companion to BGS-TRACE-1817\.\*\*[^\n]*\n\n",
     "75e68f06cb87d3922c4f45c47eaa7c43020127c56379bf02f3fbf6d18093a264"),
    ("native-haar-sum-graph-near-cubic-monitor-singular-rank.md",
     rb"\*\*Registry:\*\*[^\n]*\n\n",
     "fd159a5d487e049fa5a25257b993c9f7501f0f264fd844f51adc6b2981910a3b"),
    ("native-gibbs-homoclinic-conditional-frostman.md",
     rb"\*\*Registry:\*\*[^\n]*\n\n",
     "495c1475037856230b6768678f3ad514a64d21d4aecaae2278f75706edeb55c3"),
]
provenance = []
for name, pattern, expected in rows:
    raw = (folder / name).read_bytes()
    body, replacements = re.subn(pattern, b"", raw, count=1)
    require(replacements == 1 and sha(body) == expected, f"pre-header mismatch: {name}")
    provenance.append({"source": name, "committed_sha256": sha(raw), "pre_header_sha256": sha(body)})


def add(A, B):
    return tuple(tuple(a + b for a, b in zip(ar, br)) for ar, br in zip(A, B))


def kron(A, B):
    return tuple(tuple(a*b for a in ar for b in br) for ar in A for br in B)


def ident(n, scale=1):
    return tuple(tuple(scale if i == j else 0 for j in range(n)) for i in range(n))


def mult(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(r,c)) for c in zip(*B)) for r in A)


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


# Four unit real projectors, each represented by 2P with integer entries.
P = (((2,0),(0,0)), ((0,0),(0,2)), ((1,1),(1,1)), ((1,-1),(-1,1)))
require(sum(trace(x) for x in P)==8,"frame trace")
require(add(add(P[0],P[1]),add(P[2],P[3]))==ident(2,4),"frame identity")
for p in P:
    require(mult(p,p)==tuple(tuple(2*v for v in r) for r in p),"projector")
omega = ident(16, 0)
complement = ident(16, 0)
# Last coordinate deliberately not area-flat; choose a deterministic dependent map.
for i,j,k in itertools.product(range(4), repeat=3):
    free = kron(kron(P[i],P[j]),P[k])
    q = P[0 if i < 2 else j]
    omega = add(omega,kron(free,q))
    # Every summand is a tensor of PSD factors, I-P_last >=0.
    comp = tuple(tuple((2 if a==b else 0)-q[a][b] for b in range(2)) for a in range(2))
    require(mult(comp,comp)==tuple(tuple(2*v for v in r) for r in comp),"complement projector")
    complement = add(complement,kron(free,comp))
require(trace(omega)==1024,"normalization")
require(add(omega,complement)==ident(16,128),"cap exact decomposition 1/8")
partial = tuple(tuple(sum(omega[2*i+a][2*j+a] for a in range(2)) for j in range(8)) for i in range(8))
require(partial==ident(8,128),"first-three marginal")
last = tuple(tuple(sum(omega[2*i+a][2*i+b] for i in range(8)) for b in range(2)) for a in range(2))
require(last!=ident(2,512),"dependent last marginal deliberately nonflat")
# Fine number-theoretic net: rational enclosures of sqrt(D) by integer sqrt.
net_tests = 0
for t in range(3,26):
    D=t*t-4
    require(isqrt(D)**2 != D,"irrationality")
    B=1<<80
    lo=isqrt(D*B*B)
    require(lo*lo < D*B*B < (lo+1)*(lo+1),"strict enclosure")
    # Independent superset of ranges, no floating-point needed.
    for M in (2,3,5,8,13,21,34,55,89,144,233,377,610):
        # q alpha nearest integer enclosure: choose q with directed integer error <=1/M.
        found=None
        for q in range(1,M+1):
            p=(2*q*lo+B)//(2*B)
            err=max(abs(q*lo-p*B),abs(q*(lo+1)-p*B))
            if err*M<=B:
                found=(p,q);break
        require(found is not None, f"Dirichlet {D} {M}")
        p,q=found;g=gcd(p,q);p//=g;q//=g
        require(gcd(p,q)==1 and 1<=q<=M,"reduced denominator")
        require(abs(D*q*q-p*p)>=1,"nonzero quadratic norm")
        require(q*(2*t+1)>=M,"bad approximation denominator bound")
        require(max(abs(q*lo-p*B),abs(q*(lo+1)-p*B))*M<=B,"reduced approximation")
        require(len({j*p%q for j in range(q)})==q,"uniform rational rotation grid")
        # Each actual rotation point is within 1/M of its rational-grid counterpart.
        for j in range(q):
            require(max(abs(j*(q*lo-p*B)),abs(j*(q*(lo+1)-p*B)))*M <= q*B,"rotation net")
            net_tests+=1
# Exact stable-projector sublattice identity, for representative integral hyperbolic A.
matrix_tests=0
for b,c,d in itertools.product(range(-5,6), repeat=3):
    for a in range(-5,6):
        t=a+d
        if a*d-b*c!=1 or t<=2:
            continue
        L=((a,b),(c,d));D=t*t-4
        C=((t-2*a,-2*b),(-2*c,t-2*d))
        adj=((C[1][1],-C[0][1]),(-C[1][0],C[0][0]))
        require(mult(C,C)==ident(2,D),"C squared")
        require(mult(C,adj)==ident(2,-D),"adjugate identity")
        matrix_tests+=1
print(json.dumps({"status":"PASS","provenance":provenance,"finite_covariance_packets":64,
                  "covariance_cap":"1/8","dependent_last_marginal_scaled":last,
                  "rational_rotation_checks":net_tests,"matrix_checks":matrix_tests,
                  "scope":"proof-source headers, finite positive covariance, and algebraic rotation-net interfaces only"},indent=2))
