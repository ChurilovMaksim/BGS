# Clock-depth refinement of the full 41-adic normalized trace via cyclic divided-power compositions

**Companion candidate to TRACE-2062.** Retain that theorem's split raw Weyl order \(\mathscr W\), bare \(P_\lambda\), \(N=41^n\), local completion \(K\), normalized integral trace functionals \(T_m\), actual centered integral generator \(A\), and \(s=N10^{-80}\). For every nonzero integer clock \(m\) let \(h_m=\nu_p(|m|)\), and let
\[
  p^{-d_m}\operatorname{Tr}[(e^{izA}P_\lambda)^m]
       = \sum_{j\ge0}f_{m,j}z^j/j!
\]
be the same entire normalized formal trace of TRACE-2062. We prove
\[
  f_{m,j}\in p^{\max(0,h_m-\nu_p(j))}\mathcal O
                 \qquad(m\ne0,\ j\ge1).                             \tag{1}
\]
If \(A'-A\in p^J\mathscr W\) with the same bare step, then the coefficient differences have the additional depth \(J\). At the literal **local \(p\)-adic** evaluation,
\[
 \begin{split}
  F_m^{(p)}(s)-1 &\in p^{n+h_m}\mathcal O & &(m\ne0),\\
  F_m^{(p)}(s)-1 &\in p^{2n+h_m}\mathcal O & &(d_m\ge1,\ m\ne0),\\
  F_m'{}^{(p)}(s)-F_m^{(p)}(s)&\in p^{J+n+h_m}\mathcal O &&(m\ne0).
 \end{split}                                                          \tag{2}
\]
When both generators kill the first derivative for these clocks (e.g. the scaled actual same support comparison), the difference also has \(J+2n+h_m\) depth if \(d_m\ge1\). These same clock-depth congruences for the complete normalized trace intensity \(F_m^{(p)}(s)F_{-m}^{(p)}(s)\) follow by multiplication of integral units. No restriction on m relative to N is used; in particular this improves at high-primary clocks on the full Heisenberg band. This is congruence of the local value, not of its complex exponential evaluation.

**Proof.** Write \(M=|m|\ge1\). For positive m the \(j\)-th formal derivative of the unnormalized trace is
\[
    \sum_{j_1+\cdots+j_M=j}
       \binom{j}{j_1,\ldots,j_M}
               \operatorname{Tr}\big[(iA)^{j_1} P_\lambda\cdots
                                      (iA)^{j_M} P_\lambda\big].
\]
For negative m use the same sum with factors \(P_\lambda^{-1}(-iA)^{j_t}\). Each normalized summand after multiplication by \(p^{-d_m}\) is in \(\mathcal O\), by the Weyl-order trace ideal of TRACE-2062 §1 and exact bare covariance. The identical holds for A', and their termwise differences are in \(p^J\mathcal O\) by integer polynomial congruence; indeed powers of A' and A are congruent in \(\mathscr W\), and moving all bare factors to the right retains that congruence. This reasoning does not replace the noncommuting products by a commutative model, and does not divide by a possible small matrix-entry coefficient.

The cyclic group of order M rotates the composition \((j_1,\ldots,j_M)\). Its orbit consists of equal normalized summands, because the multinomial is rotation-invariant and the conventional matrix trace is cyclic. If the orbit length is \(L\mid M\), the composition consists of \(M/L\) repetitions of its first period-\(L\) block. Therefore \(M/L\) divides \(j\), and
\[
                 \nu_p(L)\ge \max(0,\nu_p(M)-\nu_p(j)).
\]
Every orbit's total contribution is an integer \(L\) times its integral normalized summand, proving (1), and the identical termwise comparison gives (1) with extra J for differences. This holds for all j≥1 (j=0 left separately), including a normally enormous number of compositions. There is no sum of absolute complex amplitudes here.

For positive \(j\), set \(v=\nu_p(j)\). Since \(p^v\le j\) and \(p^v\ge1+(p-1)v\), we have \(v\le(j-1)/(p-1)\). Also \(\nu_p(j!)\le(j-1)/(p-1)\) as usual. Thus
\[
 \nu_p(f_{m,j}s^j/j!)\ge h_m+jn-\nu_p(j!)-\nu_p(j)
                  \ge h_m+jn-2(j-1)/(p-1).
\]
For j≥1 the final expression is at least \(h_m+n\) because \(p=41\) and \(n\ge1\); for j≥3 it is at least \(h_m+2n\) (since \((j-2)n\ge2(j-1)/40\)), and for j=2 the direct factorial/clock terms vanish because \(p\ne2\). If the first coefficient vanishes, as when \(d_m\ge1\) for the actual unit-shift generator, this gives the stronger depth. The series converges already by TRACE-2062 §2, so the closed local ideals contain the sum. Applying the same argument to the differences yields (2) with the extra J. Negative clocks have the same d and h, and all F factors are integral units, giving the complete intensity corollary.

This arithmetic refinement does not imply a complex signed bound. The arbitrarily deep p-congruent comparison generators of TRACE-2062 satisfy the refined constraints, with prescribed J and same-support first-derivative information if one uses the scalar deformation. Thus the improvement factors attached to deep modular clock recurrence do not overcome the lack of a controlled cross-field or bounded-height archimedean readout. No modification of the actual physical model is made in proving (1)--(2); only the separate obstruction uses comparators. No full BGS result or positive-tightness result follows.
