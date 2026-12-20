"""Exact 32-label Cartan, short word and anchored cubic replay.

This test is finite integer arithmetic only. It does not evaluate the trace
at the literal coupling, prove Lindemann–Weierstrass, or estimate BGS limits.
"""

from collections import defaultdict
from itertools import product

p = 41
R = {0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2}
D = {}
for k,l in product(range(-9,10), (-1,0,1)):
    if l == 0:
        a = 2000*(abs(k)==7) + 100*R.get(k,0) - 400*(k==0)
        b = 5*(R.get(k+1,0)-R.get(k-1,0))
    else:
        a,b = -3*R.get(k,0), -4*l*R.get(k,0)
    if a or b:
        D[k,l]=a,b

def need(ok):
    if not ok: raise ArithmeticError("exact guard failed")
def L(v): return 3*v[0]+2*v[1], 4*v[0]+3*v[1]
def LJ(v,j):
    for _ in range(j): v=L(v)
    return v
def Q(v): return v[1]**2-2*v[0]**2
def cj(a): return a[0],-a[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def acc(E,k,c):
    a=E.get(k,(0,0)); E[k]=(a[0]+c[0],a[1]+c[1])
def orbit(v): return frozenset(tuple(x%p for x in LJ(v,j)) for j in range(5))
O = {v:orbit(v) for v in D}
B = defaultdict(list)
for v in D: B[Q(v),O[v]].append(v)
need(len(D)==32)
need(sorted(sorted(g) for g in B.values() if len(g)>1)
     == [[(-1,-1),(-1,1)],[(1,-1),(1,1)]])
overlap = {}
for v in D:
    if L(v) in D: acc(overlap,0,mul(D[v],cj(D[L(v)])))
need(overlap=={0:(-56,0)})

def word(dates, flip=False):
    arr=[{LJ(v,j):(cj(c) if flip and v[1] else c)
          for v,c in D.items()} for j in dates]
    def half(parts):
        P={(0,0,0):(1,0)}
        for U in parts:
            V={}
            for (k,l,s),a in P.items():
                for (x,y),b in U.items():
                    acc(V,(k+x,l+y,s+l*x-k*y),mul(a,b))
            P=V
        return P
    m=len(arr)//2; A=half(arr[:m]); B=half(arr[m:])
    groups=defaultdict(list)
    for (x,y,s),b in B.items(): groups[x,y].append((s,b))
    E={}
    for (x,y,s),a in A.items():
        for t,b in groups[-x,-y]: acc(E,s+t,mul(a,b))
    return {k:z for k,z in E.items() if z!=(0,0)}
need(word((0,1,2))=={24:(-7760000,0)})
V=word((0,1,1,3))
for w,c in word((0,1,1,3),True).items():
    acc(V,w,(-c[0],-c[1]))
need({k:z for k,z in V.items() if z!=(0,0)}=={70:(-1536000,0)})

DD=defaultdict(list)
for a,b,c in product(D,repeat=3):
    qa,qb,qc=map(Q,(a,b,c))
    DD[(qc-qa-qb)**2-4*qa*qb].append((a,b,c))
need((min(DD),max(DD))==(-78732,26892))
need(sorted(x for x in DD if (x-4608)%41==0)
     ==[-16999,-14375,-1911,57,4608])
need([x for x in DD if (x-4608)%1681==0]==[4608])
C={}; chosen=[]
for a,b,c in DD[4608]:
    qa,qb,qc=map(Q,(a,b,c))
    k,l=a; B=(qc-qa-qb)*pow(2,-1,p)%p
    x=(k*B+l*24)*pow(qa,-1,p)%p
    y=(l*B+2*k*24)*pow(qa,-1,p)%p
    if (x,y) in O[b] and ((-k-x)%p,(-l-y)%p) in O[c]:
        g=mul(mul(D[a],D[b]),D[c])
        acc(C,24,g); chosen.append((a,b,c,g))
need(C=={24:(-23280000,0)} and len(chosen)==6)
print("all exact guards passed", sorted(chosen))


# Complete unit bracket branches. The zero discriminant cancels by the
# exact character sum; all other singular discriminants have valuation one.
singular = sorted(delta for delta in DD if delta % p == 0)
need(singular == [-56375, -40180, -287, 0, 1353, 1804, 2009, 5576, 8569, 14432, 15621])
need(all(delta == 0 or delta % (p*p) != 0 for delta in singular))
need(all(Q(v) % p and len(O[v]) == 5 for v in D))
branches = {}
for delta, triples in DD.items():
    if delta % p == 0:
        continue
    for root in range(1, p):
        if (8*root*root-delta) % p:
            continue
        for a,b,c in triples:
            qa,qb,qc = map(Q,(a,b,c))
            k,l = a
            bilinear = (qc-qa-qb)*pow(2,-1,p) % p
            x = (k*bilinear+l*root)*pow(qa,-1,p) % p
            y = (l*bilinear+2*k*root)*pow(qa,-1,p) % p
            if (x,y) in O[b] and ((-k-x)%p,(-l-y)%p) in O[c]:
                acc(branches,(delta,root),mul(mul(D[a],D[b]),D[c]))
branches = {key:z for key,z in branches.items() if z != (0,0)}
need(len(branches) == 52)
need(branches[4608,17] == branches[4608,24] == (-23280000,0))
for (delta,root), (real,imag) in branches.items():
    need(imag == 0 and branches[delta,p-root] == (real,0))

SCALE = 10**45
AMP_DENOM = 4000

def ceil_div(a, b):
    return -((-a)//b)

def atan_inverse(q):
    lo = hi = 0
    for j in range(80):
        denom = (2*j+1)*q**(2*j+1)
        term_lo = SCALE//denom
        term_hi = ceil_div(SCALE,denom)
        if j % 2:
            lo,hi = lo-term_hi,hi-term_lo
        else:
            lo,hi = lo+term_lo,hi+term_hi
    return lo,hi+ceil_div(SCALE,161*q**161)

a_lo,a_hi = atan_inverse(5)
b_lo,b_hi = atan_inverse(239)
PI_LO,PI_HI = 16*a_lo-4*b_hi,16*a_hi-4*b_lo
need(3*SCALE < PI_LO < PI_HI and 7*PI_HI < 22*SCALE)

def cos_bracket(root, N):
    exponent = root*pow(2,-1,N) % N
    exponent = min(exponent,N-exponent)
    theta_lo = (2*exponent*PI_LO)//N
    theta_hi = ceil_div(2*exponent*PI_HI,N)
    x2_lo = theta_lo**2//SCALE
    x2_hi = ceil_div(theta_hi**2,SCALE)
    lo = hi = term_lo = term_hi = SCALE
    for j in range(1,32):
        denom = SCALE*(2*j-1)*(2*j)
        term_lo = term_lo*x2_lo//denom
        term_hi = ceil_div(term_hi*x2_hi,denom)
        if j % 2:
            lo,hi = lo-term_hi,hi-term_lo
        else:
            lo,hi = lo+term_lo,hi+term_hi
        if j == 30:
            upper = hi
    # Orders 62 and 60 give the lower and upper alternating bounds.
    return lo,upper

# Enclosures of tr_N(S_T^3)/T, in millionths.
enclosures = (
    (-157946,-157945), (104576,104577), (155300,155301),
    (176960,176961), (-121696,-121695), (-67293,-67292),
    (-39574,-39573), (38271,38272), (106623,106624),
    (-64248,-64247), (-116715,-116714), (-64402,-64401),
)
literal_signs = []
lifted = {key:key[1] for key in branches}
modulus = p
need(sum(abs(a)+abs(b) for a,b in D.values()) == 4744)
for n,(lower,upper) in enumerate(enclosures,2):
    N = p**n
    T = 5*N//p
    low_sum = high_sum = 0
    for key,(weight,_) in branches.items():
        delta,_ = key
        w = lifted[key]
        diff = delta-8*w*w
        need(diff % modulus == 0)
        w += modulus*((diff//modulus)*pow(16*w,-1,p) % p)
        need(0 <= w < N and (8*w*w-delta) % N == 0)
        lifted[key] = w
        low,high = cos_bracket(w,N)
        if weight < 0:
            low,high = high,low
        low_sum += weight*low
        high_sum += weight*high
    modulus = N
    scale = SCALE*AMP_DENOM**3
    need(lower*scale < low_sum*10**6 <= high_sum*10**6 < upper*scale)
    need(lower*upper > 0)

    # Real-line fourth Taylor remainder divided by the cubic witness.
    if n <= 12:
        abs_lower = min(abs(lower),abs(upper))
        need(50000*N*T**3*4744**4*10**6
             < 4*abs_lower*10**80*AMP_DENOM**4)
        literal_signs.append("+" if upper < 0 else "-")
need("".join(literal_signs) == "+---+++--++")
print("interval-certified Taylor enclosures n=2..13 (millionths):", enclosures)
print("literal imaginary first-return signs n=2..12:", " ".join(literal_signs))
