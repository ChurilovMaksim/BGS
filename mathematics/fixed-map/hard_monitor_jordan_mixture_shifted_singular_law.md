# The complete fixed-word law, Jordan run mixture, and pressure tails of shifted singular values

**Registry:** BGS-TRACE-1830. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Object and scope.** Let \(N=41^n\), \(\tau=10^{-80}\), \(Q=(\mathrm{Ad}\,U_N)^{\otimes2}\), \(P=P_G\) the native hard broad ordinary total-residue aperture with half-width \(2048\tau N\) in the two eigen-coordinates, and \(D=PQP\) padded by zero in the full Hilbert space of dimension \(d=N^4\) (TRACE-1603). The scalar shift here is exactly \(D-zI_d\). It is **not** the unmonitored pinned form factor. Results concern fixed words and limiting probability distributions; neither a smallest-singular-value asymptotic at \(N\)-dependent resolution nor Haar phase universality follows.

## 1. Statement

Use the four independent, area-uniform physical endpoints \(x\) on \(X=(\mathbb T^2)^4\), the actual product map \(F_4\), the fixed Weyl orientation \(v(x)\) of the signed ordinary physical total, and the stationary binary process \(I_j=\mathbf1_{G/N}(v(F_4^jx))\). For \(T\ge0\), put \(p_T=\Pr(I_0=\cdots=I_T=1)\), \(a_0=p_0=\mathrm{area}(G/N)>0\), \(c=H D_2/2>0\), \(H=\log(3+2\sqrt2)\), with \(D_2\) the actual structural signed collision exponent of TRACE-1307. The notation \(G/N\) means the same fixed physical polygon at each tower level. Then
\[
  p_T\asymp_\tau e^{-cT},\qquad
  w_\ell:=p_{\ell-1}-2p_\ell+p_{\ell+1}\ge0\quad(\ell\ge1).
\tag{1}
\]
Let \(J_\ell e_i=e_{i+1}\) for \(1\le i<\ell\), \(J_\ell e_\ell=0\). For every noncommutative \(*\)-polynomial \(f\) with complex coefficients in a variable and its adjoint,
\[
 \lim_{n\to\infty}d^{-1}{\rm Tr}\,f(D,D^*)
  =(1-p_0)f(0,0)+\sum_{\ell=1}^{\infty}w_\ell\,{\rm Tr}\,f(J_\ell,J_\ell^*).
\tag{2}
\]
The block traces on the right are **unnormalized** and \(\sum\ell w_\ell=p_0\). This is a limiting tracial law, not a simultaneous block diagonalization of the finite physical compression.

For every fixed \(z\in\mathbb C\), the empirical singular-value probability of \(D-zI_d\) converges weakly to the measure
\[
 \nu_z=(1-p_0)\delta_{|z|}
       +\sum_{\ell\ge1} w_\ell
           \sum_{j=1}^{\ell}\delta_{\sigma_j(J_\ell-zI_\ell)}.     \tag{3}
\]
The law depends only on \(r=|z|\). For \(0<r<1\) and sufficiently small \(x>0\),
\[
 \nu_z([0,x])\asymp_{r,\tau}
           x^{\,c/|\log r|}.
\tag{4}
\]
At \(r=1\) it instead has the exponential small-value tail
\[
 \nu_z([0,x])\asymp_\tau \exp[-\pi c/(2x)].
\tag{5}
\]
For \(r>1\) there is the deterministic gap \(r-1\); for \(r=0\) the law is the Bernoulli singular law \((1-p_1)\delta_0+p_1\delta_1\). Bounds (4),(5) hold for the limiting measure even at its atoms. The finite \(N\) count fraction at a **fixed** \(x\) converges to the displayed CDF at its continuity points. Uniform comparison constants also bound its iterated liminf/limsup at discontinuities as explained below. Nothing here gives (4) or (5) uniformly for \(x=x_N\downarrow0\).

The empirical eigenvalue law of the exact self-commutator \(C_D=D^*D-DD^*\) converges weakly as \(N\to\infty\) to
\[
 (p_1-p_2)(\delta_{-1}+\delta_{+1})
     +\bigl(1-2(p_1-p_2)\bigr)\delta_0,\qquad p_1>p_2.
\tag{6}
\]
In particular \(\|C_D\|_{\rm op}\to1\), \(d^{-1}\|C_D\|_{\rm HS}^2\to2(p_1-p_2)>0\). This limiting three-point law separates coherent nonnormality from ordinary spectral collapse; no exact finite-level three-point spectrum is asserted.

## 2. Two-sided physical survival and the exact fixed-word trace

First prove the exponential rate for \(p_T\). Let \(gF=Lg\) be the actual coherent orientation's structural conjugacy and \(u(x)=\sum_i\pm g(x_i)\), with the fixed physical coordinate identification left implicit. At each date the physical signed total differs from its structural signed total in the native \(*\)-norm by \(<104\tau\), by the four copies of the TRACE-1259 §4 bound \(26\tau\). Applying the fixed \(J\)-rotation and passing to the \(u,s\) diamond costs at most a factor two (\(\max(|k_1+k_2/\sqrt2|,|k_1-k_2/\sqrt2|)\le2\max(|k_1|,|k_2|/\sqrt2)\)). Hence there is a strictly positive fixed margin on both sides at the literal aperture. If the ordinary total stays in the aperture from 0 to \(T\), the structural total has a small unique lift satisfying the linear recurrence at all those dates. This follows since both adjacent lifts and their one-step image are too small to differ by a nonzero lattice vector after subtraction (TRACE-1315). At the middle date \(h=\lfloor T/2\rfloor\) the structural stable and unstable coordinates are both \(O(\lambda^{-h})\), from the left and right endpoints respectively. Conversely, if the structural total at \(h\) is at most \(c_0\lambda^{-\lceil T/2\rceil}\) for sufficiently small fixed \(c_0>0\), its linear iterates stay in a fixed ball strictly inside the physical aperture minus the four-leg displacement margin, at *every* date 0 through \(T\). By invariance, the tuple at the middle date has product physical area. The two-sided collision estimate of TRACE-1307 for its structural pushforward is comparable to the ball radius raised to \(D_2\). The upper and lower middle balls therefore yield (1), with constants adjusted at bounded \(T\). This uses the nonlinear structural Gibbs collision law, not a Haar assumption for \(g_*\mathrm{area}\).

Consider a nonempty word \(W\) in \(D,D^*\), with powers and adjoints read in their physical order, **right-most first**. Each \(D\) gives a step \(+1\), each \(D^*\) a step \(-1\); let \(h_0=0,h_1,\ldots,h_m\) be the resulting integer walk, \(s=h_m\), \(L=\max h_i-\min h_i\). Its visited dates are exactly the contiguous integer interval \([\min h_i,\max h_i]\), even when it backtracks.

Use the actual product coherent frame \(\Gamma_x\) at \(N^8\) centers, \(w=N^{-4}\), \(\sum w|\Gamma_x\rangle\langle\Gamma_x|=I\). For each **fixed** word remove the centers for which the physical total at one of its finitely many signed dates is within width \(\delta>0\) of the aperture boundary. The excluded fraction has limsup \(O_W(\delta)\): the unrounded tuples are independently uniform in area at each date, their ordinary signed total is uniform, the polygonal collar has area \(O(\delta)\), and a uniform grid cell follows its true orbit within \(O_W(1/N)\). Away from this collar, TRACE-1312's balanced ordinary total functional calculus plus fixed-buffer arbitrarily high positive packet localization applies also to \(I-P\) on interior centers, using its fixed smooth positive majorant. Thus telescoping along this **fixed actual sequence of contractions**, a surviving packet satisfies \(W\Gamma_x=Q^s\Gamma_x+o(1)\), whereas at the first missed sampled date \(W\Gamma_x=o(1)\) after the rest of the word. At all visits the free state is \(Q^{h_j}\Gamma_x\), irrespective of backtracking; initial and terminal masks are included.

If \(s=0\), the normalized trace thus tends to \(p_L\), by stationarity and then \(\delta\downarrow0\). If \(s\ne0\), the fixed point set of \(F_4^s\) is finite: the map is conjugate to \(L^{\times4}\), and \(|\det(L^s-I)|\ne0\) for the single hyperbolic matrix. To avoid a notational collision between that matrix and the previous integer range \(L\), the matrix is here simply the native linear toral automorphism. The sets \(\{d(F_4^sx,x)\le t\}\) have product area tending to zero as \(t\downarrow0\), and their grid fractions satisfy the same limsup after a fixed slight enlargement by uniform continuity. Outside this set the overlap \(\langle\Gamma_x,Q^s\Gamma_x\rangle=o_t(1)\) as \(N\to\infty\), uniformly: apply the exact frame identity to the overlap and split at a \(t/3\)-neighborhood of \(x\); on the nearby portion the free evolved positive Husimi mass tends to zero, on the complement the initial mass tends to zero, and apply Cauchy--Schwarz to both terms. Let first \(N\to\infty\), then both fixed buffers tend to zero. This proves the word rule
\[
  \lim d^{-1}{\rm Tr}\,W=\begin{cases}p_L,&s=0,\\0,&s\ne0.\end{cases}
\tag{7}
\]
For the empty word the limit is 1. No control of a growing word, a periodic trace over long orbits, or long-time phase cancellation is assumed.

## 3. Reconstruction from stationary finite runs

In the two-sided stationary process, \(w_\ell\) is the probability of the event \(I_{-1}=0,\ I_0=\cdots=I_{\ell-1}=1,\ I_\ell=0\) by inclusion-exclusion. Almost surely there is no one-sided infinite run containing a fixed site, by (1). Set \(\Delta_\ell=\sum_{j\ge\ell}w_j=p_{\ell-1}-p_\ell\); the sum telescopes. Each finite run of length \(j\) contains \((j-T)_+\) starting positions for \(T+1\) consecutive ones, so
\[
             \sum_{j\ge1}(j-T)_+w_j=p_T \qquad(T\ge0).
\tag{8}
\]
This also follows by summing the telescoping \(\Delta_\ell\) twice and (1). Thus \(w_\ell\ge0\), \(\Delta_\ell\) decreases, and \(\sum \ell w_\ell=p_0\). Moreover
\[
                    \Delta_\ell\asymp_\tau e^{-c\ell}.             \tag{9}
\]
For the upper bound use \(\Delta_\ell\le p_{\ell-1}\). If \(C_1e^{-cT}\le p_T\le C_2 e^{-cT}\), choose fixed \(M\) so large that \(p_{\ell+M}\le C_1e^{-c(\ell-1)}/2\) for all \(\ell\). Then \((M+1)\Delta_\ell\ge p_{\ell-1}-p_{\ell+M}\ge C_1e^{-c(\ell-1)}/2\). In particular \(\Delta_2=p_1-p_2>0\). We do not infer \(w_\ell\asymp e^{-c\ell}\) individually.

For the nilpotent shift \(J_\ell\), the exact trace of a nonempty word with walk \((h_i)\) is zero if \(s\ne0\). If \(s=0\) it is the number of initial basis sites for which every intermediate translated site remains between 1 and \(\ell\), namely \((\ell-L)_+\). Consequently (8) reproduces (7) for every nonempty word. The exterior atom of weight \(1-p_0\) and the total remaining weight \(\sum \ell w_\ell=p_0\) also reproduce the empty word. This proves (2). It yields (3) by applying it to each fixed power of \((D-zI)^*(D-zI)\) and polynomial approximation of continuous functions of the squared singular values on the fixed compact interval \([0,(1+|z|)^2]\). A diagonal phase gauge maps each \(J_\ell-zI\), up to a scalar phase and unitary equivalence, to \(J_\ell-rI\).

For (6), the block \(J_\ell^*J_\ell-J_\ell J_\ell^*\) has eigenvalues \(+1,-1\) once each and zeros otherwise if \(\ell\ge2\); for \(\ell=1\) it is zero. Its total positive and negative weight is separately \(\Delta_2\). Equation (2) and compact self-adjoint moment determination give the claimed law. The norm is at most one since it is the difference of two positive contractions; the positive limiting mass at 1 gives the matching norm lower bound.

## 4. Small singular values of the genuine scalar shift

For \(0<r<1\), \(J_\ell-rI\) is invertible, with inverse \(-\sum_{j=0}^{\ell-1}r^{-j-1}J_\ell^j\). Its norm is between \(r^{-\ell}\) (one corner entry) and \(r^{-\ell}/(1-r)\) (sum of norms). Hence
\[
         (1-r)r^\ell\le \sigma_{\min}(J_\ell-rI)\le r^\ell.
\]
At most one singular value lies below \(1-r\): completing the missing last edge gives a cyclic unitary \(U_\ell\), a rank-one change. On the codimension-one subspace where \(J_\ell\) and \(U_\ell\) agree, \(\|(J_\ell-rI)v\|\ge(1-r)\|v\|\). For \(x<\min(r,1-r)\) there is no exterior-atom contribution. Summing by block length, upper and lower CDF bounds are respectively tails \(\Delta_m\) with \(m=\log(1/x)/|\log r|+O_r(1)\), using floors, ceilings or strict inequalities as appropriate. By (9) this proves (4), with phase-independent constants for fixed \(r\).

For \(r=1\) the ascending singular values of the \(\ell\)-block are exactly
\[
       s_{\ell,j}=2\sin\!\left(\frac{(2j-1)\pi}{4\ell+2}\right),
          \qquad 1\le j\le\ell .
\]
Indeed the squared matrix has diagonal \(2,\ldots,2,1\) and off-diagonals \(-1\); in the characteristic polynomial with \(x=2-2\cos\theta\), its determinant at \(L-xI\) is \(U_\ell(\cos\theta)-U_{\ell-1}(\cos\theta)=\cos((2\ell+1)\theta/2)/\cos(\theta/2)\), with \(U_k\) the second-kind Chebyshev polynomials. This gives the \(\ell\) roots in \(0<\theta<\pi\), also for \(\ell=1\). If \(0<x<1/2\), the condition \(s_{\ell,j}\le x\) is just
\[
       \ell\ge m_j(x)=\left\lceil
           \frac{(2j-1)\pi}{4\arcsin(x/2)}-\frac12\right\rceil .
\]
For these small \(x\), \(m_j(x)\ge j\), so no truncation of \(j\) is missing. All terms are nonnegative and may be summed in either order. The CDF is exactly \(\sum_{j\ge1}\Delta_{m_j(x)}\). By (9) its first term gives a lower bound and the geometric sum of all terms gives an upper bound comparable to \(\exp[-\pi c/(4\arcsin(x/2))]\). Finally \(1/(4\arcsin(x/2))=1/(2x)+O(x)\). This proves (5) including all nonminimal small singular values, not just the first one.

At any fixed \(x\ge0\), weak convergence brackets the finite CDF's liminf/limsup between \(\nu_z([0,x))\) and \(\nu_z([0,x])\). For fixed \(0<r\le1\) and sufficiently small positive \(x\) in (4),(5), the strict versions of the length tests change weak integer thresholds by bounded additive amounts (at most one for each \(j\) at \(r=1\)), so both bounds obey the same comparisons including at discontinuities, up to fixed constants. Merely changing \(x\) by a fixed multiplicative factor would *not* preserve a multiplicative comparison for (5). For \(r>1\), the gap is immediate from the reverse triangle inequality. For \(r=0\) direct use of the shifts gives the stated Bernoulli law.

**Retained and complementary spaces.** The complement of \(P\) is a reducing zero block. On the retained space, remove its \((1-p_0)\delta_r\) term from (3) and divide the rest by \(p_0\); analogously subtract \((1-p_0)f(0,0)\) in (2) and \((1-p_0)\delta_0\) in (6) before dividing by \(p_0\). The finite ratios converge because the per-residue multiplicity is \(N^2\) and the ordinary aperture has boundary of area zero. The two fixed permutation modes form a reducing block of rank two and do not affect any normalized limit. We make no unchanged-law claim for a positive-codimension representation block without verifying its own Weyl measures.

**Interpretation.** The ordinary algebraic resonance bulk can collapse while all interior points of the disk have positive normalized mass of approximate singular solutions at every fixed accuracy. A boundary shift has a sharply different tail scale. Both regimes here are driven by the *native structural collision pressure*, not an independent mask assumption. Classical escape does not identify individual eigenvalues, and the fixed weak limits do not control accuracy coupled to the tower. Finite tests of shift arithmetic and words, and any Lean compilation, certify only their explicitly finite algebraic kernels.
