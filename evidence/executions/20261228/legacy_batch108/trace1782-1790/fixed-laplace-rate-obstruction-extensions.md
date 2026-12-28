# Weak diffuse reference and fixed smooth-test rate extensions

**Companion to BGS-TRACE-1786.** Weak diffuse reference and fixed smooth super-exponential rate extension, under their separate hypotheses; analytic scope and independent counterexample boundary in receipt.

Companion to `fixed-laplace-generic-rate-obstruction.md` SHA256 99c2d547c3cfb6a823e272e5cdbe73966fd21780e69e5f538e0ec62a0cc18b11 (frozen). Same deterministic circle setup, envelope and uniform-origin law P_N. No alteration of that source. Part A removes the local-TV convergence premise for diffuse references. Part B obtains a separate, weaker rate obstruction for actual fixed smooth tests, with explicit order of the possible Fourier frequencies. Neither gives failure of weak Sine limits or excludes polynomial control for smooth tests.

## A. Weak diffuse reference instead of local total variation

The full conclusions (2)–(3) of the frozen continuous-test theorem hold for any comparison Q_N with the following weaker three assumptions:

1. At each finite dimension, the law of the ordered positions on every positive-count event in K is absolutely continuous with respect to the corresponding Lebesgue measure. No uniformity of densities or count moments is required.
2. Along at least one infinite subsequence, Q_N converges weakly to a point-process restriction Q that has no endpoint atoms and has positive probability of two or more labels in the interior of K. Multiplicities in Q are allowed.
3. P_N is the same deterministic, randomly rooted circle array as before.

In particular Q_N⇒Sine(2) weakly suffices for diffuse finite-volume Gibbs or CUE references. The main theorem's separate local-TV hypothesis does not require the finite Q_N to be diffuse, whereas this variant does.

**Proof.** From the given weak-convergence subsequence select a further subsequence on which P_N⇒P using the frozen tightness argument, so P has no endpoints. If P≠Q, the exact analytic-line Laplace separation proof of §4 applies with Q replacing S; bounded continuous Laplace observables converge at fixed parameters for both laws. If P=Q, pick any base parameter f0 and any small t>0 fitting in its given open ball. The synchronized high-frequency sequence (4) at each fixed N gives the coherent limit H_t(P_N) of §2. By assumption 1 the very same fixed-N Riemann-Lebesgue proof of §3 now applies to Q_N, giving the independent-mark limit
\[
 J_t(Q_N)=\mathbb E_{Q_N}\exp\big(-\langle \psi f_0-\log I_0(t\psi),\xi\rangle\big).
\]
Both H_t and J_t are bounded continuous weak functionals in their argument law: for J_t use \(0\le \log I_0(t\psi)\le t\psi\le\psi f_0\). Thus H_t(P_N)−J_t(Q_N)→H_t(Q)−J_t(Q)>0, by the strict I0 covariance inequality and the limit's positive two-label probability. This holds even if Q itself has multiplicities. At each fixed N choose a sufficiently high synchronized frequency to approximate both finite-law mark limits to any positive tolerance. Then every parameter ball admits the same positive discrepancy lower bound along the chosen infinite subsequence. The Baire argument is literally unchanged. ∎

No finite absolute-continuity hypothesis can be deleted from this proof without another argument: Q_N=P_N would trivially defeat any discrepancy conclusion. Likewise if only a common vacuum limit were accessible, the strict two-mark separation could disappear.

## B. A fixed smooth Laplace test cannot universally have a super-exponential rate

Fix a smooth envelope ψ compactly supported on K, strictly positive in its interior, zero at the endpoints with all derivatives there. Let \(\mathcal U_\infty=\{f\in C^\infty(K,\mathbb R):\min f>0\}\) in its usual Fréchet topology (uniform convergence of all derivatives on K). The extrapolated test ψf is smooth and compactly supported on the line. Let Q_N have local TV distance to Sine(2) tending to zero, as in the main theorem. For any countable list of positive rates \(r_N^{(j)}\) with
\[
 \frac{-\log r_N^{(j)}}{N}\longrightarrow+\infty,
                                                                            \tag{10}
\]
a residual subset of \(\mathcal U_\infty\) satisfies (2) for the corresponding **fixed smooth** tests. The same proof works in any fixed finite C^m(K) Banach topology for m≥1. For C^0 use the stronger arbitrary-rate result of the main theorem. The claim (10) is about rates faster than every exponential in matrix dimension N, not about exponential rates in tower level n=log_41 N.

### B.1 Uniform normalized second differences

Use a weakly convergent subsequence of P_N as before. If P≠S, the analytic-line nonvanishing proof extends without change to every C^∞ open ball: smooth compact test parameters determine the laws, by approximation on compact interior subintervals, and the interpolation line between any two smooth parameters is continuous in the Fréchet topology. Hence there exists a fixed smooth parameter in each ball with nonzero limiting discrepancy. Suppose P=S.

Choose a base f0 inside any given smooth parameter ball B. There exist integer m≥1 and η>0 such that any f with \(\max_{0\le j\le m}\|\partial^j(f-f_0)\|_\infty<\eta\) lies in B (and remains positive). For a real frequency h let \(Z_h(\xi)=\langle\psi(x)\cos(hx),\xi\rangle\), \(A=\langle\psi f_0,\xi\rangle\), \(B_1=\langle\psi,\xi\rangle\), and c=min f0>0. For \(0<t\le c/2\), define
\[
 D_{t,h}(P)=\frac{L_P(f_0+t\cos(h\cdot))+L_P(f_0-t\cos(h\cdot))-2L_P(f_0)}{t^2}.
\]
This is the expectation of \(e^{-A}2[\cosh(t Z_h)-1]/t^2\). Since \(|Z_h|\le B_1\), \(A\ge cB_1\), Taylor's remainder yields uniformly for all finite-count configurations and all h,
\[
 |D_{t,h}(P)-\mathbb E_P e^{-A}Z_h^2|\le C_c t^2,\qquad
 |D_{t,h}(P)-D_{t,h}(Q)|\le C_c\|P-Q\|_{\rm TV}.                           \tag{11}
\]
Indeed the pointwise first error is bounded by an absolute constant times \(t^2 B_1^4 e^{-(c-t)B_1}\); the normalized integrand itself is uniformly bounded by a constant times \(B_1^2 e^{-(c-t)B_1}\). Both are bounded by finite constants depending only on c. Thus no uncontrolled factor t^{-2} accompanies replacement of Q_N by S in (11).

For fixed Sine target, on each count event Riemann-Lebesgue gives
\[
 \mathbb E_S e^{-A} Z_h^2\longrightarrow\tfrac12\mathbb E_S e^{-A}\sum_{x\in\xi}\psi(x)^2\quad(h\to\infty).                          \tag{12}
\]
Expand the square and use the cosine-product identity for distinct positions and the squared cosine identity for the same position; domination by the bounded \(e^{-A}B_1^2\) justifies count-tail truncation. Define the strictly positive constant
\[
 d=\tfrac12\mathbb E_S e^{-A}\left(B_1^2-\sum_{x\in\xi}\psi(x)^2\right)>0.  \tag{13}
\]
The proof of strictness is the same positive two-label event as before.

### B.2 Quantified synchronization with a uniform lower frequency

At each dimension choose the integer frequency k in the arithmetic progression of multiples of \(s_N=\lceil H N\rceil\), where H is any sufficiently large fixed constant. Apply simultaneous pigeonhole approximation with Q subdivisions per coordinate to the phases \(s_N x_{j,N}/N\) directly. For integer Q depending only on the desired fixed alignment precision δ, obtain
\[
 k=s_N q,\quad 1\le q\le Q^N,\qquad
 \max_j|e^{2\pi i k x_{j,N}/N}-1|\le 2\pi/Q\le\delta .                    \tag{14}
\]
In particular \(h=2\pi k/N\) satisfies \(2\pi H\le h\le2\pi(H+1)Q^N\).

At each origin s, the synchronized cosine sum differs from \(B_1(s)\cos(hs)\) by at most δ B_1(s). Thus \(e^{-A}\) times their squared difference in value is bounded by \(2\delta e^{-A} B_1^2\le C_c\delta\). Let \(F_N(s)=e^{-A(s)}B_1(s)^2\), a smooth periodic function. Its normalized total variation is uniformly bounded:
\[
 \frac1N\int_0^N |F_N'(s)|ds\le C_c\left(\| (\psi f_0)'\|_{L^1(\mathbb R)}+\|\psi'\|_{L^1(\mathbb R)}\right).                  \tag{15}
\]
Indeed the two coefficients in differentiating e^{-A}B_1² are bounded by the suprema of \(e^{-cB_1}B_1^2\) and \(2e^{-cB_1}B_1\). Summing individual label derivative integrals over a complete circle, divided by N, is exactly the corresponding derivative L1 norm (or an upper bound if absolute values of sums are taken). Because h is a circle harmonic, integration by parts of the nonconstant squared-cosine term yields an error at most \(C/h\). Consequently
\[
 \left|\mathbb E_{P_N} e^{-A}Z_h^2-\tfrac12\mathbb E_{P_N} e^{-A}B_1^2\right|
 \le C\delta + C/h .                                                       \tag{16}
\]
Choose δ small enough, H large enough, to make this error less than d/8, and H larger if necessary for (12) error less than d/8 uniformly over h≥2πH. Along the chosen P_N⇒S subsequence, the bounded continuous functional \(\tfrac12\mathbb E_{P_N}e^{-A}B_1^2\) tends to its S value. Thus for all sufficiently large N in that subsequence our selected h gives a positive difference at least d/2 between the two weighted quadratic moments in (11).

### B.3 Rate lower bound in each smooth parameter ball, then Baire

Choose t=t_N>0 as \(t_N=\kappa(1+h)^{-m}\), with a fixed κ>0 small enough that both f0±t cos(h·) remain in the ball B, and t≤c/2 with both Taylor errors in (11) less than d/16. This choice is possible since every derivative of the added term through order m has sup norm at most \(t(1+h)^m=\kappa\). By (14),
\[
 t_N^2\ge C_{B}Q^{-2m N}.                                                   \tag{17}
\]
Using local TV convergence Q_N→S in the second inequality of (11), the difference \(D_{t,h}(P_N)-D_{t,h}(Q_N)\) has magnitude at least d/4 for all large N in the chosen subsequence. Its numerator is a signed sum of the three Laplace residuals in this one ball, with sum of absolute coefficients 4. Thus at least one of the three residual magnitudes is at least \(d t_N^2/16\). Equations (14),(17) give
\[
 \sup_{f\in B}|L_{P_N}(f)-L_{Q_N}(f)|\ge c_B e^{-C_B' N}                   \tag{18}
\]
for infinitely many N (indeed all sufficiently large N of the subsequence). The constants depend on the ball and need not be uniform over all balls. In the previous P≠S case there is a stronger constant lower bound.

A rate satisfying (10) is smaller than the right side of (18) by any fixed factor for all sufficiently large N. The open sets of §5 of the frozen theorem are therefore dense in \(\mathcal U_\infty\), and open by sup-norm continuity of the Laplace functions. The Fréchet space C^∞(K) is complete metrizable, and its open positive cone is Baire. Their countable intersection proves the assertion. ∎

**Scope.** This is a separate weak but genuine regularity-sensitive limit on achievable rates using a bounded-simultaneous-phase-frequency estimate. It is not a claim against polynomial or ordinary exponential rates for all fixed smooth tests. No symbolic orbit cancellation, operator approximation, or native spectral law is used. It also does not produce a named explicit smooth witness; existence and genericity are the Baire conclusion. Part A cannot be substituted for the TV hypothesis in Part B without controlling reference dephasing at the specified exponential frequencies.
