# Capped spectral transport and the limiting dyadic lattice

For powers of two \(N=2^a\to\infty\) in the maintained kicked-cat quantization, the original one-spacing void tends to \(1/2\) if
\[
 |\tau_N|N^{3/2}(1+\log N)^{1/4}\longrightarrow0.
\]
The full local point process converges to the explicitly marked dyadic lattice below. This improves the square-root logarithm in the [previous dyadic void transfer](both_parities_one_spacing_void_20261130.md#refined-dyadic-block-constants-and-odd-harmonic-matching). In fact the total variation distance between the kicked and bare count laws tends to zero uniformly over all windows of bounded unfolded length with a uniform random origin. No limit at fixed nonzero coupling is asserted.

## A finite comparison for arbitrary unitaries

Let \(U,V\) be \(N\times N\) unitaries. For any even integer \(J\ge2\), write
\[
 E_J=\frac1J\sum_{j=1}^{J-1}
      (1-j/J)\|U^j-V^j\|_{2,\mathrm{norm}}^2,
 \qquad
 \|B\|_{2,\mathrm{norm}}^2=N^{-1}\operatorname{Tr}(B^*B).
\]
Unfold eigenphases on the circle of length \(N\), and let \(C_U(w)\) and \(C_V(w)\) be the respective counts in a uniformly translated interval of length \(w\). For \(0<w\le N\), set \(L=\min(w,N-w)\) and \(B=\max(L,N/J)\). Then
\[
 \begin{aligned}
 \big|\Pr(C_U(w)=0)-\Pr(C_V(w)=0)\big|
 &\le B\sqrt{4E_J/3},\\
 d_{\rm TV}(\mathcal L(C_U(w)),\mathcal L(C_V(w)))
 &\le 2B\sqrt{4E_J/3}.
 \end{aligned}
\]
The bounds may be capped at one. This estimate controls bounded local count laws, not uncapped mean spectral displacement or factorial moments.

**Proof.** Let \(x\in[0,1/2]\) denote circular phase distance in turns. The normalized Fejér kernel satisfies
\[
 F_J(x)=\left|J^{-1}\sum_{q=0}^{J-1}e^{2\pi i qx}\right|^2,
 \quad
 1-F_J(x)=\frac1J\sum_{j=1}^{J-1}(1-j/J)4\sin^2(\pi jx).
\]
If \(Jx\le1\), split the defining sum into two halves to get \(F_J(x)=F_{J/2}(x)\cos^2(\pi Jx/2)\). Thus \(1-F_J(x)\ge\sin^2(\pi Jx/2)\ge(Jx)^2\). When \(Jx\ge1\), the geometric sum and \(\sin(\pi x)\ge2x\) instead give \(F_J(x)\le(2Jx)^{-2}\le1/4\). Consequently
\[
 \min(1,Jx)^2\le \tfrac43(1-F_J(x)).
\]

The matrix of squared overlaps between orthonormal eigenbases of \(U,V\) is doubly stochastic. With the matrix divided by \(N\) as a coupling of eigenvalue indices, expansion of the normalized trace gives \(\mathbb E[4\sin^2(\pi jx)]=\|U^j-V^j\|_{2,\mathrm{norm}}^2\). Cauchy–Schwarz gives mean capped cost \(\mathbb E\min(1,Jx)\le\sqrt{4E_J/3}\) under this coupling. A doubly stochastic matrix is a convex combination of permutation matrices; at least one permutation has normalized mean capped cost no greater than this bound.

For each matched pair, the two origin arcs that detect the two levels are translates of the same length-\(w\) interval. Each one-sided arc difference has length at most \(\min(w,N-w,Nx)\le B\min(1,Jx)\). Couple the windows using the same origin. The symmetric differences for all pairs give a union bound for unequal counts. For the void difference in one direction, take only the directed arc differences from the spectrum which has a hit to the one which has no hit; then use the larger of the two directed probabilities to bound the absolute difference. Dividing the arc lengths by \(N\) and summing proves both claims.

The same matching compares local Laplace functionals. For any nonnegative \(C^1\) function \(g\) on the unfolded circle, the difference between the two uniform-origin expectations of \(\exp(-\sum g)\) is at most
\[
 \max\{(N/J)\|g'\|_1,\,2\|g\|_1\}\sqrt{4E_J/3}.
\]
Indeed the exponential on \([0,\infty)\) is 1-Lipschitz. For each pair the integral of the translated absolute difference of \(g\) is bounded by the minimum of \(Nx\|g'\|_1\) and \(2\|g\|_1\). Divide by \(N\) for the uniform origin and apply the same capped cost. In particular this works for a fixed nonnegative smooth compactly supported test periodized on the unfolded circle for large \(N\).

## Application along powers of two

In [the dyadic chronological bound](both_parities_one_spacing_void_20261130.md#refined-dyadic-block-constants-and-odd-harmonic-matching), set \(V=M_N\), \(J=N\), \(A_0=0.866|\tau_N|N^{3/2}\), \(Z=27.92\tau_N^2N^3\sqrt{1+a/2}\). This estimate holds for the varying real coupling as well: its proof bounds chronological operators at real time in terms of the stated absolute powers of the coupling. With \(t=j/N\) it gives
\[
 \|U^j-M_N^j\|_{2,\mathrm{norm}}^2
 \le A_0^2t+26A_0Zt^{3/2}+(11/2)Z^2t^2.
\]
The discrete weighted sums \(N^{-1}\sum_{j=1}^{N-1}(1-t)t=(1-N^{-2})/6\) and \(N^{-1}\sum_{j=1}^{N-1}(1-t)t^2=(1-N^{-2})/12\) follow by summing powers. For the \(t^{3/2}\) sum use their geometric mean by Cauchy–Schwarz. In particular,
\[
 E_N\le A_0^2/6+\frac{13}{3\sqrt2}A_0Z+\frac{11}{24}Z^2.
\]
The displayed shrinking-coupling assumption forces both \(A_0,Z\to0\). For bounded unfolded \(w\), also \(B\le\max(w,1)\), proving the stated uniform count-law comparison. The [bare dyadic one-spacing void](both_parities_one_spacing_void_20261130.md#projected-bare-grid-has-explicitly-located-holes) tends to \(1/2\); take \(w=1\). The weighted time-band comparison succeeds where an uncapped displacement estimate pays a harmonic sum: the count observable changes by at most one pair's origin-arc capacity, even if the pair displacement is large.

## The limiting dyadic lattice

Let \(A\) be Haar-uniform in \(\mathbb Z_2\), and let \(Y\) be independent and uniform on \([0,1)\). For nonzero \(z\in\mathbb Z_2\), write \(u(z)=z/2^{v_2(z)}\) for its odd part (the value at zero will not matter). The limiting stationary point measure is
\[
 \mathcal X=\sum_{k\in\mathbb Z}
  2\,\mathbf 1_{\{u(A+k)\equiv 3,\,5\pmod8\}}\,\delta_{k+Y}.
\]
In particular a typical occupied lattice site carries two coincident levels. This is a limit in distribution of locally finite counting measures, allowing multiplicities.

To prove the bare limit, use \(\ell=\lfloor(a+1)/2\rfloor\) and \(q=N/2^\ell\) from the [bare projection calculation](both_parities_one_spacing_void_20261130.md#projected-bare-grid-has-explicitly-located-holes). Choose an overall rotation so that every bare eigenphase site has the form \(j/N\), and its \(q\)-th power, with the corresponding rotation, has index \(j\bmod 2^\ell\). This is possible because the projection's common scalar raised to \(2^\ell\) equals the scalar \(M_N^N\). The projected allowed set is the image of \(b(2u^2-v^2)\) modulo \(2^\ell\), with \(b\) the odd part of the Pell coefficient \(B_q\) in \(S^q=A_q I+B_qJ_0\), \(J_0=(S-3I)/2\). For \(q\ge2\) a power of two, \(b\equiv3\bmod8\): \(B_2=12\), \(B_{2j}=2A_jB_j\), and \(A_{2j}=2A_j^2-1\equiv1\bmod8\). The dyadic recursions for \(2u^2-v^2\) show that, whenever \(v_2(j)\le\ell-3\), a site residue is allowed if and only if the odd part of \(j\) is \(\pm3\bmod8\) after this multiplication. The remaining residues occupy a proportion at most \(2^{2-\ell}\); when the valuation is below \(\ell-2\), there are three bits of the odd part left to decide membership.

The total number \(s\) of occupied bare sites satisfies \(N/2+3\le s\le N/2+2^{1-\ell}N\), also by that projection calculation and its Parseval identity. Thus at most \(2^{1-\ell}N\) allowed sites are missing. In addition, if \(m_j\) denotes a site's multiplicity, then
\[
 \sum_{j:m_j>0}(m_j-2)^2
   =(2N-6)-4N+4s
   \le 4\cdot 2^{1-\ell}N.
\]
Consequently outside a fraction \(O(2^{-\ell})\) of all sites, the true multiplicity equals twice the projected allowed indicator. This step does not assume that the projection describes every bare level: it uses both occupancy and the exact second moment.

Couple the integer part of the bare uniform origin, with the sign chosen so that sites in the translated spectrum are \(k+Y\), to \(A\bmod N\), and use the same independent fractional part \(Y\). At any fixed \(k\) the discrete bare label is uniform mod \(N\), while \(A+k\) is Haar-uniform. Its lower \(\ell\) bits decide the limiting indicator except on the exceptional residues just bounded. On any fixed interval of length \(w\), a union bound over at most \(\lceil w\rceil+2\) possible indices \(k\) implies equality of the bare and limiting point measures there with probability \(1-O((w+1)2^{-\ell})\). This proves the bare local limit, even in total variation on each fixed compact interval. The preceding Laplace comparison then gives the same weak limit for the kicked process under the stated shrinking-coupling condition. Smooth nonnegative compactly supported tests determine this limit; tightness on compacts follows also from the uniformly bounded expected count, which is exactly the length of the interval.

The limiting void at length one is \(1/2\) directly: one lattice site lies in a uniformly shifted interval of length one almost surely, and the conditional distribution of the odd part of \(A+k\) modulo eight, at each finite valuation, is uniform among the four odd residues.
