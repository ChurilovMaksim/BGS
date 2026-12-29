# Actual coarse affine strips can preserve noninvariant states through growing short windows

**Registry:** BGS-TRACE-1957. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an exact native obstruction to extrapolating a single-residue affine monitor gap to growing allowed phase sets, including short logarithmic windows rather than only the two transitions of the earlier coarse-strip counterexample (TRACE1919). It does not assert preservation through all logarithmic constants or macroscopic times; it is not an estimate of a signed trace. The argument uses the finite Weyl generator itself, with no approximated propagator, no semiclassical regularity hypothesis on the selected state, and no synthetic unitary.

Use the unchanged literal odd-dimensional native $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, fixed finite Weyl support of $ A_N$, and $ Q=\operatorname{Ad} U_N$. For any fixed r≥1 work on $\mathcal K^{\otimes r}$, the r-copy centered operator Hilbert space, and $ V=Q^{\otimes r}$. Let $ P_{K_N}$ be the exact coordinate-offset projector imposing
\[
        \left|-\sum_{i=1}^r\lambda_i c_i\right|_N\le K_N,
\]
where fixed integer weights $\lambda_i$ have bounded absolute sum, and $|\cdot|_N$ is centered modular absolute value. This covers the actual two-shore relative difference, all separated weighted relations, and the all-order total-hop relation. Let $K_N\to\infty$, $ K_N<N/2$. For any fixed B>0 there exist positive constants $ c_B,C_B$, depending on the fixed map, B, r and weight cap but not N, and
\[
             t_N=\lfloor c_B\log K_N\rfloor,
\]
such that
\[
     \boxed{\|P_{K_N} V P_{K_N}\cdots V P_{K_N}\|
                        \ge 1-C_BK_N^{-B}}                        \tag{1}
\]
with $t_N$ transitions. For the collective total-hop relation the same bound holds on the actual Haar-permutation-invariant orthogonal complement. Thus the obstruction is not explained by an exact fixed permutation component.

In particular if $K_N=\lfloor N^\eta\rfloor$ with $0<\eta<1$, for any desired fixed A>0 this yields $1-O(N^{-A})$ through a suitable positive constant times $\log N$ transitions; the constant may depend on $\eta,A$. If $ K_N$is polylogarithmic, it yields growing $\log\log N$ windows with arbitrarily high fixed inverse-logarithmic accuracy. The latter does not supersede the earlier two-step inverse-N-power obstruction on $O(\log N)$ width (only a growing-time inverse-width-power bound is made here).

## 1. Uniform finite Weyl Sobolev energy estimate

Use centered residue frequency labels $k\in(\mathbb Z/N)^{2r}$ and the exact orthonormal tensor Weyl basis, in any common normalized Hilbert--Schmidt convention. Its coefficient norm is Euclidean. Write $|k|_{1,N}$ for the sum of each coordinate's shortest modular absolute value and for s>0 put
\[
       \|f\|_{s,N}^2=\sum_k(1+|k|_{1,N})^{2s}|f_k|^2.
\]
Let $W_s$ be that coefficient-space positive diagonal weight $(1+|k|_{1,N})^s$. The exact generator $\mathcal L_N=iN[\sum_{i=1}^r A_N^{(i)},\cdot]$ is skew-adjoint for the unweighted coefficient norm. Its entries connect only finitely many fixed integer shifts $k\mapsto k+\ell$ modulo N from the actual kick support (fixed r); their absolute values are at most $C |k|_{1,N}$. Indeed the exact Weyl commutator multiplier has absolute value $2|\sin(\pi\Omega(\ell,k)/N)|$, also in the modular-half convention since the additional parity phase has modulus one. Multiplied by N this is at most $2\pi|\Omega(\ell,k)|\le C_\ell |k|_{1,N}$ with the centered integer representative k. Fixed coefficient factors are harmless. This bound does not require the frequencies to avoid modular wrap.

For any such shift, the modular absolute-value metric gives $||k+\ell|_{1,N}-|k|_{1,N}|\le|\ell|_1$. With $ a=1+|k|_{1,N}$, $ b=1+|k+\ell|_{1,N}$, their ratio and inverse are bounded by $1+|\ell|_1$. The mean value theorem applied to $ x^{2s}$ therefore gives, uniformly including wrap,
\[
      \frac{|a^{2s}-b^{2s}|}{a^s b^s}\le \frac{C_{s,\ell}}{a}.
\]
Thus every entry of $W_s^{-1}[W_s^2,\mathcal L_N]W_s^{-1}$ is bounded by a fixed constant; every row and column has at most a fixed finite number of allowed shift contributions. Schur's row and column bound gives its norm $\le C_s$ independently of N. On the exact finite evolution $f(t)=e^{t\mathcal L_N}f(0)$ the skew-adjointness yields
\[
    \frac{d}{dt}\|f(t)\|_{s,N}^2
        =\langle f(t),[W_s^2,\mathcal L_N] f(t)\rangle
        \le C_s\|f(t)\|_{s,N}^2 .
\]
The same absolute derivative bound applies for negative t. Hence the literal kick conjugation multiplies this norm by at most $e^{C_s|\tau|/2}$. The exact bare cat conjugation is a phase times the frequency permutation $ k\mapsto (S\oplus\cdots\oplus S) k$(or the consistent inverse convention). Since $|Sk|_{1,N}\le\|S\|_1 |k|_{1,N}$, it multiplies $\|\cdot\|_{s,N}$ by at most $\max(1,\|S\|_1)^s$. Combining these gives a fixed $ A_s>1$ such that
\[
                 \|V^j f\|_{s,N}\le A_s^j \|f\|_{s,N}\quad(j\ge0).   \tag{2}
\]
All truncations and weights are on the finite centered residue grid, not a continuum approximation. In particular skew-adjointness and the weight estimate, rather than a Cauchy bound losing a fixed analytic radius per step, give the growing-time statement.

## 2. Concrete traceless and permutation-free seed, and exact sequential survival

Take $X=Z^{\otimes r}$ where $Z=W_{(0,1)}$ is the actual primitive one-copy diagonal position phase, normalized to unit Hilbert--Schmidt vector if using ordinary rather than normalized convention. Each factor is traceless and has exactly zero coordinate offset. Thus $X\in\mathcal K^{\otimes r}$, $ P_{K_N}X=X$, $\|X\|=1$, and $\|X\|_{s,N}$ is bounded by a fixed constant independent of N.

For collective total hop, the Haar-permutation-invariant span on the physical r-adjoint space is spanned by the factor permutation matrices $R_\pi$, projected to $\mathcal K^{\otimes r}$ as in the actual all-r theorem. For N>r, the inner product of X against every such original permutation is zero: the tensor trace of $R_\pi^* Z^{\otimes r}$ factors over its cycles into $\operatorname{Tr} Z^{\ell}$, and every cycle length $1\le\ell\le r$ gives zero by the primitive Nth-root character law. The centered projection on all r tapes fixes X and is self-adjoint; hence X is also orthogonal to the projected invariant span. Both V and $P_{K_N}$ reduce that invariant span and its complement in this case, since every permutation invariant is fixed by collective $Z$ and by V. This is the required genuinely noninvariant witness.

Each tensor Weyl label k has affine offset character given by a fixed bounded integer linear form in its coordinates. If $|k|_{1,N}\le K_N/\Lambda$, with $\Lambda=\max(1,\max_i|\lambda_i|)$, its character lies in the coarse strip. Hence by (2)
\[
          \|(I-P_{K_N})V^jX\|\le C_s K_N^{-s} A_s^j .              \tag{3}
\]
Fix B>0 and s>B+2. Choose $c_B>0$ so small that $c_B\log A_s\le(s-B-1)/2$. For $ j\le t_N=\lfloor c_B\log K_N\rfloor$, the right side is at most $ C_sK_N^{-B-1}$(indeed with a stronger exponent). Define the true sequentially projected state by $ x_0=X$, $ x_j=P_{K_N}Vx_{j-1}$. Contractivity and the exact decomposition at each step give
\[
 \|x_j-V^jX\|\le\|x_{j-1}-V^{j-1}X\|+\|(I-P_{K_N})V^jX\|.
\]
Therefore by induction $\|x_{t_N}-V^{t_N}X\|\le C_s t_N K_N^{-B-1}\le C_B K_N^{-B}$. As $ V^{t_N}X$ is unit, this proves (1), including its restriction to the reducing complement in the total-hop case. Positive integer Weyl labels and mod N aliases have been kept exactly throughout.

**Remaining scope.** The same argument applies to independently varying bounded weight vectors when all centers are zero, because every small Weyl label survives every such strip; if the invariant-complement assertion is made, the collective total-hop weights are fixed all equal. The argument only produces sufficiently short growing windows and does not establish a no-gap theorem for a fixed sufficiently large logarithmic block or any longer time, nor does it quantify the signed trace of the coarse-selected paths. It is an obstruction to deriving an arbitrary-width uniform loss merely by extending the older hard exact affine triple theorem; fundamental signed pin cancellation remains open.
