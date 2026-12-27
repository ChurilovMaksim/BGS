# Same-deck growing-degree weak-kick moments and a controlled growing-genus Weingarten transfer

**Reconstruction boundary.** The predecessor's unpublished phrase “growing genus” supplies no recoverable theorem, object, error rate or proof. This note establishes an independently derived *precise* result in the available native compatible-return setting. The genus parameter here is the half-excess length in the unitary Weingarten expansion (monotone path/ribbon coefficients), not an asserted identification with arbitrary topological genera of the original orbit dictionary. We retain the exact native symbol, metaplectic map, twist cover and endpoint Weyl, but take a **weak-kick family** \(\beta=Nt\) satisfying \(r|\beta|\le10^{-12}\); this is not the fixed \(t=10^{-80}\) asymptotic on the infinite tower. The theorem covers all moment orders with explicit long-clock estimates and growing Weingarten genus. For raw higher moments the sufficient clock is extremely long; no extension to general higher degrees at the Heisenberg clock is claimed. No historical novelty is claimed for Haar Weingarten asymptotics. No predecessor proof is treated as an input.

## 1. Exact objects and results

Use \(N\ge3\) odd (in particular \(N=41^n\)); \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(R=T^t\), and \(J(h_1,h_2)=(-h_2,h_1)\). On the ordinary integral Weyl cover with \(x\in\mathbb T^2\), let
\[
 A(x)=\sum_v \widehat g_v e(v\cdot x)W_v,\qquad
 B(x)=e^{i\beta A(x)}M_N,\qquad B_m(x)=B(x)B(Rx)\cdots B(R^{m-1}x),
\]
with precisely the native finite Fourier coefficients and ordinary Weyl conventions of TRACE-522/529. For each fixed \(h\in(\mathbb Z/N)^2\) take the uniform probability on the actual finite compatible lift set \(R^m x=x+h/N\pmod1\), with matrix
\[
                         V_{m,h}(x)=B_m(x)W_{Jh}.
\]
It is projectively defined in this specified cover gauge. All observables below are balanced, insensitive to multiplying an entire \(V\) by a scalar phase; a further varying conjugacy change of gauge is not silently allowed.

For \(r\ge1\) set \(\rho_r(V)=(\operatorname{Ad}V)^{\otimes r}\), equivalently \(V^{\otimes r}\otimes\bar V^{\otimes r}\) on \(N^{2r}\) dimensions, and let \(P_{N,r}\) be the Haar-orthogonal projection onto its invariants. Write \(\mathcal M_{m,h,r}=\mathbb E_{x\mid h}\rho_r(V_{m,h}(x))\). There are absolute \(c,C>0\) such that, if \(0<r|\beta|\le10^{-12}\), the quantities
\[
 \eta=\frac{c\beta^2}{r^2N^{12}},\qquad M=C N^{2r},\qquad
 \epsilon_{\rm raw}=M\exp\{CM\log(4/\eta)-\eta(m-1)/2\},\qquad
 \epsilon_{\rm cl}=M e^{-\eta(m-1)}
\]
give the following bounds (enlarge the absolute constants or decrease \(c\) as needed).

**A. Every-deck all-degree character transfer.** For any nontrivial unitary irreducible representation \(\sigma\) occurring in \(\rho_r\),
\[
 \sup_h |\mathbb E_{x\mid h}\chi_\sigma(V_{m,h}(x))|
       \le\epsilon_{\rm cl}.
\]
The trivial character averages to one. Thus, for the explicit **centralization** of the return law (conjugate each independently by a Haar unitary), its balanced twirl \(\mathcal M^{\rm cent}_{m,h,r}\) satisfies
\[
                  \sup_h\|\mathcal M^{\rm cent}_{m,h,r}-P_{N,r}\|_{\rm op}
                       \le\epsilon_{\rm cl}.
\]
This controls the actual class observables without any change of value; noncentral observations of those artificially conjugated matrices must be designated as such.

**B. Every-deck raw all-degree transfer.** Without that centralization, for the specified true lift operators themselves,
\[
                     \sup_h\|\mathcal M_{m,h,r}-P_{N,r}\|_{\rm op}
                             \le\epsilon_{\rm raw}.
\]
The second statement pays a potentially exponential-in-\(r\) nuclear burn-in. It is not obtained by incorrectly applying a spectral-radius trace bound to arbitrary noncommuting insertions.

**C. Relative ribbon transfer.** For \(1\le r\le N\) put \(x_N=C_{\rm W}r^3/N^2<1\), with \(C_{\rm W}\) an absolute Weingarten constant from Nissim's bound below. Every balanced degree-\(r\) entry-moment or contracted moment admits the normalized Weingarten path expansion through arbitrary integer \(G\ge0\), with a controlled geometrically small remainder and an additive error \(\epsilon_{\rm raw}\) (or \(\epsilon_{\rm cl}\) on class observations/centralized moments). The explicit relative coefficient bound is in §4. Thus one may let both \(r\) and \(G\) grow at suitably long clocks. At the Heisenberg clock for \(\beta=N^{-a}\), \(0<a<1/2\), neither of these higher-degree error bounds proves a growing-degree or growing-genus relative law. Even an exact Haar-2 twirl cannot substitute for them (§5).

## 2. Full-cover complementary spectral gap before taking equivariance

Use the **unprojected** weighted Fourier space of functions with values in the internal representation. The standard equivariant transfer used in TRACE-522/529 is its zero deck sector. The full operator is
\[
 L_\beta f(x)=\rho_r(B(x))f(Rx)=\exp(i\beta K(x))L_0f(x),\qquad
 L_0 f(x)=D_0 f(Rx),\quad D_0=\rho_r(M_N).
\]
Here \(K\) is the self-adjoint collective Lie differential of \(A(x)\) in ordinary real-base Hilbert space; keep the two reciprocal Fourier weights of TRACE-525/527/529 for Schur estimates, not an assertion of self-adjointness in those weighted spaces. The one weight is \(w(k)=\exp((|k_1-k_2/\sqrt2|-|k_1+k_2/\sqrt2|)/16)\) on amplitudes. The exact bare transport has \(w(Tk)/w(k)\le e^{-\|k\|_\infty/20}\). The unprojected base-zero subspace now has the entire internal fibre. The infinite complementary Fourier block satisfies \(\|Q L_0 Q\|\le20/21\), with \(Q=I-P_0\), \(P_0\) the projection to base zero. The full trace norm bound is
\[
        \|L_\beta\|_1 \le 7100\,\dim(\rho_r)=7100 N^{2r}.
\]
Indeed every integer base frequency has dimension \(N^{2r}\), not \(N^{2r-2}\), and \(\sum_k e^{-\|k\|_\infty/20}<3529\). The kick multiplier norm costs at most two under \(r|\beta|\le10^{-12}\). These estimates also hold for a reducing unitary subrepresentation by restriction, with its own dimension. Constant Haar-invariant vectors reduce the operator and are fixed exactly: their ordinary base-zero pairing equals the weighted pairing and they are invariant under every fibre matrix. Remove only those constant invariant vectors for the complementary operator \(A_{\rm comp}\); its trace norm is bounded by the same \(M\).

The trace formula on the full cover is the direct Fourier-diagonal formula of TRACE-522, now without averaging over the deck group (TRACE-1613 established this formula for \(r=1\)). In particular at \(h=0\),
\(\operatorname{Tr} L_\beta^m\) equals the uniform compatibility sum of \(\operatorname{Tr}\rho_r(B_m(x))\) over \(R^m x=x\). It is bounded in absolute value by the internal dimension, for every \(m\). The same holds for any reducing subrepresentation. Trace-class eigenvalue summability and bounded power traces force spectral radius at most one: if the largest modulus were \(R>1\), division of \(\operatorname{Tr}L^m\) by \(R^m\) leaves a finite sum of unit exponentials with positive algebraic multiplicities plus \(o(1)\). The mean squared magnitude of the finite sum along integer \(m\) is strictly positive by grouping equal phases, a contradiction.

The near-peripheral Schur proof of TRACE-529, equations (3)–(6), uses the *whole chosen base-constant fibre* and not the condition of total Weyl label zero. More explicitly, on the full unprojected constant subspace let \(f=P_0 f_{\rm eig}\), \(g=D_0 f\ne0\), \(a=\|Kg\|_{L^2}\), and \(\zeta=z/|z|\). The same resolvent bounds on \(Q\), reciprocal-weight endpoint bounds on \(Kg\), and \(P_0KP_0=0\) give its (3). Every occupied base direction comes from the same **integer** Weyl carrier of \(A\). The doublet cancellation estimate (5) depends only on the two true native seed orbits and the inequality
\(\|D_0g-\zeta g\|\le2\|zf-g\|\); no internal total restriction is used there. Thus for \(|z|\ge1-\eta\) and \(|z|\le1\) as in that proof we have
\[
                 (1-|z|^2)\|g\|^2\ \ge\ c_1\beta^2 a^2.         \tag{1}
\]
The polynomial Lie coercivity in TRACE-528, with the three/four native axis score coefficients and its proof uniform in tensor order, gives
\[
                 \|g-P_{N,r}g\|\le C_1 r N^6 a.                 \tag{2}
\]
These two existing inputs are applicable on all constants of this larger space: the proofs use only the bare frequency contraction, uniform collective Lie norm bound \(2r\), actual finite seed support, and Lie score on a constant vector in the representation; they do not count equivariant fibre dimension until evaluating trace norm. In particular (2) is explicitly stated for an arbitrary reducing subrepresentation. The removed Haar invariant constants imply \(P_{N,r}g=0\). Combining (1),(2) contradicts \(|z|\ge1-\eta\) upon decreasing the absolute \(c\). This establishes spectral radius at most \(1-\eta\) on the unprojected complementary space and in every nontrivial irreducible unitary subrepresentation of \(\rho_r\). There is no need to obtain high-degree gaps from a false inference that the neutral two-copy uncertainty estimate of TRACE-550 covers arbitrary tensors.

## 3. Two ways to take the exact deck trace

Define deck translations
\[
  \mathscr D_h f(x)=\rho_r(W_{Jh})f(x-h/N).
\]
For a basis tensor of integer Weyls with total \(d\) and base Fourier index \(k\), its eigencharacter is \(e(h\cdot(d-k)/N)\). More generally use the eigenspaces of the commuting deck representation on any reducing subrepresentation. It genuinely commutes as a projective deck representation since the central Weyl factors disappear in \(\rho_r\). The unwrapped transfer sends sector \(z=d-k\bmod N\) to \(Tz\); the equivariance identity of TRACE-522 proves this also without an explicit Weyl basis. For every constant bounded fibre operator \(C_{\rm ins}\) (no commutativity assumption), the weighted and ordinary Fourier diagonal traces coincide and
\[
 \operatorname{Tr}\big[(I_{\rm base}\otimes C_{\rm ins})L_\beta^m\mathscr D_h\big]
  =\frac{1}{|\det(R^m-I)|}\sum_{(R^m-I)x=h/N}
       \operatorname{Tr}\!\left[C_{\rm ins}\rho_r(B_m(x)W_{Jh})\right].             \tag{3}
\]
The proof of (3) is the finite-period Fourier summation identity: expand the smooth finite-dimensional scalar function on the left diagonal in Fourier coefficients at \((I-T^m)k\), multiplying by \(e(-k\cdot h/N)\), then average the function over the affine kernel of \(R^m-I\). Each coefficient's character average is exactly that phase on the matching dual image and zero elsewhere. Absolute convergence holds at each fixed \(N,m\) by smoothness; the trace-class realization justifies the weighted trace. The endpoint Weyl is the actual multiplier in that same trace, not a detuning or independent phase. There is no assumption concerning invertibility of \(R^m-I\bmod N\); its torus covering has degree \(|\det(R^m-I)|\).

For a nontrivial representation and \(C_{\rm ins}=I\), partition the finitely many deck sectors into orbits \(\mathcal O\) under \(T\). The operator \(L_\mathcal O\) restricts to their sum, each orbit reducing the *block* operator (not necessarily normal). If its length \(l\) does not divide \(m\), no sector returns to itself and its weighted deck trace vanishes. Otherwise the diagonal traces \(\operatorname{Tr}(P_z L_\mathcal O^m P_z)\) agree for all \(z\in\mathcal O\) by cyclicity of the products of trace-class/bounded inter-sector blocks. Their common value is \(\operatorname{Tr} L_\mathcal O^m/l\). Hence
\[
 |\operatorname{Tr}L_\beta^m\mathscr D_h|
       \le \sum_{\mathcal O}|\operatorname{Tr}L_\mathcal O^m|
       \le (1-\eta)^{m-1}\sum_\mathcal O\|L_\mathcal O\|_1
       =(1-\eta)^{m-1}\|L_\beta\|_1 .
\]
The second inequality is the trace-class eigenvalue power-trace bound. We have **not** claimed that the inserted deck translation commutes with the one-step transfer. Formula (3) now yields Theorem A. By Haar conjugation averaging, on each nontrivial irreducible subspace the centralized moment is a scalar \(\mathbb E \chi_\sigma/\dim\sigma\), tensored with identity on its multiplicity space. This gives the op-norm bound, without inferring an uncentralized moment matrix from characters alone.

For arbitrary \(C_{\rm ins}\), (3) with the constant Haar-invariant part contributes exactly \(\operatorname{Tr}(C_{\rm ins}P_{N,r})\): those constant sections are fixed by the transfer and deck translation. The remaining trace is bounded in modulus by \(\|C_{\rm ins}\|_{\rm op}\|A_{\rm comp}^m\|_1\). Unlike a power trace, this bound needs a genuine norm estimate for a possibly nonnormal operator. Here is a deliberately pessimistic but completely explicit general estimate, sufficient to establish a true long-clock raw law.

**Resolvent lemma.** Let \(A\) be trace class, \(\|A\|_1\le M\), \(\rho(A)\le1-\eta\) with \(0<\eta<1/4\). Then
\[
        \|A^m\|_1 \le M\exp\{C M\log(4/\eta)-\eta(m-1)/2\},\qquad m\ge1.          \tag{4}
\]
To prove it, compress onto an increasing complete sequence of finite-dimensional subspaces. The compressions converge in trace norm, hence in operator norm. For all sufficiently fine compressions (with \(A,\eta\) fixed), their spectra lie in \(|\lambda|\le1-3\eta/4\): use the bounded resolvent on the complementary compact annulus, together with the common operator-norm bound to treat large moduli. On \(|z|=1-\eta/2\) the finite-dimensional adjugate formula and \(s_j(I-M_0)\le1+s_j(M_0)\) give
\[
  \|(I-A_{\rm fin}/z)^{-1}\|
     \le \frac{\prod_j(1+s_j(A_{\rm fin})/|z|)}{|\det(I-A_{\rm fin}/z)|}.
\]
The numerator is at most \(\exp(2M)\). For the denominator use \(|1-\lambda_j/z|\ge1-|\lambda_j|/|z|\), \(\sum|\lambda_j|\le\|A_{\rm fin}\|_1\le M\), and the elementary secant bound \(-\log(1-u)\le[-\log(1-q)]u/q\) for \(0\le u\le q=(1-3\eta/4)/|z|<1\). Here \(1-q\ge\eta/4\), \(q>1/2\). Thus the reciprocal denominator is at most \(\exp(CM\log(4/\eta))\), uniform in compression rank. Let the compressions tend to \(A\) (extend by zero on the orthogonal complement). The resulting uniform resolvent bound on the contour gives
\(\|A^k\|\le (1-\eta/2)^k\exp(CM\log(4/\eta))\) by Cauchy's formula. Multiplying by the one-step trace norm proves (4). No eigenvector conditioning or uniform diagonalization is used. This proof includes nonnormal nilpotent blocks; simply substituting spectral radius for operator norm would be false.

The deck translation has norm one in the same Fourier weighted space and preserves the removed constant invariant part; \(I\otimes C_{\rm ins}\) has norm \(\|C_{\rm ins}\|_{\rm op}\). Apply (4) and take all rank-one fibre insertions with unit input/output vectors in (3). This proves Theorem B. It keeps the true matrix gauge of the compatible lift and introduces no independent physical noise or conjugacy averaging.

## 4. Weingarten coefficients and the precise relative genus scale

For \(1\le r\le N\) let \(S_\pi\) be the permutation operators of the \(r\) tensor slots. Let \(G_{\sigma,\tau}=N^{-|\sigma^{-1}\tau|}\) be their Gram matrix in normalized Hilbert--Schmidt inner product \(N^{-r}\operatorname{Tr}(X^*Y)\); here \(|\pi|=r-\#\mathrm{cycles}(\pi)\). These linearly independent permutation operators span the Haar commutant. The exact Gram-inverse formula for \(P_{N,r}\) is
\[
        P_{N,r}X=\sum_{\sigma,\tau} S_\sigma (G^{-1})_{\sigma,\tau}
                                             \langle S_\tau,X\rangle,
       \qquad (G^{-1})_{\sigma,\tau}=N^r\operatorname{Wg}_N(\sigma^{-1}\tau).
\]
The equivalent entry formula for Haar matrices is
\[
 \mathbb E_{\rm Haar}\prod_{j=1}^r U_{i_j k_j}\,\overline{U_{i'_j k'_j}}
   =\sum_{\sigma,\tau}\mathbf1_{\sigma(i)=i'}\mathbf1_{\tau(k)=k'}
                                     \operatorname{Wg}_N(\sigma^{-1}\tau).
\]
See Collins–Śniady for the integration formula and Gram interpretation, and Collins–Matsumoto for the signed Weingarten path expansion. An unaffected increasing-genus tail is now available from [Ron Nissim, *Sharp estimates for large \(N\) Weingarten functions*, arXiv:2502.15892v2, 6 Jan 2026](https://arxiv.org/pdf/2502.15892), equation (1.4) and Lemma 3.18. In its notation \(p_g(\pi)=|\mathcal P(\pi,|\pi|+2g)|\) is the number of specified Weingarten-graph paths; \(p_0(\pi)=|\mathrm{Moeb}(\pi)|\ge1\), the product of Catalan numbers for the cycles, and for all \(g\ge0\)
\[
 \begin{split}
 (-1)^{|\pi|} N^{r+|\pi|}\operatorname{Wg}_N(\pi)
              &=\sum_{g=0}^\infty p_g(\pi)N^{-2g},\\
 p_g(\pi)&\le p_0(\pi)(C_{\rm W}r^3)^g .
 \end{split}
\]
For \(x_N=C_{\rm W}r^3/N^2<1\), summing the positive geometric tail gives
\[
 \left|\operatorname{Wg}_N(\pi)-
       (-1)^{|\pi|}N^{-r-|\pi|}\sum_{g=0}^G p_g(\pi)N^{-2g}\right|
  \le N^{-r-|\pi|}p_0(\pi)\frac{x_N^{G+1}}{1-x_N}.                        \tag{5}
\]
This is uniform in \(r,G,\pi\) in the stated range; fixed-degree expansions are not invoked beyond their regime. The exponent \(r=o(N^{2/3})\) is the sharp uniform leading-Weingarten scale in that primary source; this note does not improve the Haar bound.

For an arbitrary balanced degree-\(r\) contracted statistic \(F(U)=\operatorname{Tr}(C_{\rm ins}\rho_r(U))\), the error from the actual raw law compared with Haar is at most \(\epsilon_{\rm raw}\|C_{\rm ins}\|_1\), using the fibre-operator trace norm; use \(\epsilon_{\rm cl}\) for the centralized law or any conjugation-invariant \(F\). In normalized HS Gram notation, the Haar formula is a sum of coefficients \(a_{\sigma,\tau}(G^{-1})_{\sigma,\tau}\) with \(a_{\sigma,\tau}=\langle S_\tau,C_{\rm ins}S_\sigma\rangle\). Thus the total genus truncation error is at most
\[
            \frac{x_N^{G+1}}{1-x_N}\sum_{\sigma,\tau}
                  |a_{\sigma,\tau}|\,N^{-|\sigma^{-1}\tau|}p_0(\sigma^{-1}\tau),
\]
plus the actual-return error above. The displayed relative Haar estimate is against the **absolute** sum of leading diagram weights, not against a possibly zero signed total. Different connectedness and genus conventions for ribbon diagrams require their own identification; the proof here applies to every contraction of these precisely defined coefficients.

There is a stronger single-coefficient interpretation: choose all \(r\) row indices distinct and all \(r\) column indices distinct, and prescribe the primed tuples as permutations of them so the corresponding pair \((\sigma,\tau)\) is unique. The entry moment is a matrix coefficient of \(\mathcal M_{m,h,r}\) between unit vectors, so its error versus the corresponding \(\operatorname{Wg}_N(\pi)\) is at most \(\epsilon_{\rm raw}\). Combining with (5), the error after division by the sign-free coefficient scale \(N^{-r-|\pi|}p_0(\pi)\) is bounded by
\[
              \frac{x_N^{G+1}}{1-x_N}
                  +\frac{\epsilon_{\rm raw} N^{r+|\pi|}}{p_0(\pi)}
           \ \le\ \frac{x_N^{G+1}}{1-x_N}+\epsilon_{\rm raw}N^{2r-1}.      \tag{6}
\]
Use \(\epsilon_{\rm cl}\) for the distinct-index moments of the explicitly centralized comparison. For an error \(o(N^{-2G})\) from the **actual-return transfer** uniformly after this normalization, it suffices to have \(\epsilon_{\rm raw}N^{2r-1+2G}\to0\) (or its centralized analogue). To resolve any particular finite-genus coefficient by subtracting lower orders, the **Haar** tail in (5) must also be compared to that coefficient's scale rather than replaced by the condition \(x_N<1\) alone.

For example, choose \(\beta=N^{-a}\) with fixed \(a>0\), \(r=\lfloor N^\alpha\rfloor\) for \(0<\alpha<\min(a,2/3)\), and \(G=r\). Then \(x_N\to0\) and \(r|\beta|\to0\). For the centralized law, \(m=\lceil N^{12+2a+3\alpha+\varepsilon}\rceil\) with any fixed \(\varepsilon>0\) makes the second term in (6) even after multiplication by \(N^{2G}\) tend to zero. For the raw law it is sufficient to choose
\[
 m\ \ge\ C'\eta^{-1}\{M\log(4/\eta)+(r+G)\log N+\omega_N\},\quad
 \omega_N\to\infty,
\]
with a sufficiently large absolute \(C'\); the large \(M\) term is essential for this particular generic nonnormal proof. Both yield arbitrary growing genus truncation **relative to the full leading coefficient**. The first is a polynomial clock much longer than Heisenberg; the second is in general superpolynomial in \(N\). No fixed-coupling pinned spectral-statistics conclusion follows.

## 5. Exact Haar-2 is insufficient even as a full moment channel

There is a direct nonnative counterexample to an inference from any fixed degree of Haar twirl to growing genus. Put \(\mathcal V_r\) equal to the subspace of \(L^2(U(N),dH)\) spanned by the matrix coefficients of \(\rho_r\). It contains constants, is closed under complex conjugation (since the balanced representation is equivalent to its conjugate), and is invariant under left translations. Its dimension \(D\) is at most \(N^{4r}\). For an orthonormal basis \(f_1,\ldots,f_D\), let
\[
                 K_e(U)=\sum_j f_j(e)\overline{f_j(U)} .
\]
This real continuous reproducing kernel satisfies \(\int f(U)K_e(U)dH=f(e)\) for every \(f\in\mathcal V_r\), \(\int K_e=1\), and \(|K_e(U)|\le D\). Indeed the sum \(\sum_j|f_j(g)|^2\) does not depend on \(g\) by unitary invariance under translation; integration gives \(D\). The Cauchy–Schwarz bound follows, and a real basis is available by conjugation invariance. Consequently with \(p=(2N^{4r})^{-1}\),
\[
         d\mu(U)=(1-pK_e(U))\,dH(U)+p\,\delta_e(U)
\]
is a probability and its continuous density is everywhere at least \(1/2\). It reproduces exactly every coefficient of \(\rho_r\), hence the full degree-\(r\) balanced Haar twirl, not just \(\mathbb E|\operatorname{Tr}U|^{2r}\). But at degree \(s=2r+1\) the positive atom alone yields
\[
             \mathbb E_\mu|\operatorname{Tr}U|^{2s}\ge pN^{2s}=N^2/2 .
\]
For fixed \(r\), the Haar value is \(s!\) for \(N\ge s\). Taking \(r=2\) gives the impossibility of deducing even the tenth trace moment uniformly from an exact Haar-2 law. This comparison need not belong to the native dynamics and is not a counterexample to a future actual higher-degree estimate. It shows concretely why a strong relative genus transfer needs a higher-degree operator or appropriate class-trace input, not a rewording of the already recovered fourth-moment result.

## 6. Sources, required audits, and remaining task

Pinned native inputs (the common accessible snapshot is 55fa9da5d3592569ece1ffceb689dc223926c411):
- [TRACE-522: equivariant cover and compatible trace identity](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md), [TRACE-529: general-degree relative Schur proof](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_tensor_quantitative_mixing.md), [TRACE-528: degree-uniform polynomial Lie coercivity](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_bloch_polynomial_lie_coercivity.md). The degree-uniform gap here is inherited with a changed (unprojected) fibre count, not a new improved polynomial Lie estimate.
- [TRACE-1613: exact every-deck trace and sector transport at degree one](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md). Its fixed literal strength is different from the small \(\beta\) regime here. [TRACE-550: neutral two-copy polylog gap](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/hyperbolic_weyl_wrapped_strip_polylog_escape.md) does not supply an all-degree replacement for (2).
- [Collins–Śniady, *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*](https://arxiv.org/abs/math-ph/0402073); [Collins–Matsumoto, *Weingarten calculus via orthogonality relations: new applications*](https://arxiv.org/abs/1701.04493); [Nissim (2026), Lemma 3.18](https://arxiv.org/pdf/2502.15892), reviewed for the exact uniform all-genus geometric bound. No claim that these classical external results are new BGS mathematics.

Suggested finite guards (not reported as run in the current draft): use random nonnormal cyclic block matrices with unequal sector dimensions and several root-of-unity deck phases to replay the identity in §3, including orbit lengths not dividing \(m\). Test a noncommuting constant insertion against the generic resolvent norm estimate, avoiding the false power-trace step. Compare exact Haar degree-two and degree-three Wg entries from rational Gram inverses with the first monotone path coefficients, verifying signs and \(N^{-r-|\pi|}\) normalization. Suggested narrow Lean kernels: geometric tail (5), equal orbit cyclic trace under finite sums, positivity and reproduction of the abstract mixture in §5. These guards would not certify the analytic inherited Schur theorem or actual fixed-strength asymptotics.

**What remains necessary to recover a genuine Heisenberg growing-genus relative law.** Specify the predecessor's exact degree/genus-dependent observable and gauge. For this precise Wg notion, enough would be a higher-degree native same-return twirl estimate at \(m\asymp N\) of order \(o(N^{-2r+1-2G})\), uniformly over whatever \(r,G\) range is claimed (or a weaker appropriate absolute contraction bound for the specified diagrams). A class-character gap and a raw observable require different transfer arguments; proximity of each second tensor alone cannot establish this. The currently archived all-degree Schur gap and the two-copy finite uncertainty do not give that Heisenberg estimate. No unpublished proof has been reconstructed or certified through these results.
