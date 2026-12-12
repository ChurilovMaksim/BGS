# Sparse matching beyond the Gaussian information radius

12 December 2026. **BGS-TRACE-623**, absolute periodic-root law only. This is a geometric result under the actual rooted pair weights at the literal kick. It is not a statement on quantum gap statistics or signed pair contributions. It complements Part V's large matched fraction by studying the opposite regime, where only a sublinear number of dates has any partner.

## 1. Statement

Use Part V's notation
\[
 q_t=p(t)/P,\quad b_t=2t-q_t,\quad
 G_\alpha(t)=q_t+\alpha b_t,\quad
 D_t=1+2P/\chi_t,\quad f_t=2h_t/\chi_t=q_t D_t+b_t.
\]
Let \(t_\sharp\) be the unique root \(p(t_\sharp)=2P\). Since \(p(0)=H>2P>p(1/2)=P\) and \(p\) decreases strictly, \(0<t_\sharp<1/2\). Put
\[
 d_2=2-2t_\sharp,\qquad
 \alpha_{\rm pair}=2/d_2,\qquad D=D_{1/2}.
\]
The name \(d_2\) is justified by \(\int\mu(B_d(x,\delta))\,d\mu(x)\asymp\delta^{d_2}\), below. In particular \(1/D<1/D_{t_\sharp}<2/d_2\), the second inequality following from \(2D_{t_\sharp}-d_2=f_{t_\sharp}>0\).

For \(\delta=m^{-\alpha+o(1)}\), let \(M_\delta\) stand for the cardinality \(m-J_\delta\) of an optimal injective partial match or either number \(m-U_\delta\) of dates with at least one partner (in the corresponding orientation). For \(1/D\le\alpha<2/d_2\), set
\[
 \gamma(\alpha)=\min_{t_\sharp\le t\le1/2}G_\alpha(t)
 =\begin{cases}
  \alpha f_{t_\alpha},&1/D\le\alpha\le1/D_{t_\sharp},
                      \quad D_{t_\alpha}=1/\alpha,\\
  2-\alpha d_2,&1/D_{t_\sharp}\le\alpha<2/d_2.
 \end{cases}
 \tag{S1}
\]
For every fixed \(\epsilon>0\), some \(c,C,\eta>0\) give
\[
 \Pr\{m^{\gamma(\alpha)-\epsilon}\le M_\delta
               \le m^{\gamma(\alpha)+\epsilon}\}
        \ge 1-Ce^{-c m^\eta}
 \tag{S2}
\]
simultaneously for all three counts. For \(\alpha>2/d_2\) there is no pair within tolerance with probability tending to one. At \(\alpha=2/d_2\), \(\log(1+M_\delta)/\log m\to0\) in probability, with the much stronger extremal process approximation treated separately. The value in (S1) is positive throughout the open range and equals 1 at \(\alpha=1/D\), irrespective of the matched **fraction** there. Minimization follows from \(G_\alpha'(t)=2\alpha-(1-\alpha)\chi_t/P\): for \(\alpha<1\) use the monotonicity of \(\chi_t\), and for \(\alpha\ge1\) the derivative is positive. The assertions survive restriction to distinct primitive orbits.

## 2. Stopped-label moments

Take the balanced stopping partition of the Gaussian crossover note (GC), at \(R=\log(C/\delta)\), with \(C\) a sufficiently large constant. Its atoms \(A\) are disjoint symbolic cylinders of lengths \(\ell_A=O(\log m)\), with projected diameter \(\le\delta\). Write \(p_A=\nu_{1/2}(A)\). The Gibbs comparisons for both stopped half sums \(R+O(1)\) give, for every fixed \(t\),
\[
 p_A\asymp e^{-R-P\ell_A},\quad
 \nu_t(A)\asymp_t e^{-2tR-p(t)\ell_A},\quad
 \sum_A p_A^{q_t}\asymp_t \delta^{-b_t}.
 \tag{S3}
\]
Indeed the \(q_t\)-th powers differ from \(e^{b_tR}\nu_t(A)\) by bounded factors. For \(x\in\pi(A)\) and fixed \(C_1>0\),
\[
  \mu(B_d(x,C_1\delta))\le C' p_A
 \tag{S4}
\]
by GC (3). At \(C_1\ge1\) the reverse bound by \(p_A\) is immediate using closed balls and the diameter. Integrate over the stationary symbolic sample to get the claimed correlation estimate at \(q_t=2\). Equivalently this follows by Part V (46) on a translated grid. For the actual pair at any fixed pair of dates the probability of closeness is \(O(\delta^{d_2})\): use (S4) and IV (25) on the independent second root, and the cyclic one-word comparison I §4 on the first. The exponentially small coding-boundary exception is absorbed. The first-moment bound \(O(m^2\delta^{d_2})\) proves the stated claims at and beyond \(2/d_2\).

## 3. Upper bound without a rare-event Markov loss

Set \(t\) to a minimizer in (S1), \(q=q_t\in[1,2]\), and \(z_A=m p_A\). By (S3),
\[
 \sum_A z_A^q\le m^{\gamma(\alpha)+o(1)}.
\]
For use below, a bounded nonnegative function \(g\) of a single padded \(O(\log m)\)-word, with \(m\nu(g)\le m^{\gamma+o(1)}\), has full-period sum \(\le m^{\gamma+\epsilon/2}\) except with a stretched-exponential probability. Indeed split both half-periods into logarithmic residue classes as in GC §4. Each class has \(\asymp m/\log m\) dates, and the relative product upper I §4 transfers the independent Bernstein bound for bounded variables of variance \(\le C\nu(g)\). The proposed total deviation forces one class past a fixed multiple of \(m^{\gamma+\epsilon/2}/\log m\), giving the assertion since \(\gamma>0\). The same proof allows mean total \(\le C m^{\gamma+\epsilon/2}\) and threshold \(\tfrac12 m^{\gamma+\epsilon}\). Constants are uniform for a given bound on \(\|g\|_\infty\).

Call a label heavy if \(z_A>1\), light otherwise. All heavy source dates together are under this upper bound, since \(m\nu(\text{heavy})=\sum_{z_A>1}z_A\le\sum_A z_A^q\). Condition first on the target, as in the uniform Gaussian quantile proof §4. For a target date with label \(B\), the union of light labels whose projections touch its radius-\(\delta\) ball has probability \(\le C p_B\), and a nonempty union implies \(z_B\le C'\). The first assertion follows from (S4) at the target, as all such projections lie in its doubled ball. For the second, any realizing light label has a point within \(\delta\), and its doubled ball contains \(\pi(B)\), so (S4) applies in reverse orientation.

Thus \(m\) times the stationary mass of all touched light source labels is at most \(C\sum_j z_{B_j}1_{\{z_{B_j}\le C'\}}\). The target summand is bounded and its stationary total mean is at most
\[
 \sum_{z_A\le C'} z_A^2\le C''\sum_A z_A^q .
\]
Apply the bounded estimate on the target first, then on the independent source with the resulting deterministic union of touched light labels. Together with the heavy count this gives \(m-U_\delta\le m^{\gamma+\epsilon}\) except with a stretched-exponential probability, reducing intermediate slacks if necessary. Reverse roles. Both counts dominate the optimal injective cardinality.

## 4. Lower bound by independent sparse classes and Poissonization

Choose a fixed tilt \(t\) for which
\[
 x=\alpha D_t>1,\qquad y=\alpha f_t,\qquad
 2+y-2x>\gamma(\alpha)-\epsilon/2>0,
\]
taking a smaller \(\epsilon\) if necessary. On the curved branch take \(t\) just above \(t_\alpha\); at the join take it just above \(t_\sharp\); on the strict last branch \(t=t_\sharp\) works because \(f_{t_\sharp}=2D_{t_\sharp}-d_2\). These choices use the strict increase of \(D_t\) and continuity. The ergodic theorem under \(\nu_t\) puts both stopped lengths at \(R/\chi_t+o(\log m)\) on a set of probability tending to one. Select the corresponding deterministic stopped labels by these length inequalities, with tolerances tending to zero slowly enough. By (S3) their stationary probabilities are uniformly \(p_A=m^{-x+o(1)}\), their tilted probabilities \(m^{-y+o(1)}\) and their number \(m^{y+o(1)}\).

Use one deterministic logarithmically separated cyclic class on each orbit, with the same \(n\asymp m/\log m\) dates and enough gaps for I §4. A failure event for the two complete label vectors is bounded above by a constant times its probability under two independent lists of \(n\) draws from the stationary one-date law, plus an exponentially small boundary term. In that independent model, Poissonize each list length with a separate Poisson variable of mean \(n\). Counts of each label are then independent Poisson of means \(np_A\), on both lists (by the multinomial identity). The number of selected labels appearing on both lists is a sum of independent Bernoulli variables with mean
\[
 \sum_{A\ {\rm selected}}(1-e^{-np_A})^2
       =m^{2+y-2x+o(1)}
\]
because \(np_A=o(1)\) uniformly. A Chernoff lower bound at half this mean has stretched-exponentially small failure. Conditioning both list sizes to equal \(n\) costs at most \(O(n)\) by the Poisson mass at its mean, leaving that conclusion unchanged. Transfer the event as above. Pick one distinct pair of dates per common label: the labels are disjoint and every chosen pair is within \(\delta\). Thus the injective cardinality has the lower bound in (S2), proving the claim.

The exponent \(2/d_2\) for **shortest distance alone** has a classical rapidly mixing stationary analogue in Barros, Liao and Rousseau, [Advances in Mathematics 344 (2019), 311–339](https://arxiv.org/abs/1808.00078). No novelty is claimed for that comparison. Here the power law is for geometrically injective cardinality simultaneously with both one-sided supports of actual periodic root lists, not for a spectral statistic.
