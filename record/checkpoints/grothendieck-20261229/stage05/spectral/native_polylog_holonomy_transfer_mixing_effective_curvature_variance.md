# Actual one-adjoint Hölder mixing in logarithmic-squared time and effective curvature fluctuation mass

Fix the literal map $\tau=10^{-80}$ on the genuine tower of sufficiently large $N=41^n$. Put $D=N^2$, $d=D-1$, $L=1+\log(2N)$, $R=\lfloor b_*N^{1+10^{-62}}\rfloor$ with sufficiently large fixed $b_*$. Use the actual stable-future normalized predecessor operator $\mathcal L$ on a common sufficiently weak positive symbolic Hölder exponent for the adjoint cocycle. Its norm here is the ordinary future vector supremum plus its Hölder seminorm, with **unitarily invariant fibre Hilbert norm**, not a scalar periodic trace or a singular-value proxy. On the pointwise traceless bundle there are constants independent of $N,m$ such that
$$
          \|\mathcal L^m\|_{\mathrm{Hol}\to\mathrm{Hol}}
                 \le C\exp(-c\,m/L^2).                                  \tag{1}
$$
This bounds the actual nonnormal mixing norm with a dimension-independent prefactor. The fixed-rate spectral-radius bound of TRACE1249 alone does not imply (1); conversely (1) is not claiming a dimension-independent *decay exponent*. The input is a true broad winding gap valid at every base.

Give the inner compact Lie algebra the norm from the normalized HS superoperator action on $\operatorname{End}(E)$, $\|H\|_{2,D}^2=D^{-1}\operatorname{Tr}(H^*H)$. This just induces a fixed scalar multiple of the normalized one-body HS metric on traceless generators: for traceless anti-Hermitian $X$, $\|\operatorname{ad}X\|_{2,D}^2=2N^{-1}\operatorname{Tr}(X^*X)$. In this metric let $v_N=d\,\sigma_N^2$ be the **total variance** in the intrinsic curvature law of native_brownian_log_resolution_projective_curvature, SHA256 ba5c830ccc0efb5f4dad7ab94355f025014fe92b3a0e63a3a08202cda6276dcf. For the standard scaled flat kernel there, put $m=\lfloor\log_\lambda(1/\ell)\rfloor$, $\lambda=3+2\sqrt2$. Uniformly for the physical tower,
$$
 v_N\ \ge\ {c\over R^2 L^3},\qquad
 \left|\|J_\ell\mathcal C\|_{L^2(2,D)}-\sqrt{2m v_N}\right|\le C L^2 .
                                                                        \tag{2}
$$
Whenever $m\ge C_0 R^2 L^8$, in addition
$$
  c\sqrt{m v_N}\ \le\ \|J_\ell\mathcal C\|_{L^p(2,D)}
                 \le C\sqrt{m v_N}\quad(1\le p\le4),\qquad
  db\{\|J_\ell\mathcal C(b)\|_{2,D}\ge c\sqrt{m v_N}\}\ge c.            \tag{3}
$$
The constants in (2)–(3) do not depend on $N,\ell$; the bounded bracket correction permits the same estimates with the actual smooth-connection curvature. These simultaneous dimension-resolution estimates are intentionally at very fine scales (the *logarithm* of reciprocal smoothing, not reciprocal smoothing, must exceed the specified polynomial threshold for (3)). They are not an angular Gaussian limit uniform in dimension or coercivity of a high-rank four-leg transfer.

## 1. Broad fibre gap implies true, dimension-controlled future mixing

Here are the exact inputs. The previous all-base result, SHA256 12cfb51da1a34c1438bbe4af04f13c06b12dc183e523595adfb8d4c48e7df16d, §4 (Neumann checkpoint 14785b600c066890b0928b0b93b3b2e2f95fef57 stage24, native_connected_group_and_full_irreducible_normalizer_escape), extends the HS conjugation-channel bound to all source fibres using TRACE2121,2122,2124. In particular with the same uniform box $Q_R$ and inflation $b_*$, in every fibre and for each traceless $V$,
$$
      \mathbb E_l\|(\operatorname{Ad}W_l(b)-I)V\|^2
             \ge \gamma\|V\|^2,\qquad \gamma\ge c_0>0 .                 \tag{4}
$$
Indeed expand the square and use the operator norm bound strictly below one on the traceless component of the averaged actual adjoint action. The prior stage25 curvature source b4b0e3b93bbeb9d508931bb1bbc973069a0056581c6d229d6b69b94bdb8faf41, native_noncentral_rectangles_and_quantitative_covariant_curvature §2, already uses this same all-base statement. The true winding labels have unwrapped real stable/unstable side lengths $O(1+R)$. TRACE1290, native_uniform_near_peripheral_holonomy_bounds_and_obstructions, provides a fixed common Markov cover of the dual $B$, actual fractional charts, dimension-uniform Hölder bounds for the two-sided one-step and its true stable-future gauge, and the short physical translation estimate across coding boundaries. TRACE1309, native_finite_future_transfer_subcubic_singular_rank_and_algebraic_count, supplies the geometric central-block argument for finite word approximations. We work instead with the **actual** future operator so no finite-word substitution or representative error appears.

The argument also yields a general conditional criterion for any fixed balanced representation with these same uniform symbolic and holonomy controls. Suppose a jointly chosen probability on unwrapped $|l|\le R$ has (4) for all $b,V$ in its nontrivial invariant component, with $0<\gamma\le1$ (cap if necessary). Its actual future norm decays at most
$$
 C\exp\!\left[-{c\gamma m\over
      (1+\log(2+R)+\log(2/\gamma))^2}\right].                          \tag{5}
$$
The component is pointwise invariant under chart, time and true leaf transports (as with a balanced isotypic summand). The component dimension never enters the proof; constants may depend on fixed tensor degree. Formula (1) applies (5) with the unconditional one-adjoint (4). A proper-subgroup distance on unrelated operators or a fixed-twist-only gap cannot simply replace (4).

Take future $f$ in the component with $\|f\|_{\rm Hol}\le1$, and $f_t=\mathcal L^t f$. Sup contraction and the dimension-free Lasota–Yorke inequality $[\mathcal L f]_\beta\le \vartheta[f]_\beta+C\|f\|_\infty$, $\vartheta<1$, give $\sup_t\|f_t\|_{\rm Hol}\le C$. This inequality follows from matched finite successor-point predecessor branches, primitive Markov conditional probabilities, common Hölder cocycle, unitary products, and the one-symbol contraction of the chosen symbolic metric. Undo the same stable gauge and chart in the almost-everywhere one-to-one Parry coding, obtaining true physical sections $F_t$ on the dual torus. All $L^2$ norms and the genuine covariance defects are preserved. In particular the scalar conditional-variance identity gives
$$
     \|\mathcal V(b)F_t(b)-F_{t+1}(Bb)\|_2^2
           =\|f_t\|_2^2-\|f_{t+1}\|_2^2=:\Delta_t.                     \tag{6}
$$
Here and below $\mathcal V$ denotes the represented physical one-step map. These sections also have a **dimension-uniform** physical $L^2$ translation estimate
$$
      \|F_t(b+u)-T_uF_t(b)\|_2\le C|u|^\delta                         \tag{7}
$$
for a fixed $\delta>0$, small $|u|$, and flat fractional transport $T_u$. In detail, for common centered codes through $[-r,r]$ the chart and its future gauge comparisons together with the uniformly Hölder $f_t$ give $C\theta^r$ ($\theta<1$). The exceptional set is contained in the union of thickness $C\lambda^{|j|}|u|$ neighborhoods of the finite polygonal Markov boundaries, pulled back by $B^j$, $|j|\le r$; it has Haar measure $\le C|u|\lambda^r$. Use the uniform sup bound on this set and $r=\lfloor\frac12\log_\lambda(1/|u|)\rfloor$. This proves (7) for all $t$, without any regularity of an arbitrary measurable physical representative at the boundary.

Choose $h=\lceil C_h(1+\log(2+R)+\log(2/\gamma))\rceil$. For $m\ge10h$, some full length-$2h$ block of (6) has accumulated $\sum\Delta_t\le C h/m$ because their total over $m$ steps is at most one. Let $t_0$ be the centre. Telescoping the forward physical covariances up to $h$ steps on the stable shift and the backward physical covariances for the past $h$ steps on the unstable shift costs $C h/\sqrt m$ in $L^2$, by Cauchy–Schwarz. This uses inverse **unitary physical maps**, not an inverse Ruelle operator. More explicitly for the stable shift $u_s$, compare the two trajectories from $b$ and $b+u_s$ up to $h$; each residual has the same integrated norm on the shifted base by Haar invariance. Compare $F_{t_0+h}$ at the two terminal bases with (7) and the true stable holonomy with its finite product; the respective costs are $C[(1+R)\lambda^{-h}]^\delta$ and $C(1+R)\lambda^{-h}$, using the uniformly summable one-sided product tail of TRACE1253/1290 at a displacement $O(1+R)$ and $\|F_{t_0}\|_\infty\le C$. For unstable shifts use $F_{t_0-h}$ at the contracted bases with the inverse-time unitary products and the genuine unstable tail. Both real sides corresponding to $l$ arrive at the same torus fibre; subtract their two transported values. Uniformly $l$ in the library this yields
$$
 \|(\rho(W_l(b))-I)F_{t_0}(b)\|_2
   \le C\{h/\sqrt m+[(1+R)\lambda^{-h}]^{\delta'}\},                 \tag{8}
$$
for some $\delta'>0$. This is the single-column unnormalized central-window argument; we have not assumed the existence of an eigenvector or divided by a possibly small singular value. Apply the same probability on $l$ in every fibre, integrate (4), and use monotonicity of $\|f_t\|_2$:
$$
 \|\mathcal L^m f\|_2
    \le C\gamma^{-1/2}\{h/\sqrt m+[(1+R)\lambda^{-h}]^{\delta'}\}.      \tag{9}
$$
Given a small fixed $\epsilon>0$, choose the common $C_h$ large and $m_0=\lceil C_\epsilon h^2/\gamma\rceil$ to make the right side at most $\epsilon$.

One must still recover a contraction in the **same Hölder norm**, rather than iterate an $L^2$ estimate on an unregularized input. Write $g=\mathcal L^{m_0}f$, so $\|g\|_2\le\epsilon$ and $\|g\|_{\rm Hol}\le C$. Pointwise unitarity gives $\|\mathcal L^j g\|(x)\le P^j(\|g\|)(x)$ for the ordinary scalar Parry predecessor transfer $P$. The mixing finite Markov transfer satisfies $\|P^j u-\int u\|_\infty\le C\rho_0^j\|u\|_{\rm Hol}$ at the same exponent: approximate by functions of the first $\lfloor j/2\rfloor$ symbols with exponential uniform error and use exponential mixing of the primitive finite-state predecessor transition matrix for the remaining half, uniformly for bounded functions of the prefix. Thus for all $j\ge J$ the sup is at most $\epsilon+C\rho_0^J$. Iterated Lasota–Yorke for another $J$ gives
$$
   \|\mathcal L^{2J}g\|_{\rm Hol}
      \le C(\epsilon+\rho_0^J+\vartheta^J).
$$
Choose $\epsilon$ small then $J$ large, fixed independently of level, to obtain $\|\mathcal L^{m_0+2J}\|_{\rm Hol\to Hol}\le1/2$. Apply this **operator** estimate repeatedly and the uniform Hölder power bound to the final incomplete segment. This proves (5) and (1).

Consequently for physical traceless test sections $u,w$ Hölder with some common fixed positive exponent (we may weaken the coded exponent) and $\mathsf T u(b)=\mathcal V(b)^{-1}u(Bb)$, the actual two-sided correlations obey
$$
 |\langle\mathsf T^j u,w\rangle|\le
  C e^{-c|j|/L^2}\|u\|_{\rm Hol}\|w\|_{\rm Hol}.                     \tag{10}
$$
For details, after lifting to Parry times the projective Haar frame as in the actual Brownian proof an observable has form $h_0^{-1}u_0(x)$ with two-sided Hölder coefficient. Approximate each coefficient by a $[-k,k]$-cylinder representative with sup error $C e^{-b k}$ times its Hölder norm. Translate both approximating observables forward by $k$ so they are future functions: the $k$ forward group factors depend only on future, and the translated finite word runs from zero to $2k$. Their future coefficient Hölder norms are at most $C e^{C k}$ times the original bounds, by the cylinder metric and telescoping the unitary factors. Stationarity, contraction (1) on the appropriate coefficient under the probability predecessor, and the sup bounds give an error bound $C(e^{-bk}+e^{C k-cj/L^2})\|u\|_{\rm Hol}\|w\|_{\rm Hol}$. Choose $k=\lfloor c'j/L^2\rfloor$ with $c'$ small. Negative dates follow by reversing the two observables. Scalar inner products are unchanged by the common projective Haar frame; it is only a way to write the transfer. Formula (10) is for spatial Hölder observables, not mixing in operator norm of the unitary section transport itself.

## 2. Distributional Green–Kubo pairing and lower bound in the dimension

Write $f$ for the actual transverse-drift Lie section of ba5c830c §1 (not the arbitrary symbolic input of the preceding section). Its Hölder norm in normalized adjoint HS and the error constant in ba5c830c (5) can both be taken **uniform** here. Indeed the native generator bounds and log-Lipschitz modulus are uniform by e9a4ea26 §§3–4 in stage25; normalized HS is bounded by the operator norm in each fibre. In flat fractional charts $\theta=N x$ the one-step has fixed metaplectic and constant deck factors and the kick from the fixed finite Hamiltonian with phase $N\tau A(x)$ (TRACE522/1525). For real twists the exponential is unitary. By iterated Duhamel, a positive derivative of total order $r$ in $\theta$ has norm bounded by $C_r\sum_{p=1}^r N^{p-r}|\tau|^p$: each of the $p$ differentiated generator insertions brings one factor $N\tau$, while the $r$ twist derivatives cost $N^{-r}$ and the fixed Fourier derivatives are bounded. The same fixed-order bounds up to scalar vanishing in the balanced adjoint apply in the chosen charts, by conjugation and ordinary fixed affine changes. Thus the necessary first three derivatives are uniformly bounded. Inspecting ba5c830c (2)–(5), the first derivative of the long unitary product costs only $C\lambda^{|j|}$, all Hölder smoothing losses form a convergent geometric sum, flat kernel norm constants are fixed, and the remainder is genuinely $O(1)$ in normalized HS. The drift has uniformly bounded physical Hölder norm at a fixed exponent $<1$.

For each fixed $N$ and smooth Lie test $G$, (10) makes the bilateral pairing
$$
  \mathscr D(G)=\sum_{j\in\mathbb Z}\langle \mathsf T^j f,G\rangle
$$
absolutely convergent and continuous in a fixed positive Hölder norm, hence distributional. It is $\mathsf T$-invariant by reindexing. The bounded remainder in the bilateral smoothing identity (5) of ba5c830c gives $|\langle\mathcal C-\mathscr D,G\rangle|\le C\|G\|_{L^1}$ upon letting $\ell\downarrow0$. Therefore the difference is a bounded **traceless invariant density**. There is no such nonzero density: by strong continuity and the physical stable/unstable dilations it is parallel in both directions, has a continuous version by two one-dimensional compact-kernel averages, and at twist zero it must be fixed by all actual projective loops, which contain $\operatorname{Ad}SU(N)$ (TRACE1257/1522, or §3 of 1f0706ba). Hence the difference vanishes. We obtain the exact physical distributional Green–Kubo identity and its useful dual bound
$$
 \langle\mathcal C,G\rangle
  =\sum_{j\in\mathbb Z}\langle\mathsf T^j f,G\rangle
  =\lim_{k\to\infty} k^{-1}
    \left\langle \sum_{j=0}^{k-1}\mathsf T^j f,\sum_{j=0}^{k-1}\mathsf T^j G\right\rangle,\qquad
 |\langle\mathcal C,G\rangle|^2\le v_N\,\mathcal V_N(G),                \tag{11}
$$
where $\mathcal V_N(G)=\lim_{k\to\infty}k^{-1}\|\sum_{j<k,\ j\ge0}\mathsf T^jG\|_2^2$ exists by (10). The middle equality follows from the triangular factors $(1-|j|/k)_+$ in the absolutely summable correlation series. The corresponding variance for $f$ equals $v_N$: in its stationary Gordin decomposition (6) the martingale increments are mutually orthogonal in $L^2$ with squared norm $\mathbb E\|d_{\rm mart}\|^2=d\sigma_N^2$, and the two coboundary endpoints are bounded at fixed $N$. The notation $\mathcal V_N(G)$ here means asymptotic variance, not a Floquet matrix.

Use the actual quantitative rectangle curvature lower bound from b4b0e3b9 §2 at $\ell_* = a/(R\log(2R))$, small fixed $a$: $\|J_{\ell_*}\mathcal C\|_{L^2(2,D)}\ge c/R$. In (11) choose
$$
        G=J_{\ell_*}^*(J_{\ell_*}\mathcal C/\|J_{\ell_*}\mathcal C\|_2).
$$
This is a smooth traceless Lie test with $\|G\|_2\le1$, $\langle\mathcal C,G\rangle=\|J_{\ell_*}\mathcal C\|_2\ge c/R$, and $\|G\|_{\rm Hol}\le C\ell_*^{-C}\le C N^{C'}$. The latter follows by Cauchy–Schwarz with the smooth flat kernel and its derivatives in two dimensions, independent of fibre dimension. Every autocorrelation of $G$ is at most one by unitarity; (10) also gives $C N^{C'}e^{-c|j|/L^2}$. Summing the minimum, splitting at a sufficiently large multiple of $L^3$, gives $\mathcal V_N(G)\le C L^3$. Substitution in (11) proves the inverse-polynomial variance lower bound in (2). In the unnormalized per-coordinate variable this divides the total variance by $N^2-1$; it is not a level-independent lower bound per coordinate.

## 3. Uniform control of the actual smoothed curvature, including positive spatial mass

In the two-sided compact extension from ba5c830c §2 the correct future observable $F^+$ for this physical drift has uniformly bounded Hölder norm at a common weakened exponent. To see the uniformity, the deterministic-past transfer series compares two points with common future, each term $O(\theta^j)$ in the common packet chart, and comparison of two histories agreeing through a centred $r$-window costs $O(r^2\theta^{r/2})$ plus the uniform tail. All coefficients are unitary and uniformly Hölder by TRACE1290. Thus the future correction $w$ is bounded with uniform Hölder norm. Equation (1) bounds its Poisson correction $\psi=\sum_{j\ge1}P^j F^+$ in the actual traceless harmonic coefficient norm by $C L^2$. In the notation $F=d_{\rm mart}+H-H\circ S$ from ba5c830c (6), $\|H\|_\infty+\|d_{\rm mart}\|_\infty\le C L^2$ and the future coefficient of $d_{\rm mart}$ has Hölder norm $\le C L^2$. All these are Hilbert norms with the chosen normalized fibre metric. Comparing (5) of that note to the bilateral $n=2m$ martingale sum in the same moving projective frame therefore costs $O(L^2)$ uniformly and pointwise. Since the martingale sum has exact squared $L^2$ norm $n v_N$, the second estimate of (2) follows.

For the $L^4$ and lower $L^1$ bounds it is important **not** to treat individual coordinates of an $N^2-1$ dimensional vector as a fixed-size union. Write $a(x)=\|d_{\rm mart}(x,h_0)\|^2$; this scalar is independent of the frame $h_0$ because the increments are equivariant. It is a future scalar observable of the fixed Parry system, $\mathbb E a=v_N$, $\|a\|_{\rm Hol}\le C L^4$. Thus $|\operatorname{Cov}(a,a\circ\sigma^j)|$ is bounded both by $C L^8 e^{-c j}$ (ordinary scalar mixing) and by $C L^4 v_N$ (nonnegativity and the sup cap). As $v_N\ge c/(R^2L^3)$ the series of these absolute covariances is $\le C L^5 v_N$, by splitting at $C_1L$ with $C_1$ sufficiently large. It follows that for $n$ consecutive martingale differences and $V_n=\sum_{j=1}^n\|d_j\|^2$,
$$
          \mathbb E V_n^2\le n^2 v_N^2+C n L^5 v_N.                    \tag{12}
$$
These are the actual squared increment norms, not covariances transferred to an unproved second-adjoint gap.

For completeness the Hilbert-valued fourth-moment inequality here is dimension-free. Order a finite block by reverse reveal so its increments $d_j$ form ordinary martingale differences, and write $S_j=\sum_{i\le j}d_i$. Then $\|S_n\|^2=V_n+2M_n$ with real martingale $M_n=\sum\Re\langle S_{j-1},d_j\rangle$. Orthogonality, Cauchy–Schwarz and Doob's scalar $L^4$ maximal inequality for the submartingale $\|S_j\|$ give
$$
 \mathbb E M_n^2\le
   (\mathbb E\max_j \|S_j\|^4)^{1/2}(\mathbb E V_n^2)^{1/2}
   \le (4/3)^2(\mathbb E\|S_n\|^4)^{1/2}(\mathbb E V_n^2)^{1/2}.
$$
Hence $\mathbb E\|S_n\|^4\le C\mathbb E V_n^2$ by the scalar quadratic inequality. Doob's bound here follows from the elementary stopping inequality $t\Pr(\max_j\|S_j\|>t)\le\mathbb E[\|S_n\|\mathbf1_{\max\|S_j\|>t}]$, integration in $t$, and Hölder; no compact group probability bounds depending on dimension enter it.

If $n\ge C L^5/v_N$, (12) now gives $\|S_n\|_4\le C\sqrt{n v_N}$, while $\|S_n\|_2=\sqrt{n v_N}$. Under the stated stronger explicit condition $m\ge C_0R^2L^8$ this bound holds and the $O(L^2)$ comparison error is smaller than half $\sqrt{n v_N}$ (enlarge $C_0$). Thus the same upper $L^4$ and lower $L^2$ orders hold for $J_\ell\mathcal C$. Cauchy interpolation $\|X\|_2\le\|X\|_1^{1/3}\|X\|_4^{2/3}$ gives the lower $L^1$ bound; monotonicity gives (3) at the intermediate exponents. The elementary Paley–Zygmund estimate for the nonnegative scalar $\|J_\ell\mathcal C\|^2$ gives the asserted bounded-below Haar proportion from these same two moments. The bracket smoothing discrepancy is uniformly bounded in the chosen norm, so all assertions persist for the curvature of the smooth connection with these mollified coefficients.

**Boundary.** The actual unitary section transport is not contracting in Hilbert operator norm. The true Hölder *predecessor* estimate (1) and the two-sided correlation consequence (10) are distinct statements. The strictly positive broad gap (4) at all bases is known here for exactly the one-adjoint component; (5) for arbitrary higher representations is a conditional sufficient criterion, not a proof of their gap. None of the variance estimates require an effective second-adjoint transfer decay or an exchange in the fixed-level radial CLT. The proved uniform radial statements are only at the quantified ultrafine smoothing threshold and do not determine the original Sine2 statistic.

