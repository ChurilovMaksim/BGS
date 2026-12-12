# A quartic quantum transition in complete Heisenberg bands and in the canonical signed pair test

**BGS-TRACE-648**. Independently reviewed analytic source.

12 December 2026. Corollary of raw_clock_zero_free_turns (Z), raw_clock_antipodal_quartic (Q) and the canonical normalization of raw_clock_literal_canonical_pair. This is a **varying-coupling** asymptotic for the literal symbol, the original pinned boundary condition and all the specified clocks. It does not concern the fixed \(\tau=10^{-80}\) limit. No time-order replacement at Heisenberg clocks is assumed. The regime is supercritical for the *Heisenberg-band* variable \(\kappa\) but subcritical for the *single-turn* variable \(\sqrt R\,|t|\); those are different statements.

## 1. Statements

Take odd \(R\to\infty,\ N=h_R,\ U=e^{itA}M,\ t=N\tau_N\) real,
\[
 p_m=N^{-1}\operatorname{Tr}U^m,\quad
 \kappa=N|t|/\sqrt R,\qquad 1\ll\kappa\ll\sqrt R
\]
where the last two inequalities here mean \(\kappa\to\infty\) and \(\kappa/\sqrt R\to0\). Write \(V=\sigma^2=1650797/4000000,\ C=\kappa_4-\mathcal D<0\) from Q, and define
\[
 E_R=\frac R N\sum_{N<m\le2N}|p_m|^2,\qquad
 D_R=\frac R N\Delta_{2,N}(b_*),\qquad
 I_\kappa=\int_1^2 e^{-V\kappa^2 x^2}\,dx,\quad
 W_\kappa=\int_0^2 w(x)e^{-V\kappa^2 x^2}\,dx .
\]
Here D has **no** division by \(J_0\), and \(\Delta\) includes the full CUE subtraction. The claimed two different correction laws are
\[
 \boxed{\displaystyle
 \log\frac{E_R}{I_\kappa}=\frac C{12}\frac{\kappa^4}{R}
                              +o(\kappa^4/R),\qquad
 R\left(\frac{D_R}{W_\kappa}-1\right)\longrightarrow \frac{C}{16V^2}.}
 \tag{L1}
\]
In particular \(C/(16V^2)\simeq-.35813145\), with the antipodal quantum contribution \(-\mathcal D/(16V^2)\simeq-.27992290\). Keeping \(I_\kappa,W_\kappa\) unexpanded in (L1) matters: elementary endpoint and weight corrections may be larger than the quantum term.

At \(t=\lambda_0 R^{3/4}/N\) for fixed \(\lambda_0>0\), \(\kappa=\lambda_0R^{1/4}\), and the complete bands obey
\[
 \boxed{\displaystyle
 E_R\sim\frac{\exp(-V\kappa^2+C\lambda_0^4/12)}{2V\kappa^2},
 \qquad
 D_R\sim \frac{w(0)\sqrt\pi}{2\sqrt V\,\kappa}.}
 \tag{L2}
\]
This latter leading equivalent alone does not show the second correction in (L1).

For a precise comparison define the **surrogate** resonant sums by keeping just \(m=qR\) and replacing \(|p_{qR}(t)|^2\) by \(|F_{1,R}(qt)|^2\), i.e. one turn at the total rescaled kick, with the same prefactors, weights and optional CUE subtraction. Denote them \(E_R^{(1)}, D_R^{(1)}\). Their analogues of (L1) replace C by \(\kappa_4\). In particular
\[
 \log\frac{E_R}{E_R^{(1)}}=
    -\frac{\mathcal D}{12}\frac{\kappa^4}{R}+o(\kappa^4/R),
 \qquad
 R\left(\frac{D_R}{D_R^{(1)}}-1\right)\to-\frac{\mathcal D}{16V^2}.
 \tag{L3}
\]
At the scale of (L2) the raw ratio tends to \(e^{-\mathcal D\lambda_0^4/12}\), approximately .93840948 for \(\lambda_0=1\). For \(\kappa^4/R\to\infty\) the ratio vanishes; for \(\kappa^4/R\to0\) (L3) still resolves its first relative correction. Only the numerators on the left of these comparisons use the actual **complete** bands.

## 2. Which nonresonant estimate is sufficient

Put \(Q_0=\lfloor10^{-16}/|t|\rfloor\). Since \(\kappa=o(\sqrt R)\), \(2N/(Q_0 R)\to0\), so Z10 applies to every positive nonmultiple of R up to \(2N\). Directly, if \(R\nmid m\), the conductor \(g_m=\gcd(N,a_m-1,b_m)\) divides the entries of \(S^{\gcd(R,m)}-I\); since that odd proper divisor of R is at most \(R/3\), \(g_m\le2h_{\gcd(R,m)}=O(N^{1/3})\). The raw twisted-trace bound and absolute Weyl expansion then give
\[
 |p_m|\le(g_m/N)e^{(6/5)m|t|}
                \le N^{-2/3+o(1)}=O(N^{-3/5})
 \quad (1\le m\le 2N,\ R\nmid m)
\]
because \(N|t|=\kappa\sqrt R=o(R)\) and \(\log N\asymp R\). Thus the two complete normalized sums lose at most \(O(R N^{-6/5})\) on omitting all such terms; the scaled CUE reference costs \(O(R/N)\). The same nonresonant estimate holds up to any fixed multiple of N. **Not** asserted for arbitrary starts: the all-start Fejér estimate Z5 is an upper bound for an entire interval, not the individual nonresonant estimate far beyond \(Q_0R\). No all-start extension is used here.

## 3. Positive-clock band away from zero

For \(m=qR=xN,\ 1<x\le2\) the signed parameter in Q is \(z=qt=\operatorname{sgn}(t)x\kappa/\sqrt R=o(1)\). Q1 and its uniform logarithm give
\[
 \log|p_{qR}(t)|^2
 =-V\kappa^2x^2+\frac{C}{12}\frac{\kappa^4}{R}x^4+
 O\!\left(\frac{\kappa^3}{N\sqrt R}
          +\frac{\kappa^5}{R^{3/2}}
          +\frac{\kappa^4}R\frac{R^2}{N^2}\right).
 \tag{L4}
\]
The cubic jet is purely imaginary, the last term uses \(q^{-2}\le R^2/N^2\), and the total error is uniformly \(o(r)\) for \(r=\kappa^4/R\). The same estimate with C replaced by \(\kappa_4\) follows for \(F_{1,R}(qt)\).

Let \(a=V\kappa^2\) and place probability weights proportional to \(e^{-a x^2}\) on the grid \(x=qR/N\in(1,2]\). Their expectation of \(x^4\) tends to 1. In detail the mesh \(\Delta x=R/N\) is \(o(1/a)\), and the decreasing-grid integral error for \(e^{-a x^2}\) is \(O(e^{-a}\Delta x)\), against
\[
 I_\kappa\sim e^{-a}/(2a)
\]
by \(y=2a(x-1)\) and dominated convergence. The relative error is \(O(aR/N)=o(r)\), and a fixed positive distance away from 1 costs an exponentially smaller fraction. Since C is negative, Jensen and \(x\ge1\) give
\[
 \frac{Cr}{12}\mathbb E x^4
 \le\log\mathbb E e^{Cr x^4/12}\le\frac{Cr}{12}.
\]
This is a uniform \(Cr/12+o(r)\) statement regardless of whether r tends to zero, a finite positive value, or infinity. The additive error from §2 is negligible even relative to r times the resonant sum, since \(\kappa^2=o(R)\), \(r=o(R)\), \(r\ge1/R\) eventually and \(N\) grows exponentially in R. This proves the first assertion in (L1).

## 4. Canonical pair band, including its first relative correction

For \(x=qR/N\in(0,2]\) write \(u=\kappa x=q|t|\sqrt R\). Then
\[
 \log |p_{qR}(t)|^2
    =-V u^2+ C u^4/(12R)
           +O\!\left(\frac{u^3}{N\sqrt R}
                    +\frac{u^5}{R^{3/2}}+t^2u^2\right).
 \tag{L5}
\]
Here \(q^{-2}u^4/R=t^2u^2\), so no uniform lower bound on q is needed. For \(u\le R^{1/20}\), exponentiate after factoring out the Gaussian; the error relative to the Gaussian and to the first polynomial \(1+C u^4/(12R)\) in the sense of additive error inside the bracket is bounded by a constant times
\[
         u^3/(N\sqrt R)+u^5/R^{3/2}+t^2u^2+u^8/R^2.
\]
For larger u the true terms are bounded by \(e^{-.2u^2}\) by Z2 since \(q|t|\le2\kappa/\sqrt R=o(1)\); the comparison polynomials times the Gaussian have the same rapid tail up to a changed constant. On the mesh \(\Delta u=\kappa R/N\), normalized sums \(\Delta u\sum u^j e^{-c u^2}\) are bounded for every fixed j and the tails past \(R^{1/20}\) are \(O_A(R^{-A})\) for every fixed A, by comparison with the eventually decreasing integrands. The resulting error in \(D_R\) is \(O(\kappa^{-1}R^{-3/2})\). Riemann replacement in each retained term costs \(O(R/N)\), since \(w(x)(\kappa x)^j e^{-V(\kappa x)^2}\) has bounded variation independent of \(\kappa\) for fixed j. The nonreturn and CUE terms of §2 are smaller than the stated error. Thus
\[
 D_R=W_\kappa+\frac{C}{12R\kappa}
        \int_0^{2\kappa} w(u/\kappa)u^4e^{-Vu^2}\,du
                +O(\kappa^{-1}R^{-3/2}).
 \tag{L6}
\]
By dominated convergence \(\kappa W_\kappa\to w(0)\sqrt\pi/(2\sqrt V)\) and the fourth-to-zeroth moment ratio tends to \(3/(4V^2)\). This proves the second assertion in (L1). The one-turn surrogate obeys exactly the same proof without the \(t^2u^2\) error, with quartic \(\kappa_4\). This completes the comparison without replacing any true signed high-clock phase by a first-order Taylor expansion.
