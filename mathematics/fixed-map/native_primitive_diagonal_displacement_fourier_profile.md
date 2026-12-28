# Actual equal-clock primitive diagonal displacement: nonuniform convolution law and uniform Fourier profile

**Companion to BGS-TRACE-1950.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to the actual primitive reroot displacement entropy threshold.** Keep N,m,L, exact W6 rooted coefficients β, primitive labels P_m, probability ν_m=|β|²/Z_m, actual structural area equilibrium μ on the bare torus, and exact same-geometric-primitive opposite-sign displacement mass \(\mathcal D_m(a)\) of all nonzero cyclic lags as in the preceding theorem. Add the exact zero-lag mass: let
\[
        D_m(a)=Z_m 1_{a=0}+\mathcal D_m(a),\quad
        Z_m=\sum_{x\in P_m}|\beta(x)|^2=1+O(e^{-cm}),
        \quad \bar\mu_m=D_m/(m Z_m).
\]
All objects are literal native equal-clock primitive W6 products, not phase marks or a synthetic root probability. Let \(e(t)=e^{2\pi it}\) and ordinary finite group Fourier value \(\widehat D_m(n)=\sum_{a\in G_m}D_m(a)e(-n\cdot a)\) for any integral frequency \(n\in\mathbb Z^2\), restricted to G_m. Let \(z_n=\int e(-n\cdot x)d\mu(x)\). There is a fixed c_*>0 (depending only on actual map) such that uniformly N<m<2N and \(1+|n|\le e^{c_* m}\),
\[
           \boxed{\quad \widehat D_m(n)=m Z_m|z_n|^2+O(1+\log(2+|n|)),
                              \qquad \widehat D_m(n)\ge0 .\quad}       \tag{1}
\]
Here n=0 is exactly \(m Z_m\) without error. In particular for polynomial frequency families the absolute Fourier error is logarithmic on Heisenberg clocks. With fixed frequencies this is an O(1) diagonal profile after the factor m. Both all-lag and normalized nonzero-lag diagonal displacement probabilities converge weakly on the bare torus to \(\mu * \check\mu\), convolution with reflected measure. This limit is **not uniform Haar** at the literal coupling, since the actual affine-normalizer Fourier anchors establish nonzero \(z_{e_1}\). Such diagonal phase-space nonuniformity is compatible with, but gives no evaluation of, the quantum local point statistics problem.

## 1. Exact autocorrelation representation without action approximation

For every primitive x its m rooted shifts are distinct, and the exact sector coefficient β is cyclically invariant. The single same-primitive pair (x,L^j x) has displacement \(L^j x-x\) and signed opposite-sign weight |β(x)|², for each j including zero. Thus
\[
       \widehat D_m(n)=Z_m\sum_{j=0}^{m-1}
                 \int f_n(L^j x)\overline{f_n(x)}d\nu_m(x),
                \qquad f_n(x)=e(-n\cdot x).
\]
By cyclic L-invariance of the exact root weights, re-rooting and summing over a second cyclic index gives the positive identity
\[
       \boxed{\quad \widehat D_m(n)=m Z_m\mathbb E_{\nu_m}
               \left|\frac1m\sum_{j=0}^{m-1}f_n(L^j x)\right|^2.\quad}  \tag{2}
\]
Equivalently each whole primitive orbit contributes its actual squared coefficient times the square modulus of its rooted Fourier sum. Equation (2) is exact even at large integer frequency and does not replace the true relative phases of different primitive orbits; it merely uses cyclic invariance within each diagonal orbit. The argument includes repeated cyclic lag zero separately.

## 2. Uniform native diagonal expectation and correlation bounds

The maintained `weighted_periodic_equidistribution.md` gives, for fixed physical Hölder exponent α>0, normalized exact inverse determinant periodic measure converging to area with error \(C e^{-c_0m}\|a\|_{C^\alpha}\), uniformly over all observables of that norm, for either map orientation. The actual primitive diagonal W6 weights are comparable to the true normalized inverse determinant measure with uniform relative O(1/N) in this band: actual root modulus equation (4) of `physical_primitive_diagonal_phase_modulus_joint_20261208.md` gives |β|²=exp(−S_m φ)(1+O(1/N)); inverse determinant is exp(−S_m φ)(1+O(e^{-c m})) since the expanding multiplier is ≥e^{c m}. Removing all imprimitive roots from the positive determinant probability costs O(e^-cm): their count ≤m e^{H m/2}, each weight \(\le e^{-(H-\kappa)m}\) with \(\kappa\ll H\) in the actual fixed map. The same holds for true primitive diagonal weight normalization. Passing through the actual structural conjugacy \(H_{\rm st}\) from bare L to physical F, with inverse Hölder exponent α chosen positive, yields for every bounded bare a whose physical version \(a\circ H_{\rm st}^{-1}\) is Hölder
\[
  \left|\int a\,d\nu_m-\int a\,d\mu\right|
       \le C N^{-1}\|a\|_\infty+C e^{-c_0'm}\|a\circ H_{\rm st}^{-1}\|_{C^\alpha}.\tag{3}
\]
We use only this O(N^-1) relative modulus precision for the exact phase profile. This is not a trace-scale approximation of absolute single-amplitude sums.

The actual equilibrium μ has mixing finite Gibbs code and exponential relative mixing for separated cylinders, as used in the maintained stationary near-pair estimates and affine-normalizer theorem. For clarity derive the needed two-point correlation tail uniformly in n. A radius-\(\lfloor t/3\rfloor\) cylinder approximation of f_n in the coding has sup error ≤\(C (1+|n|)e^{-c t}\) by Hölder coding of the bare torus and the Lipschitz bound for f_n. Its centered version remains bounded by two. The two cylinder observables at times 0,t have disjoint windows with gap ≥t/3 for large t; relative mixing gives product-centered covariance O(e^-c't) uniformly in their values and window lengths. Difference from the exact centered observables costs their sup approximation error. Together with the trivial constant bound on covariance for all t we have
\[
 |\operatorname{Cov}_{\mu}(f_n(L^t\cdot),\overline{f_n})|
             \le C\min(1,(1+|n|)e^{-c_1|t|}).                            \tag{4}
\]
Here stationarity permits negative t. Consequently the sum of absolute covariances over all t is \(O(1+\log(2+|n|))\), simply by splitting before and after t≈c_1^-1 log(2+|n|). For the forward time average \(A_R(x)=R^{-1}\sum_{j=0}^{R-1}f_n(L^j x)\), this gives
\[
                  \mathbb E_\mu |A_R-z_n|^2
                         \le C(1+\log(2+|n|))/R.                       \tag{5}
\]
No fixed-time approximation of n by a bounded frequency is needed for this estimate, though the eventual ratio is most useful for polynomial n.

## 3. Periodic averaging at macroscopic length without loss of Hölder uniformity

Because each root is m-periodic, for any integer R≤m and any x∈P_m, \(A_m(x)=m^{-1}\sum_{u=0}^{m-1}A_R(L^u x)\) by counting the same R cyclic windows. Jensen for squared modulus and cyclic invariance of ν_m imply
\[
                     \mathbb E_{\nu_m}|A_m-z_n|^2
                           \le\mathbb E_{\nu_m}|A_R-z_n|^2 .             \tag{6}
\]
Take R=\(\lfloor b m\rfloor\) with a fixed sufficiently small b>0. The physical Hölder norm of f_n∘H_st^-1 is O(1+|n|), since inverse conjugacy is fixed Hölder. Composing with at most R steps of the actual smooth physical F increases a fixed Hölder seminorm by at most e^{C R}, with C fixed. Time averaging and taking the modulus square of the centered bounded function cost only constant factors: sup≤2 for A_R−z_n, so its squared modulus has Hölder norm at most C(1+|n|)e^{C R}. Thus applying (3) to |A_R−z_n|² and choosing b,c_* small enough that \(C b+c_*<c_0'/2\), for \(1+|n|\le e^{c_* m}\) gives
\[
        \mathbb E_{\nu_m}|A_R-z_n|^2
             \le C(1+\log(2+|n|))/m+C/N+Ce^{-c_0'm/2} .                 \tag{7}
\]
This is a fixed observable periodic EQ inequality applied with its proved norm-uniform exponential dependence, not a long-time quantum Egorov estimate. Crucially R may be proportional to m on the *classical* periodic law as long as its Hölder norm growth is absorbed in (3). For the mean of A_m, cyclic invariance gives \(\mathbb E_{\nu_m}A_m=\nu_m(f_n)\). Apply (3) directly to f_n (no growth in R), yielding \(|\nu_m(f_n)-z_n|\le C/N+Ce^{-c_0'm/2}\) in the same frequency range. Hence
\[
  \mathbb E_{\nu_m}|A_m|^2=|z_n|^2
           +2\operatorname{Re}(\overline z_n(\nu_m(f_n)-z_n))
           +\mathbb E_{\nu_m}|A_m-z_n|^2
          = |z_n|^2+O((1+\log(2+|n|))/m+N^{-1}).
\]
Together with exact (2) and m\(\asymp N\) proves (1); no square-root loss from a crude Cauchy bound on the linear term. In particular at fixed n the Fourier coefficients of probability \(\bar\mu_m\) tend to |z_n|², those of \(\mu*\check\mu\). Trigonometric polynomials are dense in continuous torus functions and these are probabilities, giving weak convergence; removal of zero lag costs ≤1/m in total variation. The maintained literal area Fourier anchor z_{e1}≠0 (actual τ nonzero and the controlled Taylor term in the affine-normalizer proof) makes this convolution's nonzero harmonic strictly positive, proving nonuniformity. No uniformity at all residues of the exponentially large G_m is claimed; each frequency is an ordinary integer representative in the indicated range.

## 4. A precise signed residual identity and its one-sided Fourier constraint

Define the actual primitive autocorrelation
\[
       C_m^{\rm prim}(a)=\sum_{x\in G_m}\beta_{\rm prim}(x+a)
                                  \overline{\beta_{\rm prim}(x)},
\]
putting β zero outside P_m. Subtract the same-primitive diagonal D_m to define R_m=C_m^{prim}−D_m, the actual ordered pairs on distinct primitive geometric orbits. Then the exact finite Fourier identity is
\[
  \widehat R_m(n)=\left|\sum_{x\in P_m}\beta(x)e(-n\cdot x)\right|^2
                                -\widehat D_m(n).                        \tag{8}
\]
The first term is a nonnegative primitive twisted trace square (not automatically the full physical twisted trace because imprimitive roots were removed). Equations (1),(8) imply the actual one-sided bound
\[
    \widehat R_m(n)\ge -m Z_m|z_n|^2-C(1+\log(2+|n|)) .                    \tag{9}
\]
In particular for any mode with z_n=0, the negative part of this signed Fourier residual is at most O(1+log(2+|n|)) at that mode, while at n=0 the diagonal is exactly m Z_m. This is a true Fourier-space constraint on distinct-primitive signed interference, not an upper bound or an asymptotic evaluation of the twisted first term. No estimate is transferred to arbitrary displacement-dependent selections or to the full unmarked pin, which may contain cross terms involving imprimitive roots and whose zero Fourier residual still needs a phase-sensitive cancellation estimate. The conjunction of this profile with the preceding entropy law identifies the actual dense nonuniform diagonal mass that a full signed proof must respect; it does not determine the needed canonical compensation −4/3.
