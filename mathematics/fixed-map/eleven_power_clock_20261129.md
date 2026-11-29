# Exact spectral hierarchy and a quantitative stability window at dimensions \(11^k\)

For the original odd-dimensional physical model and unchanged designated \(b_*\), let \(N=11^k\) with \(k\ge4\). For every real \(|\tau|\le N^{-7/4}/10\),
\[
\Delta_{2,N}(b_*)<-0.0014.
\]
The same bounded clipped-square statistic used in the inert prime proof has discrepancy below \(-0.00011199\). This is a shrinking-coupling theorem on an explicit infinite sequence. At literal \(\tau=10^{-80}\) it certifies the 40 odd dimensions \(N=11^4,\ldots,11^{43}\), since \(11^{301}<10^{316}<11^{308}\). It requires no density conjecture for maximal-order primes and leaves the literal fixed-coupling asymptotic open. [Canonical model](fixed_map_path_model.md). The signed statistic is the band-two energy minus finite CUE, with the [same prescribed bump and clipping](inert_band_two_20261129.md) as for inert primes.

## Exact bare trace and simple spectrum

Let \(p=11\), \(E=3+2\sqrt2\) and \(r=12p^{k-1}\). Multiplication by \(E\) is the bare cat action in the quadratic coordinates. The element 2 is a nonsquare mod \(p\), \(E\) has order 12 mod \(p\), and \(E^{12}\equiv1+110\sqrt2\bmod p^2\). Binomial lifting at odd \(p\) gives valuation \(v_p(E^n-1)=1+v_p(n/12)\) when \(12\mid n\), and zero otherwise (with \(v_p(0)=+\infty\)). Indeed a factor prime to \(p\) preserves the valuation of \(1+p^s z-1\) for a unit \(z\), and taking the \(p\)-th power increases it by exactly one. In the unramified quadratic ring, multiplication by a unit is invertible. It follows that \(S\) has period \(r\) mod \(N\), and that the kernel of \(S^n-I\) on the Weyl labels has size \(p^{2s}\), where \(s=\min(k,v_p(E^n-1))\).

[Exact periodic Weyl covariance](../../formalization/Bgs/FrozenWeylCovariance.lean) identifies conjugation by \(M_N^n\) with the permutation of the Weyl basis induced by \(S^n\). The trace of conjugation is \(|\operatorname{Tr}M_N^n|^2\). Hence it is \(p^{2s}\), including \(N^2\) at returns. Also \(M_N^r\) is scalar by irreducibility, so all phases lie on an \(r\)-grid after a common rotation. There are \(N\) residues mod \(r\) with \(s=0\), \((p-1)p^{k-s-1}\) with each \(1\le s<k\), and one with \(s=k\). Therefore
\[
\sum_{n=0}^{r-1}|\operatorname{Tr}M_N^n|^2
=N+\sum_{s=1}^{k-1}(p-1)p^{k-s-1}p^{2s}+N^2
=rN .
\]
Finite Fourier orthogonality makes the sum of squared eigenphase multiplicities \(N\), exactly their sum. Every occupied bare phase is simple. The minimum bare gap is at least \(N/r=11/12\) after unfolding. Kelmer studies the broader Weil representation over prime powers. [Primary background](https://arxiv.org/abs/0802.3237)

## Exact holes and the full local law

Write \(A_k\subset\mathbb Z/r_k\) for the simple occupied support up to
rotation, where \(r_k=12p^{k-1}\), and set
\(K_k(\ell)=|A_k\cap(A_k+\ell)|\). Its discrete Fourier transform is
\(|\operatorname{Tr}M_N^n|^2\). Expanding the latter as
\[
1+\sum_{s=1}^k(p^{2s}-p^{2s-2})\mathbf1_{12p^{s-1}\mid n}
\]
and inverting each time-divisibility indicator gives
\[
K_k(\ell)=\mathbf1_{r_k\mid\ell}+(p-1)\sum_{d=0}^{k-1}p^{k-1-d}\mathbf1_{p^d\mid\ell}.
\]

Put \(H_k=(\mathbb Z/r_k)\setminus A_k\), of cardinality \(p^{k-1}\). The complement autocorrelation is \(K^H_k(\ell)=K_k(\ell)-r_k+2p^{k-1}\), which vanishes for \(p\nmid\ell\) when \(k\ge2\), and for \(\ell=pj\) is exactly \(K_{k-1}(j)\). It follows that every hole lies in the same class modulo \(p\), since the difference of two holes contributes to the count. Within that class write \(H_k=a+pB\) uniquely with \(B\subset\mathbb Z/r_{k-1}\). Its autocorrelation is \(K_{k-1}\). Induction shows **any** support with this autocorrelation is a rotation of the canonical recursive set
\[
 O_1=(\mathbb Z/(p+1))\setminus\{0\},\qquad
 O_k=(\mathbb Z/r_k)\setminus pO_{k-1}.
\]
The base follows from there being just one missing site. The inductive rotation lifts via \(a+pb\). This establishes full bare spectrum modulo rotation, not just pair equality or a guess of support from traces.

For a uniform unfolded origin, write its position in \((p+1)/p\) grid units per unfolded unit as \(M+u\), with \(M\) uniform over the \(r_k\) labels and \(u\) independent uniform in \([0,1)\). Membership of \(M+j\) off the depth-\(m\) class \(p^m\mid(M+j)\) is determined by whether \(v_p(M+j)\) is even, as long as \(k>m\). Couple \(M\bmod p^m\) to the residue of a Haar \(Z\in\mathbb Z_p\). A fixed bounded window touches at most a constant number of grid indices, so the probability of a difference is \(O(p^{-m})\) uniformly in \(k>m\). Thus the **full** bare local law converges to the stationary process that keeps \(\frac{11}{12}(j-u)\), \(j\in\mathbb Z\), precisely when \(v_{11}(Z+j)\) is even. Null cases \(Z+j=0\) may be assigned arbitrarily. Its intensity is one since the keep probability is \(p/(p+1)\). It is not Sine₂: all distinct pair separations are multiples of \(11/12\). This is stronger than rotating the pair measure alone.

## Grid displacement from the original kick

Write \(t=N\tau\), \(A_j=M_N^j A_N M_N^{-j}\), \(\bar A=r^{-1}\sum_j A_j\) and \(G=\sum_{0\le j<r}[(r-1-2j)/(2r)]A_j\). In the literal nonzero Weyl labels, \(|l|\le1, |k|\le9\), so each label is primitive mod 11. Each has full orbit of length \(r\), since its norm is a unit in the inert ring. Within each orbit of one input label the Weyl translates are orthogonal in normalized Hilbert–Schmidt norm. The triangle inequality over the input labels gives
\[
\|\bar A\|_2\le C/\sqrt r,\qquad
\|G\|_2\le C\sqrt{r/12},\qquad
\|A_N\|_{\rm op},\|\bar A\|_{\rm op}\le C,\quad C=6/5.
\]
Here the ramp squares sum to \((r^2-1)/(12r)\). The exact coboundary identity is \(G-MGM^{-1}=A-\bar A\). Apply the two-exponential Duhamel commutator bound twice to \(e^{-itG}e^{itA}e^{itMGM^{-1}}\). The two commutators are \([-G,A]\) and \([A-G,\bar A]\), with sum of norms at most \(4C\|G\|_2+2C^2\), using the displayed bounds and \(\|\bar A\|_2\le C\). Consequently
\[
\|e^{-itG}U_N e^{itG}-M_N\|_2
\le C|t|/\sqrt r+C^2t^2\bigl(2\sqrt{r/12}+1\bigr).
\]
This estimate uses only the Hilbert–Schmidt orbit bounds and avoids conic intersection estimates over the ring. The normal matrix matching inequality and the global chord bound give unfolded RMS displacement \(\delta_u\) at most \(N/4\) times the right side. When \(|t|\le N^{-3/4}/10\) and \(N\ge11^4\), the three terms in \(\delta_u\) sum to at most \(3/1100+(36/5000)(10/33)+36/1210000<0.005\), using \(\sqrt{11}>33/10\). An optimal circular squared-cost match is cyclically ordered by uncrossing. In grid units with denominator \(r\), the displacement norm is \(\delta_g=\sqrt{r/N}\delta_u<0.00525\). For any \(\tau=o(N^{-7/4})\), the displayed bound makes \(\delta_u=o(1)\). A shared uniform origin and a compact Lipschitz test \(f\) then give \(\mathbb E|\langle f,\Xi_U-\Xi_M\rangle|\le \|f'\|_1\delta_u\), by integrating a translated test along each shortest oriented displacement and averaging. Uniform expected counts on compact intervals give tightness, so the same full local limit holds for this shrinking-coupling regime.

## Designated band and clipped-square certificate

The bare weighted one-sided energy is \(\mathcal S_N(M)=N^{-2}\sum_{1\le n<2N}w(n/N)|\operatorname{Tr}M^n|^2\). Its unique full return in the support is at \(n=r\). For layer \(d=k-s\ge1\), the trace weight equals \(p^{-2d}\) and the rescaled frequencies lie on the mesh \(r/(Np^d)\). The weight \(w\) is nonnegative and nonincreasing on \([0,2]\) because it is the square of the convolution of the symmetric decreasing bump with itself. This follows also by representing the bumps as positive superpositions of interval indicators. For these layers a right-endpoint integral bound over the full mesh gives
\[
\mathcal S_N(M)\le w(1)+\frac{N}{r(p-1)}\int_0^2 w(t)dt+\frac{2(0.34)^2}{N}.
\]
The last term bounds the \(s=0\) traces. With \(w=C_\phi^2/(4I^4)\) and \(C_\phi=\phi*\phi\), use \(\int_0^2 C_\phi=I^2/2\) and \(C_\phi(t)\le C_\phi(0)\) to get \(\int_0^2 w\le\sqrt{w(0)}/4<0.34/4\). The certified \(w(1)<0.00738002\) and \(N\ge11^4\) now give \(\sqrt{\mathcal S_N(M)}<0.1233\).

The [inert clock transport proof](inert_band_two_20261129.md#transport-through-the-prescribed-smooth-weight)
uses only the reference minimum grid gap one and the band bound
\(D=(2N-2)/r\le2\). Its sampling inequality therefore holds for the
\(N\) occupied sites, regardless of how many holes there are. The factor
\(r/N\) from the squared displacement vector, Fourier Parseval, and
the trace normalization cancels the \(N/r\) in the Fourier derivative:
differentiating the weighted trace vector gives the bound
\(2\pi\delta_g\sup_t t\sqrt{w(t)}\sqrt{(1-s)^{-1}+2\pi}\) at interpolation
parameter \(s\). Integrating gives the certified factor \(2.67\delta_g\).
With the same Haar and bump enclosures, this proves
\[
\mathcal S_N(U)<(0.1233+2.67\cdot0.00525)^2<0.01886,
\qquad \mathcal S_N^{\rm CUE}>0.0206229-5/11^4>0.02028.
\]
Subtract to get the strict deficit below \(-0.0014\). The exact clipping identity \(25B=2\Delta-R_U+R_{\rm Haar}\), with \(R_{\rm Haar}<4\cdot10^{-9}\), gives the bounded discrepancy below \(-0.00011199\). This also excludes weak convergence to Sine₂ anywhere in the stated
shrinking-coupling window. Although the bump is not compactly supported,
replace it first by a compactly supported bump cutoff: the mean omitted
linear statistic is bounded by the (L^1) tail uniformly over every
uniform-origin process involved, which has intensity one. The clipped
square is bounded and Lipschitz in the nonnegative linear statistic.
The unfolded finite CUE laws converge locally to Sine₂ (the
phase-conjugated projection kernels converge uniformly on compact
sets to the sine kernel, and the intensity-one Gram bound dominates
the local Fredholm series). Therefore a fixed signed difference of
these bounded expectations cannot persist under weak Sine₂. [Calibration and clipping](inert_band_two_20261129.md#bounded-test-and-exact-arithmetic)

## Reproduction and scope

Run [the modular and rational replay](../../computations/verification/eleven_power_clock_replay.py)
with Python. It checks the arithmetic return layers against direct ring multiplication,
reconstructs the occupied sets at the first four powers, tests the autocorrelations,
and certifies the final rational comparisons. The [Lean module](../../formalization/Bgs/ElevenPowerClockRounding.lean) independently checks the terminal rational bounds and integer cutoff. The proof of the entire hierarchy
and the limiting statement are analytic; the replay is not a machine proof of
either. Nothing here implies convergence or failure at a fixed nonzero coupling
along an infinite sequence.
