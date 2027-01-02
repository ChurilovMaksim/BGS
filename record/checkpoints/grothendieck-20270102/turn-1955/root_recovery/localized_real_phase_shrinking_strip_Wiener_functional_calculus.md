# Localized real-phase functional calculus in a shrinking independent-date Wiener strip

**General analytic theorem, conditional native application.** This addresses the collective signed discrete-Weyl stationary localization, not an evaluation of the exceptional scalar. It avoids an exponentially costly fixed-strip norm of a high-power positive contact filter. The independent-date variables below have no probability law and need not be independent on the root support.

## 1. Statement

For each finite cyclic set of dates \(I\), write \(X=(X_t)_{t\in I}\in(\mathbb R/2\pi\mathbb Z)^{d|I|}\), with fixed d, and use the Wiener norm
\[
 \|f\|_{\rho}=\sum_{k\in\mathbb Z^{dI}}|\widehat f(k)|e^{\rho |k|_1}.
\]
All dimensions, exponents and constants below except |I| and the scale L are fixed. Let C_R be the union of the radius-R neighborhoods of at most a fixed number of distinguished dates, so d|C_R|\le C(1+R). Let P_R average the variables outside C_R (Fourier projection). Suppose finitely many phase angles
\[
 \phi_j(X)=\ell_j\cdot X+f_j(X),\qquad j=1,\ldots,s
\]
have integral linear characters supported in C_0 with bounded |ell_j|_1, and f_j are real on real X, with
\[
 \|f_j\|_{\rho_0}\le C,\quad \|(1-P_R)f_j\|_{\rho_0}\le C e^{-cR}                      \tag{1}
\]
for fixed positive rho_0,c,C, uniformly in I. The lift of the linear part is used only inside a periodic function. Assume H is 2pi-periodic in each of s angles and holomorphic on |Im w_j|<b/L for some fixed b>0, L>=2, with uniform sup there <= E_L. There are constants b_*,C_* independent of L and |I| such that
\[
 \|H(\phi_1,\ldots,\phi_s)\|_{b_*/L}
     \le E_L\exp[C_*\log^2(2+L)].                                             \tag{2}
\]
In particular H may be a Laurent polynomial of total degree O(L) and Fourier coefficient l1 norm O(L^C); then E_L=O(L^C). More importantly (2) also transfers **exponentially small analytic scalar filters** into a signed relative Wiener norm, even when the polynomial coefficients themselves are enormous. The exponential smallness must hold on the entire indicated complex angle strip, not merely pointwise only on some real roots.

## 2. Proof (finite active core + analytic tail Taylor expansion)

Let R=ceil(C_1 log(2+L)), increasing C_1 depending only on c,C,b so that ||f_j-P_R f_j||_{rho_0} <= b/(16sL). Write phi_j^0=ell_j X+P_Rf_j and e_j=f_j-P_R f_j. The core is real for real X. Its imaginary part at |Im X_t|<=a/L is bounded by (a/L)(|ell_j|_1+C'_rho0), because for the real Fourier series P_R f_j, the difference between evaluation at X=x+iy and its real value at x is bounded by |y|_infty sum |hat f(k)||k|_1 exp(|y|_infty|k|_1). The sum is bounded by the fixed-strip norm (1) with a fixed smaller strip; this bound does not grow with the number of dates. Choose a>0 fixed sufficiently small so |Im phi_j^0|<=b/(4L), even on |Im X|<=2a/L. The values of phi_j^0 modulo 2pi need no real bounds.

Apply the multivariable holomorphic Taylor expansion of H at phi^0 with increment e. By Cauchy in each angle variable on discs of radius b/(4L), the coefficient functions
\[
 G_\alpha(X)=\frac{\partial^\alpha H(\phi^0(X))}{\alpha!}
\]
are periodic in core X, holomorphic on |Im X|<2a/L, and sup bounded by E_L(4L/b)^{|alpha|}. Fourier coefficient contour-shift on the finite core gives
\[
 \|G_\alpha\|_{a/L}\le E_L(4L/b)^{|\alpha|}
       \left(\sum_{n\in\mathbb Z} e^{-a|n|/L}\right)^{d|C_R|}
 \le E_L(4L/b)^{|\alpha|}\exp[C_*\log^2(2+L)].
\]
The sum at equality of strip boundaries is justified by any smaller contour then a monotone limit. This finite-dimensional loss is independent of the total |I|. In the actual full-variable Wiener algebra, ||e_j||_{a/L} <= b/(16sL), so the series sum_alpha G_alpha prod e_j^{alpha_j} is absolutely convergent in that norm, with geometric factor <= (1-1/(4s))^-s. Its pointwise value on real X is H(phi(X)) by Taylor convergence and hence equals the desired Fourier function. Absorb the geometric factor. This proves (2). In the Laurent-polynomial case the stated E_L follows by direct summation from |exp(ik w)|<=exp(b|k|_1/L). A mere core truncation without the tail Taylor expansion would *not* preserve an exponentially small E_L; the full tail expansion here is essential.

## 3. Exact discrete contact filter and a strongly localized analytic guard

Let z_j=exp(i phi_j), d_j=z_j-1, D=sum_j(2-z_j-z_j^-1), and c=1-D/(4s). On real angles D=sum |d_j|^2 in [0,4s], c in [0,1]; as a Laurent polynomial c=1/2+(1/(4s))sum_j(z_j+z_j^-1) has nonnegative coefficients summing to one. For integer L>=1,
\[
 \chi_L=c^L,\qquad b_{L,j}=\frac{z_j^{-1}-1}{4s}\sum_{r=0}^{L-1}c^r,
 \qquad 1-\chi_L=\sum_j d_j b_{L,j}.                                         \tag{3}
\]
No denominator or nonvanishing hypothesis is present. The Laurent coefficient l1 norms of chi_L,b_L are <=1,L/(2s), respectively. Thus their full relative A_{a/L} norm is exp(O(log^2 L)), by (2). This is in contrast to the estimate exp(C tau L) obtained by raising a fixed-strip phase norm to L, which need not be polynomial for growing L.

Here is a further exact analytic guard with a genuinely small **signed** error, rather than a hard support cut justified only by positivity. For 0<delta<1/8, integer n, let
\[
 g_{n,\delta}(c)=\sum_{k\ge \lceil n(1-2\delta)\rceil}\binom nk c^k(1-c)^{n-k}.
\]
For real 0<=c<=1 this is a binomial upper-tail probability. For complex c=c(w) in the angle strip |Im w|<=a/(L+n), its distance from the real c(Re w) is <=C_s a/(L+n). Define u=|c|,v=|1-c|, p=u/(u+v). Then u+v<=1+C_s a/(L+n), |p-c(Re w)|<=C_s a/(L+n). The modulus of the complex sum for 1-g is at most (u+v)^n Pr{Bin(n,p)<ceil n(1-2delta)}. If c(Re w)>=1-delta and C_s a/(L+n)<=delta/4 and n delta>=4, then p>=1-5delta/4 and the cutoff is below np by at least n delta/2. Elementary Hoeffding gives the bound C exp(-c_0 n delta^2). If c(Re w)<1-delta, then |c(w)|^L<=(1-delta+C_s a/(L+n))^L<=exp(-L delta+C_s a). On the entire strip |g|,|1-g| bounded by (u+v)^n<=exp(C_s a). Consequently
\[
 \sup_{|\Im w_j|\le a/(L+n)}|\chi_L(w)(1-g_{n,\delta}(c(w)))|
     \le C\exp[-c_1\min(L\delta,n\delta^2)] .                         \tag{4}
\]
Apply (2) with scale L+n (take fixed a as b), obtaining
\[
 \|\chi_L(1-g_{n,\delta}(c))\|_{a_*/(L+n)}
 \le C\exp[-c_1\min(L\delta,n\delta^2)+C_*\log^2(2+L+n)].                  \tag{5}
\]
For delta=log^{-u}N (u>0 fixed), choose L,n sufficiently large fixed powers of log N, e.g. L=ceil(log^{u+2}N), n=ceil(log^{2u+2}N). Then (5) is O_B(N^-B) for every fixed B, at inverse-polylog strip. Both L,n grow under polynomial log; this holds without a fixed-strip coefficient bound of the majority. The analytic guard g is near zero at real c<=1-3delta by the same binomial tail inequality, and near one at real c>=1-delta. It is not a literal compact support; (5) is the appropriate signed removal of the complementary guard at the contact filter. The same proof with a fixed number of scalar derivatives of H follows by shrinking its angle-strip by a fixed fraction and Cauchy, costing powers of L+n, so every fixed derivative of the error is superpolynomially small in N.

## 4. Change of shifted roots and discrete summation by parts

If S(X) is a relative mark with A_rho bound and analytic displacement eta(X) has sup_t||eta_t||_{rho'}<=C/N, then for rho-rho'>2C/N the Fourier expansion proves
\[
 \|S(X+\eta)-S(X)\|_{\rho'}\le \frac{C'}{N(\rho-\rho')}\|S\|_\rho.       \tag{6}
\]
Here use ||exp(i sum k_t eta_t)-1||<= |k|_1 C/N exp(|k|_1 C/N), followed by sup_{x>=0} x e^{-a x} <=1/(ea). Evaluation at X+eta is periodic; the formula includes any smaller analytic real constant translations. Fixed differences in real parameters of size 1/N obey corresponding estimates if the coefficient mark has uniform derivative norms on that interval. Taking successive fixed fractions of the inverse-polylog strip at finitely many steps costs only exp(O(log^2 log N)) or fixed powers of log N.

For an exactly periodic finite-grid phase sequence E(k) and d_j(k)=E(k+e_j)/E(k)-1, identity (3) implies, for every amplitude A on that grid,
\[
 \sum_k E(k)A(k)=\sum_k E(k)\chi_L(k) A(k)
     +\sum_k E(k)\sum_j\{b_{L,j}(k-e_j)A(k-e_j)-b_{L,j}(k)A(k)\}.       \tag{7}
\]
This is the exact discrete divergence, with no approximated derivative or boundary term. The expression remains exact when grid steps relabel roots by a bijection and the phase ratios/marks are transported along that same bijection before subtraction; periodicity on the full finite labels must be proved, not assumed for a single chosen lift. If all relevant translations satisfy (6) (or a proved real-word finite-difference analogue for the actual history markers), iterate (7) J fixed times. Under a signed shifted-root bound O(N^C)||S||_{rho_N} at the shrinking strip, the noncontact remainder is O(N^{C-J+o(1)}) after fixed label and ordinary clock counts. Retained contact marks may be replaced by chi_L times the analytic guard g by (5), even in signed sums with O(N^C) such bounds. Each step uses the exact shifted-coordinate phase ratio; the high absolute frequency of E itself is **never** placed in the relative Wiener norm.

## 5. Native scope and unresolved invariants

In the actual BGS terminal pair, a one-grid translation response is O(1/N) in the cyclic relative Green inverse, hence it is natural to seek (1) for the phase increment after exact shifted-root relabeling: its bare piece is a character at a bounded number of terminal dates and the nonlinear connector correction has exponentially localized dependence on dates. The needed statement is dependence in the full independent-date A_rho norm after projecting out distant dates, not simply localization of the displacement sequence on actual roots. This dependence and the exact folding/deck periodicity must be checked from the actual corrected ordinary or literal W6 conventions; the theorem does not posit them as automatically valid. The shrinking-strip actual word estimate requires its own extension of 5d9ba97's explicit polynomial-in-N recurrence, plus exact literal ratio treatment for W6. The actual history functions may not be placed in fixed A norms; each real mark must be left in its physical operator word or expanded through a separately justified finite differential shift cost. Likewise the contact guard does not identify the resulting signed contact-only corrections with the exceptional cubic's independent inverse-join-history mark. Thus this functional calculus is a rigorous new way to permit large polylog contact filters and signed error removal if these native inputs are established; it is not a claim of J2 or full Sine2 universality.
