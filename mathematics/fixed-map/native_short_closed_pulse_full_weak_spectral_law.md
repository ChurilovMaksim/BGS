# A single short closed native pulse recovers the full common-origin weak law almost surely

**Proposed BGS-TRACE-2011.** Exact research input: #600 at 7378be3b9390f25f0136b165200f6b8442cef28c, specifically TRACE-1967 and the fixed-degree affine twirl of TRACE-2003; the short closed form is proved in the TRACE-2006 companion. This is a new physical preparation and quenched mode of convergence for the one-state exponential-marking principle of [TRACE-434](physical_single_state_spectral_measure.md), not a new identification of that principle and not an evaluation of the BGS law.

## Theorem

Let \(N=41^n\), fix \(1/2<\gamma<1\), put \(K=41^{\lceil(\log N)^\gamma/\log 41\rceil}\), and use a single draw \(Y_N\) of the native length \(d=\lceil K^{10}(\log N)^2\rceil=N^{o(1)}\) literal translated-kick product with uniform high marks \(b_t=(N/K)u_t\) conditioned on exact native closure \(s_d=0\). Reuse it for all spectral positions, origins and tests at that dimension. Fix any deterministic unit vector \(v_N\), for example the first physical coordinate. Let \(U_N\) be the original fixed-pin, fixed-\(\tau=10^{-80}\) propagator. In fact the passive observable in the following theorem may be *any prescribed deterministic* \(N\)-dimensional unitary with an arbitrary eigenbasis and any multiplicities; it is the pulse, not this passive observable, that must obey the native moment hypothesis.

In an orthonormal eigenbasis \(\psi_i\), write \(e^{2\pi i x_i/N}\) for the eigenvalues, \(x_i\in\mathbb R/N\mathbb Z\), and
\[
 W_i=N|\langle\psi_i,Y_Nv_N\rangle|^2,\qquad \sum_i W_i=N.
\]
At the same common uniform origin \(X\) on the length-\(N\) circle form the infinite periodic, locally finite measures
\[
 \xi_N^X=\sum_{i,k\in\mathbb Z}^{*}\delta_{x_i-X+kN},\qquad
 \zeta_N^X=\sum_{i,k\in\mathbb Z}^{*} W_i\,\delta_{x_i-X+kN}.
\]
The star means \(1\le i\le N,\ k\in\mathbb Z\). The weighted atom at a repeated eigenvalue is \(N\) times the squared norm of the projection of \(Y_Nv_N\) onto its entire eigenspace and does not depend on resolving its eigenspaces. The underlying weighted spectral measure, and so the readout, is determined by the one-state return sequence \(\langle Y_Nv_N,U_N^mY_Nv_N\rangle\). Expectations \(E_X\) below average *only* over the common origin, after freezing this one pulse.

Under **any** joint coupling of the pulse laws across dimensions, with probability one **simultaneously for all** nonnegative \(f\in C_c(\mathbb R)\),
\[
 E_X e^{-\langle\zeta_N^X,e^f-1\rangle}
     - E_X e^{-\langle\xi_N^X,f\rangle}\ \longrightarrow\ 0.       \tag{1}
\]
The pulse is not redrawn at different origins; no pair-count bound, microscopic tightness input, simplicity, one-body short trace or eigenbasis delocalization is assumed. The only coarse bound needed for the unweighted process is its exact origin-averaged first intensity one, valid for *all* spectra. In particular (1) is for the original unmarked process, not for the random clock spectrum of \(Y_N\).

For every locally finite point-process law \(\nu\), the native common-origin laws converge weakly (vague topology) to \(\nu\) **if and only if** the origin-only laws of \(\zeta_N^X\), conditioned on the one pulse at each dimension, converge weakly almost surely to the independently mean-one-exponential-marked version of \(\nu\). Give each label an independent exponential, including different labels at coincident atoms, then sum its weights. This equivalence holds also along every subsequence on one event. Choosing unitary sine as \(\nu\) is a criterion, not a proof of that limit.

## 1. Dirichlet moments and the exact native pulse

The TRACE-2006 short-bridge argument, repeated for clarity, uses only the ordinary balanced degree-\(j\) affine three-observation gap of TRACE-2003. The ending constraint consists of two surjective linear equations modulo \(K\) on the high marks: the last two columns \(v_0,Cv_0\) have unit determinant. On Fourier expansion there are \(K^2\) conditional calendars; only zero frequency gives the all-zero calendar. The permutation-invariant tensor space supplies exactly the Haar moment there and zero in the others, and every calendar has norm at most \((1-K^{-10})^{\lfloor(d-1)/2\rfloor}\) on its complement. The closed gauge from TRACE-1967 differs only by scalar phase in the actual translated word, irrelevant to balanced products. The native degree-\(j\) balanced tensor expectation thus differs in operator norm from the Haar projector by
\[
 \epsilon_{N,j}\le K^2(1-K^{-10})^{\lfloor(d-1)/2\rfloor}
                 =O_{j,A}(N^{-A})                                      \tag{2}
\]
for each fixed \(j,A\). No increasing-degree uniform bound is used.

For Haar \(Y\), its column \(Yv_N\) has the distribution of a standard complex Gaussian vector divided by its norm, in *every* deterministic orthonormal basis. Thus
\[
 W_i=N E_i/\sum_j E_j,\qquad E_1,\dots,E_N\text{ independent Exp}(1).
\]
Changing variables from the \(E_i\) to their sum and simplex proportions gives density proportional to \(r^{N-1}e^{-r}\) times constant simplex density. For distinct labels and fixed exponents \(a_i\ge1\) of total degree \(m\), taking moments of that independent product gives
\[
 E_{\rm Haar}\prod_i W_i^{a_i}
   =\frac{N^m}{N(N+1)\cdots(N+m-1)}\prod_i a_i!
   =\bigl(1+O_m(N^{-1})\bigr)\prod_i a_i!.                         \tag{3}
\]
The independent-exponential moment is exactly \(\prod_i a_i!\). Formula (2), evaluated between unit product tensors in these arbitrary bases and multiplied by \(N^m\), transfers (3) to the literal closed pulse up to \(O_{m,A}(N^{-A})\), uniformly even for repeated input vectors. This compares each fixed monomial absolutely; it does not assert global independence of the weights (their sum is exactly \(N\)).

## 2. A finite quantitative Haar control without a window-count premise

Let \(g=e^f-1\ge0\), supported in an interval \(J\) of length \(b\). Assume \(N>2b\). As a comparator first assign independent \(E_i\) to each label, reusing these same \(E_i\) around the whole circle. Conditional on \(X\), its Laplace integral has mean \(\prod_{i}(1+g(x_i-X))^{-1}=\exp(-\langle\xi_N^X,f\rangle)\), with arguments periodized. Two origins whose translated \(J\)'s are disjoint use disjoint labels; their Laplace factors are independent. The probability of possible overlap of two independent uniform origins is at most \(2b/N\); the integrands lie between zero and one. Consequently the independent-exponential origin average has variance at most \(2b/N\), irrespective of coincident phases or local oversampling.

For \(r>0,z\ge0\), \(|e^{-z/r}-e^{-z}|\le2|r-1|\): for \(r\ge1/2\) use the logarithmic derivative bound \(\sup_{x\ge0} xe^{-x}=1/e\) and \(|\log r|\le2|r-1|\); for \(r<1/2\) use the trivial bound one. Apply this pathwise with \(r=N^{-1}\sum E_i\), whose variance is \(1/N\). From the exact Haar column representation and the \(L^2\) triangle inequality,
\[
 \left\|E_X e^{-\langle\zeta_{N,\mathrm{Haar}}^X,g\rangle}
       -E_X e^{-\langle\xi_N^X,f\rangle}\right\|_{L^2(\mathrm{Haar})}
       \le (2+\sqrt{2b})/\sqrt N .                                 \tag{4}
\]
This numerical rate is for the Haar comparator; extending it wholesale to the finite native bridge would require a nonlinear, not only fixed-moment, rate.

## 3. Native almost-sure origin averaging, including arbitrarily crowded spectra

Fix \(g\ge0\) bounded by \(T\) on \(J\), and an integer cutoff \(R\ge1\). If at most \(R\) labels occur in \(X+J\), let \(S(X)=\sum_i g(x_i-X)W_i\), otherwise set \(S(X)=0\). Define its probability distribution \(\lambda_{N,Y}\) over the uniform \(X\) for the *frozen* pulse. Let \(\bar\lambda_N\) be the deterministic comparator distribution using the same cutoff, the uniform \(X\), and independent exponentials in place of \(W_i\). For large \(N\) at most one translate of a particular label occurs in the interval. Zero weights of \(g\) within \(J\) are harmless.

For each fixed integer \(m\ge1\), let \(A_m=\int z^m\,d\lambda_{N,Y}\), \(B_m=\int z^m\,d\bar\lambda_N\). Uniformly over passive spectra, for fixed \(R,m,T,b\),
\[
 |\mathbb E_Y A_m-B_m|\le C/N,\qquad
 \mathbb E_Y|A_m-B_m|^2\le C/N .                                   \tag{5}
\]
At one good origin expand its power into at most \(R^m\) ordered terms with coefficient at most \(T^m\). Formula (3) and its transfer compare them to the independent moments with error \(O_{m,R,T}(1/N)\); at a discarded origin \(S=0\) in both laws. For the second moment sample two independent uniform origins. On disjoint translated windows the support labels are disjoint; after expanding their product the independent moments factor between the windows, while (2)--(3) give \(O_{m,R,T}(1/N)\) error at degree \(2m\). On overlapping windows, of probability at most \(2b/N\), each expanded joint expectation and each product of comparator expectations is \(O_{m,R,T}(1)\) even if some coordinates coincide. Thus \(\mathbb E_Y A_m^2-B_m^2=O(1/N)\); the first estimate and \(B_m=O_{m,R,T}(1)\) give (5).

Since \(\sum_n 41^{-n}<\infty\), Chebyshev and first Borel--Cantelli give \(A_m-B_m\to0\) almost surely for *every* fixed \(m,R\) and each of a countable dense family of compact tests. No independence across \(n\) is required. For this event and fixed \(R,g\), all moments of both scalar probability measures are uniformly bounded. They are tight by their first moments. Along any subsequence extract further weak limits of both; the uniform next-moment bound gives convergence of each moment on that subsequence. Their limiting moments agree. Moreover \(B_m\le T^m R(R+1)\cdots(R+m-1)\) by comparison to \(T\) times a sum of \(R\) independent exponentials. If \(T=0\) this is trivial; otherwise both limiting laws have a finite moment generating function on \(0\le t<1/T\), by their identical moments and monotone summation. Their Laplace transforms agree near zero by Taylor expansion and hence on the positive half-line by analytic uniqueness. In particular their integrals against \(e^{-z}\) are equal. The subsequence argument proves
\(\int e^{-z}\,d(\lambda_{N,Y}-\bar\lambda_N)\to0\) for the full sequence.

The fraction of origins discarded by the cutoff is at most \(b/R\) for **each** \(N\), by Markov and the exact origin-averaged count \(b\), not by any moment assumption on the process. Replacing the discarded values by their original Laplace integrands changes either average by at most \(b/R\). Let \(R\to\infty\) after the full-sequence limit. Independent exponential integration from §2 proves (1) on the countable tests. Finally for two nonnegative tests on a fixed interval the Laplace averages are Lipschitz in the sup norm with bound \(b\) for the input functions on either side before applying \(f\mapsto e^f-1\), since the deterministic unweighted and frozen weighted measures both have exact first intensity one after common translation. The exponential transform is Lipschitz on each bounded sup-norm ball. Dense countable approximation on increasing compact intervals gives (1) simultaneously for all the claimed \(f\).

## 4. Inversion and scope

The laws of each family of origin shifts are tight as random locally finite measures, since their expected mass on each bounded interval is its length, even conditional on the pulse. Independently marking a point process by exponentials changes its Laplace functional at \(g\) to the unweighted one at \(\log(1+g)\). Thus (1), the inverse substitutions \(g=e^f-1\) and \(f=\log(1+g)\), and uniqueness of Laplace functionals on nonnegative compact tests prove the full two-way assertion. Multiple labels at a common point give their sum of independent exponentials, not a single exponential at the whole eigenspace.

TRACE-434 already proves an analogous equivalence in probability for an independently randomized phase-only physical preparation, with eigenbasis control. The present result uses an actual exactly closed, subpower native time history to prepare a fixed vector; the actual one-state weights need no eigenvector flatness and are re-used quenched at all locations. In particular a scalar Gaussian law of \(\operatorname{Tr}Y_N\) or any argument redrawing the pulse at each origin is not the theorem. A pulse with deterministic equal weights instead fixes the unweighted Laplace average and fails the required exponential transformation even on the equally spaced spectrum. The native long one-state return record still has to be analyzed to identify its marked limit. Neither the signed canonical value, any higher factorial moment convergence, nor the literal BGS law follows from (1).
