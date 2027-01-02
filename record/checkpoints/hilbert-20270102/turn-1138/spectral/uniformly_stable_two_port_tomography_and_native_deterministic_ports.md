# Polynomial-precision two-port reconstruction without a single gap hypothesis

Let $N\ge2$ and let $U$ be any deterministic unitary, multiplicities allowed. Two independent true complex Haar openings yield $N-1$ complex compression eigenvalues in each row. Suppose an observer is given only two unordered lists, each admitting a bijection to the corresponding true list within **absolute complex error $\delta$** in the unit disk, with no probabilistic restriction on the errors or their relation to the ports. Points initially outside the disk can be projected into it first. Use one common angular coordinate. This paper is an all-label noisy theorem; the exact two-port character/Blaschke identity is in the companion, and the separated-spectrum *shallow-only* coupon theorem uses substantially less data per port.

**Theorem.** For $0<\epsilon,\eta\le1/2$, there is an explicit estimator from these two lists which, with probability at least $1-\eta$, recovers the complete original closed angle multiset with maximum matched **radian-unfolded** error at most $\epsilon$, whenever
\[
                        \delta\le c\,\eta\epsilon^2/N^4.                 \tag{1}
\]
Absolute constants, all spectra, no a priori separation, no Vandermonde inversion, no exponential coefficient precision. If $\sigma^2=1-|\operatorname{tr}_N U|^2$ is bounded below (as for the true unheated native family at large odd $N$ by its maintained first-trace bound), the usual non-scalar estimator without fallback works already under
\[
       \delta\le c\min\{\epsilon^2/N^3,\ \eta\,\sigma\epsilon/N^{5/2}\}. \tag{2}
\]
A deterministic, observed-contrast version, an explicit fixed two-site port dictionary, and actual native closed-pulse witnesses are given below. The exponents in (1),(2) are upper accuracy requirements, not claimed optimal.

## 1. Stable extraction of the missing boundary phase

Radially clip observed compression eigenvalues to the closed disk of radius $1-\delta$ (for $\delta>0$); this costs at most an additional $\delta$ after projection to the unit disk. Denote the two new lists by $\widehat a_{i,\ell}$. On each compute the trace and determinant as sum and product of its points. By telescoping products of factors of modulus at most one, the individual sum and product errors are at most $2N\delta$. Let
\[
 r=\operatorname{Tr}C_2-\operatorname{Tr}C_1=s_1-s_2,\qquad
 b=\det C_1-\det C_2=\det U\,\bar r,
\]
where $s_i=\langle v_i,Uv_i\rangle$. These identities are exact by the complementary minor formula. When the observed $|\hat r|\ge 10N\delta$ the normalized estimate $\widehat{\det U}=\operatorname{phase}(\hat b/\overline{\hat r})$ has angular error
\[
       \operatorname{dist}_{\mathbb S^1}(\arg\widehat{\det U},\arg\det U)
                         \le C N\delta/|\hat r|.                         \tag{3}
\]
Indeed $|\hat b-(\det U)\overline{\hat r}|\le8N\delta$, so the relative unit directions lie on a chord disk of the indicated radius; increasing the fixed threshold gives any desired margin. This bound is a fully deterministic certificate from the recorded data.

For exactly TWO independent Haar directions we need a genuine small-ball estimate, not the use of a positive-probability fourth-moment estimate at arbitrary confidence. If $\sigma>0$, project the centered labels onto a real axis such that their uniform-label second moment is at least $\sigma^2/2$; write their real projections as $a_j$ with sum zero. The projected $r$ is the difference of two independent uniform-simplex linear functionals $\sum w_j a_j$, with exact variance $2\sum a_j^2/[N(N+1)]\ge\sigma^2/(N+1)$. It is a nonconstant real linear projection of uniform measure on the product of two simplices. Its density is symmetric and log-concave: the sections normal to that linear functional have $(2N-3)$-dimensional volumes whose $1/(2N-3)$ powers are concave by applying the ordinary Brunn--Minkowski inequality to pairs of parallel sections. Symmetry is exchange of the two simplices. For completeness an even log-concave probability density of variance $v$ and peak $M$ satisfies $M\le C/\sqrt v$. Let $l$ be the right endpoint of the level set $f\ge M/e$. Then $l\le e/(2M)$; beyond $l$ log-concavity bounds $f(x)\le M e^{-x/l}$ (trivial when the support ends there), so $v\le C M l^3\le C/M^2$. Consequently
\[
     \Pr(|r|\le h\,\sigma/\sqrt{N+1})\le C h\quad(0<h\le1).             \tag{4}
\]
No Gaussian approximation or assumption that the complex variable has a two-dimensional density: a collinear two-eigenvalue input is covered. With probability at least $1-\eta$, $|r|\ge c_0\eta\sigma/\sqrt N$, with a fixed sufficiently small $c_0$.

## 2. A stable comparison of all winding-level roots

For an interior disk point define its unwrapped, degree-one boundary phase
\[
        \phi_a(t)=t+2\arg(1-ae^{-it}),\qquad -\pi/2<\arg(1-ae^{-it})<\pi/2.
\]
It is nondecreasing (derivative the Poisson kernel), and $\phi_a(t+2\pi)=\phi_a(t)+2\pi$. For a row $a=(a_1,\ldots,a_{N-1})$ put $\Phi_a(t)=t+\sum_j\phi_{a_j}(t)$. Its extra linear term gives $\Phi_a(t')-\Phi_a(t)\ge t'-t$ for $t'\ge t$ even if the opening is very ill-conditioned. With $p=(-1)^N\det U$, the true (or predicted) paraorthogonal roots are the successive real levels $\Phi_a(t)=\arg(-p)+2\pi m$, by $P=zQ+pQ^*$ for $Q(z)=\prod(z-a_j)$. Use the same rule with the measured row and estimate (3) for the non-scalar estimator. In particular it may be evaluated by monotone bisection on unwrapped phases rather than noisy expanded polynomial coefficients.

Suppose two lists of **interior** disk points match at distance $\Delta$. For $0<L\le1/8$ and any $t$, each factor admits its own point $v_j\in[t,t+2L]$ with $|e^{iv_j}-a_j|\ge cL$: the endpoints of this short arc themselves have chord distance comparable to $L$. If $\Delta\le cL/2$, the canonical arguments for the two factors at that point differ by at most $C\Delta/L$. This follows along the line between $1-a_j e^{-iv_j}$ and $1-\widehat a_j e^{-iv_j}$ in the right half-plane, which stays at distance $\ge cL/2$ from zero. By monotonicity on each side,
\[
 \phi_{\widehat a_j}(t)\le\phi_{\widehat a_j}(v_j)
             \le\phi_{a_j}(v_j)+C\Delta/L
             \le\phi_{a_j}(t+2L)+C\Delta/L.
\]
Apply the same reasoning on $[t-2L,t]$ for the lower bound. **It is not necessary to choose a common nonsingular point for all factors.** Summing gives
\[
 \Phi_a(t-2L)-CN\Delta/L
       \le\Phi_{\widehat a}(t)\le\Phi_a(t+2L)+CN\Delta/L .
\]
Compare using the same level index $m$ and any pair of real phase representatives with angular difference $\gamma\le\pi$. Since $\Phi_a^{-1}$ is 1-Lipschitz, the corresponding consecutive roots match to RAW angular error $2L+CN\Delta/L+\gamma$. Choose $L$ a fixed multiple of $\sqrt{N\Delta}$ when $N\Delta$ is sufficiently small. If the true list includes protected boundary points, first move every true $a_j$ to $(1-h)a_j$, holding $p$ fixed. The resulting paraorthogonal polynomials converge coefficientwise at fixed $N$ to the exact polynomial (including its dark roots); their root multisets converge counting multiplicity. Apply the just-proved comparison with $\Delta+h$ and then let $h\downarrow0$. This limit invokes no quantitative polynomial-root estimate. We conclude the deterministic, noise-adversarial bound
\[
 d_{\max,\mathrm{unfolded}}\le C N\sqrt{N\delta}+C N^2\delta/|\hat r|    \tag{5}
\]
whenever the empirical contrast passes the fixed threshold, with constants absorbing clipping. A scalar with vanishing phase contrast is handled next.

## 3. Uniform fallback even when all labels nearly coincide

For (2), (3)--(5) and the good event of (4) give (2) directly. For a completely uniform decoder use the observable threshold $T=c_1\eta\epsilon/N^2$ with absolute $c_1>0$ sufficiently small compared with $c_0$. If $|\hat r|>T$, (1) ensures $T\ge10N\delta$ and makes both terms of (5) at most $\epsilon$ in sum after choosing $c$ small. If $|\hat r|\le T$, (4) implies $\sigma\le (T+4N\delta)\sqrt N/(c_0\eta)\le c_2\epsilon/N^{3/2}$, where $c_2$ can be made arbitrarily small. For a scalar this holds outright. Every original $\lambda_j$ lies within $\sqrt N\,\sigma$ of $\operatorname{tr}_N U$ by the exact variance identity. Every true compression eigenvalue lies in the same disk because it is a numerical-range point of the original normal matrix (evaluate on a compression eigenvector). Thus any measured row point and every original eigenvalue differ by at most $2\sqrt N\,\sigma+2\delta$. This small chord disk is far from zero; return $N$ copies of the argument of any one such observed point. Its maximum unfolded angular error is at most $\epsilon$. No decision requires knowing $\sigma$, original weights or the minimum gap.

## 4. A deterministic physical library, and certified truly native pulse choices

The phase-certificate argument (3),(5) uses **no randomness** once two observably contrasting spectra are supplied. There is also a fixed elementary $O(N^2)$ probe dictionary for any prescribed basis $(e_j)$: use its coordinate rays and the two-site states $(e_j\pm e_k)/\sqrt2,(e_j\pm i e_k)/\sqrt2$, $j<k$. For every non-scalar $U$ the dictionary contains two directions with Rayleigh contrast at least $c\sigma/\sqrt N$. Indeed the Frobenius square of $U-\operatorname{tr}_N U\,I$ is $N\sigma^2$, hence some centered matrix entry has modulus at least $\sigma/\sqrt N$. If diagonal, a difference of two diagonal values attains at least this magnitude since the center is their average. If off-diagonal, differences for the two sign pairs give $U_{jk}+U_{kj}$ and $i(U_{jk}-U_{kj})$, one at least $|U_{jk}|$. Selecting the largest observed trace contrast in the library preserves this lower bound up to the $O(N\delta)$ errors. These are deterministic coordinates and two-site superpositions, **not asserted** to each be available as a literal closed translated word.

A separate genuinely native conclusion follows on $41^n$ using the actual closed subpower pulse from TRACE-2011, §1 equation (2), based on TRACE-2006: for every fixed balanced degree $j$, the moment tensor differs from Haar by $O_{j,A}(N^{-A})$ in operator norm for any fixed $A$. For any fixed deterministic initial ray and a fixed input with $\sigma\ge c>0$ (including the literal native map), choose the real projection $a$ used above. Its second and fourth single-state Rayleigh moments under the actual pulse agree with the corresponding Haar ones up to $O_A(N^{-A})$. To see why operator-norm tensor error is sufficient, pair the fixed input tensor with the vectorized observable tensor of squared HS norm at most $C_jN^j$ since the observable operator norm is bounded; any polynomial factor is absorbed by the available errors. For two independent actual pulses, the expansion through degree four of the real Rayleigh difference has the matching moment bounds. The Paley--Zygmund calculation of the exact two-port theorem then implies uniformly positive probability of an observable contrast $c'/\sqrt N$, up to adjusting constants for sufficiently large $N$. It is **not** legitimate to transfer the continuous-Haar small-ball estimate (4) to a discrete design without such a separate argument.

Thus among $O(\log(1/\eta))$ independent pairs of authentic short closed pulses there is, with probability at least $1-\eta$, a pair giving the deterministic noise certificate (5) with contrast $\gtrsim N^{-1/2}$ at the required input accuracies. Operators are never modified when choosing the two diagnostic directions. Taking $O(\log N)$ pairs makes failures summable on $41^n$, so their selected pair may be frozen under any coupling across dimensions. Equivalently a truly native successful pair **exists** at each sufficiently large native size, selectable by the observable trace contrast by enumeration of the finite allowed pulse support (no claim of an efficient search over all words). The $O(N^2)$ explicit two-site dictionary and the existential/finite-trial native closed-pulse selection are distinct. Neither gives a universal predetermined pair independent of all possible spectra, nor an estimate on the actual native unheated Sine or signed pair law.
