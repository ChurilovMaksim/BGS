# The entire marked screened Ward family reduces to fixed signed combinations of the actually Schur-projected positive interior ratios

**Status.** This is the direct connection between the bounded marked Ward route and the actual complete finite Schur-projected matched W6 ratio theorem. It is not a new positive ratio hierarchy requirement: each Ward test is equivalent, in a controlled accuracy limit, to a particular fixed signed combination of complete grouped unmatched positive ratio moments. The actual matched contribution to these combinations is already the finite CUE Ward value, zero, in that accuracy limit. No limit of any individual unmatched moment is needed; no differentiation of an asymptotic matched formula is used. Control of these *signed unmatched combinations* remains open for the original fixed native map. Together with the one first projected positive unmatched upper criterion the reductions are sufficient for weak Sine₂, but neither finite signed estimate is supplied here.

Exact inputs: `native_positive_poisson_probes_generate_screened_marked_ward.md` SHA 02a40a5f1b6dd18e9e2f6ba7fc42fee8ca9cebc22437ce433ba13899359a0ae7; `native_actual_phase_transfer_and_weighted_positive_ward_bilinears.md` SHA 81c669d2fb76b4ebd31f047ed5240a3d56516b61a43107d8829189b843f73484; `native_bounded_ward_single_projected_positive_ratio_upper_criterion.md` SHA 5f90d9a9321d64bb3a5f58d56b2f2c0d6ac2ae84fd1b2ac7f24abca07a77d26f. Most importantly use the independently reviewed `dimension-global/native_full_finite_schur_projected_w6_matched_gaussian_transfer.md` exact SHA ea5ecc6f57ae833cf0da1bd36e9f27f2b93a76b1a6f55a978001489275b81bc2, which evaluates the complete Schur-length-projected matched germ at **one fixed pair** $0<a<b$ and any finite list of real shifts (with repetitions for positive integer powers). Our construction uses exactly that theorem, not an unverified extension to arbitrary mixtures of different radial pairs. The new approximation reduces all probes of each Ward combination to the same fixed pair before applying it.

## 1. Statement: a controlled accuracy hierarchy of one-pair signed combinations

Keep $U_N=e^{iN10^{-80}A_N}M_N$ on the literal zero-twist tower and one common origin. For a fixed finite positive marked screened field $f$ of the bounded Poisson hierarchy, denote its actual finite origin-averaged residual by $\mathscr W_N(f)$. For clarity a test consists of finite linear combinations of upper positive Poisson kernels $u,v,a_0,\ldots,a_d$, a nonzero nonnegative reference combination $a_0$, and smooth bounded scalar $g$ of their linear statistics with bounded first two derivatives and compact cutoff in the first positive statistic, field $f_i=g(S_{a_0},\ldots,S_{a_d})(S_vu_i-S_uv_i)$.

**Theorem.** For every accuracy $\varepsilon>0$ there is a fixed finite real linear combination
\[
        L_{f,\varepsilon,N}(J_N)=\sum_{\nu=1}^Q c_\nu\,J_{N,a,b}(\mathbf s_\nu)      \tag{1}
\]
of genuine positive determinant-ratio moments, all with **the same** pair $0<a<b$ (this pair may depend on $f,\varepsilon$), and finite lists of shifts $\mathbf s_\nu$ including repetitions. The coefficients, shifts, radii, and lists are fixed before $N\to\infty$. The empty list means the constant one. The actual physical moment is
\[
 J_{N,a,b}(\mathbf s)=E_X\prod_{s\in\mathbf s} e^{-2a}
         \left|D_N(e^{-(b-a)/N}e((s/N)-X))/D_N(e^{-(b+a)/N}e((s/N)-X))\right|^2 .     \tag{2}
\]
For every spectrum of size $N$ and the same common-origin test,
\[
        \limsup_{N\to\infty}|\mathscr W_N(f)-L_{f,\varepsilon,N}(J_N)|\le\varepsilon ,              \tag{3}
\]
with the limsup also valid uniformly over all such spectra. In the actual tower write the exact represented moment $J_N=M_N+U_N^{\rm un}$ using the **complete Schur-length-projected** matched $M_N$ and exact grouped unmatched remainder (these scalar moment names do not denote the physical matrices). Then
\[
 \limsup_N|L_{f,\varepsilon,N}(M_N)|\le\varepsilon,
 \qquad \limsup_N|\mathscr W_N(f)-L_{f,\varepsilon,N}(U_N^{\rm un})|\le2\varepsilon .                 \tag{4}
\]
Consequently all actual bounded marked Ward limits are zero **if and only if** for each fixed test $f$, along any accuracy sequence $\varepsilon_j\downarrow0$ with the above constructions one has
\[
              \lim_{j\to\infty}\limsup_N |L_{f,\varepsilon_j,N}(U_N^{\rm un})|=0.   \tag{5}
\]
The proof of (4) uses only matched convergence for every fixed positive ratio moment in the finite linear combination and exact finite Haar Ward identity. It does not differentiate the convergence of $M_N$ in a radius or source variable. Thus (5) asks only for the particular signed **linear combinations** of grouped unmatched tests, not individual matching of the whole joint ratio law. In particular approximate one-sided inequalities for each $f$ and $-f$, with the same opposite linear combination, suffice. Once (5) and the separate one-first-ratio unmatched upper pin of the preceding companion hold, the literal full weak Sine₂ law along this tower follows by the entirely bounded criterion. No claim is made that (5) is proved, or that individual matched/unmatched phase weights may be discarded.

## 2. Bounded actual marked Ward residual is a function of finitely many decaying linear statistics

At each fixed $f$, the exact loop identity and real conjugate-difference cancellation of the earlier probe theorem express the finite residual pointwise as
\[
             \mathcal W_N(f)=\Phi_N(Y_N),\qquad
             Y_N=(S_{h_{0,N}},\ldots,S_{h_{m,N}}).                   \tag{6}
\]
Here $h_{0,N}=a_0$ is the fixed nonnegative reference combination, and all other $h_{j,N}$ are a finite list of real decaying functions: the positive probes, their finite linear combinations and derivatives, real conjugate **differences** $\Re k_N(w-x)-\Re k_N(z-x)$, and fixed same-label products such as $uv'$ and $ua_j'$. They are elementary functions of the finite spectral coordinate, not unknown limiting objects. The leading wedge term for two elementary probes is $2G B_wB_z S_{a_w-a_z}$, so no lone nondecaying conjugate statistic enters the unweighted residual. Each such $h_{j,N}$ is uniformly dominated in absolute value by $C_f h_{0,N}$ and converges uniformly on compact sets to its line counterpart $h_j$ with uniform integrable inverse-square tails. The scalar $\Phi_N$ is polynomial in the observation vector times $g$ and its first derivatives, with the fixed reference-coordinate cutoff. These observations lie in the convex feasible cone $Y_0\ge0$, $|Y_j|\le C_fY_0$. On that cone the function is uniformly bounded and Lipschitz, as proved in the actual marked-transfer companion. Indeed the polynomial factors have bounded feasible values wherever the mark or first derivatives are nonzero. We may extend $\Phi_N$ to a globally bounded Lipschitz function on all of $\mathbb R^{m+1}$ with uniform constants by smoothly clipping the arguments outside a larger compact box, maintaining the vanishing reference cutoff. This agrees on all actual observation vectors. Coefficients in (6) may depend on the fixed elementary kernels, but are bounded and converge to the corresponding line-form coefficients (or retain direct same-label product functions in the list, which needs no partial-fraction coefficient limits). Thus the extension may be approximated uniformly on the clipped support by a fixed bounded continuous/Lipschitz function $\Phi$. These are deterministic bounds independent of microscopic counts.

## 3. Reduce all observations to common-height positive Poisson probes

The reference moment matching theorem applies at one radius pair; this is why we explicitly approximate every observation by probes at a common fixed height rather than mixing height families in (2). For any $h_j$ in (6), cut it off smoothly outside a sufficiently large bounded interval. Its original and truncated line kernels are close in $L^1(\mathbb R)$ by inverse-square decay. Approximate the truncated function in $L^1$ by convolution with the positive line Poisson kernel at a sufficiently small common height $\eta>0$. This is an ordinary approximate identity in $L^1$; for any finite list choose the *same* $\eta$ small enough for all. Approximate the convolution integral by a finite real linear combination of shifted line Poisson kernels of this same height; Riemann sums converge in $L^1$ since shifts depend continuously in $L^1$ and the integration is over a compact support. Periodization is a contraction from line $L^1$ into circle $L^1$ by the triangle inequality. Moreover the actual $h_{j,N}$ differs from the periodization of its line limit by $o(1)$ in circle $L^1$ (compact convergence plus uniform integrable tails for both). Thus for any prescribed accuracy the actual circle observation functions are approximated in circle $L^1$, uniformly for all sufficiently large $N$, by fixed real linear combinations of $b_{s+i\eta,N}$, all at the chosen common height. There is no assumption of uniform higher-count moments:
\[
 E_s|S_{h_{j,N}}-S_{h_{j,N}^{\rm approx}}|
        \le\int_{\mathbb T_N}|h_{j,N}-h_{j,N}^{\rm approx}|,         \tag{7}
\]
by exact unit intensity alone. Consequently the globally Lipschitz extension in §2 shows that the expectation error of replacing all coordinates in (6) by those finite common-height combinations is arbitrarily small uniformly over all spectra and large $N$.

The approximated residual is now a bounded continuous scalar function of a finite vector of *positive* observations $B_j=S_{b_{s_j+i\eta,N}}\ge0$. Add one reference probe $B_0=S_{b_{i\eta,N}}$ of the same height if it is absent. All these probe values satisfy $0\le B_j\le C B_0$ uniformly in $N$ and the spectrum (pointwise kernel comparability at fixed shifts/heights), and $E B_0=\pi$ exactly. We may multiply the approximated scalar function by a smooth cutoff equal to one for $B_0\le H$ and zero for $B_0\ge2H$: its expectation changes by at most $C\Pr(B_0>H)\le C\pi/H$, uniformly. On the feasible range of this cutoff the observation coordinates are all in a fixed compact box, and the function can be smoothly clipped to zero outside a larger compact box in the nonnegative coordinates while retaining its values there. We have therefore reduced to a fixed bounded continuous function $F(B_0,\ldots,B_q)$ with compact support in the nonnegative orthant, up to arbitrary uniform expectation error.

## 4. Positive Laplace combinations and the precise differential interpretation

For emphatic clarity, no differentiation of the matched asymptotic is needed to approximate the scalar function $F$. Put $z_j=e^{-B_j}\in(0,1]$. For any fixed $\alpha>0$ the function
\[
       \widetilde F(\mathbf z)=e^{\alpha B_0}F(B_0,\ldots,B_q),\qquad B_j=-\log z_j,
\]
extends continuously by zero to the closed cube faces $z_j=0$, since $F$ has compact support in all nonnegative coordinates. Approximate it uniformly by a polynomial in the real variables $z_0,\ldots,z_q$ (e.g. multivariate Bernstein polynomials). Multiplying by $e^{-\alpha B_0}$ shows $F$ is approximated uniformly by a finite real linear combination of
\[
                    \exp[-\alpha B_0-\sum_j n_j B_j],\qquad n_j\in\mathbb Z_{\ge0}.                \tag{8}
\]
The reference damping is fixed positive in every such term. All finite coefficients are fixed before the subsequent approximation in radii and the dimension limit. This gives an immediate finite positive Laplace-combination formulation of every bounded residual, not an unjustified interchange of derivatives and asymptotic convergence.

There is also a more explicitly **differential** interpretation if one retains the polynomial factors of the Ward formula itself rather than approximating the entire compact scalar. For a fixed Laplace mark $G=e^{-\sum_j t_j B_j}$ with a reference coefficient $t_0\ge\alpha>0$, any product $B_{j_1}\cdots B_{j_k}G$ is $(-1)^k\partial_{t_{j_1}}\cdots\partial_{t_{j_k}}G$. The expectation has these derivatives under the bounded reference damping (all $B_j\le C B_0$, and $B_0^k e^{-\alpha B_0}$ is uniformly bounded). The relevant finite difference approximations to these derivatives are uniform over all dimensions and configurations: use forward differences in nonnegative $t_j$ (including when a coefficient is zero), and the elementary Taylor integral remainder bounded by $C_{k,\alpha}\Delta$ after division by the fixed step for each derivative. Higher derivatives obey the same reference bound. The conjugate differences/derivative observations in a marked residual can first be approximated by the common-height linear observations via §3, using the cutoff as in (7), or by their explicit Cauchy--Riemann finite differences with fixed steps and limiting accuracy. Thus each differential Ward combination of the joint positive Laplace expectation can alternatively be evaluated by a finite signed difference stencil at nonnegative coefficients. **The step is held fixed before the native limit, and sent to zero only afterwards.** This construction expands the marked tests into bounded ratio moments below with no derivative of a matched convergence statement. The polynomial-in-$z$ construction (8) avoids even needing differentiability of a limiting Laplace law.

## 5. Replace the common-height Laplace factors by exact positive ratios of a common fixed pair

Fix $b=2\pi\eta$ from §3. For $0<a<b$ and a probe centered at the real coordinate $s$, use the positive mark in (2) with **physical shift $-s$** (the local coordinate is $y=N(\theta-X)$). Denote this mark $Z_{N,a,b}(-s)$. It is exactly $e^{-S_{q_{a,b,N,s}}}$ with the shifted nonnegative profile
\[
 q_{a,b,N,s}(y)=\log\frac{\cosh((b+a)/N)-\cos(2\pi(y-s)/N)}{\cosh((b-a)/N)-\cos(2\pi(y-s)/N)}
       =\frac1\pi\int_{b-a}^{b+a} b_{s+i v/(2\pi),N}(y)\,dv .        \tag{9}
\]
This is the exact radial logarithmic derivative, with the ordinary factor $e^{-2a}$ already normalized in the ratio. For $a<b/2$, the fixed-height family on $v\in[b/2,3b/2]$ has its derivative in $v$ bounded pointwise in absolute value by $C_b b_{s+i\eta,N}(y)$ uniformly in $N,y$, by its explicit positive periodized Cauchy kernel. Thus
\[
 \big|q_{a,b,N,s}(y)-(2a/\pi)b_{s+i\eta,N}(y)\big|
             \le C_b a^2 b_{s+i\eta,N}(y) .                          \tag{10}
\]
For any fixed finite vector of coefficients $t_j\ge0$ (including the positive reference coefficient in (8) or the difference stencil), choose nonnegative integers $k_j(a)$ nearest to $\pi t_j/(2a)$ (zero when $t_j=0$). Equations (9)–(10) give
\[
 \left|\sum_j k_j(a) q_{a,b,N,s_j}(y)-\sum_j t_j b_{s_j+i\eta,N}(y)\right|
           \le C_{\mathbf t,b}a\sum_j b_{s_j+i\eta,N}(y).            \tag{11}
\]
Both full spectral sums in (11) are nonnegative. Taking their exponentials, using the 1-Lipschitz bound on $e^{-t}$ for $t\ge0$, exact intensity one and mean $\pi$ of each positive probe sum, gives
\[
 \left|E e^{-\sum_j t_j B_j}-E\prod_j Z_{N,a,b}(-s_j)^{k_j(a)}\right|
                 \le C_{\mathbf t,b}' a ,                           \tag{12}
\]
uniformly in large $N$ and all spectra. The reference damping could give an additional pointwise error bound, but the stated mean bound is sufficient. Choose the **same** small $a$ for every term in the finite signed Laplace combination from §4, after its coefficients have been fixed. The resulting integer powers are finite fixed repetitions in the shift lists, exactly the input permitted in the matched theorem ea5ecc6f; they may grow when the *accuracy* increases, not with dimension at any fixed accuracy.

Combine §§2–5 as successive accuracy choices: choose common-height approximations and cutoff, then the finite Laplace polynomial or fixed differential stencil, then a sufficiently small common $a$ inside the fixed $b=2\pi\eta$. At each choice keep all later dimension limits separate. Equation (7) for observation replacement, the compact scalar/damping approximation, and (12) allow their total uniform error to be below $\varepsilon$, as in (3). All coefficients may be signed; there is no assertion of a separately positive Ward sector or cancellation of the large ungrouped orbit coefficients.

## 6. The actual projected matched contribution is already the (zero) CUE Ward reference in the accuracy limit

For the exact finite CUE eigenangle law, every globally smooth screened probe field $f$ has zero expected unweighted Ward divergence for every $N$: integration by parts on the circle against the squared Vandermonde density proves this, as in the trace-loop companion (the density is a smooth periodic polynomial and its derivative extends across collisions). The fixed approximation (3) is uniform over all deterministic spectra, hence also for the CUE random spectra. Thus the finite CUE linear combination of positive ratio moments has limsup absolute value at most $\varepsilon$. The complete Schur-length-projected matched theorem ea5ecc6f at the literal map gives, for each fixed probe list in (1), including repetitions, equality of its matched moment with the **complete finite CUE** moment plus $o(1)$. Since (1) is finite with fixed coefficients **after** the accuracy has been chosen, its matched combination consequently satisfies the first estimate in (4). Actual total = matched + grouped unmatched in that same exact projection convention; subtracting the matched combination from (3) proves the second estimate, and then (5) follows in both directions by letting accuracy $\varepsilon_j\to0$. This is why the finite reflection/Schur projections are essential: unprojected matched values generally differ from CUE and could not simply be dropped in this differential comparison. No derivative of the matched $o(1)$ term is ever taken; finite fixed differences or polynomial combinations precede the dimension limit.

The positive bounded hierarchy and the one-first projected positive ratio upper can therefore be formulated entirely using actual fixed two-interior-radius determinant-ratio tests and their prescribed finite signed combinations, with the full matched reference already handled. Proving (5) for the actual grouped unmatched remainders is the remaining coherent marked Ward step; proving the separate first positive projected unmatched upper is the density pin. These are substantive unresolved numerical/analytic limits of the physical primitive expansion, not assumed by this change of test basis. In particular (5) does not follow from matching the absolute mass of selected sparse calendars or from pointwise Haar field one-shore estimates.
