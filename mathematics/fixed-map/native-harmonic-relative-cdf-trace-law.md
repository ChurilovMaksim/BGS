# Explicit positive trigonometric bracketing gives a quantitative compatible trace CDF and relative small-ball law

**Registry:** BGS-TRACE-1791. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Standalone strengthening of the immutable `native-harmonic-laguerre-gram-small-ball.md`**, SHA256 3959ac25ce5ed6810a2089b88b4a10e643493ca231e1f4904815aee56e26e01f. Use its already established exact Laguerre harmonic character and uniform polynomial Gram estimates for the actual compatible-deck trace squared modulus in the cumulative-gauge weak triangular corridor. This note does not modify that source. The new ingredient is a self-contained positive trigonometric convolution bracket with a shifted-kernel correction whose first absolute moment has no logarithmic loss. After its cosine polynomial is extended by a controlled tail, relative expectations of nonnegative polynomials give a distributional bound. No assumed native trace density, random matrix substitution, fixed physical τ, literal pin, or local eigenangle BGS result.

## 1. Statements

Keep N=41^n, r→∞ integral, X=Nβ², and the actual cumulative-gauge hypotheses of the stable Laguerre theorem (hence r=o(N^{1/6})), additionally X/log N→∞. Denote the actual compatible endpoint squared trace modulus by Z=|Tr V|². For every fixed a>0, uniformly h and m≥aN, and with fixed A>0 chosen sufficiently large below, there are constants C,c>0 independent of r,N,h,m,t such that with b=A floor(r/3),
\[
 \boxed{\left|\Pr_{h,m}(Z\le t)-(1-e^{-t})\right|
 \le C\left(e^{-t}\sqrt{t/r}+\frac1r\right),\quad 0\le t\le b,}             \tag{1}
\]
and the left side is ≤C e^{-cr} for t>b. Constants may depend on the fixed clock lower bound a and on the fixed native score, but not on t or r. In particular
\[
 \sup_{t\ge0,h,m\ge aN}|\Pr_{h,m}(Z\le t)-(1-e^{-t})|\le C r^{-1/2}.         \tag{2}
\]
For any t_N with 0<t_N≤1 and r t_N→∞, the sharper **relative** small-ball conclusion holds uniformly:
\[
        \frac{\Pr_{h,m}(Z\le t_N)}{1-e^{-t_N}}\longrightarrow1.             \tag{3}
\]
If 0≤t_N≤log r−ω_N with ω_N→∞ (whenever this interval is nonempty), then also the precise upper tail ratio \(\Pr_{h,m}(Z>t_N)/e^{-t_N}\to1\) uniformly. At the extreme small scale t~1/r we keep the earlier upper/small-ball estimates; no relative assertion there. Together with the already proved moment-tilt result, moderate log tails extend to thresholds polynomial in N. For X=(log N)^2 and r=⌊N^γ⌋ every 0<γ<1/6 is allowed by the gauge theorem. Thus, for example, (3) includes relative tiny probabilities at t_N=N^{-δ}, δ<γ<1/6, in the actual **conditional trace** law. These are not assertions about the unaveraged native spectrum or canonical signed BGS remainder.

## 2. Relative expectation for every nonnegative polynomial of degree ≤r

Let P be the actual compatible law of Z and E the unit exponential distribution on [0,∞), ordinary Lebesgue density e^{-x}. In the stable Laguerre theorem, the actual degree-sensitive harmonic rate and exact character equation yield \(|\mathbb E_P L_d|\le C q^d/d!\) for 1≤d≤r, q=N²e^{-c_a X}. Its polynomial-square bounds (2),(3), using ordinary Exp L² norm, give uniformly for deg p≤k,
\[
 \begin{split}
 |\mathbb E_P|p|^2-\mathbb E_E|p|^2|&\le C(e^{C' k q}-1)\mathbb E_E|p|^2,\
 |\mathbb E_P x|p|^2-\mathbb E_E x|p|^2|&\le Ck(e^{C' k q}-1)\mathbb E_E|p|^2
 \quad(2k+1\le r).                                                        \tag{4}
 \end{split}
\]
Here the first requires 2k≤r, and polynomials of degree zero may use k=1 once r≥3. q tends to zero faster than any inverse power of N by X/log N→∞.

The second line becomes a **relative weighted** norm estimate via a simple finite Laguerre Hardy bound. Write p=∑_{j=0}^k a_j L_j, a_{k+1}=0. The exact ordinary Laguerre tridiagonal multiplication identity (12) of the frozen proof gives
\[
 \mathbb E_E x|p|^2=\sum_{j=0}^k(j+1)|a_j-a_{j+1}|^2 .                   \tag{5}
\]
For each j, write a_j=∑_{i=j}^k(a_i−a_{i+1}); weighted Cauchy-Schwarz bounds
\[
 |a_j|^2\le\Big(\sum_{i=j}^k(i+1)^{-1}\Big)\mathbb E_E x|p|^2.
\]
Summing over j gives the exact factor ∑_{j=0}^k∑_{i=j}^k1/(i+1)=k+1. Therefore \(\mathbb E_E|p|^2\le(k+1)\mathbb E_E x|p|^2\). Inserting in (4), for all degrees with 2k+1≤r,
\[
 |\mathbb E_P x|p|^2-\mathbb E_E x|p|^2|
           \le C k(k+1)(e^{C' kq}-1)\mathbb E_E x|p|^2.                  \tag{6}
\]
With r q→0 this factor is O(r³q). The first relative error in (4) is no larger. These estimates do not require P to have a density.

Every real polynomial g of degree n≤r nonnegative on [0,∞) has a decomposition
\[
                     g(x)=|p(x)|^2+x|q_1(x)|^2,                          \tag{7}
\]
with complex coefficient polynomials of degrees ≤floor(n/2) and ≤floor((n−1)/2) respectively (the zero polynomial or constant case is immediate). Indeed G(t)=g(t²) is a real polynomial nonnegative on the entire real line. Every real root has even multiplicity, the nonreal roots occur in conjugate pairs and its leading coefficient is positive. Factoring these finite roots yields a complex polynomial f with deg f=n and G(t)=|f(t)|² on real t (select half the multiplicities of real roots, the upper-half-plane roots with their full multiplicities, and positive square root of the leading coefficient). Split f(t)=p(t²)+t q_1(t²); averaging |f(t)|² and |f(−t)|² cancels the cross term and yields (7), with the stated degree bounds. This is a polynomial identity on x≥0. Apply both relative positive norm estimates from (4),(6) termwise. Thus for **every** nonnegative real polynomial g of degree≤r, including N-dependent coefficients,
\[
 \boxed{|\mathbb E_P g-\mathbb E_E g|\le\varepsilon_N\mathbb E_E g,
             \qquad \varepsilon_N=C r^3 q_N=o(r^{-B})\quad\text{each fixed }B>0.}  \tag{8}
\]
All integrals finite at finite N for P (Z≤N²) and Exp. This is not a relative estimate for arbitrary signed polynomials: we will use positive majorants and positive differences.

## 3. Self-contained bounded degree trigonometric brackets with localized error

Take an integer K≥2 and normalized measure dμ=dθ/(2π) on the circle. Let d(θ) denote circular distance to zero in [0,π]. The Fejér polynomial is
\[
              F_K(\theta)=K^{-1}|\sum_{j=0}^{K-1}e^{ij\theta}|^2 .          \tag{9}
\]
It is nonnegative, even, real trigonometric degree K−1, normalized integral one by orthogonality. Its elementary sine representation gives
\[
 F_K(\theta)\le C K(1+K d(\theta))^{-2},\qquad
 F_K(\theta)\ge c K\ \text{if }d(\theta)\le1/K .                         \tag{10}
\]
For the upper bound use both F≤K and |sin(θ/2)|≥d(θ)/π on a principal representative, numerator ≤1. For the lower use sin(y)≥2y/π for y=Kd/2≤1/2, denominator sin(d/2)≤d/2 (at zero use continuity). In particular ∫F_K³dμ≥cK² from its lower value on an arc of length 2/K. The normalized even positive kernel
\[
               J_K=F_K^3/\int F_K^3d\mu                                  \tag{11}
\]
has integral one, degree 3(K−1), and from (10) the pointwise upper bound C K(1+K d(θ))^{-6}. Hence for every δ∈[0,π],
\[
                  \int_{d(u)\ge\delta}J_K(u)d\mu(u)
                            \le C(1+K\delta)^{-5}.                        \tag{12}
\]
Next use the even nonnegative polynomial
\[
 B_K(\theta)=K^{-2}\{F_K(\theta)^2+F_K(\theta+\pi/K)^2
                                  +F_K(\theta-\pi/K)^2\}.                \tag{13}
\]
It has degree≤2(K−1). There are fixed constants c,C>0 such that
\[
             c(1+K d(\theta))^{-4}\le B_K(\theta)
                                      \le C(1+K d(\theta))^{-4}.           \tag{14}
\]
For the upper bound apply (10) at all three arguments. If d(θ)≥2π/K then the two shifted distances are at least d(θ)/2 by circular triangle inequality; otherwise B≤3 is sufficient after enlarging the universal constant. For the lower choose θ∈[-π,π]. The unshifted and +shifted summands have numerators sin⁴(Kθ/2) and cos⁴(Kθ/2) in the exact formula F_K²/K²=sin⁴(Kθ/2)/(K⁴ sin⁴(θ/2)); their denominator factors obey |sin((θ+shift)/2)|≤(|θ|+π/K)/2. Thus each is bounded below by the corresponding sine/cosine numerator times c(1+K|θ|)^−4, except removable denominator zeros where continuity gives the same inequality. Since sin⁴+cos⁴≥1/2, the lower bound follows. This shifted correction avoids zeros of individual Fejér polynomials; both lower and upper estimates are needed. Integrating the pointwise upper bound gives
\[
               \int B_K\,d\mu\le C/K,\qquad
               \int d(\theta)B_K(\theta)d\mu\le C/K^2 .                   \tag{15}
\]
Both absolute moments are finite with the stated powers, unlike the first absolute moment of a single Fejér kernel.

For any θ0∈[0,π], let I(θ)=1_{d(θ)≤θ0} (closed arc, including singleton and whole circle). Let δ be distance to its nearest endpoint ±θ0. Away from the endpoints I is constant under any displacement of circular size <δ. Therefore
\[
            |(I*J_K)(\theta)-I(\theta)|\le C(1+K\delta)^{-5},              \tag{16}
\]
where convolution is normalized by μ and follows by (12). At the boundary the same bound follows from total mass one; for singleton arc the convolution is zero and only the singleton point requires that boundary bound, and for whole circle the difference is zero. By the lower estimate of (14), a fixed sufficiently large coefficient C_B, independent of K,θ0, gives pointwise brackets
\[
 S^\pm(\theta)=(I*J_K)(\theta)\ \pm C_B\{B_K(\theta-\theta_0)+B_K(\theta+\theta_0)\},
                    \qquad S^-\le I\le S^+ .                             \tag{17}
\]
These are even real trigonometric polynomials of degree D=3(K−1), uniformly bounded in supremum norm by an absolute C_0 (since I*J_K∈[0,1] and B≤3). Their exact nonnegative gap is 2C_B times the sum of the two localized correction kernels. Equations (14),(15) provide both its mass and first absolute moment bounds around the two endpoints. The construction is elementary and no external Selberg/Vaaler approximation theorem or unstated endpoint assumptions are used.

## 4. Cosine-to-polynomial map and controlled extension outside [0,b]

Choose K=floor(r/3), D=3(K−1)≤r eventually, b=A K with a fixed sufficiently large A (e.g. any large A≥100). For given 0≤t≤b choose θ0=arccos(1−2t/b). On θ∈[-π,π], x(θ)=b(1−cosθ)/2 lies in [0,b] and I(θ)=1_{x≤t}. Since S^± are even, they have real cosine coefficients α_j^± with |α_j^±|≤2C_0. Define their corresponding real polynomials
\[
              P^\pm(x)=\sum_{j=0}^D \alpha_j^\pm T_j(1-2x/b),             \tag{18}
\]
where T_j(cos θ)=cos(jθ) is the standard Chebyshev polynomial (recurrence T_{j+1}=2yT_j−T_{j-1}). On [0,b] these bracket 1_{x≤t} by (17). For x≥b, elementary recurrence or the hyperbolic-cosine formula gives |T_j(y)|≤(|y|+√(y²−1))^j on |y|≥1; with y=1−2x/b we obtain |T_j(y)|≤(4x/b)^j. Thus both |P^±(x)|≤C_1(D+1)(4x/b)^D for x≥b. Set the nonnegative tail polynomial
\[
 T(x)=C_1(D+1)(4x/b)^D,\qquad Q^+=P^++T,\quad Q^-=P^--T                 \tag{19}
\]
with C_1 large enough for that domination. These have degree≤D. On [0,b] their bracket follows since T≥0; outside b, Q^+≥0 and Q^-≤0, exactly bracketing 1_{x≤t}=0 for x>b. Hence on **all** [0,∞),
\[
 Q^-\le1_{x\le t}\le Q^+,qquad Q^+\ge0,\qquad Q^+-Q^-\ge0 .             \tag{20}
\]
No unresolved polynomial growth outside a compact approximation interval is hidden. In Exp expectation this tail costs exponentially little:
\[
 \mathbb E_E T=C_1(D+1)(4/b)^D D!
           \le C_1(D+1)(12/A)^D\le C e^{-cr}                             \tag{21}
\]
because D!≤D^D, D≤3K, A≥100, and D comparable to r eventually. On x≥b the gap Q^+−Q^-≤4T by the domination of each |P^±|, so its integral outside b is likewise negligible.

The gap on [0,b] from (17) is precisely the localized trigonometric gap plus 2T. Change variables to θ on the circle: for even f,
\[
 \int_0^b f(\theta(x)) e^{-x}dx=2\pi\int_{-\pi}^\pi f(\theta) w(\theta)d\mu(\theta),
 \qquad w(\theta)=\frac b4 |\sin\theta|\exp[-b(1-\cos\theta)/2].           \tag{22}
\]
This weight is even, periodic, Lipschitz with constant C b. To verify, a.e. differentiate absolute sin and exponential. The first term ≤b/4, second controlled by C b² sin²θ e^{-x(θ)}≤C b x(θ)e^{-x(θ)}≤C' b since sin²θ≤2(1−cosθ)=4x(θ)/b. The continuous endpoint/zero cusps preserve the Lipschitz bound by integration along circular arcs. At each ±θ0 its value is (1/2)√(t(b−t))e^{-t}≤C√(bt)e^{-t}. Hence by (15), for either endpoint,
\[
 \int B_K(\theta\mp\theta_0)w(\theta)d\mu(\theta)
                  \le C\{\sqrt{bt}e^{-t}/K+b/K^2\}.                       \tag{23}
\]
Use w(θ)≤w(±θ0)+Lip(w)d(θ∓θ0). Combining (17),(21)–(23) with b=A K and K comparable to r proves the exact integral gap bound
\[
                \Delta:=\mathbb E_E(Q^+-Q^-)
                               \le C(e^{-t}\sqrt{t/r}+1/r) .              \tag{24}
\]
The sines at t=0 or t=b can vanish, which only helps. This estimate carries the weight's dependence on threshold t, not a supremum density that would lose the tiny-threshold relative rate.

## 5. CDF comparison, global error and relative ranges

From (20), both Q^+ and G=Q^+−Q^- are nonnegative polynomials of degree≤r, so (8) applies to both. Although Q^- need not be nonnegative and may have large signed coefficients, Q^-=Q^+−G exactly. Let F_E(t)=1−e^{-t}. Under Exp, F_E≤E_E Q^+≤F_E+Δ and E_E G=Δ. Consequently
\[
 \begin{split}
 F_P(t)&\le\mathbb E_P Q^+\le(1+\varepsilon_N)(F_E(t)+\Delta),\\
 F_P(t)&\ge\mathbb E_P Q^-\ge(1-\varepsilon_N)\mathbb E_E Q^+
                   -(1+\varepsilon_N)\Delta
          \ge F_E(t)-\Delta-\varepsilon_N[F_E(t)+2\Delta].                \tag{25}
 \end{split}
\]
Since ε_N=o(1/r) and Δ uniformly bounded by (24), (25) proves (1). In particular the actual finite sample may have atoms at thresholds; the pointwise **closed-arc** bracketing applies even there, not only almost everywhere under a continuous measure.

For t>b=A K, use the previously proved uniform relative factorial moment M_r≤2r! for large N (also follows from (8) applied to x^r), and Markov. Since K≥r/4 eventually and A≥100,
\[
       \Pr_P(Z>t)\le 2 r!/t^r\le2(r/b)^r\le C e^{-cr}.
\]
Exp has tail e^{-t}≤e^{-b}. The two CDF errors above b are thus exponentially small. For t≤b the factor e^{-t}√t is bounded on [0,∞), so (1) gives (2). For t≤1, F_E(t)≥(1−e^{-1})t, hence the relative error in (3) is bounded by C[(rt)^{-1/2}+(rt)^{-1}]→0. For upper tails at t≤log r−ω_N with ω_N→∞, divide the CDF error in (1) by e^{-t}: it is ≤C[√(t/r)+e^t/r]→0. This proves both asserted relative ranges. The threshold t~1/r is not a relative asymptotic consequence of this approximation; the earlier two-sided small-ball comparison remains useful there.

**Audit and control targets.** All added approximation kernels and their moment orders are proved directly, so no external Selberg/Vaaler theorem or hidden citation identity is required. Narrow finite tests can check the shifted correction's lower/upper decay on a circle grid, finite trigonometric bracket inclusion at arbitrary arc endpoints, Chebyshev extension bound and exact Exp polynomial tail integral, the finite Laguerre Hardy sum, and exact exponent/relative threshold arithmetic. The analytic kernel pointwise estimates, polynomial factorization, exact degree-sensitive dynamic source, and distribution limit are not claimed fully Lean-formalized by such checks. No external novelty claim for Fejér/Jackson kernels, one-sided trigonometric approximation, or the real-polynomial square factorization.
