from collections import Counter
import json

tested = nontrivial = 0
for mod in (41**2, 41**3):
    root = next(t for t in range(17, mod, 41) if t*t % mod == 2)
    lam = (3+2*root) % mod
    for L in (8, 21, 45):
        xs = [pow(lam, i, mod) for i in range(L)]
        for a,b,y0,lag in ((1,1,1,0),(1,3,7,19),(1,-1,7,19),
                            (7,19,7,19),(5,5,1,1),(9,17,7,19)):
            ys = [(y0*pow(lam,lag+j,mod)) % mod for j in range(L)]
            ix = {x: pow(x,-1,mod) for x in xs}
            iy = {y: pow(y,-1,mod) for y in ys}
            f = Counter(((x+y)%mod,(a*ix[x]+b*iy[y])%mod) for x in xs for y in ys)
            score = sum(t*t for t in f.values())
            nontrivial += score > L*L
            if (a,b,y0,lag) == (1,1,1,0) and score < 2*L*L-L:
                raise ArithmeticError("swapped collisions lost")
            for x in xs[::max(1,L//4)]:
                for xx in xs[::max(1,L//4)]:
                    d = (xx-x)%mod
                    for y in ys[::max(1,L//4)]:
                        yy = (y-d)%mod
                        if yy not in iy:
                            continue
                        label = (a*ix[x]+b*iy[y]-a*ix[xx]-b*iy[yy])%mod == 0
                        polynomial = d*(a*y*yy-b*x*xx)%mod == 0
                        if label != polynomial:
                            raise ArithmeticError("collision equivalence")
            tested += 1
if tested != 36 or nontrivial < 6:
    raise ArithmeticError("missing fixture")
print(json.dumps({"scope":"small exact collision fixtures","checked":tested,"nontrivial":nontrivial},sort_keys=True))
