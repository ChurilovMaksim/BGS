# Growing arithmetic relation width with full-period lags in the true winding sum

**Companion to BGS-TRACE-1860.** Growing full-period coefficient and arbitrary lag tests with finite-kernel price, explicit cap. Short span rank-two distinct-map compression and all-clock polynomial removal; not unrestricted high-order scalar sum.

Continue the literal setup, exact ordinary $W_m(a)$, 41-primary group $H_m$, and projector means of `native_sparse_lag_arithmetic_conditioning.md` (source SHA-256 `46547b754dfcce2a042b9bba16abd26f8d9f58814dd99a0698cd8e2eda6496a7`). The following upgrade uses the actual support-sensitive physical affinity and the integer carry recurrence; applying a Gibbs-concentration statement with a shrinking threshold and unspecified constants would not suffice.

Let $u_j$ be the cyclically centered lift of $L^j a$, $n_j=u_{j+1}-Lu_j$ and $\sigma_m(a)=\#\{j:n_j\ne0\}$. The all-period wide-strip estimate of `physical_arithmetic_radical_suppression_20261204.md`, (2), and its explicit all-period source check in `exceptional_template_all_clock_signed_tail_localization.md`, (P), give
\[
        W_m(a)\le C\exp(Cm/N^2-c_\tau\sigma_m(a)).                                    \tag{1}
\]
All constants are fixed by the actual pin, for sufficiently large odd $N$, all $m\ge1$. There is an absolute $C_G$ with
\[
        \sum_{j<m}d(L^ja)\le C_G\sigma_m(a).                                          \tag{2}
\]
Indeed $|n_j|_\infty\le4$. Use the bounded bi-infinite periodic solution of the hyperbolic linear recurrence: the stable component of $u_j$ is $\sum_{k\ge0} L^k\Pi_s n_{j-1-k}$ and its unstable component is $-\sum_{k\ge0}L^{-k-1}\Pi_u n_{j+k}$. Absolute convergence follows from the uniform $O(\lambda^{-k})$ bounds on the projected operators. Summing over one full period first with nonnegative absolute values, each translate has the same total kick magnitude. This yields (2), with no small-denominator, end-date or dimension factor. Half-open lift ties only change the choice of the bounded digits, not the identity. Conversely $\sigma_m(a)\le C\sum_{j<m}d(L^ja)$ since a nonzero digit has norm at least one and $\|L\|_\infty=7$; this converse is not required.

If a list of integer coefficients $P_j$ has $\sum_j|P_j|\le B$ and $P(L)a\in H_m\setminus\{0\}$, the orbit of $P(L)a$ has mean wrapped distance at least $1/82$ by the 41-adic last-order shift in the companion (the pure-primary orbit mechanism is prior TRACE680). Its mean is also at most $B m^{-1}\sum_j d(L^ja)$, for arbitrary lags since the distance is subadditive and the finite time law is stationary. Thus
\[
       \sigma_m(a)\ge m/(82 C_G B),\qquad
       W_m(a)\le C\exp(Cm/N^2-gm/B),\quad g=c_\tau/(82C_G)>0.                       \tag{3}
\]
Choose any fixed sufficiently small $\kappa>0$ depending only on the physical constants, so that $B\le\kappa N^2$ absorbs the first exponent in (3) into at most $gm/(8B)$. This explicit cap is void throughout the pre-Heisenberg range for the budgets below at sufficiently large $N$; it is retained for unrestricted very large $m$. No uniform-pressure perturbation theorem with a growing test list is tacitly assumed.

**Arbitrary lag positions; price by actual finite kernel.** For an integer $1\le B\le \kappa N^2$, put $A=m/B$. Allow **all** coefficient lists on $\mathbb Z/m$ of norm at most $B$, retaining those with $|\ker(P(L)|G_m)|\le e^{gA/8}$. Representatives of lags are immaterial on $G_m$. Let $\mathcal V$ be the union of $(H_m+K_P)\setminus K_P$ over the retained lists. Provided
\[
         B\log(2m+1)+2\log(2+m)\le gA/4,                                             \tag{4}
\]
one has $\sum_{a\in\mathcal V}W_m(a)\le C e^{-gA/2}$. Indeed there are at most $(2m+1)^B$ lists by padding ordered signed monomials, and each set has size at most $|H_m||K_P|\le C(2+m)^2 e^{gA/8}$. Now sum (3). For example budgets a sufficiently small fixed multiple of $\sqrt{m/\log(2+m)}$ are admissible whenever below the stated $N^2$ cap. At such budgets, every growing full-lag test is covered **simultaneously** at $O(e^{-c\sqrt{m\log(2+m)}})$ absolute error. All finite-lag positions including the far side of the period are allowed. For $P=X^s-1$, $K_P=G_{\gcd(s,m)}$ exactly by the Euclidean algorithm for the invertible $L$, so the kernel price can be significantly less than the unrestricted torus determinant at that chosen lag. If $P(L)$ vanishes identically on $G_m$ its contribution is always empty.

**Short span; budgets almost linear in the clock.** Suppose instead all exponents of $P$ belong, modulo $m$, to some translated interval of integer span $h$, still with coefficient norm $\le B$. Translating that interval to $[0,h]$ preserves every selected set, since $L$ is an automorphism preserving $H_m$. On the real torus any such matrix has integer entries bounded by $C B\lambda^h$ (the fixed $2$-by-$2$ map is real diagonalizable). The matrix lies in the rank-two integral module $\mathbb Z I+\mathbb Z L$, since $L^2=6L-I$. Writing it as $aI+bL$, the entries determine $a,b$ with $|a|+|b|\le C B\lambda^h$ (e.g. use one off-diagonal and one diagonal entry). Hence there are at most $C B^2\lambda^{2h}$ **distinct maps**, independent of how many terms represent them. A nonzero such map has nonzero determinant of magnitude at most $B^2\lambda^h$ by the two real eigenvalues; the zero map has no selected directions. Thus the whole union has size at most $C(2+m)^2 B^4\lambda^{3h}$. With a sufficiently large fixed $C_0$ and
\[
        3 h\log\lambda+4\log(1+B)+2\log(2+m)+C_0\le gA/3,                            \tag{5}
\]
the same total $O(e^{-gA/2})$ follows. Given any desired fixed $J>0$, one may allow $B\le b_J\min(N^2,m/\log(2+m))$ and $h\le b_J m/B$ with a sufficiently small fixed $b_J>0$, obtaining $\sum_{\mathcal V}W_m(a)\le C_J(2+m)^{-J}$. Adjust the constant for the finitely many $m$ where (5) may fail. This permits near-linear signed coefficient budget together with logarithmic span at its upper end, without multiplying by the vast number of polynomial representations. In particular at $m<N/4$ this is a real native bound even when the number of terms is unbounded, not a result conditional on an unproved bound for root moduli.

Either union can be tested by arbitrary absolute-unit masks and admits exactly the conditional finite Bloch readout in the companion for each admitted $P$. The harmonic total of the removed directions, the $1/m^2$ total and the Abel-weighted total are uniformly $O(1)$ without averaging the actual pin. For variable budgets with only polynomial remainder this gives corresponding boundary differentiability at a chosen order, **not** a common disk of holomorphic continuation beyond the unit circle: that stronger conclusion was for fixed budgets. This is genuinely partial. If $5\nmid m$ then $H_m=0$ and none of these relations remove a nonzero direction at that clock. Even when $5\mid m$, every purely prime-to-41 displacement is invisible to these tests; general near-matching four-root, unequal-period or corrected translated fields are not replaced by the one-body Fourier identity. These structural restrictions are not altered by the larger budgets.
