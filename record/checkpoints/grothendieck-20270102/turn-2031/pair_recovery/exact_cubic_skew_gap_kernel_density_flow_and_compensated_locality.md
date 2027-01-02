# Exact exceptional cubic skew: cyclic gap asymmetry, density-flow derivative and compensated locality

This is an exact deterministic spectral identity and a sharper formulation of the outstanding **directional** signed problem, not an evaluation of the native BGS cubic or of J2. The complete Weyl sewing theorem controls a full frame, whereas the exceptional scalar below has an independent third-order reflection-sensitive content.

## 1. Exact finite triple-gap kernel

For any N-point circular spectrum (with multiplicities allowed), write theta_i, p_m=sum_i exp(i m theta_i), r in (0,1), and

    D(x)=1-2r cos(x)+r²,
    P(x)=(1-r²)/D(x), H(x)=2r sin(x)/D(x),
    F_i=N^-1 sum_{m>=1} r^m p_m exp(-im theta_i)
       = (P_i-1+i H_i)/2,

where P_i=N^-1 sum_j P(theta_j-theta_i), H_i=N^-1 sum_j H(theta_j-theta_i). The geometric series is absolutely convergent at each finite N. Let

    C_r=N^-3 sum_{m,n>=1} r^(m+n) p_m p_n conjugate(p_(m+n))
       =N^-1 sum_i F_i².

Since H is odd, sum_i H_i=0. Thus

    Im C_r=(2N)^-1 sum_i P_i H_i.                                  (1)

Repeated-index contributions to the expansion of (1) vanish after summing: H(0)=0, and the remaining repeated factors are odd by exchanging the two distinct labels. For each unordered triple {a,b,c}, put x=theta_b-theta_a, y=theta_c-theta_b, z=theta_a-theta_c. Its six ordered contributions are

    S=P(x)(H(y)-H(z))+P(y)(H(z)-H(x))+P(z)(H(x)-H(y)).

This expression is invariant under relabeling the three points (the oddness of H compensates reversal of the oriented triangle). Substitution gives

    S= -4r²(1-r²) [sin(x-y)+sin(y-z)+sin(z-x)]/[D(x)D(y)D(z)]
     = 16r²(1-r²) sin((x-y)/2) sin((y-z)/2) sin((z-x)/2)
                     /[D(x)D(y)D(z)].

The last step uses alpha+beta+gamma=0 for the three differences. This formula is independent of the lifts of the theta labels. Consequently the **exact** finite skew is

    Im C_r= (8r²(1-r²)/N³) sum_{a<b<c}
           sin((x-y)/2) sin((y-z)/2) sin((z-x)/2)
                 /[D(x)D(y)D(z)].                                (2)

The effect is an oriented disparity of three successive circular gaps, not a function of pair correlation alone. Global reflection reverses it. A triangle with equal cyclic gaps, or with any two oriented gaps congruent modulo 2pi, has zero contribution. This is not a generic smallness estimate: if one pair is close but the third remote in unfolded units, the kernel can have a 1/d tail. In particular neither the complete-frame real quadratic nor a two-point intensity can replace (2).

## 2. Exact shape derivative at the natural microscopic scale

Set r=e^(-s/N), s>0, and write

    E_N(theta)=N^-1 sum_{i<j} log D(theta_j-theta_i).

Consider the finite, frozen-height density flow with initial velocity

    dtheta_i/dt |_(t=0) = P_i/N.

No change of the parameter r is made. Differentiating the smooth potential, including at a repeated eigenphase, gives

    partial_{theta_i} E_N = -H_i.

Therefore

    d E_N(theta(t))/dt |_(t=0)
       = -N^-1 sum_i P_i H_i = -2 Im C_r.                         (3)

This is the sharp next directional condition for the unrestricted Abel cubic skew: microscopic pair-energy stationarity under the **native spectrum-dependent Poisson-density transport** is equivalent to disappearance of the skew at that height. Neither stationarity under a common scalar shift (identically true for any spectrum), nor stability under operator-norm o(1) perturbations, supplies (3). A physical derivation of this specific flow's stationarity, e.g. through a genuine signed phase-space current, would be new information. This identity does not assert such invariance.

## 3. A rigorous local reflection witness via compensation at two heights

For fixed positive s,t,u,v define F^s as in section 1 with r_s=e^(-s/N), and

    K_N(s,t;u,v)=N^-1 sum_i Im[(F_i^s-F_i^t)(F_i^u-F_i^v)].
                                                    (4)

Equivalently it is the unrestricted cubic with weights (r_s^m-r_t^m)(r_u^n-r_v^n), or

    K_N=(2N)^-1 sum_i [(P_i^s-P_i^t)(H_i^u-H_i^v)
                      +(P_i^u-P_i^v)(H_i^s-H_i^t)].

Use unfolded angular difference d=N dist(theta,2pi Z), and constants allowed to depend on the four fixed heights. The exact identities

    H_r(theta)=sin(theta)/(cosh(s/N)-cos(theta)),
    P_r(theta)=sinh(s/N)/(cosh(s/N)-cos(theta))

show uniformly for all N>=1

    N^-1 |P^s(theta)-P^t(theta)| <= C (1+d)^-2,
    N^-1 |H^s(theta)-H^t(theta)| <= C (1+d)^-3.                   (5)

For the second, subtract the exact denominators: cosh differences are O(N^-2), each denominator is bounded below by c(N^-2+dist²), and |sin(theta)|<=dist. The first is immediate by bounding each positive P.

Divide the circle into N consecutive equal bins I_j and let n_j count labels in I_j, j modulo N. Let B_3=N^-1 sum_j n_j³. Expand (4) as a triple sum, and truncate by retaining only terms where both actual distances from the base label are at most R in unfolded angular units. Then

    | K_N - K_N^(R) | <= C B_3/(1+R),                             (6)

uniformly in N,R>=1 (if R exceeds the circular diameter, the error is zero). Proof: if base label in I_j and other labels in I_(j+a),I_(j+b), the two normalized kernels are bounded by summable sequences C(1+|a|_circ)^-2 and C(1+|b|_circ)^-3. For each a,b the number of ordered triples is sum_j n_j n_(j+a) n_(j+b), at most sum_j n_j³ by Hölder. If a physical distance exceeds R, the corresponding cyclic bin distance exceeds cR-C; the first sequence tail is O((1+R)^-1) and the second O((1+R)^-2). Multiply the other full summable norm, sum both tails, and apply the same proof to the exchanged terms. This is a genuine uniform absolute estimate for the doubly compensated statistic; it avoids a false absolute summability assertion for the uncompensated H_r tail.

As a consequence, a sequence with uniformly integrable local cubic counts in the common-uniform-origin laws, and weak subsequential local limit invariant under reflection, has K_N->0. For a fixed R, express the rooted triple sum as an ordinary uniform-origin expectation by integrating the base point over a fixed compact test function of integral one in unfolded coordinates (the circle translation average exactly counts labels); all participating labels then lie in a bounded window. The truncated kernel can first be chosen continuously with a soft boundary and bounded on the finite window, and its expectation converges by uniform integrability of the cube of that window's count. The limiting odd statistic vanishes by reflection. The count cube assumption bounds B_3 uniformly, so (6) removes the truncation. No claim follows under mere weak count tightness or from pair UI alone.

The compensated witness measures an actual local signed three-point asymmetry with explicit summable tails. It is not the full original scalar. In particular, proving that (4) tends to zero still requires genuine native reflection information, and recovering the original untempered C_r would require separate far Hilbert-gauge or height-boundary control. The original source uses more general clock weight w_(M,m), for which the simple factorizable Abel identity (1) need not apply directly. No unlicensed replacement of the physical clock profiles is made.

## 4. Why full contact sewing is not yet a mechanism for (2)

The full exact Weyl identity sums all N² relative labels. The scalar C_r singles out the identity label. First-entry FUP can re-root ordinary cyclic words at a prescribed local ball; it cannot re-root a marked Weyl chord to that ball while keeping the same Weyl matrix. Algebraically moving W_k to date a changes it to U^{-a}W_kU^a. A sum over entry histories thus creates a transformed marked family, not the original orthogonal Weyl system. The chronological telescope at identity k=0 is exact, but treating this equality as uniform mark equivariance would silently discard the relative endpoint factor. Thus simultaneous positive localization and complete stationary sewing do not imply (2) or (3). The necessary new information is native directional covariance; source positive norms or full-grid HS estimates alone cannot distinguish the two reflected spectra.

All statements above have exact finite proof. The reduced local-witness result is deliberately distinguished from the canonical J2 target and from the actual corrected W6 clock arrays.
