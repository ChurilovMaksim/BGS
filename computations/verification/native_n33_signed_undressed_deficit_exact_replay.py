#!/usr/bin/env python3
"""Independent exact-arithmetic replay for finite n=33 signed/two-hop constants.

The operator compression proof, TRACE-994 bound |q_T|<.9996877, and
TRACE-1045 classical three-date guard are upstream inputs, not replayed here.
This script checks the exact modular/finite support guards and all numerical
margins downstream, using only int/Fraction. Run with python3 and python3 -OO.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt


def check(condition, name):
    if not condition:
        raise RuntimeError(f"FAIL: {name}")


def gauss_add(a, b):
    return a[0]+b[0], a[1]+b[1]


def gauss_mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def convolution(a, b):
    out = defaultdict(lambda: (0, 0))
    for (x, y), z in a.items():
        for (u, v), w in b.items():
            n = x+u, y+v
            out[n] = gauss_add(out[n], gauss_mul(z, w))
    return {n: z for n, z in out.items() if z != (0, 0)}


def norm2(a):
    return a[0]**2+a[1]**2


def norm_hi(a, scale=10**9):
    t = norm2(a)*scale**2
    f = isqrt(t)
    return F(f+(f*f != t), scale)


def centered(t, p):
    return (t+p//2) % p-p//2


p, n = 41, 33
N, T = p**n, 5*p**(n-1)
s = F(N, 10**80)
root = 17
for j in range(1, n):
    base = p**j
    root += (-((root*root-2)//base)*pow(2*root, -1, p) % p)*base
check(root*root % N == 2, "split square root")
lam = (3+2*root) % N
check(pow(lam, T, N) == 1 and pow(lam, T//5, N) != 1
      and pow(lam, T//p, N) != 1, "exact Cartan order")
check(all(pow(lam, 5*p**(m-1), p**m) == 1
          and (m == 1 or pow(lam, 5*p**(m-2), p**m) != 1)
          and pow(lam, p**(m-1), p**m) != 1 for m in range(1, n+1)),
      "all quotient orders")
check(all((p-1)*p**(m-1)//(5*p**(m-1)) == 8 for m in range(1, n+1)),
      "eight annular cycles")
mult = 8*n+1
opbar = F(6, 10**6)
check(mult == 265 and (F(mult*2*p,5))**2/F(p**11) < opbar**2,
      "split orbit compression constant")
check(all((n+r+1)//2-r >= n-(n+r+1)//2 >= 11
          for r in range(11)), "all tail linearization ranges")
zz = tuple(pow(lam, j, p) for j in range(5))
check(zz == (1, 37, 16, 18, 10), "first conductor order-five subgroup")
min_squares = min(sum(centered(a*z+b*pow(z,-1,p),p)**2 for z in zz)
                  for a,b in product(range(p), repeat=2) if a or b)
check(min_squares == 74, "first conductor discrete squared minimum")
check(1-F(8*min_squares,5*p*p) < F(93,100),
      "first conductor cosine bound")
check(F(93,100)*(1+F(p**6,N))+F(2,5*p) < F(94,100),
      "cosine/parity projection bound")

# r coefficients with denominator 4, then V with denominator 800.
rr = {0:4, 1:2, -1:2, 6:-1, -6:-1, 7:-2, -7:-2, 8:-1, -8:-1}
V = defaultdict(lambda: (0,0))
for k, u in rr.items():
    V[k,0] = gauss_add(V[k,0], (20*u,0))
    V[k+1,0] = gauss_add(V[k+1,0], (0,-u))
    V[k-1,0] = gauss_add(V[k-1,0], (0,u))
V[0,0] = gauss_add(V[0,0],(-80,0))
for k in [-7,7]:
    V[k,0] = gauss_add(V[k,0],(400,0))
V = {k:v for k,v in V.items() if v != (0,0)}
# Ordinary half: the transverse amplitude is r(q+1/2)/100.
amp = {(k,0):((-1 if k%2 else 1)*u,0) for k,u in rr.items()}
v3 = convolution(convolution(V,V),V)[0,0]
va2 = convolution(convolution(V,amp),amp)[0,0]
check(v3 == (-6988800,0) and va2 == (16640,0), "both cubic convolutions")
cube = F(v3[0]+6*va2[0],800**3)
check(cube == -F(2691,200000), "classical cubic")
# Ordinary half full coefficients in denominator 4000, transverse phase
# e^(±i alpha)=(-3±4i)/5; absolute supports same as modular half.
g = {k:(5*v[0],5*v[1]) for k,v in V.items()}
for (k,_),(a,_) in amp.items():
    g[k, 1] = -3*a,-4*a
    g[k,-1] = -3*a,4*a
check(all(g.get((-k,-l)) == (c,-d) for (k,l),(c,d) in g.items()),
      "fixed Hermitian symbol")
wiener = sum(norm_hi(z) for z in g.values())/4000
check(g[7,0] == g[-7,0] == (1800,0), "literal dominant cosine")
rest = set(g)-{(7,0),(-7,0)}
check(wiener < F("1.151") and wiener-F(".9") < F(".251"),
      "full and rest Wiener caps")
check(F(2,100**2) > F(".014")**2, "odd parity lower from +/- first rail")
c0 = sum(norm2(x) for x in g.values())/F(4000**2)
check(c0 == F(66033,160000), "exact quadratic mass")


def Q(v):
    k,l = v
    return l*l-2*k*k


def S(v):
    k,l = v
    return 3*k+2*l, 4*k+3*l


def sigma(v,w):
    return v[0]*w[1]-v[1]*w[0]


check(set(map(Q,rest)) ==
      {-162,-128,-127,-97,-72,-71,-50,-8,-2,-1,1},
      "full noncosine raw quadratic-norm list")
for v in [(-7,0),(7,0)]:
    check(all(Q((v[0]+k,l))%p != 0 for k,l in rest), "unit summed norm")
    check(all((sigma(v,S(v))-sigma(w,S(w))) % p != 0 for w in rest),
          "doubled nonisotropic plane")
check(max(max(abs(k),abs(l)) for k,l in g) <= 9, "fixed native support")
check(max(max(abs(k),abs(l)) for k,l in map(lambda v:S(S(v)),g)) * 2 <= 882,
      "three-date squared support cap for positive frame")
maxsig = max(abs(sigma(v,w)) for v,w in product(g,repeat=2))
check(maxsig <= 18 and 3*F(22,7)*maxsig*wiener**2 < 225,
      "three square phase error budget")
check(3*F(22,7)*maxsig*wiener**3 < 300,
      "three cubic phase error budget")
check(3*wiener**2 < 4 and N > (F(80000)/F("8e-22"))**2,
      "positive frame symbol and AW margin")
check(6*s*wiener**3 < F("2e-26"), "actual two-conjugation cost")
check(F("4e-8")-F("8e-22")-F(225,N)-F("2e-26") > F("3e-8"),
      "quantized three-date row lower")
check(F(".81")*(1-F(".94")-opbar)>F(".048"), "dominant cosine gap")
check(F(".048")/50**2>F("1.55e-5")
      and F("1.55e-5")<F(".00395")**2
      and F(".014")**2*(1-F(1,50**2))>
          (F(".00395")+F(".502")/50)**2,
      "two regimes for bare cosine and parity")
cross=8*F(".9")*F(".251")*opbar
check(cross<F("1.085e-5") and F("1.55e-5")-cross>F("4e-6"),
      "four mixed terms and bare gap")
delta=F("4.5e-29")
check(T*s<F("3.4e25") and 1-T*s*delta/2>F(".999"),
      "Pell finite scale and dominant bare projection")
check((1+wiener*T*s)*delta<F(".00181")
      and F(".00181")**2<F("4e-6")*F(".999")**2
      and delta**2>F("2e-57"), "actual commutant transfer")
R=F("1.325")
gamma=F("7.5e-58")
check(wiener**2<R and F("2e-57")/(2*R)>gamma,
      "normalized positive Markov gap")
check(abs(cube)-F(300,N)>F(".0134")
      and 2*F(".0134")/(3*R)>F(".0067")
      and F(".0067")**2/(2*c0)>F("5e-5"),
      "negative Markov gap via cubic")
delta_minus=F("4e-63")
check(F("5e-5")*gamma/9>delta_minus, "negative phase rounding")
var=1-F(".9996877")**2
check(var>F(".000624") and F("2e-57")*var/2>F("6e-61"),
      "signed finite native deficit")
check(F("1e-8")*delta_minus*F("6e-61")>F("1e-131"),
      "undressed finite native deficit")
print("PASS: n=33 exact support/arithmetic/constants; first-conductor minimum 74; "
      "cubic numerators -6988800,16640; signed and undressed scopes finite only.")
