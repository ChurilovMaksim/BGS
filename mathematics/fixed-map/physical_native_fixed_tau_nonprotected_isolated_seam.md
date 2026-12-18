# An actual nonprotected isolated shrinking-seam crossing, and a high-pressure signed class through it

The original fixed-kick map has an explicitly localized nonprotected point with \(q=0\) and both adjacent positions uniformly away from the seam. The proof uses quantitative linkedness of the actual perturbed Cantor sets, not presumed reflection symmetry or transport of thickness by a Hölder map. A separate [schedule-uniform register theorem](physical_native_fixed_tau_schedule_uniform_register.md) handles the unmarked occurrence union.

Use the centered five-digit register \(d_i\in\{-2,-1,0,1,2\}\) forbidding triples of either extreme, i.e. the first five-digit opening translated to center q=0. This opening has fixed opposite seam q=1/2 and the same register proof and entropy lower \(4.9\); every full bounded true trajectory lies at distance \(>.03\) from the opposite seam by Green positivity. The physical generating function and lifted branch convention are exactly the folded bridge: edge \(i\) maps \(q_{i-1}\) to \(q_i\) with input position shift \(j_i\) and output momentum subtraction \(k_i\); \(j_{i+1}=d_i-j_i\bmod4\) and \(d_i=j_i-3j_{i+1}-4k_i\). In all statements below the actual perturbation is fixed at \(10^{-80}\).

## 1. Actual independent half-orbits and the exact p matching

Prescribe \(q_0=0,d_0=0,j_0=j_1=0\) and consequently \(k_0=0\). On the forward half impose \(d_1=1\), then arbitrary legal five-digit tails; its image residues are then determined by the recursion from \(j_1\). On the backward half impose \(d_{-1}=-1\), then arbitrary legal negative-index tails, taking the unique backward recursion from \(j_0\). Solve the exact half-line recurrence on each using the Dirichlet boundary q0=0:
\[
       6q_i-q_{i-1}-q_{i+1}=d_i+e_i(q_{i-1},q_i,q_{i+1};j_i,j_{i+1}).
\]
Here \(e_i\) is the actual error from the exact generating derivatives. Its value and finitely many real derivatives needed below are \(<10^{-49}\), conservatively, by the fixed analytic strip of the exact phase and the stated tiny coupling. The half-line inverse norm is at most 1/4, so the nonlinear contraction gives a unique bounded solution on each side. Reversing the index on the negative side gives identical estimates, though generally a different nonlinear correction. This is not using any physical reversal symmetry.

Define the two compact physical momentum sets at the seam as the forward required incoming \(P_+=\{-F_q(q_1,0)\}\) and backward furnished outgoing \(P_-=\{F_Q(0,q_{-1})\}\), over those half-codes. These exact formulas use \(j_0=j_1=k_0=0\), not a symmetry relating perturbed \(F\)'s. A common p is precisely the remaining stationarity equation \(F_Q(0,q_{-1}+j_0)+F_q(q_1,0+j_1)-k_0=0\) at the seam. It splices the two true half-orbits into one actual bi-infinite trajectory through \((0,p)\). Its complete digit code is legal because the middle block is \((-1,0,1)\).

## 2. True geometric thickness at every depth, not Hölder transport of a bare thickness

Set \(r=3-2\sqrt2\). Fix a prefix of length \(n\ge1\) on either half and give it boundary \(q_0=0,\ q_{n+1}=t\) (use reversed indexing for the negative half). Let \(q_1(t),\ldots,q_n(t)\) be the exact nonlinear Dirichlet solution. Its derivative matrix \(A\) in the recurrence is a strongly diagonally dominant tridiagonal M-matrix: diagonal \(6+O(10^{-49})\), off-diagonal \(-1+O(10^{-49})\), \(\|A^{-1}\|_\infty\le.26\), positive nearest-neighbor inverse entries. There is a positive last source \(b_n=1+O(10^{-49})\) for variation of \(t\). By the same comparison barrier as the weighted register proof,
\[
        0<q_i'(t)\le .2^{\,n+1-i}\quad(1\le i\le n).
\]
Indeed the RHS is a boundary-driven positive solution, and the .2-geometric barrier has \(A\) image nonnegative because \(6-(.2+.2^{-1})>0\), with fixed endpoint digits. This estimate is uniform on all bounded \(t\) of interest.

For the leading response \(q_1'\), the off-corner cofactor gives **exactly**
\[
        q_1'= (A^{-1})_{1n}\,b_n
              =\frac{b_n\prod_{i=1}^{n-1}(-A_{i,i+1})}{\det A}.
\]
The numerator factors are all \(1+O(10^{-49})\), and logarithmic derivatives along varying t are uniformly summable, since the entry derivatives are bounded by the tiny fixed second derivatives of \(e_i\) times neighboring \(q_i'\)'s (including endpoint derivative one). Likewise \(|\partial_t\log\det A|=|\operatorname{tr}(A^{-1}A')|\le .26\sum_{i,j}|A'_{ij}|\), with the same uniformly tiny sum. Thus along the bounded \(t\) interval the ratio of any two \(q_1'(t)\) is below 1.001, regardless of n. This is the needed actual boundary-response distortion; value closeness of two entire Cantor sets would not prove their thickness.

Rescale the endpoint by \(y=H_n(t)=t-r q_n(t)\). Its derivative is in \([1-.2r,1]\). The exact half-tail recurrence telescopes against the geometric weights \(r^k\), giving at \(t=q_{n+1}\)
\[
             H_n(t)=\sum_{k\ge1}r^k(d_{n+k}+e_{n+k}).
\]
The total e perturbation is \(<10^{-48}\), **in the rescaled endpoint coordinate at every prefix depth**. The transformation from this y to physical p on the fixed prefix is monotone (possibly reverses orientation on the forward side), with derivative distortion factor strictly below 1.04: multiply the 1.001 response distortion by \(1/(1-.2r)\) and the mixed-generating derivative ratio \(F_{Qq}=1/4+O(10^{-49})\). It is unnecessary for dependent maps from different prefixes to have similar absolute derivatives.

In the y coordinates the next free digit children are ordered, consecutive integer choices (possibly excluding one of \(\pm2\) following two copies of that extreme). Their hull geometry can be bounded directly:
- Every child has hull length \(> .0710\): admissible suffixes after it include respectively all \(+1\) and all \(-1\), giving \(2r^2/(1-r)\) before the tiny error.
- Any adjacent-child gap has length between .0294 and .0417. The lower bound follows from \(r-4r^2/(1-r)\), since the tails have magnitude at most \(2r^2/(1-r)\). For the upper bound choose the rightmost available continuation for a lower digit at least by taking next \(+2\), then all \(+1\), and the leftmost of the upper digit at most by next \(-2\), then all \(-1\). The first such extreme is always allowed on the lower/upper side, since the lower digit cannot itself equal \(+2\) and the upper cannot itself equal \(-2\). Thus the bound is \(r-2(2r^2+r^3/(1-r))\), with ample margin for the actual error.
The intervals shrink to points by the .2-geometric boundary locality, so these are compact perfect Cantor sets, and their bounded gaps are exactly generated by the child splittings. Present the gaps by depth so that a child's descendants are not removed before the parent split. At each such gap both bridges include the adjacent complete child hull, even if some sibling gaps at that same level have already been removed. In the p coordinate the ratio is therefore at least \(.0710/(1.04\cdot .0417)>1.6\). This proves thickness \(>1.6\) of each actual momentum Cantor set according to the defining-sequence convention in the primary theorem, independent of any regularity of the global conjugacy. If a “larger-gap bridge” convention is preferred, child gaps are strictly smaller than their ancestor gap: adding one more prefix digit has \(d q_{n+1}/d q_{n+2}\le .2\), hence its rescaled gap maps with slope at most \(.2/(1-.2r)\); multiply the above gap bounds and distortion to get a ratio \(<.32\).

## 3. Quantitative linkedness and isolated seam hit

At the bare map, both fixed-first-digit p Cantor sets coincide by simply reflecting their digit signs (this claim is only for the bare affine recurrence). Their forward half \(q_1\) ranges inside \(r+[-2r^2/(1-r),2r^2/(1-r)]\), so physical p lies in \((-.061,-.025)\) with strict slack. The actual sets are within \(O(10^{-48})\) of their respective bare sets by the half-line contraction and smooth generating derivative. For obvious interior hull witnesses from the bare code, after the first digit take every digit respectively \(1,-1\), so the two p values lie on opposite sides of \(-r/4\) at distance \(r^2/(4(1-r))>.0088\). The matching actual witnesses show both actual convex hulls contain \(-r/4\) in their interiors and each set has diameter \(>.017\).

For any bounded gap in either fixed-first-digit Cantor its splitting prefix has \(n\ge1\); the preceding q1 response satisfies \(q_1'(t)\le .2^n\), the rescaled inverse derivative is \(\le1/(1-.2r)\), and the momentum derivative with respect to q1 has absolute value \(<.251\). Thus every p gap has length at most
\[
            .0417\,\frac{.251\cdot.2}{1-.2r}<.0022 .
\]
Neither actual Cantor set is contained in the closure of a bounded gap of the other, by diameter; nor in an unbounded gap, by overlapping hull interiors. Apply [Newhouse's Gap Lemma, Lemma 4](https://www.numdam.org/article/PMIHES_1979__50__101_0.pdf#page=8). The product of the actual thickness lower bounds exceeds one, so there is a common physical p. By §1 its two actual half trajectories match exactly at q=0. For either neighbor the fixed initial digit gives \(|q_{\pm1}|\ge r-2r^2/(1-r)-O(10^{-48})>.1004\), with the upper bound \(<.243\), so the neighboring q's are both more than .10 from q=0 and far from q=1/2. The seam momentum \(p\in(-.061,-.025)\) is separated from \((1/8)\mathbb Z\); the trajectory does not enter q=0 by shadowing either protected vertical spine at that date. The proof neither supposes \(r(q)\sin 2\pi q\) is even nor ignores the actual p phase of the kick.

## 4. A hard marked-date class through this nonprotected seam point

Fix one such actual reference trajectory before N. At the marked central date freeze its true \((d_i,j_i)\) word for \(|i|\le K_N+1\), with \(K_N=\lceil3\log N/\log5\rceil+10\). Let \(\mathcal G_{N,m}\) be all original rooted geometric points of the centered five-digit background whose register words exhibit this **specified single marked-date** window. The true prefix locality gives \(|q_0|<N^{-2}\) for all sufficiently large odd \(N\), with p in a slightly larger interval \((-.062,-.024)\) and both adjacent q positions away from the two protected q lines, say at distance \(>.09\). This is a genuine isolated visit to the shrinking physical q seam (both neighbors excluded), not a rank-one grid test or a protected long dwell. Because the reference itself is actual and the reconstruction error is geometric in the window size, the tiny but fixed perturbation gives no floor at this accuracy.

A lower positive count holds at every large band clock. Let \(r_N=2K_N+3\) be the fixed window's length. After its end append two middle digits in \(\{-1,0,1\}\) to send its current image to zero; then take any free admissible prefix of length \(m-r_N-4\) in the five-digit rule. After that append two middle digits to send its image to the required initial image of the prescribed guard. The update after two digits is \(j\mapsto j+b-a\bmod4\), whose differences cover all residues. Middle digits break extreme triples at both joins and no parity is needed. Distinct free prefixes give distinct complete rooted words and true physical roots by the exact register bijection. The inherited positive count is \(c\,4.9^{m-r_N-O(1)}\), and the actual absolute sum has exponent \(>.7078\) (up to polynomial loss since \(r_N=O(\log N)\)).

For the exact signed comparison, use the wide nonperiodic plateau of the centered five-digit register. In its analytic plane trace put the prescribed individual letter matrices at the \(r_N\) consecutive dates, leaving the rest the **complete** unrestricted background register. The finite letter-matrix norms cost only \(C^{r_N}=N^{O(1)}\), with no assumption on a separate guard gap. By cyclicity the remaining factor is \(L_h^{m-r_N}\). The fixed background log gap already proven gives \(\|L_h^{m-r_N}\|_1\le\|L_h\|_{\mathcal S_2}^2\|L_h^{m-r_N-2}\|\le C h^{-1}e^{-cN}\). Thus the entire analytic marked trace is exponentially small. The exact folded wide-plateau bridge on its selected subset costs exponentially small uniformly, even allowing the full \(4\cdot5^m\) background count. It follows for the literal signed geometric contribution that
\[
             \left|\sum_{x\in\mathcal G_{N,m}}\beta_{N,m}(x)\right|
                          \le C e^{-c'N}
               \quad(5N/4\le m\le 7N/4).
\]
The claim is for that hard, phase-independent, fixed marked-date class (not a weighted derivative or a grid coordinate word). We do not extrapolate to union over all possible nonprotected references or all seam-hit roots, and do not infer a positive fraction of absolute mass from the high pressure exponent. An independently audited unmarked union already exists for the different protected alternating-run class.
