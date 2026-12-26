# Conditional microscopic Sine-2 rigidity from a marked multiplier DPP

**Registry:** BGS-TRACE-1553. Nonnative, class-conditional rigidity and countermodel. No assertion that the literal BGS map has a determinantal subsequential law. No priority claim for the classical scalar extremization.

## 1. Class, conventions and exact criterion

Let \(r<\infty\), \(E=\mathbb R\times\{1,\ldots,r\}\) with Lebesgue/counting reference measure, and \(F(\xi)\) a measurable Hermitian \(r\times r\) matrix satisfying
\[
0\le F(\xi)\le I,\qquad
\int_{\mathbb R}\operatorname{tr}F(\xi)\,d\xi=1.
\]
Use the translation-invariant convolution DPP with kernel
\[
K_{ab}(x-y)=\int_{\mathbb R}e^{2\pi i(x-y)\xi}F_{ab}(\xi)\,d\xi .
\]
This is a positive-contraction convolution operator, locally trace class: the factor from a bounded spatial interval through Fourier transform and multiplication by \(\sqrt F\) is Hilbert–Schmidt with squared norm equal to the interval length. Thus the usual Macchi–Soshnikov theorem gives the DPP, uniquely. Forget the marks, obtaining a stationary intensity-one process \(X\) on the line. It is simple a.s. because the marked factorial measures are absolutely continuous in their spatial coordinates. Its unmarked factorial densities \(g_j\) sum the marked determinants over the \(j\) marks. In particular with \(B=\int F\),
\[
g_2(h)=1-\|K(h)\|_{\mathrm{HS}}^2,\qquad
S(t)=1-\int\operatorname{tr}[F(\xi)F(\xi+t)]\,d\xi .
\]
Here \(S\) is the Fourier transform, in cycles per unit unfolded length, of the reduced covariance \(\delta_0+(g_2-1)\,dh\). The formula follows by Plancherel and the Fourier convention above; \(F\) is square integrable in HS norm since \(\operatorname{tr}F^2\le\operatorname{tr}F\). Trace products are nonnegative. The kernels and \(g_2\) are continuous by dominated convergence. Write \(\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)\).

**Theorem A (bounded two-hit rigidity).** Put \(Q(e)=\Pr[X((0,e))\ge2]\). If
\[
\liminf_{e\downarrow0}\frac{Q(e)}{e^4}\le \frac{\pi^2}{36},
\]
then the entire unmarked point-process law is \(\mathrm{Sine}_2\). The constant is attained by \(\mathrm{Sine}_2\). The same statement holds if the hypothesis is replaced by \(\liminf_{h\to0}g_2(h)/h^2\le\pi^2/3\), or by the corresponding integrated pair-density version.

**Theorem B (complete post-Heisenberg plateau rigidity).** If \(Q(e)=o(e^2)\) and \(S(t)=1\) almost everywhere for \(t>1\), the entire unmarked law is \(\mathrm{Sine}_2\). For \(r=1\) the near-collision assumption is automatic, so only the complete plateau is needed. It suffices that a single integrable weight positive a.e. on \((1,\infty)\) has exactly zero plateau defect \(\int_1^\infty w(t)(1-S(t))\,dt=0\); a small weighted defect need not control the unweighted tail without further hypotheses.

These are class-conditional infinite-volume statements, not deductions of multiplier-DPP structure from stationarity, weak convergence, matrix unitarity, or any finite-map trace statistic. A stationary law admitting some arbitrary DPP representation is also not automatically assumed to have the convolution matrix symbol above.

## 2. Bounded hit probabilities reduce all hidden marks

For a fixed triple of marked labels and positions the positive semidefinite kernel matrix obeys
\[
\det A_{123}\le \det A_{12}\,A_{33}
\]
by Schur complement (singular principal block via a positive regularization, or Gram determinants). Summing marks and using \(\operatorname{tr}B=1\) yields \(g_3(x,y,z)\le g_2(x,y)\). Let \(C=X((0,e))\) and \(H=\mathbb E\binom C2=\int_0^e(e-h)g_2(h)\,dh\). The integer inequalities
\[
0\le\binom C2-\mathbf1_{C\ge2}\le2\binom C3
\]
hold also for \(C=0,1,2\). Hence
\[
0\le H-Q(e)\le2\mathbb E\binom C3\le(2e/3)H .
\]
This removes any need to exchange a prelimit unbounded pair-count observable for a bounded event. In particular \(Q(e)/e^2\to g_2(0)/2\). Either hypothesis above forces \(g_2(0)=0\), so \(\operatorname{tr}B^2=(\operatorname{tr}B)^2=1\). The positive matrix \(B\) consequently has rank one, \(B=vv^*\), with \(v\) a unit vector. For an orthonormal basis \(u_j\) of \(v^\perp\),
\[
0=\langle u_j,Bu_j\rangle=\int\langle u_j,F(\xi)u_j\rangle\,d\xi .
\]
Each integrand is nonnegative, so \(F(\xi)u_j=0\) a.e. by positivity. Therefore \(F(\xi)=f(\xi)vv^*\) a.e., with \(0\le f\le1,\ \int f=1\). The unmarked factorial determinants now equal those of the scalar convolution kernel \(\check f(h)=\int e^{2\pi ih\xi}f(\xi)\,d\xi\): each fixed-mark determinant is that determinant times \(\prod_i|v_{a_i}|^2\), which sums to one. The factorial hierarchy determines the law by its local convergent Fredholm/Laplace series; all unmarked factorial densities are bounded by one via Hadamard and summing marks.

## 3. Sharp near-hit variance rigidity and stability

Take independent \(Y,Z\) with density \(f\). Then
\[
g_2(h)=\mathbb E[1-\cos(2\pi h(Y-Z))].
\]
Scale \(h=eu\) in \(H\) and apply Fatou to the nonnegative integrand. Along any sequence realizing the finite liminf in Theorem A,
\[
\liminf_{e\downarrow0}H/e^4
\ge 2\pi^2\mathbb E(Y-Z)^2\int_0^1(1-u)u^2du
=\frac{\pi^2}{6}\mathbb E(Y-Z)^2.
\]
Finite right-hand side implies finite second moment of \(f\): by Fubini there is some finite \(z_0\) with \(\int (y-z_0)^2 f(y)\,dy<\infty\). Dominated convergence using \(1-\cos a\le a^2/2\) now shows
\[
\lim_{e\downarrow0}Q(e)/e^4
=\lim H/e^4
=\frac{\pi^2}{3}\operatorname{Var}(Y).
\]
Similarly \(g_2(h)/h^2\to 4\pi^2\operatorname{Var}(Y)\) when the small finite liminf hypothesis is on \(g_2\) instead; Fatou first proves finite second moment just as above.

Set \(I=[\mathbb EY-1/2,\mathbb EY+1/2]\) and
\(\delta=\frac12\|f-1_I\|_1\), the mass missing inside \(I\) and added outside. In centered coordinates the hole \(1-f\) with mass \(\delta\) is bounded by one; its largest possible second moment is attained by the two outermost interior strips of total length \(\delta\). The exterior density of mass \(\delta\) minimizes its second moment on the two nearest exterior strips. These comparisons follow directly by subtracting the threshold value of \(x^2\) and comparing the resulting signed integrals. Thus
\[
\operatorname{Var}(Y)-\frac1{12}\ge
2\int_{1/2}^{1/2+\delta/2} x^2dx-
2\int_{1/2-\delta/2}^{1/2} x^2dx
=\frac{\delta^2}{2}.
\]
The bound is sharp for every \(\delta\in[0,1]\), by moving exactly those symmetric strips; the center of mass remains zero. Hence the sharp near-hit coefficient is \(\pi^2/36\), and equality forces the indicator of a unit interval. The quantitative result is
\[
\|f-1_I\|_1\le \sqrt{8(\operatorname{Var}Y-1/12)}.
\]
This bounds the sup norm of the gauged kernel error against \(\operatorname{sinc}\). For each fixed order \(k\), the corresponding factorial-density difference is bounded by \(k!\,k\) times this kernel error using the permutation expansion and entries bounded by one. For sequences, weak convergence of the local laws then follows by dominated convergence of the Fredholm Laplace series (Hadamard domination by one). Translation of the frequency interval only multiplies the kernel by a gauge \(e^{2\pi i a(x-y)}\), leaving all determinants unchanged.

## 4. Sharp complete-plateau stability

For the scalar symbol \(f\), let
\[
J=\int_1^\infty[1-S(t)]\,dt=\Pr(Z-Y>1).
\]
If \(L\) is the CDF of \(f\), put \(q=\sup_x(L(x+1)-L(x))\), \(\delta=1-q\). For all \(x\),
\(1-L(x+1)\ge (\delta-L(x))_+\).
The probability integral transform gives \(L(Y)\) uniform on \([0,1]\), since \(f\) has no atoms. Therefore
\[
J\ge\mathbb E[(\delta-L(Y))_+]=\delta^2/2,\qquad
\inf_a\|f-1_{[a,a+1]}\|_1=2\delta\le\sqrt{8J}.
\]
The constant is sharp, already on \(f=c\,1_{[0,1/c]}\), \(0<c\le1\): \(\delta=1-c\) and \(J=(1-c)^2/2\). The interval mass \(L(a+1)-L(a)\) is continuous and vanishes at infinity, so its positive maximum is attained. If \(J=0\), all the mass is inside a length-one interval; the Pauli cap \(f\le1\) forces its indicator. The same kernel/correlation stability and gauge argument as above applies. Qualitatively, \(J=0\) also says that two independent occupied frequencies have separation at most one a.s., so essential support has diameter at most one. This proves Theorem B after purification (or directly in the scalar case).

## 5. Countermodels: the scalar compact band and the entire marked plateau

The canonical compact band \([5/4,7/4]\) cannot identify Sine even in the scalar pure-projection class: \(f=1_{[0,1/2]}+1_{[3,7/2]}\) has \(S=1\) throughout that band (possible positive frequency differences lie in \([0,1/2]\cup[5/2,7/2]\)), but the occupied frequencies are not a unit interval. Its pair-curvature coefficient is strictly above that of Sine.

More strongly, let \(d\ne0\),
\[
F(\xi)=1_{[-1/2,1/2]}(\xi)v(\xi)v(\xi)^*,\qquad
v(\xi)=2^{-1/2}(1,e^{2\pi i d\xi})^{\mathsf T}.
\]
This is a two-color projection DPP symbol of total intensity one. Its unmarked structure factor and pair density are exactly
\[
S(t)=1-(1-|t|)_+\cos^2(\pi dt),\qquad
g_2(h)=1-\tfrac12\operatorname{sinc}^2h
-\tfrac14\operatorname{sinc}^2(h-d)-\tfrac14\operatorname{sinc}^2(h+d).
\]
Indeed the HS squared coherence of \(v(\xi)v(\xi)^*\) with \(v(\xi+t)v(\xi+t)^*\) is \(\cos^2(\pi dt)\). The kernel entries are half of \(\operatorname{sinc}(h)\) or \(\operatorname{sinc}(h\pm d)\); sum their squares. Thus the entire plateau \(S(t)=1\) for \(|t|\ge1\) and the correct short-time slope \(\lim_{t\to0}S(t)/|t|=1\) hold exactly, but
\[
g_2(0)=\tfrac12(1-\operatorname{sinc}^2d)>0 .
\]
Hence this law is not Sine, and even the marked pure-projection class does not admit a plateau-only proof of Theorem B. It can equivalently be generated by independent Bernoulli marks \(0,d\) assigned to Sine points and shifting each point by its mark: the independent coloring creates the rank-one constant-color kernel, and the mark-dependent displacement effects precisely the frequency-dependent phase above.

### Finite and deterministic realizations of the marked obstruction

Finite CUE on the unfolded circle of length \(N\) has intensity-one projection kernel \(N^{-1}\sum_{a=0}^{N-1}e^{2\pi ia(x-y)/N}\). Its ordinary nonzero integer trace obeys \(\mathbb E|p_m|^2=\min(|m|,N)\), directly by the triangular Fourier coefficients of the squared kernel. Independently displace every label by \(0\) or \(d\) with probability \(1/2\), respecting circular wrapping. The new trace \(p'_m\) satisfies exactly
\[
\mathbb E |p'_m|^2=N+\cos^2(\pi d m/N)(\min(|m|,N)-N),\qquad m\ne0 .
\]
Condition on the starting array and expand diagonal/off-diagonal terms; each latter displacement factor has expectation \(|(1+e^{2\pi idm/N})/2|^2\). Thus every annealed post-Heisenberg trace-square agrees exactly with CUE at each finite dimension, whereas the unfolded weak limit is the above non-Sine marked process. Indeed the finite circle projection kernels converge locally to the sinc kernel up to a frequency gauge, and independent bounded displacements preserve marked local convergence by the local determinant series. This expectation statement alone is not deterministic convergence.

A deterministic comparator on *every* sufficiently large integer dimension, hence also on the odd \(41^n\) tower, follows as below. The unmarked displaced sine law is stationary mixing (cross marked convolution kernels vanish at large separation by Riemann–Lebesgue, and local determinantal Laplace series factorize using Hadamard domination). It has locally bounded factorial moments of every order since its unmarked factorial densities are at most one. Take a single typical realization on the line, periodize its restriction to \([0,N)\), and let \(n_k\) be counts in the unit bins. Ergodic averages give count \(N+o(N)\) and \(\sum_{k=0}^{N-1}n_k^2=O(N)\) almost surely. Repair the label count with \(o(N)\) edits, at most one per bin: insert into distinct bins or delete one label in each of distinct occupied bins with bounded occupancy. There is a positive density of occupied bins of bounded occupancy by unit density and finite second moment. This gives exactly \(N\) labels, and a uniform origin sees an edit in any fixed-radius window with probability \(o(1)\). The seam of the periodization also occupies \(o(1)\) of the origin law. The local law of the deterministic arrays therefore converges to the displaced sine process by the spatial ergodic theorem on a countable convergence-determining set of bounded continuous local tests.

For the energy statement let \(w\) be any real **continuous** compactly supported clock weight in \((0,\infty)\) with finite second derivative measure, and \(f_w(h)=\Re\int w(t)e^{2\pi ith}\,dt\). Then \(|f_w(h)|\le C_w/(1+h^2)\), and its periodization \(f_{w,N}\) gives the exact usual energy:
\[
N^{-2}\sum_{m\ge1}w(m/N)|p_m|^2
=N^{-1}\sum_{x,y\ {\rm labels}} f_{w,N}(x-y).
\]
For unedited periodized arrays, compact-distance pair-energy averages converge by the unit-translation ergodic theorem on unit-bin-anchored pair sums. For fixed truncation radius, seam contributions vanish: finite mean \(n_0^2\) implies \(n_k^2/k\to0\) a.s. by Borel–Cantelli and stationarity, controlling every fixed number of bins near \(N\). The uniform tail bound follows by Cauchy–Schwarz on periodic bins, \(\sum_k n_kn_{k+j}\le\sum_k n_k^2=O(N)\), and the summable distance envelope \(C/(1+j^2)\). The \(o(N)\) edits have a count-change envelope \(e_k\in\{0,1\}\) with \(\sum e_k^2=o(N)\); all energy discrepancies are bounded by a constant times \(N^{-1}\|e\|_2(\|n\|_2+\|e\|_2)=o(1)\) using the same summable convolution envelope. Consequently the deterministic energy converges to
\[
f_w(0)+\int_{\mathbb R}f_w(h)g_2(h)\,dh=\int_0^\infty w(t)S(t)\,dt .
\]
(The intensity term is zero since \(w(0)=0\).) Taking a countable dense family of compact-distance tests and the local pair-mass bounds gives this conclusion simultaneously for every such weight; the tail truncation uses the same pathwise unit-bin bound. In particular all smooth post-Heisenberg bands, including the canonical tent-square weight, attain their CUE plateau values, yet the weak local law is non-Sine. This is a stronger nonnative comparison than matching one compact band. The formalized results should specify that the structural DPP hypothesis and near-hit input are indispensable.

## 6. Prior art and scope

- C. A. N. Biscio and F. Lavancier, *Quantifying repulsiveness of determinantal point processes*, Bernoulli 22 (2016), 2001–2028, DOI 10.3150/15-BEJ718. [Primary paper](https://arxiv.org/pdf/1406.2796), Definition 2.2 explicitly restricts to real symmetric scalar kernels, condition K(rho), Proposition 3.2 and Corollary 3.3, proof §6.1. The scalar local-curvature optimizer is prior art; do not claim new priority for it. The bounded two-hit formulation, matrix-mark purification, the sharp mass and complete-plateau stability inequalities and their application to these BGS logical boundaries are separate scoped statements here.
- A. Soshnikov, *Determinantal random point fields*, Russian Math. Surveys 55 (2000), 923–975. [Author manuscript](https://arxiv.org/pdf/math/0002099), Theorem 3 existence/uniqueness for positive-contraction locally trace-class Hermitian kernels. Translation-invariant DPP mixing is also treated there; the short argument here extends directly to the finite-mark example.
- A. Gabrielli, *Point processes and stochastic displacement fields*, Phys. Rev. E 70 (2004), 066131. [Primary manuscript](https://arxiv.org/pdf/cond-mat/0409594), Eq. (23) is the independent-displacement power-spectrum formula; the two-color example is its elementary Bernoulli specialization, not a discovery of that formula.
- Repo TRACE-1180 supplies an abstract comparator matching the canonical test, but with different scope; TRACE-086 warns against replacing a full correlation hierarchy by a restricted band. TRACE-005 concerns all fixed orders and bandwidths. A search of the base registry and fixed-map frontier did not locate the exact bounded two-hit marked or sharp complete-plateau stability formulations. That negative search is not a literature priority determination. The newly emerging local TRACE-1550 (if accepted) concerns lattice-conditioned marked Palm laws and ordinary trace countermodels, not the structural multiplier-DPP hypothesis here.

## 7. Verification contract and scope

1. **Independent proof audit.** Kernel/ref-measure convention, marked determinant summation, Schur inequality, exact factor \(2e/3\), Fatou finite-moment step, gauge equivalence and local Laplace convergence; verify scalar and marked zero-coherence counterexamples.
2. **Exact rational/algebra checks.** Symbolic integrals of the symmetric strip moments for rational \(\delta\); prove sharp equality examples, one-sided tail occupancy formula for the flat density, exact coefficient \(\pi^2/36\), exact tent-band avoidance for the scalar two intervals. These reduce to finite integrals of polynomial or indicator functions and are amenable to Lean. No claim that full probability/Fredholm theory is Lean formalized by checking algebra alone.
3. **Independent numerical tests.** On a fine frequency grid choose random scalar \(f\in[0,1]\) of unit mass, compare \(8J\) and interval \(L^1\) error; compare sharp strip configurations and flat symbols at high precision. For \(d=1/2,1,2\), numerically Fourier transform the matrix kernel and verify the analytic structure factor, plateau and \(g_2(0)\), and simulate small CUE finite trace perturbations, using known ensemble means only as checks. For small \(e\), verify the \(e^4\) coefficient by quadrature of the sine pair density and the direct Fredholm count expansion; in the two-color example verify \(e^2\) behavior. Numerical support does not establish a native map law.
4. **Adversarial checks.** Nonstationary or nonconvolution DPPs excluded; unit intensity mandatory; complete plateau cannot be replaced by one compact window; matrix projection alone insufficient; weak convergence does not give pair UI, but bounded occupancy probability is continuous in distribution at fixed deterministic boundaries with no target atoms. For a native conditional application, explicitly establish every subsequential weak law is in the convolution matrix-symbol class at intensity one and then the requisite near-hit or plateau tests. Tightness or subsequential existence alone is not such establishment.
5. **Formalization boundary.** Lean targets should include finite matrix positivity and rank-one purification in finite dimension, the combinatorial count inequality, the sharp polynomial strip identity, and the plateau-stability algebra/probability inequalities as allowed by library coverage. Any theorem assumed in Lean rather than proved must be called out. Full actual-map and DPP/free-fermion structure are open, not solved by these reductions.
