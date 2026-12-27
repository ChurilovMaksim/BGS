# Exponentially accurate growing-degree Haar and relative growing-genus transfer at the native Heisenberg clock

**Registry:** BGS-TRACE-1751. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Scope.** The actual compatible (same-return) deckwise law of the native centered Fourier score, in the specified ordinary Weyl cover gauge and on the `41`-power tower. The coupling is triangular, real and weak, \(\beta_N=Nt_N\); the result does not cover the infinite fixed physical \(t=10^{-80}\) asymptotic, nor does it transfer a conditional average to a prescribed pin. The new mechanism is *blocking actual weighted transfer powers at a finite kinetic time*, not iterating additive approximations of the conditional return laws, which need not form a semigroup. As a result the comparison error is exponentially small in kinetic time, sufficient for strong growing-degree moments and genuinely relative growing unitary Weingarten genus at the Heisenberg clock. Ribbon genus here is precisely Weingarten graph half-excess length; no identification with arbitrary orbit-topological genera is asserted. No predecessor's unpublished proof or priority claim about Haar calculus is used.

## 1. Statements

Keep the definitions of `growing-degree-critical-effective-law.md` and `growing-degree-sharp-haar-gap.md`. In particular \(p=41,N=p^n,T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right),R=T^t\), \(\rho_r(U)=\mathrm{Ad}(U^{\otimes r})\), \(\mathcal K_r=\mathrm{End}((\mathbb C^N)^{\otimes r})\) in normalized Hilbert--Schmidt norm, \(P_{N,r}=\int\rho_r(U)dU\) the orthogonal Haar projection and \(D=\rho_r(M_N)\). For each \(h\in(\mathbb Z/N)^2\) the actual matrix law is uniform over the finite compatible set \((R^m-I)x=h/N\pmod1\) and is realized by \(V_{m,h}(x)=B_m(x)W_{Jh}\), where \(B(x)=e^{i\beta A(x)}M_N\), \(B_m(x)=B(x)\cdots B(R^{m-1}x)\), with the exact native score. Thus \(\mathcal M_{h,m}^{(r)}=\mathbb E_{x\mid h}\rho_r(V_{m,h}(x))\).

**Theorem A (degree-uniform exponential mixing).** Let integers \(r=r_N\ge1\), real \(\beta=\beta_N\ne0\), and write \(X=N\beta^2\). Suppose
\[
        X\longrightarrow\infty,\qquad Xr^4=o(N^{1/4}).                      \tag{1}
\]
There exist absolute \(c,C>0\), independent of N, r, h and m, such that for every sufficiently large tower level along any sequence (1), **for all integers** \(m\ge1\) and every h,
\[
 \boxed{\quad\|\mathcal M_{h,m}^{(r)}-P_{N,r}\|_{2\to2}
                         \le C e^{-c\beta^2(m-1)}.\quad}                   \tag{2}
\]
For every fixed \(a>0\) this is at most \(C_a e^{-c_a X}\) for \(m\ge aN\), hence in every fixed Heisenberg band. In particular
\[
 \|\mathcal M_{h,m}^{(r)}-P_{N,r}\|_1\le N^{2r}C_a e^{-c_aX},              \tag{3}
\]
where the norm is the ordinary (not normalized) trace norm of the degree-r superoperator of dimension \(N^{2r}\). If \(r\log N=o(X)\), then (3) tends to zero faster than any fixed power \(N^{-K}\). This is an actual strong trace-norm result, not a rescaling of a weak \(o(1)\) approximation. The conclusion is also uniform for all lower degrees \(1\le s\le r\) along the same parameters.

**Theorem B (relative growing-genus law at Heisenberg time).** Under (1), for large N we have \(1\le r\le N\). For any integer \(G=G_N\ge0\), permutation \(\pi\in S_r\), and matched distinct-index balanced monomial \(F_\pi\) whose unique Haar entry integral is \(\mathrm{Wg}_N(\pi)\), put \(p_g(\pi)=|\mathcal P(\pi,|\pi|+2g)|\), \(p_0(\pi)=|\mathrm{Moeb}(\pi)|\), and \(x_N=C_{\rm W}r^3/N^2\), with \(C_{\rm W}=6\sqrt8\,10^6\) admissible by Nissim Lemma 3.18. We use \(|\pi|=r-\#\mathrm{cycles}(\pi)\). Then \(x_N<1\) eventually and, uniformly across all these monomials, every deck h and \(m\ge aN\),
\[
 \boxed{\left|\frac{(-1)^{|\pi|}N^{r+|\pi|}}{p_0(\pi)}
                 \mathbb E_{x\mid h}F_\pi(V_{m,h}(x))
     -\sum_{g=0}^G\frac{p_g(\pi)}{p_0(\pi)N^{2g}}\right|
 \le\frac{x_N^{G+1}}{1-x_N}+C_a e^{-c_a X}N^{2r-1}.}                     \tag{4}
\]
This is the actual relative all-genus expansion with a uniform geometric tail and an exponentially small non-Haar contribution. In particular, if
\[
                        (r+G)\log N=o(X),                               \tag{5}
\]
then the latter error is \(o(N^{-2G})\), and even \(o(N^{-2G-K})\) for each fixed K. The Haar truncation error is stated **separately**, at the true growing-order scale \(x_N^{G+1}\); it is not claimed to be \(o(N^{-2G})\) for arbitrary growing r,G. For instance \(r=\lfloor N^\gamma\rfloor,G=\lfloor N^\gamma\rfloor,X=N^u\) for \(0<\gamma<u\), \(u+4\gamma<1/4\) meet (1),(5), so any \(\gamma<1/20\) allows genuinely power-growing degree and genus at Heisenberg time. One concrete choice is \(\gamma=1/25,u=2/25\), \(\beta=N^{-23/50}\). Since the tail is \(O(x_N^{G+1})\), it is also \(o(x_N^G)\); this controls the expansion at its natural uniform growing-degree bound scale without assuming a lower bound on each individual higher-genus coefficient. If one specifically needs the total remainder \(o(N^{-2G})\), a sufficient *additional* condition is \(x_N^{G+1}N^{2G}\to0\).

Contractions with arbitrary (possibly signed, complex or noncommuting) insertion matrices have the precise absolute-diagram relative bound in §5. No relative error is asserted for a signed sum that may cancel.

## 2. Uniform finite kinetic-time estimate on the unaveraged cover

Use the weighted Fourier Hilbert space \(\mathcal H_w=\ell^2_w(\mathbb Z^2;\mathcal K_r)\) on the **full** integral cover. The amplitude weight is \(w(k)=\exp((|k_1-k_2/\sqrt2|-|k_1+k_2/\sqrt2|)/16)\). The ordinary Weyl covariance gives the bare shift \(\mathcal L_0f(x)=D f(Rx)\), with contraction ratio \(w(Tk)/w(k)\le e^{-|k|_\infty/20}\). The actual transfer is \(\mathcal T=e^{i\beta K}\mathcal L_0\) where the fixed finite Fourier polynomial \(K(x)=\sum_v g_v e(v\cdot x)C_v\) has \(C_v=[\sum_{j=1}^r W_v^{[j]},\cdot]\). The weights and finite support are fixed independent of N,r. Each \(\|C_v\|\le2r\), hence \(\|K\|_w\le C_0r\), so \(\|e^{i\beta K}-I\|_w\le C\zeta\) when \(\zeta=r|\beta|\le b_0\) for a fixed sufficiently small \(b_0\). The ordinary real-base operator is unitary for each real \(\beta\). None of these claims assert that \(\mathcal T\) or K is unitary/selfadjoint on the weighted space.

Let P be the base Fourier zero projection onto the **entire** internal fibre, Q its complement. Let \(\Pi_*\) be the subprojection on constant Haar-invariant vectors. It reduces \(\mathcal T\) and \(\mathcal T\Pi_*=\Pi_*\mathcal T=\Pi_*\): the right invariance is pointwise, and every ordinary inner product with an invariant constant is unchanged under the ordinary unitary transfer (the weighted functional of this constant is the same). Initially prove on Fourier polynomials, then extend the identity by boundedness to the weighted completion. The deck translation \(\mathcal D_hf(x)=\rho_r(W_{Jh})f(x-h/N)\) is unitary on the weighted space and also fixes \(\Pi_*\) on both sides. No commutation of \(\mathcal D_h\) with \(\mathcal T\) is needed.

Write \(A_0=P\mathcal TP,B_0=P\mathcal TQ,C_0'=Q\mathcal TP,F=Q\mathcal TQ\). For \(\zeta\le b_0\), \(\|B_0\|+\|C'_0\|\le C\zeta\) and \(\|F\|\le q<1\) uniformly because \(\|Q\mathcal L_0Q\|\le20/21\). Set \(x_j=P\mathcal T^jP\), understood on P so \(x_0=I\). Ordinary real-base unitarity for constant initial data gives \(\|x_j\|\le1\) for every nonnegative integer j in the weighted norm as well. This does not assume ordinary L2 membership for arbitrary weighted initial data.

The native second-order lag computation, retained at growing degree in `growing-degree-critical-effective-law.md` §2, gives
\[
 \|x_j-(e^{-\beta^2G}D)^j\|\le C(\zeta^2+j\zeta^3),\quad
 G=\sum_v c_v C_v^*C_v\ge0,\qquad \|G\|\le Cr^2.                       \tag{6}
\]
For clarity about the uniform time range, its derivation expands \(A_0=D-\beta^2PK^2PD/2+O(\zeta^3)\), \(B_0=i\beta PK\mathcal L_0Q+O(\zeta^2)\), \(C_0'=i\beta QKPD+O(\zeta^2)\), and uses the exact renewal relation \(x_{j+1}=A_0x_j+\sum_{l=0}^{j-1}B_0F^l C_0'x_{j-1-l}\). Replacing its lag blocks by bare blocks costs at most \(C\zeta^3(l+1)q^{\max(l-1,0)}\) per lag, summably. The only surviving second-order lag is l=0 because the native integer support has no any-later orbit overlap; the exact metaplectic order of this lag yields coefficient \(c_v=|g_v|^2/2+\sum_{u:Tu=v}\Re(\bar g_v g_u)>0\). The leading replacement \(Dx_{j-1}\mapsto x_j\) costs \(O(\zeta^4)\) since renewal itself gives \(\|x_j-Dx_{j-1}\|=O(\zeta^2)\). Positivity of G makes the exponential step a contraction; Taylor replacement costs \(O(\zeta^4)\). A first-step \(O(\zeta^2)\) error and subsequent per-step \(O(\zeta^3)\) errors telescope against contractions. All constants are independent of internal dimension and j, and no smallness of total kinetic time is assumed in (6). The only real-beta smallness used there is \(\zeta\le b_0\).

Let \(L=\lceil N^{3/4}\rceil\). As in that proof §3, the actual arithmetic translated orbit blocks satisfy
\[
 \sup_t\Big\|L^{-1}\sum_{j=t}^{t+L-1}D^jGD^{-j}-\bar G\Big\|
                       \le Cr^2N^{-1/8},\qquad
 \bar G=P_n^{-1}\sum_{j=0}^{P_n-1}D^jGD^{-j},\quad P_n=5N/41.            \tag{7}
\]
Here every opposite-side Weyl pair is a pure-conjugation character comparison, either directly or after slot permutation, and each same-side pair is the restricted additive-energy mixed Weyl comparison on its two slots. There are \(O(r^2)\) such pairs, spectators are identities, so the bound is operator norm on the whole fibre, no commutation of different paired charts is used. A product of L positive exponential factors differs from the exponential of its sum by \(O((\beta^2r^2L)^2)\) when \(\beta^2r^2L\le1\), followed by Duhamel against contractions and (7). Telescoping complete L-blocks and bounding the last short block gives the following **P-block** estimate for every j≥1 under those same prerequisites:
\[
 \big\|x_j-e^{-j\beta^2\bar G}D^j\big\|
 \le C\left[r^2\beta^2+jr^3|\beta|^3+jr^4\beta^4L
                   +j\beta^2r^2N^{-1/8}+\beta^2r^2 L\right].             \tag{8}
\]
This proof and its estimate apply also to j smaller than a Heisenberg clock, including j<L (then the last-short-block estimate alone suffices). No base-diagonal or scalar-character averaging is used to infer (8), and it has no hidden \(e^{Cj\beta^2}\) factor. Only the previously proved native frequency overlap and uniform arithmetic bound (7), not an arbitrary abstract random-unitary replacement, enter here.

## 3. Uniform full weighted power contraction and exponential rate

First establish all four P,Q block bounds for the actual powers, without any spectral-radius or eigenbasis assertion. For every j≥0,
\[
 \|Q\mathcal T^jP\|\le C\zeta,
 \qquad \|P\mathcal T^jQ\|\le C\zeta,
 \qquad \|Q\mathcal T^jQ\|\le q^j+C\zeta^2 .                             \tag{9}
\]
The first follows from the Q recurrence \(Q\mathcal T^jP=\sum_{l=0}^{j-1}F^l C'_0 x_{j-1-l}\). For initial Q data expand paths at the **first** P-visit: the identity of bounded operator blocks is \(P\mathcal T^jQ=\sum_{l=0}^{j-1}x_{j-1-l}B_0F^l\); this follows by partitioning the expansion with P+Q inserted between factors, or telescoping \(\mathcal T^jQ-F^jQ\). Since \(\|x_j\|\le1\), this proves the second. The corresponding Q-ending formula is
\[
 Q\mathcal T^jQ=F^j+\sum_{l=0}^{j-1}(Q\mathcal T^{j-1-l}P)B_0F^l,
\]
whose sum is bounded by the first estimate times \(C\zeta\sum_lq^l\). This proves the third. The j=0 formulas have empty sums. Because P,Q are orthogonal weighted projections, \(\|x_j\|\le1\) together with (9) yields a dimension-independent \(\sup_{j\ge0}\|\mathcal T^j\|\le M\), for instance by the scalar two-by-two matrix of block norms. The uniform bound M requires only \(\zeta\le b_0\), not a total time cutoff.

The sharply positive homogenized Haar-complement gap has already been proved in `growing-degree-sharp-haar-gap.md` Theorem A: \(\lambda_{N,r}\ge\lambda_*-Cr^2N^{-1/6}\), with \(\lambda_*>.068170\). (The stronger multiscale improvement is not needed here.) Haar is annihilated by \(\bar G\) and reduced by D. Now (1) implies \(r=o(N^{1/16})\), \(\beta^2=X/N\to0\), \(\zeta^2=Xr^2/N\to0\), \(\beta^2r^2L=O(Xr^2N^{-1/4})\to0\), and \(r^2N^{-1/6}\to0\), so both (8) and the eventual gap \(\lambda_{N,r}\ge\lambda_*/2\) hold.

Choose a fixed \(C_*>0\) large enough that \(e^{-C_*\lambda_*/2}<1/4\), and let \(j_0=\lceil C_*/\beta^2\rceil\) be an **integer finite kinetic-time** block. Then \(j_0\to\infty\), \(C_*\le j_0\beta^2\le C_*+1\) eventually. At this time (8) is bounded by an absolute multiple (depending on the fixed C_*) of
\[
 r^2\beta^2+r^3|\beta|+r^4\beta^2L+r^2N^{-1/8}+\beta^2r^2L.              \tag{10}
\]
Every term tends to zero under (1): \(r^4\beta^2L=O(Xr^4 N^{-1/4})=o(1)\); \(r^2N^{-1/8}\to0\); \(r^6\beta^2=(Xr^4)r^2/N=o(N^{-5/8})\), using \(r^2=o(N^{1/8})\); the other two were checked above. Thus \(\|P(\mathcal T^{j_0}-\Pi_*)P\|\le e^{-C_*\lambda_*/2}+o(1)<1/3\) for large N. The mixed blocks in (9) are o(1) and the Q-Q block is \(q^{j_0}+o(1)=o(1)\). Using the diagonal base-block operator norm (the maximum of the two norms) and the sum of mixed norms, the **full** complementary operator satisfies
\[
                         \|\mathcal T^{j_0}(I-\Pi_*)\|\le1/2             \tag{11}
\]
for large N, with fixed threshold. No normality is assumed in this argument.

Write j=kj_0+l, \(0\le l<j_0\). Because the invariant projection reduces \(\mathcal T\), the actual complementary powers multiply: \((\mathcal T^s(I-\Pi_*))(\mathcal T^t(I-\Pi_*))=\mathcal T^{s+t}(I-\Pi_*)\). Hence (9),(11) give
\[
 \|\mathcal T^j(I-\Pi_*)\|\le M 2^{-k}
              \le 2M\exp[-c\beta^2j],\qquad
 c=(\log2)/(C_*+1)>0.                                                     \tag{12}
\]
In the final step \(k=\lfloor j/j_0\rfloor\ge j/j_0-1\) and \(j_0\le(C_*+1)/\beta^2\). This holds for every j≥0, including the end-block, with constants independent of r. At no point are separately conditioned return channels multiplied. In particular it replaces the all-time additive homogenization bound by a true exponential decay of actual powers and does not inherit the growing dimension factors of a generic nuclear nonnormal resolvent.

## 4. Return to the genuine all-deck matrix laws without a dimension factor

For each integer k let \(\iota_k:\mathcal K_r\to\mathcal H_w\) be its normalized Fourier embedding \(\iota_k u=w(k)^{-1}e(k\cdot x)u\). The trace-class argument of F6 and TRACE-1613 on the full cover is exact in every finite degree:
\[
 \mathcal M_{h,m}^{(r)}=\sum_{k\in\mathbb Z^2}\iota_k^*\mathcal T^m\mathcal D_h\iota_k.
                                                                            \tag{13}
\]
Indeed the k-diagonal on the ordinary Fourier basis equals \(\widehat{\rho_r(B_m)}((I-T^m)k)\rho_r(W_{Jh})e(-k\cdot h/N)\); weighted diagonal factors cancel. The torus affine-fibre Fourier orthogonality leaves just these labels and phases (replace k by −k), giving the exact degree-\(|\det(R^m-I)|\) uniform average, with no modular determinant invertibility condition. The multiplier is real analytic for each finite N,m,r and the weighted transfer is trace class: the summable bare shrink factors times the finite fibre dimension give \(\|\mathcal L_0\|_1\le N^{2r}\sum_ke^{-|k|_\infty/20}\), and \(\|e^{i\beta K}\|_w\le e^{C\zeta}\). Hence no unjustified Fourier trace is taken.

Subtract the contribution of \(\Pi_*\) to (13), which is precisely \(P_{N,r}\) since its only base index is zero and \(\Pi_*\mathcal D_h=\Pi_*\). By reduction,
\[
 \mathcal T^m\mathcal D_h-\Pi_*=
       \mathcal T^{m-1}(I-\Pi_*)\mathcal T\mathcal D_h,\qquad m\ge1.      \tag{14}
\]
The one-step end factor has the **uniform column bound**
\[
 \|\mathcal T\mathcal D_h\iota_k\|\le e^{C\zeta}\,\frac{w(Tk)}{w(k)}
                                \le e^{C\zeta}e^{-|k|_\infty/20}.         \tag{15}
\]
Here \(\mathcal D_h\) maps that column to itself by a unitary matrix and scalar phase; it is not moved past the transfer. Apply (12) to (14) and (15), and use \(\|\iota_k^*\|=1\). Summing operator norms of diagonal blocks, whose scalar majorant is the finite constant \(\sum_ke^{-|k|_\infty/20}\), proves (2). The bound is uniform in all decks, has no \(N^{2r}\) factor in operator norm, and uses the first-step weighted contraction even for k=0. Multiplying by the finite fibre dimension gives (3). For \(m\ge aN\) the bound (2) is at most \(C_a e^{-c_a X}\) since \(\beta\to0\). Under \(r\log N=o(X)\) its dimension cost is negligible and since r≥1, \(\log N=o(X)\) as well, proving the claimed faster-than-polynomial strong norm. All estimates were uniform in degree under their upper purely monotone degree bounds; they apply simultaneously to lower degrees with the same constants and large-N threshold.

## 5. Exact entry and contracted relative growing-genus comparison

Use the standard Haar permutation Gram of the independent permutation operators \(S_\sigma\) on \((\mathbb C^N)^{\otimes r}\) at r≤N, with normalized HS scalar product. It is \(\mathsf G_{\sigma\tau}=N^{-|\sigma^{-1}\tau|}\), and \((\mathsf G^{-1})_{\sigma\tau}=N^r\mathrm{Wg}_N(\sigma^{-1}\tau)\). The Haar projection is \(P_{N,r}Y=\sum_{\sigma,\tau}S_\sigma(\mathsf G^{-1})_{\sigma\tau}\langle S_\tau,Y\rangle\). Equivalent entry formula for Haar is
\[
 \mathbb E_{\mathrm H}\prod_{a=1}^rU_{i_a k_a}\overline{U_{i'_a k'_a}}
   =\sum_{\sigma,\tau}\mathbf1_{\sigma(i)=i'}\mathbf1_{\tau(k)=k'}
                   \mathrm{Wg}_N(\sigma^{-1}\tau).                       \tag{16}
\]
Use a consistent permutation action on tuples in both indicators; since each tuple has distinct entries the specified pair is unique for any separately prescribed permutations. With \(r\le N\), every \(\pi\in S_r\) can be realized by such a pair, e.g. choose \(\sigma=1,\tau=\pi\) in that convention. In the normalized HS representation, matrix units multiplied by \(N^{r/2}\) are unit vectors. Taking the matrix coefficient of \(\rho_r(U)\) between these normalized basis vectors indexed by \((k,k')\) and \((i,i')\) gives precisely the product in (16), with **no** N factor: the two unit-basis scalings cancel the normalization \(N^{-r}\). Therefore its actual average has error at most \(\epsilon=C_a e^{-c_aX}\) versus (16). This holds for the uncentralized native gauge itself, not only a distribution conjugated by an independent Haar unitary.

The exact uniform unitary Weingarten path identity and coefficient bound, as registered for BGS-TRACE-1730 (`nissim_2026_growing_weingarten_sources_20261227.md`), are
\[
 (-1)^{|\pi|}N^{r+|\pi|}\mathrm{Wg}_N(\pi)=\sum_{g=0}^\infty p_g(\pi)N^{-2g},
 \quad p_0(\pi)=\prod_{C\,\mathrm{cycle\ of}\,\pi}\mathrm{Cat}(|C|-1)\ge1,
 \quad 0\le p_g(\pi)\le p_0(\pi)(C_{\rm W}r^3)^g.                        \tag{17}
\]
Here the paths go from level r to empty with r dashed deletions and \(|\pi|+2g\) solid arrows in the source's Weingarten graph. This is the precise genus counting convention, not a claim that the actual return dynamics has a canonical ribbon model with the same geometry. Equations (1.4),(2.1), Lemmas 2.3 and 3.18 in [Ron Nissim, Sharp estimates for large N Weingarten functions, arXiv:2502.15892v2](https://arxiv.org/pdf/2502.15892v2) give (17) for r≤N (path count bound all r), with \(C_{\rm W}=6\sqrt8\,10^6\). The source is pinned to 6 January 2026 version 2; use the positive normalizing exponent in the exact identity, not typographic inconsistent exponents noted in the existing source audit. The same source Theorem 2.4 gives (16). Classical historical attributions are Collins–Śniady, [arXiv:math-ph/0402073](https://arxiv.org/abs/math-ph/0402073), and Collins–Matsumoto, [arXiv:1701.04493](https://arxiv.org/abs/1701.04493). We do not re-prove or claim an improvement of Nissim's Haar estimate.

Summing the positive geometric majorant in (17) shows that the normalized omitted tail after genus G is at most \(x_N^{G+1}/(1-x_N)\). The relative native entry error is at most \(\epsilon N^{r+|\pi|}/p_0(\pi)\le\epsilon N^{2r-1}\) since \(0\le|\pi|\le r-1\). This proves (4), and (5) makes \(\epsilon N^{2r-1+2G+K}\to0\) for every fixed K, as claimed. In particular the actual leading entry coefficient is captured uniformly relatively, including when its value is as small as order \(N^{-2r+1}\). The stronger any-G statement retains the exact sum through arbitrary growing G and the explicit geometric remainder. It does not assert relative accuracy to each individual coefficient of the expansion when its size is smaller than the omitted, potentially growing-order terms. For r=1, \(p_g=0\) for g≥1 by the path definition, also consistent with the estimate.

For any fibre insertion \(C_{\rm ins}\), set \(F(U)=\operatorname{Tr}_{\mathcal K_r}(C_{\rm ins}\rho_r(U))\), where the trace is ordinary. Define \(a_{\sigma,\tau}=\langle S_\tau,C_{\rm ins}S_\sigma\rangle\) and \(A_{\mathrm{abs}}=\sum_{\sigma,\tau}|a_{\sigma,\tau}|N^{-|\sigma^{-1}\tau|}p_0(\sigma^{-1}\tau)\). The contraction of the Haar Gram formula gives the explicit estimate
\[
 \left|\mathbb E_{x\mid h}F(V_{m,h})-
  \sum_{\sigma,\tau}a_{\sigma,\tau}(-1)^{|\sigma^{-1}\tau|}
          N^{-|\sigma^{-1}\tau|}\sum_{g=0}^G p_g(\sigma^{-1}\tau)N^{-2g}\right|
 \le \epsilon\|C_{\rm ins}\|_1+\frac{x_N^{G+1}}{1-x_N}A_{\mathrm{abs}}.    \tag{18}
\]
Thus the ribbon/path truncation error is relative to the **absolute** sum of leading diagram weights, with an independent explicit actual-return error for arbitrary insertions. If the insertion is norm one rather than trace norm one, \(\|C_{\rm ins}\|_1\le N^{2r}\); condition (5) then makes its absolute native error \(o(N^{-2G-K})\). This controls unnormalized observations: for example \(C_{\rm ins}=I\) gives \(\mathbb E|\operatorname{Tr}V_{m,h}|^{2r}=r!+O(N^{2r}\epsilon)\) at r≤N, because Haar invariant dimension equals r! by the independent permutation basis and the trace identity \(\operatorname{Tr}_{\mathcal K_r}\rho_r(U)=|\operatorname{Tr}U|^{2r}\). No factorial bound or cancellation-dependent relative assertion was needed in (18).

## 6. Dependency, validation, and boundary

Native identities and estimates: F6 full-cover Fourier partial trace; TRACE-522/525/529/1613 for the weighted cover and deck conventions; TRACE-1609 exact score and lag overlap (derived directly in `critical-window-effective-channel.md`); F8 audited incomplete primitive character and restricted additive-energy estimates; degree-tracked whole-fibre noncommuting homogenization in `growing-degree-critical-effective-law.md` §§2–3; the separately proved sharp Haar gap in `growing-degree-sharp-haar-gap.md` Theorem A (its original weaker O(r²N^-1/6) version suffices). The new core in this note is (9)–(15), converting the finite kinetic-time **P-block** comparison into genuine full-cover dimension-independent exponential contraction by controlling its Q endpoints. All constants are explicit in their dependence on r,m,N; an absolute kinetic block threshold is enough. TRACE-1730 registers the external Haar formulas, and the same exact path conventions are used here.

Finite checks should separately test first-P-visit formula identities with arbitrary nonnormal P,Q blocks, the tiling/end-block rate for integer j_0 and m, actual weighted Fourier diagonal versus fibre averaging including a nontrivial deck, and the independent normalized HS entry moment plus rational Haar Gram/path coefficients for small r. Narrow Lean kernels may certify integer arithmetic and geometric norm power consequences, without implying the noncommuting analytic memory/channels or arithmetic orbit estimates themselves are fully formally verified. This result is independent from the prior long-clock polynomial-resolvent stronger-genus theorem and removes that long-clock restriction in the explicit window (1),(5). It is not a proof of BGS, of the original pinned deterministic spectral law, or of fixed-physical-strength asymptotics. All new analytic and formal gates require independent review on the final unchanged source before integration.
