#!/usr/bin/env python3
import json
import math
import random

if not __debug__:
    raise SystemExit('FAIL CLOSED: optimized Python is forbidden')

import mpmath as mp
import numpy as np


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def main():
    mp.mp.dps = 50
    rng = random.Random(93811)
    maxlow = 1e9
    maxup = [0.0, 0.0, 0.0]
    maxpair = 0.0
    cases = 0
    for N in (31, 101, 1009, 10007):
        for b in (1.0, 2.0, N/16, N/4):
            if b < 1:
                continue
            for ar in (.002, .1, .49):
                a = b*ar
                n = mp.mpf(N)
                c = mp.pi/n
                kappa = 2*c
                Ap = mp.cosh((b+a)/n)
                Am = mp.cosh((b-a)/n)

                def dc(t):
                    return abs((float(t)+N/2)%N-N/2)

                def G(t):
                    z = kappa*mp.mpf(t)
                    s, C = mp.sin(z), mp.cos(z)
                    d1, d0 = Ap-C, Am-C
                    diff = (Am-Ap)/(d1*d0)
                    g = mp.log(d1/d0)
                    gp = kappa*s*diff
                    gpp = kappa*kappa*(C*diff-s*s*diff*(1/d1+1/d0))
                    return g, gp, gpp

                def K(t):
                    return c*mp.cot(c*mp.mpf(t))

                def K0(t):
                    d = dc(t)/b
                    if d <= .25:
                        return mp.mpf('0')
                    if d >= .5:
                        return K(t)
                    u = (d-.25)/.25
                    return K(t)*(3*u*u-2*u*u*u)

                for _ in range(125):
                    ti = rng.uniform(-N/2, N/2)
                    mode = rng.randrange(4)
                    if mode == 0:
                        tj = rng.uniform(-N/2, N/2)
                    elif mode == 1:
                        tj = ti+rng.choice((-1,1))*10**rng.uniform(-11,-1)*b
                    elif mode == 2:
                        ti = rng.uniform(-b,b)
                        tj = rng.uniform(-N/2,N/2)
                    else:
                        ti = N/2-rng.uniform(1e-10,b*.2)
                        tj = -N/2+rng.uniform(1e-10,b*.2)
                    if abs(ti-tj)%N < 1e-14:
                        continue
                    Ai, Aj = 1+dc(ti)/b, 1+dc(tj)/b
                    gi,gpi,gppi = G(ti)
                    gj,gpj,gppj = G(tj)
                    maxlow = min(maxlow,float(gi*b*Ai**2/a))
                    for j,val in enumerate((gi,gpi,gppi)):
                        maxup[j] = max(maxup[j],float(abs(val)*b**(1+j)*Ai**(2+j)/a))
                    T = K(ti-tj)*(gpi-gpj)-gpi*K0(-tj)-gpj*K0(-ti)
                    maxpair = max(maxpair,float(abs(T)*b**3*Ai**2*Aj**2/a))
                    cases += 1
    require(cases == 6000, 'coverage')
    require(maxlow > 0.01 and max(maxup) < 1000 and maxpair < 1000, 'scaled screening stress')
    maxext = -1e100
    maxdrift = -1e100
    blocks = 0
    for N in (11,29,101):
        for _ in range(100):
            x = np.array(sorted(rng.uniform(0,N) for _ in range(N)))
            r = rng.randint(2,N)
            a = rng.randrange(N)
            y = np.r_[x[a:],x[:a]+N]
            z = y[:r]
            ds = z-z.mean()
            ex = 0.0
            for v in y[r:]:
                val = float(np.sum(ds*(math.pi/N)/np.tan(math.pi*(z-v)/N)))
                require(val <= 1e-7*max(1,r*N), 'external covariance')
                maxext = max(maxext,val)
                ex += val
            internal = sum(2*(z[j]-z[i])*(math.pi/N)/math.tan(math.pi*(z[j]-z[i])/N) for i in range(r) for j in range(i+1,r))
            drift = r-1+internal+2*ex
            require(drift <= r*r+1e-7*max(1,r*N), 'block Ito drift')
            maxdrift = max(maxdrift,drift/(r*r))
            blocks += 1
    require(blocks == 300, 'block coverage')
    print(json.dumps({'screened_pair_cases':cases,'scaled_g_lower_min':maxlow,'scaled_derivative_max':maxup,'scaled_pair_max':maxpair,'circular_blocks':blocks,'maximum_external_covariance':maxext,'max_drift_over_r2':float(maxdrift)},sort_keys=True))


if __name__ == '__main__':
    main()
