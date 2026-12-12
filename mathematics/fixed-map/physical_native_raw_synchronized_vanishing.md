# Vanishing synchronized damping by exact Weyl escape; a bare obstruction

12 December 2026. Working proof for independent audit. Use R = **bgs_20261212_raw_synchronized_analytic.md**, D = **bgs_20261212_raw_synchronized_diagonal.md**, K = **bgs_20261212_raw_geometric_skew_cancellation.md**, and E = **bgs_20261212_raw_synchronized_weyl_escape.md**. In particular we use the exact bare-plus-kick cone inequality E (E2), not a growing-time Egorov estimate. All dimensions are odd, \(m\asymp N\), and all conventions are R's with \(\tau=10^{-80}\) fixed except in the explicitly marked bare comparison in §V5.

## V1. Result

Put
\[
 V_0(x,y)=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y),\qquad
 a_j(x,y)=1-\epsilon_j V_0(x,y),\quad 0<\epsilon_j\le 1/4 .
\]
There is a fixed constant \(C_*>0\) such that if
\[
    \epsilon_{\min}=\min_j\epsilon_j\ \ge\
                 C_*\,\frac{(\log N)^2}{N},
       \qquad \bar\epsilon=m^{-1}\sum_j\epsilon_j=o(1),         \tag{V1}
\]
then, for every fixed bare Wiener weight D,
\[
 \boxed{\displaystyle
 \sum_{X,Y\in Z_m}\beta(HX)\overline{\beta(HY)}D(X,Y)
                 \prod_{j<m} a_j(F^j HX,F^j HY)
         =\int D(H^{-1}z,H^{-1}z)\,dz+o(1).}                  \tag{V2}
\]
D may range over compact sets in the Wiener norm. The contribution on distinct primitive orbits is \(o(1)\). For \(D=1\), one can take every cyclic offset, with leading contribution on the rotated diagonal; summing over offsets gives \(m+o(m)\), with \(o(m)\) from distinct primitive orbits. Each pair is then weighted by the sum of all offset weights and not by a Boolean union.

Quantitatively, for every fixed \(A>0\) one can choose \(C_*(A)\) so that for \(D=1\) the error from 1, before removing the identical-root diagonal, is \(O(\bar\epsilon+N^{-A})\). For a common strength \(\epsilon_j=\epsilon_N\), the assertion of convergence alone holds over the whole interval \([C_*(\log N)^2/N,1/4]\): subsequences bounded below follow from D and those tending to zero from (V1). At the bottom of this interval all weights are positive, no smaller than \(\exp(-O((\log N)^2))\); the positive pair mass remains \(\exp(2Pm+o(m))\). Nevertheless the estimate cannot simply be evaluated at zero strength.

## V2. Exact difference channel and the block gap

The mask has finite Fourier support, so we may use **no smoothing** in R (R5): all displacement moments there are finite at fixed N. For \(n\in\{(1,0),(-1,0),(0,1),(0,-1)\}\) its coefficient at \((n,-n)\) is \(\epsilon_j/4\), and the constant is \(1-\epsilon_j\). On matrix space between any pair of character fibres its inserted operator is
\[
       A_j M=(1-\epsilon_j) M+
                \frac{\epsilon_j}4\sum_n W_n M W_n^*,
 \qquad
       A_j E_\rho=(1-\epsilon_j V_0(\rho/N,0))E_\rho .         \tag{V3}
\]
The two copies of a Weyl matrix on the right of the first equality act in their respective fibres. This follows exactly from R (R12) with the smoothing omitted. Thus all \(A_j\) are positive contractions on matrix space, diagonal in the current chord basis. At equal characters the identity line is preserved exactly by \(A_j,\mathcal V\), as is its orthogonal complement. The operation is a random-unitary channel there, but the physical observable still needs the squarefree correction below.

Use E (E2), with \(G,P_s,P_h\) there. For \(v\) in a retained block put \(u=A_j v\), \(\ell_j=\|v\|^2-\|u\|^2\). By (V3),
\[
 \|P_h u\|^2\le C\ell_j/\epsilon_j,\quad
 |\langle u,Gu\rangle-\langle v,Gv\rangle|\le3\log N\,\ell_j,
 \quad
 \|(I-P_s)u\|^2\ge\|(I-P_s)v\|^2-\ell_j.
\]
Here \(V_0(\rho/N,0)\ge c>0\) on \(|\rho|>N/40\) in the square representatives. Therefore in a block of \(b=\lceil C_0\log N\rceil\) dates the second singular value is at most
\[
                              1-c_1\epsilon_{\min}.          \tag{V4}
\]
Indeed, if two orthonormal inputs have output norms at least \(1-\delta\) for \(\delta<.01\), the sum of the two squared masses outside \(P_s\) is \(\ge2(1-\delta)^2-1>.9\) at every date by contraction and the rank-one cap on \(P_s\). Sum (E2) over these inputs and the b dates, using the preceding bounds and \(\sum\ell_j\le2\delta\) per input. This gives
\[
            12\log N\ge .008b-C\log N\,\delta/\epsilon_{\min}.
\]
Fix \(C_0\) sufficiently large and then \(c_1>0\) sufficiently small. This is impossible with \(\delta=c_1\epsilon_{\min}\). The gap is uniform in all evolving characters and requires no lower bound on \(\epsilon_{\min}\) at this step.

For any word missing at most \(m/(4b)\) masks there are at least \(m/(2b)\) disjoint full blocks. Exterior-square multiplication shows that the trace differs from a rank-at-most-one trace of modulus at most 1 by at most \(N^2 e^{-c_2 m\epsilon_{\min}/b}\): the first two singular values multiply to at most \((1-c_1\epsilon_{\min})^{m/(2b)}\), so the second separately is at most its square root. This proves the uniform all-character bound \(1+O(N^{-A})\) on choosing \(C_*(A)\) large. On equal-character returns the trace is specifically \(1+O(N^{-A})\): the exceptional direction is exactly \(E_0\). Moreover on the zero-character fibres every uninterrupted product of length \(m-O(1)\) differs from the orthogonal projection onto \(E_0\) by \(O(N^{-A})\) in trace norm. Omitting more dates always costs at most \(N^2\) for the trace.

## V3. Return to the unaltered physical coefficients

Let \(\mathcal M\) in R §3 use the exact unsmoothed insertions (V3). Then for each fixed \(t>1\),
\[
                 \|\mathcal M^{-1}-1\|_t\le C_t\bar\epsilon .   \tag{V5}
\]
For clarity the proportionality in (V5) is useful here. In the normalized recurrence of R §3 the perturbation due to the formal variable at date j has norm \(O_t(s\epsilon_j)\), and odd first coefficient, \(s=\sqrt h\), because the constant mask gives exactly zero defect. The sum over all dates of the norm changes in the cyclic right sections, relative to all variables zero, is \(O_t(s\sum\epsilon_j)\). Indeed the inverse of \(I-\mathrm{shift}(Q)\) used there is bounded also in the sum norm over dates by the same summable consecutive-product estimate. The nonlinear remainder is Lipschitz \(O_t(s)\) in that norm on the fixed small maximum-norm ball; absorb it and sum the inhomogeneous terms. The scalar log changes then sum in norm to \(O_t(s^2\sum\epsilon_j)\): the direct odd contribution vanishes against the zero-parameter sections, the section displacement multiplies an \(O_t(s)\) operator change from the zero-parameter recurrence, and the zeroth-order scalar kills every complementary section. The normalized complementary trace changes by \(O_t(e^{-cm}s\sum\epsilon_j)\) by telescoping one varying operator at a time with exponentially decreasing products on each side as in R §3. Taking logarithms of those near-unit residual factors and exponentiating proves (V5), since \(mh=O(1)\). The same proof is valid for constant zero kick.

R (R11) expresses the physical sum as the inserted comb sum plus the correction coefficients tested against complementary retained words. Their contribution is \(O(\bar\epsilon)\|D\|_{\mathcal A}\) by (V5), the uniform all-character bound in §V2, and \(N^2t^{-m/(4b)}=o(1)\) on the large tail. For \(D=1\) the remaining zero-character comb trace is \(1+O(N^{-A})\), giving the claimed quantitative assertion. For general fixed D, use D §§D3–D4 with **one fixed window**, containing all its approximating physical probes. D (D6) needs only uniform \(O(1)\) bounds on physical sums with a few missing masks (and \(CN^2\) always), which follow as above by R (R10)–(R11), reserving half the omission budget. The single complementary interval has length \(m-O(1)\) so §V2 suffices in place of D (D5). No growing separation between multiple windows is needed. The density via the conjugacy equation in D §D4 and compact approximation now give precisely (V2).

## V4. Imprimitive slices and shifted diagonal

For a fixed real sequence of centers \(y_j\), use R's **anti-Wick** single-root matrices \(A_j\) for \(a_j(\cdot,y_j)\). If \(\ell_j\) is the one-root loss on \(v_j\) and \(w_j=v_jv_j^*\), frame compression and \(0\le V_0\le2\) give
\[
 \int d(z,y_j)^2\langle v_j,dM(z)v_j\rangle
              \le C\ell_j/\epsilon_j,\qquad
        \|(I-A_j)v_j\|^2\le C\epsilon_j\ell_j .
\]
The first bound uses \(1-a_j^2\ge \epsilon_j V_0\) and comparability with distance squared; the second uses \(|1-a_j|^2\le 2\epsilon_j^2 V_0\). As in E §E4 the doubled state therefore has \(\|P_h w_j\|^2\le C\ell_j/\epsilon_j\), and
\(\|w_{j+1}-\mathcal Vw_j\|\le C\sqrt{\epsilon_j\ell_j}\).
Its identity component has squared norm \(\|v_j\|^4/N\). If the one-root b-block output norm on a unit input is at least \(1-\delta\), then summing E (E2) gives
\[
             6\log N\ge .008 b-
                    C\log N\,(\delta/\epsilon_{\min}+\sqrt{b\delta})
\]
by Cauchy–Schwarz and \(\epsilon_j\le1/4\). As before this yields a first singular gap \(\ge c_3\min(\epsilon_{\min},1/b)\). The trace bound on words with at most \(m/(4b)\) omissions is now \(N\exp[-c_4(m/b)\min(\epsilon_{\min},1/b)]\). With \(C_*(A)\) large and the weighted tail of R (R11) this gives \(O(N^{-A})\) for every single-root physical sum in such centered masks with a unit Wiener probe, uniformly in the centers. As in E §E5, fixing either imprimitive root and summing its absolute mass costs only a constant.

For their intersection, and for different rotations of the same primitive orbit, use the fixed-radius close-date rarity of E §E5 and R §7. The underlying area exceptions still have exponentially small probability. Outside them there are at least \(c m\) far dates and the product costs \(e^{-c' m\epsilon_{\min}}\), superpolynomially small by (V1) even after summing m offsets. The equal-root diagonal converges to the right side of (V2) by the normalized area-weighted periodic estimate, first for continuous fixed D by uniform approximation, and the \(O(1/m)\) relative modulus comparison of R. This proves the stated primitive and offset conclusions.

## V5. Bare comparison: exact order \((\log N)\log\log N/N\)

This section alone puts the coupling equal to **zero** and the strength \(\epsilon_j=\epsilon\to0\) common to all dates. It is an obstruction to improving a proof that is uniform down to zero kick, **not** a counterexample for the nonzero fixed coupling. Write \(T_{\mathrm{phys}}^0\) for the complete rooted left side of (V2) in this bare model with \(D=1\). Put \(A=L^{-T}=S^T\) and
\[
 Z_{\rm ch}=
 \sum_{\rho\in(\mathbb Z/N\mathbb Z)^2:\ A^m\rho=\rho}
             \prod_{j<m}(1-\epsilon V_0(A^j\rho/N,0)).
\]
Then
\[
                 |T_{\mathrm{phys}}^0-Z_{\rm ch}|
                               \le C\epsilon Z_{\rm ch}.       \tag{V6}
\]
In fact the zero-character comb product has exactly this trace: the bare map conjugates the modular Weyl basis by a permutation, with no phase, and (V3) is unchanged by the scalar per basis element converting to the modular convention. Equivalently, the ordinary real-midpoint signs differ by \((-1)^{\rho_q\rho_p}\) and telescope on the orbit since \(A\equiv I\bmod2\). At every equal-character return the trace with a set I of omissions is bounded by \(2^{|I|}Z_{\rm ch}\): the same permutation of frequencies acts up to unit phases and each omitted positive weight was at least \(1/2\). For unequal-character returns apply Cauchy–Schwarz to the exact random-unitary expansion (V3). For each realization the product trace equals the first-fibre trace times the conjugate second-fibre trace, under the **same** Weyl choices in both. The two second moments are precisely the equal-character traces just bounded. Apply (V5) at \(t=2\) and R (R11) to obtain (V6).

There is a fixed C such that, with \(b_0=\lceil C\log N\rceil\),
\[
           1\le Z_{\rm ch}\le
        (1+C\exp(-c\epsilon m/b_0))^{b_0}.                    \tag{V7}
\]
To prove it, mark a chord date high when \(A^j\rho/N\) has torus distance at least some small fixed \(r_0\) from zero. Each high date costs at least \(c\epsilon\) in the negative log weight. Code a segment of \(b_0\) dates by the exact list of high dates and a member of a fixed finite fine partition for the position at each such date. Every other date is in the small ball at zero. Two trajectories with the same code remain within a small fixed tolerance throughout that segment. Their differences in small Euclidean lifts then follow A without any wraps: choose the tolerance below \(1/(2(1+\|A\|))\). By the two eigendirections the middle difference is \(O(\lambda^{-b_0/2})<1/N\), hence zero in the N-grid. Thus at most \(\binom{b_0}{l} C^l\) starting chords have l high dates in such a segment. For a full periodic chord, its exponential upper bound is the geometric mean over cyclic starting dates of \(\exp(-c\epsilon(m/b_0)l)\) evaluated on the respective segments. Bound the geometric mean by the arithmetic mean and sum over chords, using the preceding count at each starting date. This gives (V7), including the zero chord. In particular if \(\epsilon\ge C'(\log N)\log\log N/N\) with a sufficiently large fixed coefficient, \(T_{\mathrm{phys}}^0=1+o(1)\) throughout the Heisenberg band.

Conversely there are infinitely many odd N and clocks \(m=N+O(\log N)\) for which
\[
        Z_{\rm ch}\ge
           (1+\exp(-C\epsilon m/b))^{\lfloor b/2\rfloor},
                       \qquad b\asymp\log N.                  \tag{V8}
\]
Take odd \(b\to\infty\) and integers \(P_b,Q_b\) with
\((1+\sqrt2)^b=P_b+Q_b\sqrt2\). Put \(N=P_b\), which is odd, and let m be the least multiple of b at least N. Since
\[
      S^b-I=\begin{pmatrix}
             2P_b^2&4P_b Q_b\\
             2P_bQ_b&2P_b^2
            \end{pmatrix},\qquad
      d_b=(S^b-I)^{-1}(0,1)^t=(Q_b/P_b,-1/2)^t,
\]
the map \(A^b\) is the identity modulo N and \(2d_b\) belongs to the N-grid. Take a contiguous interval I of \(\lfloor b/2\rfloor\) integers in the middle of \([0,b)\) and all chords
\[
                  \rho_\eta/N=
                     2J\sum_{i\in I}\eta_i S^i d_b\bmod\mathbb Z^2,
           \qquad \eta_i\in\{0,1\},
           \quad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
These chords are distinct: on subtracting two such words the unwrapped vector before J has size \(O(\lambda^{-b/4})\) by the stable and unstable projections of \((S^b-I)^{-1}\), so an integer difference must vanish. The unstable projection of \((0,1)^t\) is nonzero, and no nonzero polynomial of coefficients in \(\{-1,0,1\}\) can vanish at \(\lambda>2\), by domination by its highest term.

Finally \(A^jJ=JS^{-j}\), and the centered cyclic homoclinic bound is
\(\operatorname{dist}(S^i d_b,0)\le C\lambda^{-\operatorname{dist}_b(i,0)}\)
by the same projections and reduction modulo the integer vector \((0,1)^t\). Summing squares of this convolution with \(\eta\) gives
\(\sum_{j<b}V_0(A^j\rho_\eta/N,0)\le C\sum_i\eta_i\)
by the summable geometric kernel. Since \(\log(1-\epsilon v)\ge-2\epsilon v\) for \(0\le v\le2\), each word contributes at least \(\exp(-C\epsilon(m/b)\sum_i\eta_i)\). Summing all binary words proves (V8). Consequently the bare physical sum diverges along this sequence whenever \(\epsilon\le c'(\log N)\log\log N/N\) with a sufficiently small fixed \(c'>0\). This includes **every** fixed multiple of \(\log N/N\). The comparison has the same synchronized observable as (V2); it is not the original fixed-coupling case. Neither (V2) nor the bare obstruction licenses discarding the mask in the latter.
