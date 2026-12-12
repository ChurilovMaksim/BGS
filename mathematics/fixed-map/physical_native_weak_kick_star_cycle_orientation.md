# The winding response at central width: a signed all-clock law with two different sign changes

Registry: **BGS-TRACE-654**. Analytic proof and directed arithmetic independently checked internally.

12 December 2026. Scoped project proof. Inputs: **raw_clock_zero_free_turns** (Z), **raw_clock_turn_orientation** (H), **raw_clock_complete_orientation** (B), and the canonical weight definition in **raw_clock_literal_canonical_pair**. No asymptotic statement at fixed classical kick is made. Both signs here refer to actual pinned unitaries of the same family, not two readouts or two choices of boundary condition.

## 1. The results

Let \(R\to\infty\) through the odd Pell periods, \(N=h_R,\ 2N=\lambda^{R/2}-\lambda^{-R/2},\ \lambda=3+2\sqrt2\). Use the normalized trace, \(U(t)=e^{itA}M,\ M^R=\rho I,\ F_{q,R}(x)=\bar\rho^q\operatorname{tr}U(x/q)^{qR}\) from Z. Set
\[
 V=\frac{1650797}{4000000},\quad
 \alpha=\frac{291\pi}{100000},\quad
 B_2=-\frac{39956993}{10^6},\quad B_3=\frac{4583591}{10^7}.
\]
For each positive integer q and separately for its infinite limit define entire even functions
\[
 \begin{split}
 G_q(u)&=-\alpha+\frac{\pi B_3}{2\sqrt2}
  \sum_{j=1}^{q-1}\left[
    \cosh\left(\frac{\pi B_2 u^2}{2\sqrt2\,q\sin(\pi j/q)}\right)-1\right],\\
 G(u)&=-\alpha+\frac{\pi B_3}{\sqrt2}
    \sum_{j=1}^\infty
      \left[\cosh\left(\frac{B_2 u^2}{2\sqrt2\,j}\right)-1\right].
 \end{split}
 \tag{S1}
\]
Then \(G_q\to G\) locally uniformly since \(q\sin(\pi j/q)\ge2\min(j,q-j)\). The first nonconstant coefficient of G is
\[
             [u^4]G=\frac{\pi^3 B_2^2 B_3}{96\sqrt2}
                    =167.130164\ldots .
\]
The full series, not merely this quartic correction, enters the result.

**All finite turns.** Uniformly for every \(1\le q<\infty\) and real u in compact sets,
\[
 \boxed{\displaystyle
 \frac{Nq\sqrt R}{2}\log
      \frac{|F_{q,R}(u/\sqrt R)|}{|F_{q,R}(-u/\sqrt R)|}
                 =u^3\{G_q(u)+o(1)\}.}
 \tag{S2}
\]
The error after removal of \(u^3\) is locally uniform, including at zero. At q=1 the correction in the sum is absent. At diverging q it includes contributions from arbitrarily long odd cycles.

**Complete signed bands.** Set \(t=\kappa\sqrt R/N\), i.e. the classical coupling is \(\tau_N=\kappa\sqrt R/N^2\). For any fixed real compactly supported bounded-variation weight on the positive half line use
\[
 \mathcal E_R(U;\varphi)=\frac RN\sum_{m\ge1}
                    \varphi(m/N)|\operatorname{tr}U^m|^2 .
\]
Locally uniformly for real \(\kappa\),
\[
 \boxed{\displaystyle
 \frac{N^2}{\sqrt R}
       [\mathcal E_R(U(t);\varphi)-\mathcal E_R(U(-t);\varphi)]
 \longrightarrow
  4\kappa^3\int_0^\infty \varphi(r)r^2
                    e^{-V\kappa^2 r^2}G(\kappa r)\,dr .}
 \tag{S3}
\]
For \(\varphi=w=|\widehat b_*|^2\), the left side is exactly
\(N\sqrt R[\Delta_{2,N}(b_*;t)-\Delta_{2,N}(b_*;-t)]\), with no CUE residual. For the raw weight it uses **all** \(N<m\le2N\).

**Separated sign changes.** G increases strictly from a negative value to infinity on \(u>0\), with one positive zero. The right side of (S3) has exactly one positive zero for each of the raw weight \({\bf1}_{(1,2]}\) and the canonical weight w. In increasing \(\kappa>0\) each signed response goes from negative to positive. The following brackets are certified by the companion arithmetic:
\[
 \begin{array}{c|c}
\text{response}&\text{positive zero}\\ \hline
 G&(.085986852,.085986853)\\
 \text{complete raw}&(.051497391,.051497392)\\
 \text{canonical pair}&(.108972084,.108972085).
 \end{array}
 \tag{S4}
\]
In particular at \(\kappa=.08\), for all sufficiently large odd R the positive-kick operator has strictly **larger** complete raw energy and strictly **smaller** canonical pair defect than the negative-kick operator. This is a small difference between two tested bands. Neither a CUE limit nor a fixed-coupling conclusion follows.

## 2. A factorial winding estimate at all bounded central widths

The need for this estimate is substantive: applying H10 at \(x=u/\sqrt R\) would at best justify a small, unspecified disk in u, not even necessarily reaching the first sign change.

Use the unmarked carry runs, independent turn marks, local signs, ordering and branch expansion in H §4. Write
\[
 m_{n,q,R}=i^{-n}[x^n]F_{q,R}(x).
\]
These coefficients are polynomials in \(v=1/q\) of degree at most n, by the fixed-R matrix log as in H §2. Their imaginary parts vanish at \(v=0\) since the infinite-turn endpoint is a Hermitian characteristic function. We claim the following uniform estimate, with a finite absolute C which can increase between bounds:
\[
 |\Im m_{n,q,R}|\le
 \frac{C^n}{q N}
 \begin{cases}
 \displaystyle\sum_{1\le k\le n/2}\frac{R^k}{k!},
                                  &2\le n\le 2R,\\[3pt]
 R^{R/2},                         &n>2R .
 \end{cases}
 \tag{S5}
\]
It suffices to prove this **without** \(1/q\), then apply H's elementary polynomial bound on the nodes \(0,1,1/2,\ldots\) to the imaginary part (the factor polynomial in n is absorbed in \(C^n\)). The second line already follows from the H10 moment proof: at most \(R/2\) proper separated runs can occur, and the full-circle case has only one. The internal phase error before branching in H, and the full-circle case, satisfy the first line directly as well: for k ordered runs the unbranched summation costs at most \(C^n R^k/k!\), and the internal replacement costs at most \(C^n/N\). As there, a full circle requires \(22n\ge R\) so its entire cost can be charged to \(C^n/N\).

It remains to sharpen the stopped branches of H for the first line; nonstopped branches are real after mark averaging and pairing opposite labels. A stopped branch is a forest with one extra edge making a unique inconsistent simple cycle of t vertices. For such a cycle write \(a_i\) for the starting dates, \(L_{ij}=R-2d(a_i,a_j)\) with d the shortest original circular distance. The product along the cycle costs at most
\[
 \frac{C^n}{N}\lambda^{-(\sum L_{ij}-R)/2},
               \qquad \sum L_{ij}\ge R                              \tag{S6}
\]
by H12. Sum the remaining exponential over the cycle starting dates. Choose the first start in R ways, and note that each of its next \(t-1\) edge lengths \(L_{ij}\) allows at most two choices of the next start. For \(\sum L_{ij}=R+s\) the first \(t-1\) positive lengths have sum at most \(R+s\), so the total is at most
\[
 R\,2^{t-1}\sum_{s\ge0}\lambda^{-s/2}
                     \binom{R+s}{t-1}
 \le \frac{C^t R^t}{(t-1)!}.
 \tag{S7}
\]
Indeed \(t\le R/2\), and \((1+s/R)^{t-1}\le e^{s/2}\) is summable after the geometric factor. All counts may ignore parity restrictions.

Orient the remaining forest edges toward this cycle or toward one chosen root in each other component (say, the smallest list index). For fixed local atom lists, summing a leaf start against its parent uses the bound
\[
 \sum_{a_i\bmod R}|f_{ij}|\le 3000 n_i n_j .
\]
For the sum use Z's crossing envelope for each pair of atoms at their translated local offsets: the two-sided sum of \(\lambda^{d-R/2}\) over the **nonzero** circular distances, with multiplicity, is at most 1. Forbidden coincident or overlapping placements are dropped, and the envelope may be summed over all translated placements with distinct atom dates. Successive leaf summation costs R for each free root. Summing over all choices of parents or root symbols is bounded by
\[
       \prod_{i\ {\rm off\ cycle}}\left(R+3000 n_i\sum_jn_j\right)
        \le R^{k-t} C^n,\qquad n\le2R .
\]
Here cycles and other invalid parent assignments in the upper bound only add positive terms. This uses the atom count at a high-degree parent inside the sum, rather than replacing it separately by n at every edge.

There are at most \(k!/(k-t)!\) choices of an ordered cycle, and at most t choices of a stopping edge given the resulting graph. As in H the merge forest and stopping edge determine the branch. The site-list weights for fixed counts and starts sum to at most \(C^n\), using the one-sided \(22n_i\) windows in H, and the number of count compositions is at most \(2^n\). With \(1/k!\) for the ordered list, (S6)–(S7) and the forest sum therefore give at most
\[
 \frac{C^nR^k}{N}\sum_{t=3}^k\frac{t}{(k-t)!(t-1)!}
                    \le\frac{C_1^nR^k}{N k!}
\]
using the binomial sum. This proves (S5).

For a fixed complex disk \(|u|\le K\), set \(f(u)=F_{q,R}(u/\sqrt R)\), \(f^\dagger(u)=\overline{f(-\bar u)}\). Equation (S5) proves
\[
             f-f^\dagger=O_K(1/(Nq)),\qquad
   (f-f^\dagger)_{\rm odd}=O_K(1/(Nq\sqrt R)).
 \tag{S8}
\]
Indeed sum over \(n=2k+j\) in the first line of (S5): the majorant after removing \(1/(Nq)\) is
\(\sum_{k\ge1}(CK)^{2k}/k!\sum_{j\ge0}(CK/\sqrt R)^j\), and odd n require \(j\ge1\). The second line costs \(O_K(R^{-R/4})\) for large R. Also by Z1,
\(f,f^\dagger=e^{-Vu^2/2}+O_K(R^{-1/2})\) uniformly; in particular their odd parts are \(O_K(R^{-1/2})\). Consequently (S8) holds with \(f-f^\dagger\) replaced by \(\log f-\log f^\dagger\): divide the difference by the interpolating function \(f^\dagger+s(f-f^\dagger)\) and integrate \(0\le s\le1\). The interpolants are uniformly close to the nonzero even Gaussian, so their reciprocals are bounded with odd parts \(O_K(R^{-1/2})\). The branch identity holds by agreement at zero.

Thus the analytic functions
\[
       \mathcal O_{q,R}(u)
        =\frac{Nq\sqrt R}{2}(\log f-\log f^\dagger)_{\rm odd}(u)
 \tag{S9}
\]
are locally bounded uniformly in all q and sufficiently large R. On real u they equal the left side of (S2). Their linear term vanishes exactly. To prove local uniform convergence, including after division by \(u^3\), it suffices to establish the coefficient limits: use a concentric larger disk and Cauchy's estimate for the geometric tails. This argument is why no smallness assumption on the central parameter K remains.

## 3. Which connected configurations survive?

Use \(C_{n,R}(v)=[x^n]R^{-1}\log F_{q,R}(x)\) as in H. The coefficient of order \(2k+1\) of (S9) is
\[
                    N q R^{1-k}\Re C_{2k+1,R}(v).                  \tag{S10}
\]
For \(k=1\) its limit is \(-\alpha\) by H9. For fixed larger k first take the limit **without q** at each fixed positive integer q. The polynomial in v then has bounded degree depending only on k and no constant term. Its coefficients converge by interpolation on finitely many nodes, so multiplying back by q gives uniform convergence on the entire discrete set of finite turns. This avoids multiplying pointwise error bounds by an unbounded q.

At fixed degree use the exact formal connected-graph expansion of the scalar logarithm of the marked run gas. Explicitly sum ordered lists of l polymer occurrences with weight \(1/l!\), take the product of their activities and sum over connected simple graphs on their indices with factor \(f_{ij}=\xi_{ij}-1\) per edge. Overlap, adjacency and repeated occurrences have \(f=-1\). Marks on the occurrences are independent, and averaging is performed after multiplying all edge factors. The formula follows from expanding \(\prod(1+f)\), with repeated compatible appearances killed by the hard exclusion, and partitioning every graph by its connected components. Only finitely many terms occur at fixed order and size.

There are \(l\le k\) runs at degree \(n=2k+1\), for large R all proper. For each fixed graph and site configuration, after averaging marks and pairing opposite atom labels, the imaginary part with the factor \(i^n\) stripped is \(O_n(1/N)\). To see this replace the internal phases by their plane signs as in H. Ignore hard edges, whose factors are real constants. If the remaining edges satisfy (H11), the mark reversal conjugates them and the resulting average with paired labels is real. Otherwise an inconsistent cycle gives \(O_n(1/N)\) by H12. This applies also to configurations with repeated or overlapping supports. The original interior-phase error obeys the same estimate. Thus each l costs \(O_n(R^l/(NR))\) in the real odd log coefficient, where the last denominator R normalizes the log. All \(l<k\) vanish in (S10) at fixed q.

For \(l=k\), one run has three atoms, all others two. Their finite internal types relative to their starts are independent of R for large R. With \(a_i\) the starts, summation normalized by \(R^{-k}\) is integration over \(s_i\in[0,1)\) with \(a_i=\lfloor Rs_i\rfloor\). The pointwise bound just proved applies **after multiplication by N**, so bounded convergence is available. Outside a null set the limiting s are distinct and no two are antipodal. There are then eventually no hard edges, and every \(f_{ij}\) is exponentially small, with exponent
\[
       |f_{ij}|\le C_n\lambda^{-L_{ij}/2},
       \qquad L_{ij}=|2(a_j-a_i)-R\operatorname{sgn}(a_j-a_i)|.
\]
Consequently for \(k\ge2\) the internal error \(O_n(1/N)\) times the product of the edges tends to zero at the indicated scaling. A consistent graph contributes nothing after stripping it. An inconsistent graph containing **any** edge in addition to one inconsistent simple cycle also gives zero in the limit, since the cycle already costs \(1/N\). The only possible graph is therefore a simple cycle through all k runs; in particular \(k=2\) gives zero.

For a directed cycle put \(\delta_i=(a_{i+1}-a_i)\bmod R\) in \(1,\ldots,R-1\). Then \(L_{i,i+1}=|2\delta_i-R|\), and the sum of \(2\delta_i-R\) is \(R(2w_0-k)\) where \(w_0=\sum\delta_i/R\) is the integer number of forward wraps. Inconsistency means \(2w_0-k\ne0\). Nonvanishing after multiplication by N requires equality in the limiting lower bound \(\sum L_{i,i+1}\ge R\), since a strict gap proportional to R forces exponential decay. Hence k is odd and all directed increments are on the same side of the half-period. Orient the cycle uniquely so that
\[
        \delta_i<R/2,\qquad w_0=(k-1)/2,\qquad \sum_i L_{i,i+1}=R.
 \tag{S11}
\]
These conditions are eventually exact at almost every contributing point.

For each fixed **directed** cycle the volume of (S11) is \(2^{1-k}/(k-1)!\): fix the first position and replace the next \(k-1\) positions by consecutive forward gaps modulo 1, a measure-preserving triangular torus change of variables. In coordinates \(\epsilon_i=1/2-\delta_i/R\) the limiting domain is \(\epsilon_i>0,\ \sum_{i<k}\epsilon_i<1/2\). The last coordinate is determined by the sum \(1/2\) and satisfies the same strict bounds. There are \((k-1)!\) directed cycles on the labelled runs. Summing them counts each contributing undirected cycle exactly once at that configuration, and the total geometric factor is \(2^{1-k}\). As a finite check, for each chosen anchor the admissible odd lengths \(L_i=2s_i+1>0\) along an oriented cycle sum to R. Their count is \(\binom{(R+k-2)/2}{k-1}\) by stars and bars. No proper contiguous subchain revisits a start: it would require a positive partial sum of lengths less than R to be a multiple of R. Dividing by \(R^{k-1}\) recovers the volume. For k at least five these cycles need not proceed in the sorted chronological order.

## 4. The oriented cycle contraction

For an atom a in run i write \(U_{ia}=S^{d_{ia}}u_{ia}\), where \(d_{ia}\) is the nonnegative offset from the run start; then \(\sum_a U_{ia}=0\) over the integers. Let \(U^\pm=U_1\pm\sqrt2 U_2\). Write the time of each atom as \(a_i+d_{ia}+R b_{ia}\bmod qR\) with independent uniform local marks. For an edge \(i\to i+1\) satisfying (S11), cut just before \(a_i\). The second run has relative marks \(b_{i+1,b}-c_i\bmod q\), where \(c_i={\bf1}_{a_{i+1}<a_i}\), and \(\sum_i c_i=w_0\). A same-turn second block is after the first. Put
\[
 H_c(b,b')={\bf1}_{(b'-c\bmod q)<b},\qquad
 Z_i=\sum_{a,b}U_{ia}^- U_{i+1,b}^+
                         H_{c_i}(b_{ia},b_{i+1,b}).
\]
The exact commutator in the grouped-to-chronological inversion has exponent in turns \(-\det(U,S^{\delta_i}U')/N\). Indeed the first run is grouped before the second, and exchanging that pair costs the negative determinant under the convention of Z. Using
\[
 \det(U,S^\delta U')=
       (U^-\lambda^\delta U'^+-U^+\lambda^{-\delta}U'^-)/(2\sqrt2)
\]
and the exact expression for N, we obtain pointwise in the above region
\[
     \lambda^{L_{i,i+1}/2} f_{i,i+1}\longrightarrow
                      -\sqrt2\,\pi i\,Z_i .
\]
This uses both \(\delta_i\to\infty\) and \(L_{i,i+1}\to\infty\), valid at generic positions. Since \(N\lambda^{-R/2}\to1/2\), the whole product multiplied by N tends to \(\tfrac12(-\sqrt2\pi i)^k\prod_i Z_i\).

The exact contraction of the mark average is particularly simple. Put
\[
 D_i=\sum_a U_{ia}^+U_{ia}^-=\sum_a (u_{ia,1}^2-2u_{ia,2}^2),
 \qquad P=I-q^{-1}{\bf1}{\bf1}^T .
\]
At vertex i an incoming and outgoing mark must either belong to the same atom or to distinct atoms. The same-atom contributions sum to \(D_i\delta_{bc}/q\), and the distinct-atom ones sum to \(-D_i/q^2\) by the two zero sums. Independence across runs now gives the ordinary matrix trace
\[
 \mathbb E\prod_i Z_i=
 \Big(\prod_i D_i\Big)q^{-k}\operatorname{Tr}
                             \prod_i(PH_{c_i}P).
\]
On a nonconstant Fourier mode \(b\mapsto\omega^b,\ \omega^q=1\), \(P H_c P\) has eigenvalue \(\omega^c/(\omega-1)\), by the finite geometric sum. The constant mode is killed. With \(k=2p+1,\ w_0=p\), the normalized trace factor equals
\[
 q^{-k}\sum_{\omega\ne1}\frac{\omega^p}{(\omega-1)^k}
       =\frac{(-1)^{p+1}}{(2q)^k}
                \sum_{j=1}^{q-1}\csc^{2p}(\pi j/q).
 \tag{S12}
\]
Indeed \(\omega^p/(\omega-1)^{2p}=(-1)^p(2\sin(\pi j/q))^{-2p}\) and \(\Re(1/(\omega-1))=-1/2\), with conjugate modes paired. At \(q=1\) the sum is empty.

The sum of \(D_i\) against the plane weights of all k-independent rooted run types of size \(s=2,3\) is \(B_s\) in §1. Explicitly, with \(j_1=0\) and \(g_u=(-1)^{u_1u_2}a_u\),
\[
 B_s=\frac1{s!}\sum_{j_2,\ldots,j_s\in\mathbb Z}\ 
 \sum_{\sum S^{j_i}u_i=0}
 \left(\prod_{i=1}^s g_{u_i}\right)
                 \sum_{i=1}^s (u_{i,1}^2-2u_{i,2}^2).
 \tag{S13}
\]
To see the normalization, a closed tuple of two or three atoms occurs in just one run since each run requires at least two atoms. At fixed order recentering a closed tuple at its first labelled date rather than the start costs no factor: both normalize the R translations once. The \(s!\) removes permutations of the tuple, leaving the site factorials for the ordered lists. The gap bound in H §3 restricts all signed lags to \([-6,6]\), and the companion integer enumeration computes (S13).

Finally the one triple run can be chosen in k ways, against the ordered-list factor \(1/k!\). Multiply the geometric factor \(2^{1-k}\), phase factor \(\tfrac12(-\sqrt2\pi i)^k\), \(i^{2k+1}\), mark factor (S12), and \(q B_2^{k-1}B_3\). The phase sign \(i^{2k+1}(-i)^k=(-1)^{p+1}\) cancels the sign in (S12). For \(k=2p+1\ge3\) the limiting coefficient of (S10) is precisely
\[
 \frac{\pi B_3}{2\sqrt2\,(k-1)!}
  \left(\frac{\pi B_2}{2\sqrt2\,q}\right)^{k-1}
                          \sum_{j=1}^{q-1}\csc^{k-1}(\pi j/q).
\]
It is zero for even k. This proves the coefficients of \(u^3G_q(u)\). By (S8)–(S10) the convergence is locally uniform in u and uniform over all finite q. The same holds for the limiting series as a family in q by the uniform bound following (S1). This proves (S2).

## 5. From returns to complete bands

At \(m=qR=rN\) set \(u=\kappa r\). By Z the two squared normalized traces converge to \(e^{-Vu^2}\) uniformly over this compact u range. Using the real mean-value theorem and (S2), one obtains
\[
 \frac{N^2}{\sqrt R}
    \left(|\operatorname{tr}U(t)^{qR}|^2-
          |\operatorname{tr}U(-t)^{qR}|^2\right)
       =4\kappa^3 r^2 e^{-V\kappa^2 r^2}
                   \{G_q(\kappa r)+o(1)\}.
\]
The appearance of \(r^2\) rather than \(r^3\) uses \(q=rN/R\). The gain \(u^3\) in (S2) makes this valid uniformly down to the first return, in the sense of the displayed bounded error in braces. On every region \(r\ge\epsilon>0\) the turn count tends uniformly to infinity; use \(G_q\to G\). The small-r tail is bounded by a constant times its \(r^2\) Riemann sum. Summing with mesh \(R/N\) proves the formula for the multiples.

The nonmultiples are negligible in this **difference** by B §§B–C. To recall the estimate, put \(V_t=e^{it B/R}M\) with \(B=\sum_{j<R}M^jAM^{-j}\) and \(\beta=N t=\kappa\sqrt R\). On any compact \(m/N\) interval, the Weyl-algebra coefficient norm before the final \(M^m\) of the discrepancy between \(U(t)^m\) and \(V_t^m\) is \(O(e^{C|\beta|}(1+\beta^2)R/N)\), by matching the first-order full-block terms. For a nonmultiple the twisted trace costs \(O(N^{-2/3})\) by C11/Z10. The opposite signs for \(V_t\) are paired by \(qR+d\leftrightarrow qR+R-d\), costing the same norm bound and \(R\,\mathrm{Var}(\varphi)\) in summed weight variation. The error even after the larger normalization \(RN^2\) is \(O_\varphi(e^{C|\beta|}(1+\beta^2) R^3 N^{-1/3})\), which tends to zero uniformly on every compact set of \(\kappa\). This part of B never uses \(\beta=o(\sqrt R)\); only its previous resonant expansion did. This completes (S3).

## 6. Unique sign changes

The G assertion follows directly from (S1), using \(B_3>0\). Write \(u_0\) for its unique positive zero, and \(f(u)=u^2 e^{-Vu^2}G(u)\). For the raw weight the sign for positive \(\kappa\) is that of
\(\int_\kappa^{2\kappa}f(u)\,du\). It is negative up to \(u_0/2\), positive from \(u_0\) onward, and has strictly positive derivative \(2f(2\kappa)-f(\kappa)\) in between.

For the canonical weight, \(w\) is positive on \((-2,2)\), zero outside, even and log-concave. Here is a direct verification of log-concavity. The log of the defining bump \(\phi(s)=e^{-1/(1-s^2)}{\bf1}_{|s|<1}\) is concave in the interior. Thus the kernel \(\phi(x-y)\) has nonnegative two-by-two minors for increasing x and y, since the two diagonal differences are more balanced than the off-diagonal ones and have the same sum. This includes vanishing exterior values by interval support. For the convolution kernel \((\phi*\phi)(x-y)\), expand its minor and split the double integral into the two orderings of the intermediate points. After swapping them in one region the integrand is the product of the two minors, hence nonnegative. Taking equally spaced x and y gives midpoint log-concavity, and continuity gives full log-concavity. Squaring and normalizing preserves it.

Now \(w(u/\kappa_2)/w(u/\kappa_1)\) is nondecreasing on \(0<u<2\kappa_1\) for \(\kappa_2>\kappa_1>0\): the log derivative of w is nonpositive and nonincreasing on the positive half, and the ratio uses the larger denominator scale in the numerator. Consequently \(\int_0^{2\kappa} f(u) w(u/\kappa)\,du\) can cross zero at most once from below. Indeed if it is nonnegative at \(\kappa_1\), then \(2\kappa_1>u_0\); multiply by the above ratio at \(u_0\) to obtain a lower bound at \(\kappa_2\) on the shared support, and the new interval contributes strictly positively. It is negative at small \(\kappa\) and positive at large \(\kappa\), since the negative part is bounded on \([0,u_0]\) while the first cosh term gives exponential growth on \([\kappa,3\kappa/2]\): \(|B_2|/(2\sqrt2)> V\) and w is positive on \([1,3/2]\). Continuity completes the proof. The arithmetic in (S4) is independent of this uniqueness argument.

## 7. Exact numerical guard

The companion **raw_clock_star_cycle_orientation_replay.py** uses only integer and rational arithmetic for every asserted inequality. It checks (S13) on 36 pairs and 630 triples, 218,252 finite ordered cycles at odd periods 5 through 11 with lengths up to seven vertices, and 248 mark traces (\(1\le q\le31,\ 1\le p\le8\)). For the last check it constructs the integer circulants \(q^2 P H_c P\). Independently the circulant with first row \(q^2-1-6j(q-j)\) is \(12q\) times the inverse cycle Laplacian on the nonconstant modes and zero on constants, as verified by second differences. Hence comparing its powers with the projected mark products checks (S12) without floating trigonometry.

For \(0\le u\le .22\), put \(c=B_2^2/8\). Then \(c u^4<1/2,\ Vu^2<1/50\). Use
\[
 G(u)=-\alpha+\frac{\pi B_3}{\sqrt2}
         \sum_{j\ge1}\frac{\zeta(2j)(c u^4)^j}{(2j)!}.
\]
This follows by absolute convergence of (S1). Enclose \(\sqrt2\) by integer square root, and \(\pi\) by 40 terms of the alternating arctangent expansion in Machin's identity. Enclose each \(\zeta(2j)\) by summing to \(10^5\) rounded down on a grid of width \(10^{-36}\), adding the full rounding allowance to the upper bound, and bounding the tail by the lower and upper integral tests. Retain \(1\le j\le8\), and multiply by the degree-eight Taylor polynomial in \(V u^2\) for \(e^{-Vu^2}\). For G alone or the product, the uniform error is at most
\[
       2.2\,(1/2)^9\,2/18!+3(1/50)^9/9!<10^{-17},
\]
since \(\zeta(2j)<2,\ \pi B_3/\sqrt2<1.1\), and the truncated G has modulus less than 3. This controls every zero bracket in (S4).

At \(u=\kappa r\) the product polynomial is of degree 24 in \(y=(r/2)^2\). For the raw band evaluate each normalized moment by
\[
          \int_1^2 r^2y^j\,dr=\frac{8(1-2^{-2j-3})}{2j+3}.
\]
For the canonical band use the directed 4096-mesh convolution argument of **raw_clock_literal_canonical_pair**, replacing its power \(r^q\) by \(r^2(r/2)^{2j}\) for \(0\le j\le24\). On \([-2,2]\) its derivative of order l is bounded by \(4\cdot25^l\) since the degree is at most 50. Thus in the notation of that proof the outer moment error becomes \(2\cdot45\cdot4\cdot4e_n+32\epsilon_F\), with the same denominator, node and convolution enclosures. The exact replay checks that every normalized moment interval has width less than \(10^{-12}\); signed polynomial coefficients are multiplied using both interval endpoints. Finally add \(10^{-17}\int r^2\varphi(r)\,dr\) to the error for either nonnegative test. The closest certified endpoint margin in these unscaled integral signs is greater than \(1.4\cdot10^{-12}\). The replay separately verifies positivity for the raw sign and negativity for the canonical sign at \(\kappa=.08\). These checks bound the limiting coefficients, not a finite dimension at which the small asymmetry first has its limiting sign.

## 8. Transverse finite zeros and the two-term commuting comparison

The convergence in (S3) holds with all fixed real derivatives on compact \(\kappa\)-intervals. Indeed complexify each squared trace \(f(\kappa)\) as \(f(\kappa)\overline{f(\bar\kappa)}\). The log identity (S9) is already holomorphic. The difference of the two complexified squared traces on multiples follows by integrating the exponential along the segment between their analytic logarithms. Both complexified squared traces have leading term \(e^{-V\kappa^2 r^2}\), their logs uniformly close to \(-V\kappa^2 r^2\) by Z. The estimates of §5 thus hold on every fixed complex disk with the same \(r^2\) gain, rather than invoking the real mean-value theorem. The exact paired residual identity of B after complexification holds by equality on the real axis, or by applying adjunction at the conjugate argument. All of its coefficient-norm errors use absolute values and are still negligible. Local uniform convergence of the Riemann sums and Cauchy's derivative bounds give the assertion.

Both positive zeros in (S4) for the complete bands are simple with positive derivative. This was already seen for the raw weight. For the canonical weight, writing \(F=\phi*\phi\), the identity \(F(0)-F(x)=\|\phi-\phi(\cdot-x)\|_2^2/2>0\) for nonzero x and log-concavity show that \((\log w)'(x)<0\) on \(0<x<2\). Thus
\[
 T_\kappa(u)=\partial_\kappa\log w(u/\kappa)
                   =-u(\log w)'(u/\kappa)/\kappa^2
\]
is strictly increasing on \(0<u<2\kappa\). At a zero of the canonical response, differentiate the integral in §6 under the smooth compactly supported weight. The endpoint term vanishes, and by subtracting \(T_\kappa(u_0)\) the derivative has sign that of
\[
 \int_0^{2\kappa} f(u)w(u/\kappa)
                          \{T_\kappa(u)-T_\kappa(u_0)\}\,du>0 .
\]
The integrand is interpreted through the derivative of w at the boundary. Consequently for every sufficiently large odd R each true signed difference in (S3) has a unique zero in a fixed small neighborhood of its own limiting zero; these finite zeros converge to their respective limits. On any fixed compact subset of \((0,\infty)\) away from those neighborhoods the signs are eventually those of the limiting responses. No global count of finite zeros arbitrarily near zero or at unbounded widths is asserted.

Finally retain the single comparator \(V_t=e^{it B/R}M\) of B, distinguished from the variance V. On each compact set of \(\kappa\) one has
\[
 \begin{split}
 \frac{N^2}{R}[\mathcal E_R(U(t);\varphi)-\mathcal E_R(V_t;\varphi)]
 &=\frac{\mathcal D\kappa^4}{12}
            \int_0^\infty \varphi(r) r^2 e^{-V\kappa^2r^2}\,dr\\
 &\quad+\frac{2\kappa^3}{\sqrt R}
            \int_0^\infty \varphi(r) r^2 e^{-V\kappa^2r^2} G(\kappa r)\,dr
            +o(R^{-1/2}).
 \end{split}
 \tag{S14}
\]
To see this, the log ratio of squared moduli to the comparator at a multiple is the sum of the sign-balanced log ratio in (H1), \(q'=\infty\), and the oriented log ratio in (S2). For \(x=u/\sqrt R,\ u=\kappa r\), after multiplying by \(N^2/R\) the former is \(\mathcal D\kappa^4r^2/12+O_K(r^2/R)\), and the latter is \(2\kappa^3 r^2(G_q(u)+o(1))/\sqrt R\). The comparator squared trace is \(e^{-Vu^2}(1+O_K(R^{-1}))\) by the even real Taylor series at infinite turns, so exponentiation preserves the two displayed orders. The multiples in the leading term have Riemann error \(O_K(R/N)\), those of the second term converge as in §5, and the nonmultiples are negligible by (B4). This separates the larger, positive even response to averaging the generator from the smaller signed response distinguishing opposite kicks. The latter is present in the true bands without the comparator.
