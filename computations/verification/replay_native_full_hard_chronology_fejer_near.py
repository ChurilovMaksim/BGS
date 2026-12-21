#!/usr/bin/env python3
"""Exact finite algebra checks for the native near-biased Fejer inverse.

The analytic operator, trace-ideal, and fixed-tower estimates are proved
separately. This replay uses no spectrum and no floating point.
"""

from dataclasses import dataclass
from fractions import Fraction as F
import json


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


@dataclass(frozen=True)
class Z:
    re: F = F(0)
    im: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "re", F(self.re))
        object.__setattr__(self, "im", F(self.im))

    @staticmethod
    def from_value(x):
        return x if isinstance(x, Z) else Z(x)

    def __add__(self, other):
        y = Z.from_value(other)
        return Z(self.re+y.re, self.im+y.im)

    __radd__ = __add__

    def __neg__(self):
        return Z(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-Z.from_value(other))

    def __rsub__(self, other):
        return Z.from_value(other) + (-self)

    def __mul__(self, other):
        y = Z.from_value(other)
        return Z(self.re*y.re-self.im*y.im, self.re*y.im+self.im*y.re)

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = Z.from_value(other)
        t = self*y.conj()
        d = y.abs2()
        return Z(t.re/d, t.im/d)

    def __rtruediv__(self, other):
        return Z.from_value(other)/self

    def conj(self):
        return Z(self.re, -self.im)

    def abs2(self):
        return self.re**2+self.im**2


def inner(a,b):
    return a.conj()*b


def zpow(z,n):
    t = Z(1)
    if n < 0:
        n, z = -n, 1/z
    for _ in range(n):
        t *= z
    return t


def check_laurent():
    coeff_checked = 0
    for K in range(2,257):
        nums = [0]*(2*K-1)
        center = K-1
        for j in range(1,K):
            for l in range(1-j,j):
                nums[center+l] += (K-j)*(j-abs(l))
        require(6*nums[center] == K*(K*K-1), "k constant coefficient")
        require(12*sum(nums) == K*K*(K*K-1), "k coefficient sum")
        for l in range(1-K,K):
            i = center+l
            val = 2*nums[i]-(nums[i-1] if i>0 else 0)-(nums[i+1] if i+1<len(nums) else 0)
            require(val == (K*K if l==0 else 0)-(K-abs(l)), "far factor identity")
            coeff_checked += 1
    cot_checked = 0
    for j in range(1,257):
        # (z-1) times the sine-series identity, with the factor i/2 removed.
        A = {0:2, j:-1, -j:-1}
        D = {l:(1 if l==j else -1 if l==-j else 2 if l>0 else -2)
             for l in range(-j,j+1) if l}
        for l in range(-j,j+2):
            require(A.get(l,0)+A.get(l-1,0) == D.get(l,0)-D.get(l-1,0),
                    "cotangent Laurent identity")
            cot_checked += 1
    return coeff_checked, cot_checked


def check_scalar_splits():
    points = (Z(1),Z(-1),Z(0,1),Z(0,-1),Z(F(3,5),F(4,5)),
              Z(F(5,13),-F(12,13)),Z(-F(8,17),F(15,17)))
    samples = (Z(0),Z(F(1,3)),Z(F(2,5),F(1,3)),
               Z(F(3,10),-F(2,5)),Z(F(3,5),F(4,5)))
    checked = 0
    for K in (2,3,7,16):
        for lam in points:
            f = sum((zpow(lam,j) for j in range(K)),Z()).abs2()/K**2
            a = 1-f
            k = sum((F(K-j,K**2)*sum((zpow(lam,l) for l in range(j)),Z()).abs2()
                     for j in range(1,K)),F(0))
            require(Z(a) == -k*(1-lam)*(1-lam)/lam, "a=-lambda^-1 k(1-lambda)^2")
            far_at_one = Z(0) if lam == Z(1) else a/(1-lam)
            cot = Z(0) if lam == Z(1) else Z(0,1)*(lam+1)/(lam-1)
            require(cot.im == 0, "cotangent real")
            B = a*cot.re/2
            require(far_at_one == Z(a/2,B), "reactance sign")
            for z in samples:
                if z*lam == Z(1):
                    continue
                C = 1/(1-z*lam)
                C_f = f+a/(1-z*lam)
                C_n = f*z*lam/(1-z*lam)
                require(C==C_f+C_n, "split cancels exactly")
                require(C_f==f+far_at_one+(1-z)*k-(z-1)*(z-1)*k*lam/(1-z*lam),
                        "far linear correction and quadratic sign")
                Herglotz = (1+z*lam)/(1-z*lam)
                require(f+far_at_one+C_n==Z(F(1,2),B)+F(1,2)*f*Herglotz,
                        "positive-real interpolation")
                checked += 1
    return checked


def check_causal():
    checks, wrong_sign_separated = 0, 0
    for K in (2,3,7):
        S = F(K*K-1,6*K)
        for J in (F(1,2),F(2,3)):
            R = (1+J**2)/2
            for w in (Z(0,1),Z(F(3,5),F(4,5)),Z(-F(8,17),F(15,17))):
                for h in (2,4,8):
                    coeff = [Z(S+R)]+[J**2*zpow(w,n)-(S if n==1 else 0)
                                       for n in range(1,h)]
                    inverse = [1/coeff[0]]
                    for n in range(1,h):
                        inverse.append(-sum((coeff[i]*inverse[n-i]
                                            for i in range(1,n+1)),Z())/coeff[0])
                    f = Z(F(2,3),F(1,5))
                    a,b,resp,V,old_energy = Z(),Z(),Z(),Z(),F(0)
                    for j in range(h):
                        g = zpow(w,j)*f
                        last_a = a
                        a = (g+S*a-J*w*b)/(S+R)
                        b = w*b+J*a
                        exact = sum((inverse[n]*zpow(w,j-n)*f for n in range(j+1)), Z())
                        require(a==exact, "causal recurrence and analytic inverse")
                        energy = S*a.abs2()+b.abs2()
                        require(energy-old_energy+a.abs2()+S*(a-last_a).abs2()
                                == 2*inner(a,g).re, "passive energy identity")
                        old_energy = energy
                        resp += inner(g,a)
                        V += zpow(w,-j)*a
                        checks += 1
                    boundary = f.abs2()*sum(((h-n)*inverse[n]*zpow(w,-n)
                                            for n in range(h)),Z())
                    wrong = f.abs2()*sum(((h-n)*inverse[n]*zpow(w,n)
                                         for n in range(h)),Z())
                    require(resp==boundary==inner(f,V), "original Fejer dephasing")
                    wrong_sign_separated += int(boundary!=wrong)
                    require(zpow(w,1-h)*b==J*V, "resonant storage")
                    require(2*resp.re>=(F(1,h)+J**2)*V.abs2(), "finite storage inequality")
                    require(resp.abs2()<=4*f.abs2()**2/(F(1,h)+J**2)**2, "response bound")
    require(wrong_sign_separated>0, "boundary sign test is nondegenerate")
    return checks, wrong_sign_separated


def main():
    kernel, cot = check_laurent()
    scalar = check_scalar_splits()
    steps, orientation = check_causal()
    print(json.dumps({"laurent_convolution_coefficients":kernel,
                      "cotangent_coefficients":cot,
                      "far_near_scalar_checks":scalar,
                      "causal_energy_steps":steps,
                      "fejer_conjugation_distinguished":orientation},
                     sort_keys=True))


if __name__ == "__main__":
    main()
