# Growing relative echoes and no-meeting compression: a fixed-strength norm obstruction

**BGS-TRACE-797 (scoped).** Use the original odd-dimensional, zero-character \(U_N=K_NM_N\), \(K_N=e^{iN\tau A_N}\), \(\tau=10^{-80}\). No average, varying coupling, or change to the physical quantization occurs. The new conclusion is an empirical **singular-value** comparison for the two no-meeting contractions in a short growing window, not an eigenvalue-angle bound, a trace/form-factor estimate at Heisenberg time, or a gap from CUE. The relative echo Fourier estimate itself is already covered by FM-029's [growing-word window](literal_growing_word_window.md), Q1–Q4, after free reduction. Here is an independent elementary witness for this family, without a quantitative transcendence input. For the finite clocks \(j<120\) we use FM-029 only qualitatively.

## Statement

Let \(V=\operatorname{Ad}_{U_N}\), \(V_0=\operatorname{Ad}_{M_N}\) on the \(N^2\)-dimensional matrix Hilbert space. Let \(D\) retain the coordinate diagonal, \(Q=I-D\), \(H=QVQ\), \(H_0=QV_0Q\), with both contractions extended by zero on \(\operatorname{ran}D\). The exact site no-meeting interpretation is [TRACE-762](physical_native_pinned_killed_cone.md). Define \(B_N(j)=H^j-H_0^j\). The empirical singular-value CDF of \(B_N(j)\) tends to
\[
 \mathcal F(s)=\frac{2}{\pi}\arcsin(s/2)\quad(0\le s\le2)
\]
uniformly in \(s\), simultaneously for \(1\le j\le J_N\) whenever \(J_N=o(\log\log\log N)\). Use \(\mathcal F=0,1\) off the displayed interval. Consequently, for \(r_N/N^2\to\alpha\in[0,1)\),
\[
 \inf_{\operatorname{rank}R\le r_N}\|B_N(j)-R\|
       \longrightarrow 2\cos(\pi\alpha/2)
\]
uniformly for these \(j\). In particular the uncorrected limit and best rank-\(o(N^2)\) corrected limit are 2. For arbitrary corrections of such rank only a **lower** bound \(2-o(1)\) is asserted; the correction may create outliers. This also holds after compressing away any further root projection of rank \(o(N^2)\), by the same rank argument.

More explicitly, put \(\kappa=(16\log16)^{-1}\), \(\ell_N=\log\log\log N\), with natural logarithms and sufficiently large \(N\). For \(120\le j\le\kappa\ell_N/2\), the CDF error is \(O(j/\ell_N)+O_A((\log N)^{-A})+2(j+1)/N\) for each fixed \(A>0\), with constants at the literal coupling. This is an asymptotic estimate, not an accessible startup guarantee or an improvement in the length of FM-029's existing relative-word window.

## 1. Exact elementary witness at one physical fixed point

Use the exact ordinary-midpoint symbol in [TRACE-765 A](physical_native_corrected_prequantum_bridge.md#a-precise-statement-and-conventions) and [TRACE-747 §1](physical_native_ordered_coarse_packets.md#1-localization-and-exact-signs), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(J(q,p)=(p,-q)\), \(X=-J\nabla g/(2\pi)\), \(F=C_\tau L\). At the common fixed point \(0\), \(d g=0\), and the Hessian is \(\mathrm{diag}(-(19606/125)\pi^2,0)\). Indeed the four contributions to \(g_{qq}/\pi^2\) are \(-196,392/10,0,-24/500\). The shear is exactly \(D C_\tau(0)=I+\xi E_{21}\) with \(\xi=-(9803/125)\pi\tau<0\), by nilpotence of the linearized flow. Set \(A_0=(I+\xi E_{21})L\) and \(G_j=F^j L^{-j}\). Then \(D G_j(0)=A_0^j L^{-j}\).

Put \(b=\operatorname{arcosh}3\), \(a=\operatorname{arcosh}(3-2\xi)>b\), \(\lambda=e^b=3+\sqrt8\), and
\[
 c_*=(8-6\xi)/\sqrt{8(8-12\xi+4\xi^2)}.
\]
Cayley–Hamilton yields \(A_0^j=\cosh(ja)I+\sinh(ja)(A_0-\cosh(a)I)/\sinh(a)\) and the corresponding formula for \(L^{-j}\) with the second term negative. Using \(\operatorname{Tr}A_0=6-4\xi\) and \(\operatorname{Tr}(A_0L)=34-24\xi\) gives
\[
 \tfrac12\operatorname{Tr}D G_j(0)
 =\cosh(j(a-b))-(c_*-1)\sinh(ja)\sinh(jb).
\]
Let \(q=|\xi|\), so \(2\cdot10^{-78}<q<4\cdot10^{-78}\). Since \(c_*^2-1=4q^2/(64+96q+32q^2)\), the inequalities \(q<1/10\), \(c_*<2\) give \(c_*-1>q^2/100\). Both hyperbolic sines are at least one quarter of their positive exponentials. Thus the second summand divided by \(\cosh(j(a-b))\) is \(\ge q^2\lambda^{2j}/1600>10^9\) for \(j\ge120\), using \(\lambda^2>30\) and \(3^{10}>10^4\). The half trace is \(<-2\). The derivative is real symplectic with a real eigenvalue of modulus \(>2\), hence \(\|D(G_j^k)(0)-I\|_\infty\ge1\) for every \(j\ge120,k\ge1\). This step is valid at literal \(\tau\) for all \(j\ge120\), independently of any packet clock cutoff.

## 2. From the witness to the relative echo Fourier estimate

For \(k\ge1\) and \(\ell=2jk\), the exact word \(W_j^k=(U_N^jM_N^{-j})^k\) transports packet centers by \(G_j^k\). The letters here are \(U_N\) and \(M_N^{-1}\). The latter is exact bare Egorov with matrix \(L^{-1}\); it obeys the same localization estimate as the forward metaplectic letter. The \(C^2\) norms of lifted word derivatives are \(\le C_1^\ell\) for fixed \(C_1\ge16\), by the chain rule for the two fixed smooth letters. Pick a real vector \(v\) with max norm 1 and \(\|(D(G_j^k)(0)-I)v\|_\infty\ge1\). At \(z_0=v/(16 C_1^\ell)\), the lifted displacement lies between \(1/(32 C_1^\ell)\) and \(1/8\) in max norm, by Taylor's theorem and the derivative bounds. Thus it has no wrap at this witness.

By the strip bounds used in [FM-029, growing window §Q3](literal_growing_word_window.md#q3-uniform-holomorphic-strip-for-a-word-of-length-at-mostl), \(L^{-1}\) expands imaginary width by at most 7, and \(F=C_\tau L\) by less than 16 on the smaller common strip. The \(\ell\)-letter word is holomorphic on \(\sigma_\ell=10^{-3}16^{-\ell}\) and the imaginary parts of all its lifted outputs are \(\le10^{-3}\). The periodic analytic function
\[
 f(z)=\sum_{i=1}^2[1-\cos(2\pi ((G_j^k z)_i-z_i))]
\]
therefore has a word-independent bound \(M\) on that strip, and \(B=1+\log(M/f(z_0))=O(1+\ell)\). It is nonnegative on the real torus. [TRACE-790 §4 (Q5)](physical_native_macroscopic_coarse_commutant.md#4-analytic-sublevel-and-packet-transfer), the quantitative strip-to-disk ray sublevel bound, gives
\[
 |\{f\le\nu\}|\ll \sigma_\ell B d^{-2}\exp[-d\log(M/\nu)/(8B)],
 \qquad d^{-1}\le\exp(C/\sigma_\ell),
\]
provided \(\log(M/\nu)\ge8B/d\). Apply with \(\nu=16\pi^2 N^{-1/2}\) and \(jk\le\kappa\ell_N\). Indeed \(16^\ell\le(\log\log N)^{1/8}\), so \(d^{-1}=(\log N)^{o(1)}\), and the displayed bound is \(O_A((\log N)^{-A})\) for every fixed \(A\), uniformly here.

The exact translated packet frame and signed Weyl localization error from [TRACE-747 §1](physical_native_ordered_coarse_packets.md#1-localization-and-exact-signs) and [TRACE-787, “Exact finite frame and the physical packet estimate,”](physical_native_uniform_mixed_trace_and_return_deletion.md#exact-finite-frame-and-the-physical-packet-estimate) give initial localization error \(O(N^{-1/2})\) and at each letter amplification at most 8 plus a fixed \(O(1/N)\) source. Hence along this word the error is \(O(8^\ell N^{-1/2})\). With physical turn radius \(\rho=N^{-1/4}\), the fraction of \(N\)-mesh points with torus mismatch at most \(\rho\) is bounded by the area sublevel just proved: thickening by \(O(8^\ell/N)=o(\rho)\) gives distance at most \(2\rho\) and \(f\le16\pi^2\rho^2\). On the complementary points move a separating unitary coordinate marker through the packet overlap; the overlap is \(O(8^\ell/(\rho\sqrt N))\). The exact frame resolves \(I/N\), so summing normalized overlaps gives
\[
 |\operatorname{tr}_N((U_N^jM_N^{-j})^k)|=O_A((\log N)^{-A}),
 \qquad j\ge120,\quad 1\le |k|\le\kappa\ell_N/j .
\]
Negative \(k\) follows by adjoints. The separate FM-029 result already gives this degree range, since the freely reduced mixed word length is \(|k|(3j-2)\le3\kappa\ell_N<\ell_N/(4\log8)\) with \(\kappa\) as above. The elementary shear computation is specific to this echo and does not replace FM-029 for all words.

## 3. Compression and exact \(N^2\) normalization

Let \(\nu_{N,j}\) be the empirical phase probability of \(W_j\) in turns. Then \(\operatorname{Ad}_{W_j}\) has phase probability \(\nu_{N,j}*\widetilde\nu_{N,j}\), with its Fourier coefficient at \(k\) equal to \(|\operatorname{tr}_N(W_j^k)|^2\); all \(N^2\) pairs, including equal indices, are included. Since
\[
 V^j-V_0^j=(\operatorname{Ad}_{W_j}-I)V_0^j ,
\]
its singular values have probability the pushforward of that pair law by \(t\mapsto2|\sin(\pi t)|\). Haar pushes to the displayed \(\mathcal F\). With \(K=\lfloor\kappa\ell_N/j\rfloor\ge2\), elementary squared Fejér smoothing ([TRACE-112 §4](displacement_density_trace_bound.md#4-global-spectral-discrepancy-and-matching)) gives uniform arc discrepancy \(O(1/K)+O_A((\log N)^{-A})\); the inverse images of chord CDFs are centered arcs. For \(j<120\) use [fixed-word FM-029 F1/F5](literal_fixed_word_freeness.md) for each fixed Fourier coefficient and then continuity of Haar distribution, with no new rate. This proves the desired singular distribution for the uncompressed comparison.

Write \(H^j=Q(VQ)^j\). Inserting the \(j+1\) distinct copies of \(Q\), or telescoping \((VQ)^j-V^j\) first, gives \(\operatorname{rank}(V^j-H^j)\le(j+1)N\); likewise for \(V_0,H_0\). Consequently the two differences differ by rank \(\le2(j+1)N\). The singular-value minmax rank inequality changes their empirical CDFs by at most \(2(j+1)/N\). Removing further left/right complementary projections of rank \(d\) is another rank-\(2d\) change. The largest singular value of \(B_N(j)\) is at most 2 because both powers are contractions. The \((r_N+1)\)-st singular value is exactly the optimal rank-\(r_N\) norm residual, and the continuous strictly increasing \(\mathcal F\) gives its stated quantile even at \(\alpha=0\) by the upper bound 2. In particular the high-root restriction cannot be controlled by a small operator perturbation of the bare comparison, even after small-rank corrections. No sign control for the actual high-root Abel trace follows; a broad singular-value discrepancy is not an angular distribution theorem for the eigenvalues of either nonnormal contraction.

## 4. Short bare replacement inside an arbitrary pre-Heisenberg packet

Here the surrounding clocks can be genuinely long. Let \(a,b\ge0\), \(a+b\le\epsilon N\) with \(0\le\epsilon<1\). For \(1\le j\le J_N=o(\log\log\log N)\) consider
\[
 \Delta_{a,j,b}=H^{a+j+b}-H^aH_0^jH^b=H^a B_N(j)H^b .
\]
For the comparison with the same actual surrounding powers without the killing, \(V^aB_N(j)V^b\) has exactly the singular values of \(B_N(j)\). The direct two-factor telescoping changes it by rank at most \((a+b+2)N\), using the preceding rank bound for each surrounding power (\(H^0=V^0=I\)). Thus if \(r_N/N^2\to\alpha\), \(\epsilon+\alpha<1\),
\[
 \liminf_{N\ \mathrm{odd}}\ \inf_{\substack{a,b\ge0,\ a+b\le\epsilon N\\1\le j\le J_N}}
 \ \inf_{\operatorname{rank}R\le r_N}\|\Delta_{a,j,b}-R\|
 \ \ge\ 2\cos\!\left(\frac{\pi(\epsilon+\alpha)}2\right)>0 .
\]
For example the norm lower bound is at least \(\sqrt2-o(1)\) with rank-\(o(N^2)\) repair and total surrounding length \(\le N/2\). This is an order-one obstruction to a small-norm replacement *within* the preband, not a claim that the full covariance or \(V_N\) differs from its comparison. The argument loses a rank fraction \((a+b)/N\), and cannot be applied to a post-Heisenberg surrounding packet with \(a+b\ge N\).

The two deterministic arithmetic replays run under ordinary Python and \(-OO\). The derivative checks are exact rational arithmetic, including two rational brackets for the literal shear. The additional projection-word checks are exact permutation/compression rank examples, not a calculation of actual-map singular values or a verification of packet/analytic estimates.


[Verification scope](../../evidence/research/20261216_native_killed_echo/README.md).
