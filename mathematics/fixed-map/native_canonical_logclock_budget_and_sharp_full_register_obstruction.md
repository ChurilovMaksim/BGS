# A sliding unit budget on the genuine unmarked Heisenberg traces, and a sharp full-register obstruction

**Native upper bound.** Write $u_h=\operatorname{tr}_N U^h$, $U=e^{iN10^{-80}A_N}M_N$, $N=41^n$, zero twist, with normalized trace. Nonvanishing short exponent constants below are fixed independently of $n$. Choose any sufficiently small $c_0>0$ for both the short-time plane-comb/charge estimates and put $L_0=\lfloor c_0\log N\rfloor$. For every subset $S\subset\mathbb Z$ of diameter at most $L_0$,
\[
                 \sum_{m\in S}|u_m|^2\le 1+O(L_0 N^{-\eta}) .          \tag{1}
\]
In particular even a window **chosen after inspecting the full spectrum**, no matter how late, cannot contain more than one unit of squared normalized raw trace. The same bound holds with $u_m$ replaced by $\langle X,U^m\rangle_N$ for an arbitrary common Hilbert--Schmidt unit $X$. Finite collections of high traces near their scalar maximum exclude each other within this logarithmic distance, but a single selected high trace is not estimated pointwise by (1).

For any fixed nonnegative compactly supported Lipschitz $w$, and any $K\asymp\log N$ with $K-1\le L_0$ or $K/L_0\to1$,
\[
        \sum_m w(m/N)|u_m|^2\le
               (\textstyle\int w+o(1))N/K .                           \tag{2}
\]
This includes the original complete canonical $V_N$, where $\int w=8/3$. The bound is of order $N/\log N$, **not** of order one. Proof: fixed_power_plane_comb_flatness.md gives $|u_h|\le C^{|h|}/\sqrt N\le N^{-\eta}$ for $1\le |h|\le L_0$ after reducing $c_0$. The Gram matrix of $U^m$ on the selected dates has diagonal one and off-diagonal entries $u_{m-m'}$, so its spectral norm is at most $1+(|S|-1)N^{-\eta}$ by row sums. Synthesis/analysis norm duality gives (1). Split a support interval into blocks of $\min(K,L_0+1)$ consecutive dates and use the supremum of $w$ in each block. The rescaled upper sum tends to $\int w$ because $K/N\to0$. This short-time Bessel bound is elementary; the main point is the following sharpness **with the genuine full-register constraints imposed simultaneously**.

**What the full-register theorems alone cannot do.** Fix the *exact physical bare matrix* $M=M_N$ including its multiplicities and all its charge sectors. Choose the least prime $K>L_0$. The ordinary prime number theorem gives $K/L_0\to1$; Bertrand alone gives $K\le2L_0$ and is sufficient if only order sharpness, not the matched leading coefficient, is desired. Thus not a single prescribed short date up to $L_0$ is a revival. There are two separate sequences of genuine unitary comparison matrices. In both:
* For $P_W(m)=\sum_\zeta\|\Pi_\zeta W^m\|_{2,N}^4$ and $a_W(m)=\|\Pi_1 W^m\|_{2,N}^2$, where $\Pi_\zeta$ is the **full** $\operatorname{Ad}M$ charge projection, all translated windows of $B\ge K$ consecutive dates have mean $O(1/K)$ for both sequences. The nearly logarithmic multiple-stride conclusion of the charge collision theorem also holds. These are positive-definite coherent clock data.
* The hard unmeasured endpoint-register estimates of native_unmeasured_adaptive_bare_register_escape.md hold: for every fixed integer $k\ge2$ its full $K_k(m)=N^{-1}\sum_{s,t}\|P_t W^mP_s\|_{\rm HS}^{2k}$ tends to zero at every nonzero fixed $m$; its positive Fourier measures and associated translated polynomial-calendar/selected-cell conclusions follow with the same bare multiplicity limits. The centered one- and two-copy measure-valued singular Hardy display of native_full_bare_register_maximal_resolvent.md also satisfies its stated weak-$L^1$ and $p<1$ bounds (with the same $\tau$-model used only as the reference). Separate basis-invariant output residues, not the underlying unmarked resolvent, are what this latter condition constrains.
* Nevertheless, for every fixed such $w$,
\[
                 \sum_m w(m/N)|\operatorname{tr}_N W^m|^2
                      =(\textstyle\int w+o(1))\,N/K .                \tag{3}
\]
The complete canonical is therefore asymptotic to $(8/3)N/K$, entirely compatible with the specified coherent and hard-register estimates. The exceptional $K$-spaced spikes alone carry this leading value, and each can be asymptotically scalar even in a simple, projectively nonresonant spectrum.

The first construction below satisfies a **polynomially small cap for every charge at every logarithmically short clock**. The second keeps **the exact native eigenvectors** and is **operator-norm close to the literal propagator**, while preserving the charge *collision and neutral output estimates*, not asserting the same stronger polynomial short cap. These are different extra strengths, not claimed together. Neither sequence is the original fixed quantization. This distinguishes the obstruction from prior Planck rounding that inserts a single order-one return, from arbitrary isospectral comparisons, and from previous high-band counterexamples based only on short scalar traces.

## 1. Full polynomial short-charge cap with the exact bare reference

In any fixed $M$-eigenbasis let $D$ have all $K$th roots of one with multiplicities differing by at most one. Set $W=H D H^*$ with a single choice of a unitary $H$. Then $|\operatorname{tr}_ND^h|\le K/N$ whenever $K\nmid h$, and $W^K=I$.

We justify an appropriate deterministic choice by elementary concentration. For a fixed unit vector $v$ and a fixed diagonal unitary $Z$, $v^*HZH^*v$ for Haar $H$ has the distribution $\sum z_j X_j/\sum X_j$ with independent unit-mean exponentials $X_j$. The same applies to $H^* Z H$. For the centered numerator use the real and imaginary parts of $\sum (z_j-\operatorname{tr}_N Z)(X_j-1)$. For real $|b|\le2$ and $|t|\le1/4$, $\mathbb E e^{tb(X-1)}=e^{-tb}/(1-tb)\le e^{C t^2}$; Chernoff gives $O(e^{-cN u^2})$ after restricting $\sum X_j\ge N/2$ (exponentially likely), $0<u\le1$. Testing basis vectors and the four unit polarizations of each pair recovers every complex matrix entry even for nonselfadjoint $Z$. A union bound over $O(N^2K)$ tests, with $u=C_1\sqrt{\log N/N}$ and large fixed $C_1$, therefore yields simultaneously
\[
  \max_{i,j,\ 1\le h<K}|(W^h)_{ij}|\le C\sqrt{\log N/N},
 \quad
  \max_{i,\ 1\le h<K}|(H^* M^h H)_{ii}-\operatorname{tr}_N M^h|
       \le C\sqrt{\log N/N}.                                       \tag{4}
\]
The mean $K/N$ in the first estimate is negligible; only $K-1$ residues are needed.

The physical full bare projectors have ranks $d_s$ with $\max_s d_s=O(\log N)$ and $\sum_s d_s^2=(42N-37)/5=O(N)$ (TRACE1458/1867 and the hard-register multiplicity calculation). In sector $\zeta$ there are $\sum_s d_s d_{\zeta s}\le\sum_s d_s^2$ basis matrix units, treating missing bare phases as zero. Consequently (4) gives
\[
 \sup_{\zeta,\ K\nmid h}\|\Pi_\zeta W^h\|_{2,N}^2=O(\log N/N),\qquad
 \max_{s,t,\ K\nmid h}\|P_t W^h P_s\|_{\rm HS}^2=O((\log N)^3/N).       \tag{5}
\]
This controls even *all* nonreviving residues, far more than average bare-charge delocalization. The latter bound to the $(k-1)$st power bounds $K_k(h)$ since the total cell mass is $N$. At $K\mid h$ it is the unchanged bare rank moment $N^{-1}\sum_s d_s^k=O_k(1)$. On a degree-$r$ polynomial calendar of fixed nonzero leading integer coefficient and arbitrary lower coefficients, the exceptional fraction is at most $r/K+r/B$ in any interval of $B$ consecutive calendar parameters, by the root bound modulo the prime $K$ eventually not dividing the leading coefficient. This checks directly the hard-register calendar claim.

Moreover $|\operatorname{tr}_N M^h|\le C(1+|h|)/N$ for $0<|h|<K$, by its exact common-phase singleton plus complete nested root grids. The second part of (4) thus bounds every small nonzero Fourier coefficient of the bare measurement distribution in each chosen $W$ eigenvector by $O(\sqrt{\log N/N})$. In a product-vector eigenbasis of $\operatorname{Ad}W$ the corresponding bare $\operatorname{Ad}M$ coefficients are products with a conjugate and are smaller still. Fourier truncation and the finite Hilbert-valued maximal inequality of the bare-register Hardy theorem give its claimed output rate, irrespective of how these poles merge. The observable is basis independent when the terms at a given pole are grouped. Finally (3) follows since $W^{jK}=I$ and $|\operatorname{tr}_N W^h|\le K/N$ otherwise; the Riemann sum over the spike dates gives the main term.

## 2. A near-native sharp obstruction in the same exact eigenvectors

Use the original eigenvectors $u_i$ with $D_i=|u_i\rangle\langle u_i|$ and their eigenangles $x_i$ in radians. A key, physically established additional input of TRACE1513 is the participation bound
\[
             \frac1N\sum_{i,s}\langle u_i,P_su_i\rangle^2
                       \le C/\log N.                                  \tag{6}
\]
For every charge define $b_\zeta=\sum_i\|\Pi_\zeta D_i\|_{2,N}^2$. The exact formula $\|\Pi_\zeta D_i\|_{2,N}^2=N^{-1}\sum_s v_{i,s}v_{i,\zeta s}$, $v_{i,s}=\langle u_i,P_su_i\rangle$, and Cauchy give $\max_\zeta b_\zeta\le C/K$; $\sum_\zeta b_\zeta=1$. The short-time all-charge bound for $U^{\pm h}$, $1\le h\le\lfloor K/2\rfloor\le L_0$, is $\sup_\zeta\|\Pi_\zeta U^h\|_{2,N}^2=O(N^{-\eta})$ by the same TRACE1513, noting the commutation of charge projection with right multiplication by $M^{-h}$.

For each $x_i$ independently select a $K$th root angle $y_i$, close to $x_i$, using the following positive scheme. Put $p=\lceil\log K\rceil$, $H=\lfloor K/(4p)\rfloor$, and
\[
 F(x)=\left|H^{-1}\sum_{j=0}^{H-1}e^{ijx}\right|^{2p}.
\]
It has trigonometric degree $<K/4$. The sum of its weights on the $K$-grid, translated relative to any $x_i$, is $K\widehat F(0)$ exactly. For a signed representative $|h|\le K/2$ the corresponding $h$th grid expectation of $e^{ihy}$ is precisely $c_h e^{ihx_i}$, $|c_h|\le1$, because no other Fourier alias can occur. Truncate these grid probabilities to distances at most $\Delta=C_2/H=O(\log K/K)$ from $x_i$ and renormalize. Uniformly $F(x)\le(\pi/(H d(x,0)))^{2p}$ away from zero, and $F(x)\ge(2/\pi)^{2p}$ for $|x|\le1/H$. Thus the discarded fraction, using the exact denominator or its integral bound, is at most $C H(\pi^2/(2C_2))^{2p}=O(K^{-5})$ by choosing fixed $C_2$ large. Truncation changes any bounded Fourier expectation by $O(K^{-5})$. The resulting genuine matrix $W=\sum e^{iy_i}D_i$ has $\|W-U\|_{\rm op}\le\Delta$ for *every* outcome.

For $1\le |h|\le K/2$, write $W^h=c_h U^h+B_h+\sum_i \xi_i D_i$ with deterministic $\|B_h\|_{\rm op}=O(K^{-5})$, independent centered complex $|\xi_i|\le2$. The $\xi_i$ are independent at a fixed $h$; **independence between dates is never used**. For vectors $z_i$ in any complex Hilbert space,
\[
 \mathbb E\|\textstyle\sum_i \xi_i z_i\|^2\le4\sum_i\|z_i\|^2,\qquad
 \mathbb E\|\textstyle\sum_i \xi_i z_i\|^4\le C(\sum_i\|z_i\|^2)^2.
\]
Expand the four-index sum: a singleton index gives zero by independence, and the three possible pairings plus the one-index term are bounded by Cauchy and $|\xi_i|\le2$. Apply this in each charge block to $z_i=\Pi_\zeta D_i$. The deterministic charge vectors have fourth sum $O(N^{-\eta})+O(K^{-20})$ since $\sum_\zeta\|\Pi_\zeta B_h\|_2^4\le\|B_h\|_2^4$. Thus $\mathbb E P_W(h)\le C(N^{-\eta}+K^{-20}+\sum_\zeta b_\zeta^2)\le C/K$. The analogous second moment in sector one gives $\mathbb E a_W(h)\le C/K$. Both are even and $K$-periodic. In addition $\operatorname{tr}_N\sum_i\xi_iD_i$ has second moment at most $4/N$, and $|u_h|\le N^{-\eta'}$ at these short dates. Markov/union gives $\sup_{1\le |h|\le K/2}|\operatorname{tr}_N W^h|\le K^{-2}$ with probability tending to one. The two sums of $a_W(h),P_W(h)$ over $1\le h<K$ have bounded expectations. With positive probability one realization has both sums bounded by fixed constants and satisfies the trace bound; choose it. As both sequences are nonnegative, even, positive definite with value one at zero, the translated Fejer and multiple-stride lemmas apply exactly as for $U$. Periodicity, the small off-grid traces, and $K$-multiple spikes give (3): the off-grid contribution is $O_w(N K^{-4})=o(N/K)$.

For the hard endpoint theorem no growing-word invariance is assumed. At each fixed $h$, $\|W^h-U^h\|_{\rm op}=o(1)$ also for negative $h$. If $A_{ts},A'_{ts}$ are the two unnormalized cell masses, Cauchy, orthogonality of matrix blocks, and $\sum A_{ts}=\sum A'_{ts}=N$ give $\sum|A_{ts}-A'_{ts}|\le 2N\|W^h-U^h\|_{\rm op}$. With both endpoint ranks at most $D$, the change in normalized $k$th moment is at most $2k D^{k-1}\|W^h-U^h\|_{\rm op}$. The complementary endpoint contribution of each model is bounded by $2N^{-1}\sum_{d_s>D}d_s^k$, which tends to zero as $D\to\infty$ uniformly eventually by the physical geometric rank tail. Thus $K_k(h)\to0$ at every fixed nonzero $h$. The exact positive Fourier lift and polynomial-calendar lemma in the hard-register theorem require nothing else beyond this and the identical $K_k(0)$. Every fixed normalized word statistic with the same uniformly bounded external matrices is also preserved by norm telescoping. For the one/two-copy Hardy theorem the *actual* chosen eigenvectors and hence the individual bare defect measures in its proof are unchanged. Its maximal inequality for finite Hilbert residues is uniform in the locations of the new physical poles, including coincidences.

**No exact revival or eigenvalue multiplicity loophole.** Either model may, in its same eigenvectors, split each selected angle by $N^{-3}\alpha_i$ with bounded positive, rationally linearly independent real algebraic $\alpha_i$ (choose scaled square roots of distinct primes), obtaining $\widetilde W$. No zero-sum nonzero integer character of its eigenphases can be a root of unity: a rational multiple of $2\pi$ cannot equal a nonzero algebraic number and the chosen $\alpha_i$ are independent. This variant has a simple, projectively multiplicatively independent spectrum. The operator perturbation is $O(N^{-3})$, all short-time charge bounds and summed short budgets survive by telescoping in normalized HS, and the bare Hardy and positive-lift hard endpoint conclusions above persist (the direct all-residue estimate (5) need not persist at arbitrarily late individual dates after splitting). For $|m|=O(N)$ the normalized trace changes by $O(N^{-2})$, so (3) persists, and no selected large return is exactly scalar. The instability here concerns **how many exceptional dates can jointly carry the whole energy**. It does not show that they do so for the literal $U_N$, or dismiss the specific dynamical/signed information absent from these inputs.
