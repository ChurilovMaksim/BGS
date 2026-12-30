# Exact physical screened Ward loop operator: native trace split–join and secular resolvent identities

**Scope.** Companion to `screened_dipole_ward_full_dlr_and_weak_sine.md` (source SHA 2b5cdcac976aec0cdf311f7d15df3ce06c4ad25c59d7a6fa324e8cd392021619). For the actual literal $U_N$, these are finite exact formulas without eigenvector data or phase averaging other than the allowed common origin. They reduce the screened residual to an explicitly signed trace split–join expression or a mixed upper/lower secular field expression; the zero limit of the mixed expressions is not proved. In particular known marked split–join estimates (e.g. TRACE-876) do not evaluate the retained full expression. The circular log-gas polynomial loop equation itself is elementary prior algebra, not claimed novel. The screened wedge generation, exact resolvent closure and the location of the needed *mixed* native statistics are the useful features here.

## 1. Separable screened wedges generate the local identity

Let $u,v$ be smooth real periodic functions on the unfolded circle of length $N$, localized initially in a fixed bounded interval $J$. Write $S_b=\sum_j b(x_j)$ for the true common-origin linear spectral statistic. Let $G=G(x_1,\ldots,x_N)$ be a bounded permutation-invariant local scalar whose fibre derivatives in moved-label directions exist. A screened wedge is the field
\[
        f_i=G\,[S_v u(x_i)-S_u v(x_i)] .                              \tag{1}
\]
It has zero total displacement identically, even with repeated labels. Multipliers may include an indicator that the count in $J$ is a prescribed integer, and a smooth function of finitely many local linear statistics. As before all derivatives are fibre derivatives, and smooth compact support of $u,v$ inside $J$ provides the moving-label boundary guard. If $G$ is a fixed-count scalar, choose any global smooth representatives of the auxiliary linear-statistic functions agreeing with them in the fixed fibre after a small boundary cutoff; the bounded-exterior tests of the preceding theorem justify the subsequent boundary limit. This fixed-count formulation does not assert global smoothness across count changes for use in a phase-family mixed derivative.

These wedges span a $C^1$-dense family for the screened tests in the preceding theorem on each fixed-count fibre. Indeed that theorem represents an arbitrary field as a sum of boundary-safe antisymmetric pair coefficients $h(x_i,x_j;x_{\rm rest})$. On $\overline J^n$ each coefficient can be approximated in $C^1$ by a multivariate polynomial, e.g. by the usual tensor Bernstein approximation and its difference-quotient derivative convergence. Symmetrize in the spectator coordinates and antisymmetrize in the distinguished coordinates; these bounded finite projections preserve $C^1$ approximation. Multiplying by the product of a smooth one-coordinate cutoff of the two distinguished coordinates, equal to one on the support of the given pair coefficient, preserves the approximation and the boundary guard. The resulting polynomial symmetric in spectator coordinates is a polynomial in their first $n-2$ power sums by the elementary symmetric polynomial theorem/Newton identities (for $n=2$ there are none). Replace each spectator power sum by the full power sum minus the two distinguished powers. Expand and antisymmetrize the polynomial in those two distinguished variables. This writes each such pair component as a finite sum of
\[
 G(S_{b_1},\ldots,S_{b_d})\,[u(x_i)v(x_j)-v(x_i)u(x_j)] ,
\]
with the same cutoff on both $u,v$, and the scalar polynomial in the full power sums common to all moved labels. Summing over the other label gives (1). Counts are bounded on each guarded fibre, so all these polynomials and their first derivatives are bounded there. Distinct fibres are combined with their count indicators. The absolute tail and compact divided-difference estimates of §§1–2 of the preceding theorem then show continuity of Ward expectations in these fixed-fibre uniform $C^1$ approximations, uniformly for large $N$ under only local first-count uniform integrability. Thus verifying asymptotic zero for the screened wedge family suffices for its full screened test condition; no independent higher factorial-moment UI is introduced.

Define $k_N(d)=(\pi/N)\cot(\pi d/N)$ and the unweighted finite loop operator
\[
 {cal A}_N(u):=S_{u'}+2\sum_{i<j}k_N(x_i-x_j)[u(x_i)-u(x_j)],             \tag{2}
\]
where $u'$ differentiates the real unfolded coordinate. At coincidences use the continuous quotient extension. Direct differentiation and linearity of the pair interaction give the exact residual for (1):
\[
 \begin{split}
 {\cal W}_N(f)={}&G\,[S_v {\cal A}_N(u)-S_u {\cal A}_N(v)+S_{uv'}-S_{vu'}]\\
 &+\sum_i(\partial_i G)[S_v u(x_i)-S_u v(x_i)].                         \tag{3}
 \end{split}
\]
If $G=g(S_{b_1},\ldots,S_{b_d})$ on the guarded fibre, the last summand is
\[
 \sum_{a=1}^d(\partial_a g)(S_b)\,[S_v S_{ub_a'}-S_u S_{vb_a'}].         \tag{4}
\]
In particular for the physical positive determinant mark $G=e^{-S_\phi}=\det e^{-\phi(U_{N,s})}$ (functional calculus in angular coordinates, $U_{N,s}=e^{-2\pi i s/N}U_N$), it is $-G[S_v S_{u\phi'}-S_u S_{v\phi'}]$. This is an exact scalar trace/characteristic-functional expression, not a resampling-normalizer derivative. When evaluating the tail in the local test, keep the difference of the two terms $S_v{\cal A}_N(u)-S_u{\cal A}_N(v)$ together: their common far-field coefficient cancels by $S_v S_u-S_u S_v=0$. Each unbalanced loop separately has a different tail estimate.

## 2. The exact native trace loop, with the full split–join inside the residual

For $p_m=\operatorname{Tr}(U_{N,s}^m)$, including $p_0=N$ and $p_{-m}=\bar p_m$, put $e_m(x)=e^{2\pi i mx/N}$. A direct finite identity (first for distinct nodes, then by continuity) is
\[
 {\cal A}_N(e_m)=\frac{2\pi i}{N}\left(N p_m+\sum_{k=1}^{m-1}p_k p_{m-k}\right),\quad m\ge1,       \tag{5}
\]
with the conjugate identity for $m\le-1$ and ${\cal A}_N(e_0)=0$. To verify it, let $z_i=e^{2\pi i x_i/N}$. Since
\[
 \cot(\pi(x_i-x_j)/N)(z_i^m-z_j^m)
   = i(z_i+z_j)\sum_{k=0}^{m-1} z_i^{m-1-k}z_j^k,
\]
the sum over unordered pairs is $i[(N-m)p_m+\sum_{k=1}^{m-1}p_kp_{m-k}]$. Indeed the endpoint monomials contribute $(N-1)p_m$ and the doubled inner monomials contribute $\sum_{k=1}^{m-1}(p_kp_{m-k}-p_m)$ after ordered unequal-label summation. The $S_{e_m'}$ term adds $(2\pi i m/N)p_m$, yielding (5) with *N*, not $N-m$. Fourier series of smooth periodic functions pass termwise by absolute convergence, since for fixed $N$ (5) grows at most linearly in $m$ and the Fourier tails decay faster than any power for smooth functions. Hence (3)–(5) express the full required screened residual in actual power traces and local spectral scalar marks. Using smooth periodizations of fixed compact functions, their coefficients are $N^{-1}\widehat u(m/N)$: the principal frequencies are physical Heisenberg clocks, not the known logarithmic ramp.

For the unmarked wedge ($G=1$) the common-origin integral selects only opposite total Fourier frequencies. Define the real native loop discrepancy at the fixed pin, with *no origin* in its value,
\[
 D_{m,N}=N(|\operatorname{Tr}U_N^m|^2-m)+\Re\left(\overline{\operatorname{Tr}U_N^m}\sum_{k=1}^{m-1}\operatorname{Tr}U_N^k\operatorname{Tr}U_N^{m-k}\right).             \tag{6}
\]
Then the exact integrated unmarked wedge residual is
\[
 E_s{\cal W}_N(S_v u-S_u v)=\frac{4\pi i}{N}\sum_{m\ge1}(u_m v_{-m}-u_{-m}v_m)D_{m,N}.            \tag{7}
\]
For $u=e_m,v=e_{-m}$, (3) gives $(4\pi i/N)[N|p_m|^2+\Re(\bar p_m\sum_{k=1}^{m-1}p_kp_{m-k})-Nm]$; all terms have zero total frequency, and the term $-Nm$ comes exactly from $S_{uv'}-S_{vu'}$. For other nonopposite frequencies the average vanishes. This proves (7) by linearity. In particular for a real periodized smooth $u$ and $v=u'$, this reduces to the real, positive-weight signed combination
\[
                       E_s{\cal W}_N(S_{u'}u-S_u u')
   =\frac{16\pi^2}{N^4}\sum_{m\ge1} m\,|\widehat u(m/N)|^2 D_{m,N},                 \tag{8}
\]
where the hat on the right is the fixed underlying real-line function's transform, not the periodic coefficient. Verify the sign by $v_m=(2\pi i m/N)u_m$, so $u_m v_{-m}-u_{-m}v_m=-(4\pi i m/N)|u_m|^2$. The unmarked native residual thus needs the *combined* pair and third-clock split–join correction, not smallness of either absolute term separately. (7)–(8) alone give only unmarked wedge tests; the marked/count-conditioned family in §1 is essential for the full weak process conclusion. The unguarded $G=1$ fields may exceed the fibre count cutoff. We claim the finite identities for them; transfer to the earlier screened sufficient family requires a separate count-integrability approximation if using unbounded fields.

## 3. Closed resolvent form and an exact holomorphic obstruction

For complex $w$ off the real circle (use positive or negative imaginary height), put
\[
     r_w(x)=k_N(w-x),\qquad H_N(w)=S_{r_w}.
\]
These are the actual circular secular field with convention $H_N(w)=\frac\pi N\sum_j\cot(\pi(w-x_j)/N)$ (negative imaginary part for upper half-plane arguments). Unlike compact tests, $r_w$ is global; below the statements are exact finite identities, not claims about extending the weak transfer to every unbounded global field. The elementary trigonometric identities are
\[
 r'_w(x)=r_w(x)^2+(\pi/N)^2,\qquad
 k_N(x-y)[r_w(x)-r_w(y)]=r_w(x)r_w(y)+(\pi/N)^2,                    \tag{9}
\]
with the true divided-difference extension at $x=y$. The second identity follows by the cotangent difference formula and $\cos(A-B)=\cos A\cos B+\sin A\sin B$. Substituting into (2) gives the exact closed loop
\[
                       {\cal A}_N(r_w)=H_N(w)^2+\pi^2.                \tag{10}
\]
The constant is $N^2(\pi/N)^2$ from all ordered-label terms plus the self derivatives, not a surviving random contribution. In particular differences $r_w-r_{w_0}$ remove this constant exactly. Products entering (3)–(4) are also explicit functions of the same field evaluations and their derivatives. For example, with $w,z$ distinct modulo the period,
\[
        r_w(x)r_z(x)=k_N(w-z)[r_z(x)-r_w(x)]-(\pi/N)^2,              \tag{11}
\]
by $\cot A\cot B=\cot(A-B)(\cot B-\cot A)-1$. Differentiation in the complex arguments yields product formulas with squared factors, including $r'_w=-\partial_w r_w$, and repeated arguments use continuous derivatives. Thus wedge residuals built from any finite list of secular resolvent probes and smooth scalar functions of their linear statistics close into explicit expressions of the actual mixed analytic field (no eigenvectors, no unproved normality of an exterior contraction). The secular field can be computed without diagonalization by trace of the unitary resolvent, or by logarithmic derivative of its characteristic polynomial.

A crucial warning: the whole upper-only (or lower-only) holomorphic wedge residual is **identically zero for every spectrum**, before any dynamics. For $\Im w>0$, with common origin $s$ and disk variable $\lambda=e^{2\pi i s/N}$, the cotangent expansion shows
\[
 r_w(x_j-s)= -\frac{i\pi}{N}\left[1+2\sum_{m\ge1}e^{2\pi i m(w-x_j)/N}\lambda^m\right].          \tag{12}
\]
It is holomorphic beyond the closed unit disk, with constant term $-i\pi/N$ independent of the label and argument. Thus every wedge $S_v u_i-S_u v_i$ built from finite linear combinations of upper resolvents (including constants) has zero constant term: at $\lambda=0$ each $u_i,v_i$ is label-independent. The same holds for the diagonal divergence, since differentiation with respect to any eigenlabel of the constant term gives zero, and for the pair term because $k_N(x_i-x_j)$ is origin-independent; the removable collision version follows by continuity. Multiplication by any holomorphic scalar function $G$ of finitely many upper field arguments whose composition is holomorphic on a neighborhood of the closed disk preserves zero constant term and this diagonal-derivative property. Mean value proves the exact vanishing of the common-origin residual. The lower-only version follows by conjugation. This is not a Gibbs property and cannot distinguish even the exact clock. Using rational upper/lower probes together is not merely a technical approximation artifact: only mixed analytic data can evaluate the missing native loop relation. Pure holomorphic determinant/return identities, regardless of how exact, cannot suffice for the screened criterion.

## 4. Physical status

Equations (3)–(8) identify the missing finite estimate in the genuine W6 setting: for instance the actual full signed triangular calendar $N(|p_m|^2-m)$ must be combined with the actual complete signed three-clock product, including all repeated/merged periods and retained generic nonradical coefficients. The split–join identity is just the exact loop observable and does not prove that compensation. TRACE-876 gives a marked split–join cancellation and positive once-counted partners but explicitly does not evaluate the unmarked third moment; no subtraction of those tagged sectors supplies (6). The previous pure analytic Herglotz identities also cannot do so, by (12). The actual phase-family Ward identity TRACE-1963 would need both its score cancellation and local weighted pair/derivative comparison; the screened unweighted field does not null its unequal intensity Gram weights. These independent finite native dynamical estimates remain open. No result here asserts $D_{m,N}$ tends to zero individually, or declares the unmarked tests alone sufficient for BGS.
