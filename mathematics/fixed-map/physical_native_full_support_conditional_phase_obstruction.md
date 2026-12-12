# Pressure-typical orbit pairs. XIV: the cost of full support and the absolute-scale obstruction for conditional phase tests

12 December 2026. **BGS-TRACE-628**, independently reviewed, after I, IV and V. This is a sharp limit on possible improvements of [physical_native_dense_phase_hidden_area_block.md](physical_native_dense_phase_hidden_area_block.md) (D1) when the observation includes the other root. It does **not** preclude stronger cancellation for the comparison matrix alone. It does not evaluate the full signed trace.

## 1. Statement

As throughout, \(\delta=m^{-\alpha+o(1)},\ m\asymp N\), odd \(N\to\infty\), fixed physical coupling, independent roots with the actual positive law \(w\). Use
\[
 P=p(1/2),\quad D_t=1+2P/\chi_t,\quad
 q_t=p(t)/P,\quad b_t=2t-q_t,\quad
 f_t=2h_t/\chi_t,\quad h_t=p(t)+t\chi_t,\quad \chi_t=-p'(t).
\]
Assume
\[
 1/D_1\le\alpha<1/D_{1/2}=1/D .
\]
This includes \(\alpha=1/2\) by strict curvature. There is a unique \(t=t_\alpha\in(1/2,1]\) with \(\alpha D_t=1\); put
\[
 G_*=q_t+\alpha b_t=\alpha f_t\in(0,1).
\]
The assertions follow from V §2 and strict convexity: \(G_\alpha(u)=q_u+\alpha b_u\) has a strict minimum at \(t\), and \(G_\alpha(1/2)=1\).

Write \(\mathcal E=(1_{\{d(x_i,y_j)\le\delta\}})_{i,j\bmod m}\) for the full labelled comparison matrix. Let \(\mathcal M\) denote existence of a perfect matching within \(\delta\), and \(\mathcal U_x,\mathcal U_y\) the events of no zero source row and no zero target column respectively. Then
\[
 \boxed{
 \Pr(\mathcal M),\quad
 \Pr(\mathcal U_x\cap\mathcal U_y),\quad
 \Pr(\mathcal U_x),\quad\Pr(\mathcal U_y)
       =\exp[-m^{G_*+o(1)}].
 }
 \tag{XIV1}
\]
The notation means \(\log(-\log\Pr)/\log m\to G_*\) for each quantity. The same estimates hold in probability for the corresponding conditional probabilities given the entire target \(y\). All statements persist after conditioning on distinct primitive orbits.

For every integer \(k\), on \(\mathcal U_x\) the conditional phase \(\zeta(x)^k\) is **determined exactly** by \((\mathcal E,y)\). In particular
\[
 \begin{split}
 \sup_{|G|\le1}\left|\mathbb E[\zeta(x)^k G(\mathcal E,y)
                                    1_{\mathcal M}]\right|
  &=\Pr(\mathcal M),\\
 \sup_{|G|\le1}\left|\sum_{x,y}\beta(x)\overline{\beta(y)}
                 G(\mathcal E,y)1_{\mathcal M}\right|
  &= Z_m^2\Pr(\mathcal M)
   = \exp[2mP-m^{G_*+o(1)}].
 \end{split}
 \tag{XIV2}
\]
The identities also hold with \(\mathcal M\) replaced by either \(\mathcal U_x\) or \(\mathcal U_x\cap\mathcal U_y\). The root sums in (XIV2) use the unrestricted rooted law; with restriction to distinct primitive orbits, the probability factor on the right is the corresponding **joint** probability under the original law, of the same asymptotic order. Thus unrestricted observation-dependent raw cancellation cannot even lower the exponential growth rate \(2P\) when the other root is included. This is compatible with a normalized \(o(1)\) or stretched-exponential upper.

## 2. A synchronized histogram gives the lower bound

Take a deterministic grid of standard squares of side \(v\asymp\delta\), diameter below \(\delta\) in the metric of I, with a fixed half-open rule. Write \(H_x=(H_x(A))_A\) for the histogram of the \(m\) source dates and \(K_x\) for its number of nonzero entries. By IV (25)–(28), at any prescribed date the probability to lie in \(A\) is at most \(C\mu(A)\); use an enclosing ball and the concentric inscribed ball together with doubling, and the arbitrary-date version of I (1). By V (46) and \(0\le q_t<1\),
\[
 \mathbb E K_x
 \le\sum_A\min(1,Cm\mu(A))
 \le C_t m^{q_t}\sum_A \mu(A)^{q_t}
 \le C'_t m^{q_t}v^{-b_t}=m^{G_*+o(1)}.
 \tag{XIV3}
\]
This includes \(q_t=0\) at the left endpoint since every cell has positive stationary mass.

Fix \(0<\epsilon<1-G_*\). With probability tending to 1, \(K_x\le m^{G_*+\epsilon/3}\). There are at most
\(\exp[O(m^{G_*+\epsilon/3}\log m)]\)
such histograms: the grid has only \(m^{2\alpha+o(1)}\) cells; specify each occupied cell and its count up to \(m\). If two histograms agree, an arbitrary within-cell pairing gives a complete bijection. By Cauchy–Schwarz applied to the histogram probabilities of two independent copies,
\[
 \Pr(\mathcal M)\ \ge\ \Pr\{H_x=H_y\}
        \ \ge\ \exp[-m^{G_*+\epsilon}]
 \tag{XIV4}
\]
eventually. Moreover except on a set of targets of probability tending to zero, \(\Pr_w\{H_x=H_y\mid y\}\ge e^{-m^{G_*+\epsilon}}\): each of the above typical histograms having mass below this threshold contributes at most that mass, and their number has strictly smaller logarithm. This also proves the conditional lower bound.

## 3. Rare regions give the matching upper exponent

Choose a fixed \(t'>t\) arbitrarily close and write
\[
 x'=\alpha D_{t'}>1,\quad y'=\alpha f_{t'},\quad
 z'=1+y'-x'.
\]
Here \(x',y',z'\) denote exponents only. With \(t'\) sufficiently close, \(0<z'<y'<1\) and \(z'>G_*-\epsilon/3\), by strict increase of \(D_t\) and continuity. This also works when \(t=1\), using finite \(t'>1\).

By the separated-center construction V (47), choose \(M=m^{y'+o(1)}\) deterministic centers \(z_l\) pairwise more than \(10\delta\) apart, such that the \(\mu\)-mass of each of their balls of radius \(c\delta\) is \(m^{-x'+o(1)}\), uniformly for the fixed factors \(c=1/4,1/2,2,3\). Enclose the union of radius-\(2\delta\) balls from outside by a centered \(C_0\log m\) word event, projecting into the union of radius-\(3\delta\) balls. Its stationary probability is at most \(m^{y'-x'+o(1)}\), so over all target dates its expected stationary count is at most \(m^{z'+o(1)}=o(M)\). By I (7) the probability of at least \(M/2\) such target visits is
\[
 O\!\left(\exp[-c M/\log^2m]\right)+O(e^{-c m}).
 \tag{XIV5}
\]
Indeed the deviation threshold is at least \(M/3\), and the quadratic Bernstein term is larger than the linear one. Include all target boundary ambiguities in the exponential exception.

For every remaining target at least \(M/2\) centers have **no** target visit within \(2\delta\), by disjointness. A source visit within \(\delta/2\) of any such center has no target partner. Conditional on the fixed target take the inner union of words whose projections lie in these \(\delta/2\) balls; choose the same \(O(\log m)\) radius large enough to include all lifts from the concentric \(\delta/4\) balls. Its stationary mass is at least \(m^{y'-x'+o(1)}\), uniformly over these subfamilies. Absence of all such source visits costs at most
\[
 C\exp[-m^{z'+o(1)}]+O(e^{-c m})
 \tag{XIV6}
\]
by a decimated class of \(\asymp m/\log m\) dates in I §4. The number of subfamilies costs nothing: the choice was deterministic after conditioning on the independent target. Equations (XIV5)–(XIV6) yield \(\Pr(\mathcal U_x)\le \exp[-m^{G_*-\epsilon}]\) eventually, and the conditional statement outside the target exception. Interchanging lists gives the same integrated bound for \(\mathcal U_y\); its conditional version given \(y\) follows directly by Markov at a slightly weaker exponent from this integrated upper bound. Combine with (XIV4) and the inclusions, and let \(\epsilon\downarrow0\). I §1 removes exponentially small imprimitive/same-orbit probabilities, negligible against (XIV4). For the conditional lower under that restriction, exclude imprimitive targets and remove at most \(O(e^{-cm})\) source probability uniformly for each remaining target: same-orbit roots have at most \(m\) choices with exponentially small individual weights by I (1). This proves (XIV1).

## 4. Why full conditional cancellation cannot hold at trace scale

For fixed \(y\) and \(\mathcal E\) without a zero row, choose one \(j(i)\) with \(\mathcal E_{i,j(i)}=1\) for each \(i\). Two possible period-\(m\) roots \(x,\widetilde x\) for this same record have \(d(x_i,\widetilde x_i)\le2\delta\) at every date, hence at all integer times by periodicity. Since \(2\delta<r_*\) eventually, expansivity I §1 forces \(\widetilde x=x\). The map from the record to the root thus exists on the realizable event without a zero row. There are only finitely many roots for fixed \(m\). Taking the test there to be \(\overline{\zeta(x)^k}\) gives the first identity (XIV2); for the raw pair take \(\overline{\zeta(x)}\zeta(y)\) to align each contribution. Elsewhere the test can be zero. The opposite inequalities follow by modulus, and \(Z_m=e^{mP}(1+O(N^{-1}))\) gives the last exponential form.

This demonstrates an obstruction to uniform estimates against all functions of the matrix **and the target**, even if one keeps distinct primitive assignments only. A function of the matrix alone cannot in general be replaced by the test just constructed. Nothing here gives a lower bound for the unmasked coherent sum.
