# Sharp uniform Heisenberg threshold, coherent critical law, and a separation of two matrix norms

**Registry:** BGS-TRACE-1722. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Independent research synthesis, 27 December 2026.** This result concerns the actual compatible same-return two-copy channel. On the fixed 41-power tower the scale \(N\beta^2\) is necessary as well as sufficient for *uniform Hilbert–Schmidt operator-norm* Haar convergence. There is also a logarithmic strong-norm obstruction with an explicit one-sided constant. The bare scalar phase is kept in the critical law. No fixed-characteristic, total-variation or full fixed-nonzero-literal-kick result is asserted.

## 1. Statement

Let \(p=41,N=p^n\to\infty\), and take the native centered score, \(\beta=Nt\), and balanced common-cover two-copy moment from F6:
\[
 {\cal M}_{h,m}={1\over\Delta_m}\sum_{D_m x=h/N}
        \mathscr R(B_m(x)W_{Jh}),\qquad
 \mathscr R(U)X=U^{\otimes2}X(U^{\otimes2})^* .
\]
This is a superoperator on normalized Hilbert–Schmidt \(\mathcal K\) of dimension \(N^4\). Write \(H\) for the Haar projection onto \(I,\mathrm{Swap}\), and
\[
 X_N=N\beta_N^2,\quad {\cal I}_N=\{m\in\mathbb Z:5N/4\le m\le7N/4\},\quad
 d_N=\sup_{h,\ m\in{\cal I}_N}\|{\cal M}_{h,m}-H\|_{2\to2},\qquad
 s_N=\sup_{h,\ m\in{\cal I}_N}\|{\cal M}_{h,m}-H\|_1 .
\]
Here the suprema run over every compatible deck, and the 1-norm is **unnormalized trace norm of the superoperator**, not the physical matrix norm. For every real sequence \(|\beta_N|\le10^{-12}\), allowing fixed nonzero small phases, arbitrary oscillation and zeros:
\[
 \boxed{\quad d_N\longrightarrow0\quad\Longleftrightarrow\quad
                         X_N\longrightarrow\infty .\quad}        \tag{1}
\]
Sufficiency is uniform even at all later \(m\ge5N/4\). Necessity is a statement about the **supremum** over the indicated window: it is witnessed at a particular genuine compatible deck and time and not claimed for every fixed clock or deck. One may also take the supremum over all \(m\ge5N/4\), since that contains the same witness.

In fact for absolute \(C,\kappa_0>0\), \(l=\log(2N)\), for all large tower levels,
\[
 d_N\le C\exp[-\kappa_0\min(X_N,\sqrt N/l^{12})],\qquad
 s_N\le CN^4\exp[-\kappa_0\min(X_N,\sqrt N/l^{12})] .         \tag{2}
\]
Thus \(s_N\) has superpolynomial convergence whenever \(X_N/\log N\to\infty\). For any sufficiently large constant \(A\), \(\liminf X_N/\log N>A\) already suffices for strong convergence, not necessarily superpolynomial. The constants resulting from the proofs can be poor; no near-optimal positive upper threshold coefficient is claimed.

Put \(\kappa=55/41,\ m_*=\kappa N=11(5N/41)\),
\(\sigma_g^2=1650797/4000000\), and
\[
       a_*=2\kappa\sigma_g^2={18158767\over16400000}.
\]
Along any subsequence with \(X_N\to b\in[0,\infty)\), at \(h=0,m=m_*\) there is the **exact limiting coherent amplitude** after removing the bare scalar:
\[
 { \mathbb E(\operatorname{tr}_N B_{m_*}(x)\mid D_{m_*}x=0)
       \over \operatorname{tr}_N M_N^{m_*}}
       \ \longrightarrow\ e^{-\kappa\sigma_g^2 b/2},\qquad
 \liminf d_N\ge e^{-a_* b/2}>0 .                                 \tag{3}
\]
Here \(\operatorname{tr}_N=\operatorname{Tr}/N\), and the denominator has modulus one but is not assumed to be exactly 1 or to converge. At \(b=0\) one has \(d_N\to1\) along the subsequence. At \(b>0\) (3) is a lower bound for the channel distance: we do **not** identify its entire critical limiting moment or its largest singular value.

There is a genuine weak-versus-strong separation:
\[
 1\ll X_N\ll\log N\quad\Longrightarrow\quad
 d_N\to0,\qquad
 s_N\ge(1+o(1))N^4e^{-a_*X_N}-2=N^{4-o(1)}\ \text{in lower-bound order}.
                                                                 \tag{4}
\]
The conditional scalar fourth trace moment diverges at the same witness. More generally, if
\[
 \limsup {X_N\over\log N}
     <{4\over a_*}={65600000\over18158767}\simeq3.61258008,
                                                                 \tag{5}
\]
then the strong trace norm and conditional unnormalized fourth moment diverge polynomially at that witness. The same holds along any such subsequence. These strong conditions bracket the onset on the scale \(\log N\); (5) is **not** an exact critical coefficient and no iff for strong convergence in the remaining constant window is claimed.

## 2. Upper bound: two genuinely different estimates

The smoothed-arc theorem (triangular-weak-haar-corridor.md) gives \(\|\mathcal M-H\|_{2\to2}\le C e^{-c(m-1)g_N}\) with \(g_N=\beta^2/(1+\sqrt N\beta^2)^2\); crucially its prefactor is dimension- and phase-independent. In the range \(0<|\beta|\le N^{-1/4}\), \(g_N\ge\beta^2/4\). Thus at the Heisenberg lower clock the exponent is at least \(c'X_N\). When \(\beta=0\), the same coarse bound follows by the contraction argument below with \(X_N=0\).

For \(N^{-1/4}\le|\beta|\le10^{-12}\), invoke the all-odd, fixed-small-strength result of F10 §1 (only that paragraph, not its finite-level extension). On this tower its unnormalized strong bound is
\[
  C N^4 l^{12}\beta^{-2}\exp[-c\beta^2(m-1)/l^{12}]
  \le C N^{9/2} l^{12}\exp[-c'\sqrt N/l^{12}].
\]
The exponent scale dominates \(\log N\); absorb the polynomial into half the exponential rate for all sufficiently large N. The operator norm is at most that trace norm in this branch. Combining proves the first inequality of (2) with common fixed constants. The second follows from \(\|E\|_1\le N^4\|E\|_{2\to2}\) in dimension \(N^4\). If \(X_N\to\infty\), the minimum in (2) tends to infinity for any sequence, including ones crossing the split infinitely often. This proves sufficiency without imposing \(\beta\to0\). Conversely, the argument below supplies the missing necessity. For strong rates, if \(X_N/\log N\to\infty\), the minimum divided by \(\log N\) also tends to infinity, giving every inverse power even with the \(N^4\) factor. A sufficiently large constant \(\liminf X_N/\log N\) similarly proves ordinary convergence.

## 3. Exact coherent witness on the correct deck and clock

The primary source for this lower argument is TRACE1609, native_coherent_magnetic_deck_factor_finite_floor.md, §1 (1), §2 (3)–(4) and §3, as certified on the PR-519 frontier. Its identity concerns the **complex** single-chart amplitudes with ordinary specified Weyl lifts:
\[
    \mathbb E[\operatorname{Tr}(B_m(x)W_{Jh})\mid D_mx=h/N]
             =Z_{N,m}(\beta)\operatorname{Tr}(M_N^mW_{Jh}).       \tag{6}
\]
The scalar magnetic factor is dimension-uniform:
\[
 Z_{N,m}(\beta)=\Lambda_N(\beta)^m+O(4000\cdot.975^{m-1}),\qquad
 \Lambda_N(\beta)=1-\tfrac12\sigma_g^2\beta^2+O(|\beta|^3)
                                                                 \tag{7}
\]
for small real \(\beta\), with the explicit error bound of the cited source. The error in (7) for a **centered** native score is independent of N; a retained real constant adds \(e^{im\beta g_0}\) to (6), and should be removed when stating its complex phase limit. This global scalar never changes the channel or Jensen bounds.

At tower N, the native ordinary cat has \(M_N^{5N/41}\) scalar (TRACE1609 §3). Indeed \(T^5\equiv I\bmod41\) lifts to \(T^{5N/41}=I\bmod N\); the symmetrically rephased Weyls transform exactly since \(T\equiv I\bmod2\). The commutant of the irreducible Weyls is scalar. Thus \(\omega_N=\operatorname{tr}_N M_N^{m_*}\) has modulus one. The clock \(m_*=55N/41\) is an integer for \(n\ge1\) and lies in the *literal* \([5N/4,7N/4]\) since \(5\cdot41<4\cdot55<7\cdot41\). The fibre \(D_{m_*}x=0\) is a finite **conditional** common-cover fibre of size \(\Delta_{m_*}\); its mark \(W_0=I\). It is not the single zero characteristic, and no use is made of its overall density among decks.

Dividing (6) by \(N\omega_N\) gives exactly \(Z\), not \(Z/N\), at this deck. If \(X_N\to b<\infty\), then \(\beta\to0,\ m_*\to\infty,\ m_*\beta^2\to\kappa b\). Equation (7) yields \(Z\to e^{-\sigma_g^2\kappa b/2}\), proving the complex statement of (3) including its phase convention.

A stronger relative asymptotic will be needed for (4)–(5). Whenever \(X_N=O(\log N)\), the principal logarithm at 1 in (7) gives, uniformly,
\[
 m_*\log\Lambda_N(\beta)
    =-\tfrac12\sigma_g^2\kappa X_N+O(N|\beta|^3)
    =-\tfrac12\sigma_g^2\kappa X_N+o(1),
\]
since \(N|\beta|^3=O((\log N)^{3/2}/\sqrt N)\), including the smaller fourth-order logarithm term by \(|\beta|\le1\). The main exponential decays at most polynomially in N; the additive \(O(.975^{m_*-1})\) in (7) is negligible **relative** to it. Hence \(Z=e^{-\sigma_g^2\kappa X_N/2}(1+o(1))\), as a complex equality for the centered score. This is not an unjustified application of the bounded-\(b\) limit to a diverging \(b_N\).

## 4. Trace normalizations, Jensen and the converse

For any unitary U, the superoperator trace in dimension \(N^4\) is \(\operatorname{Tr}_{\mathcal K}\mathscr R(U)=|\operatorname{Tr}U|^4\), with the **unnormalized** physical trace on the right. Every unitary two-copy conjugation fixes \(I,\mathrm{Swap}\) on both sides. Thus the complement is reducing, \(\mathcal M-H\) is supported on dimension \(N^4-2\), and
\[
 0\le \|\mathcal M-H\|_{2\to2}\le1,\qquad
 (N^4-2)\|\mathcal M-H\|_{2\to2}
  \ \ge\ \|\mathcal M-H\|_1\
  \ge \big|\mathbb E|\mathrm{Tr}U|^4-2\big|.                    \tag{8}
\]
The first upper bound is convexity of operator norm of the average of unitaries restricted to the complement, not a general assertion that subtracting unrelated contractions preserves this norm. For the marked \(U=B_{m_*}(x)\), Jensen gives \(\mathbb E|\mathrm{Tr}U|^4\ge|\mathbb E\mathrm{Tr}U|^4=N^4|Z|^4\) by (6). Inserting in (8) bounds the strong error below by \((N^4|Z|^4-2)_+\), and hence the weak error below by this quantity divided by \(N^4-2\).

**A stronger weak lower from the actual embedded one-body channel.** With normalized HS norms the map \(Y\mapsto Y\otimes I\) is isometric. For \(\operatorname{Tr}Y=0\), both overlaps with the two-copy invariants vanish: the identity overlap is proportional to \(\operatorname{Tr}Y\), and \(\mathrm{Tr}((Y\otimes I)\mathrm{Swap})=\mathrm{Tr}Y\). Every two-copy conjugation restricts to ordinary conjugation on this subspace: \(\mathscr R(U)(Y\otimes I)=(UYU^*)\otimes I\). Its adjoint preserves it too, so \(H\) vanishes there and the actual channel restricts to its one-body traceless average. The ordinary trace of the latter is \(\mathbb E|\mathrm{Tr}U|^2-1\), because the full one-body adjoint has trace \(|\mathrm{Tr}U|^2\) and its identity lane contributes 1. Its dimension is \(N^2-1\). Jensen for the square, (6), and the elementary norm bound for the trace on this lane therefore give the separate finite inequality
\[
  \|\mathcal M_{0,m_*}-H\|_{2\to2}\ \ge\
     {(N^2|Z|^2-1)_+\over N^2-1}.                             \tag{9}
\]
This need not be inferred by taking a square root of (8): it uses the actual invariant physical lane. It improves the bounded-critical weak lower, while the fourth-order estimate (8) remains the useful one for the full strong trace norm. If \(X_N\to b<\infty\), (9) yields \(\liminf d_N\ge e^{-\sigma_g^2\kappa b}=e^{-a_*b/2}\) (where the purely quartic argument alone gave \(e^{-a_*b}\)). If \(b=0\), the exact operator upper 1 gives \(d_N\to1\) along the subsequence. If \(X_N\) fails to tend to infinity there is a bounded subsequence, and then a convergent subsequence \(X_N\to b<\infty\); its positive lower bound excludes \(d_N\to0\). This proves the iff with no hidden expectation normalization. If \(X_N=O(\log N)\), the relative asymptotic in §3 gives strong lower \((1+o(1))N^4e^{-a_*X_N}-2\) and fourth moment lower \((1+o(1))N^4e^{-a_*X_N}\). If \(1\ll X_N\ll\log N\) they are \(N^{4-o(1)}\) while (2) forces weak convergence. Under (5), some fixed \(\delta>0\) satisfies \(4-a_*X_N/\log N>\delta\) eventually, giving a polynomial lower. An exact unitary expectation has fourth moment at most \(N^4\), but generally no equality in Jensen should be expected. The phase law (3) is exact for the coherent first observable only. The same trace-square witness and isometric inclusion also give (1) for the corresponding degree-one conditional Hilbert–Schmidt operator distance, without asserting a higher-degree upper theorem.

**Dependencies and boundaries.** Upper results: F6 full cover and partial trace, F7 uniform relative Schur bounds; F10 §1 all-odd small fixed dimensionless strength uniform theorem; triangular-weak-haar-corridor.md for a dimension-free Heisenberg bound below the diffusive strength split. Lower results: the invariant traceless one-body lane (improved weak bound), TRACE1609 coherent factor, native resonance and explicit quadratic variance. Strong-metric threshold constants are not matched. The residual proof is not a joint multitime result and provides no control of a single boundary. The original literal \(t=\tau=10^{-80}\) is not in this globally weak window along an infinite N tower. The separate finite-level certificates must not be obtained by extrapolating (1).
