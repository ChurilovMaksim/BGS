# A square-root charged-cardinality threshold for unweighted void readout

Keep the original literal fixed \(41^n\) map, with \(\tau=10^{-80}\), the exact all-lap W6 orbit trace, and the sole common uniform unfolded origin \(X\). Here \(C=C_1(X)\) is the **unweighted** unit-window count, \(H_N=\Pr(C=0)\), and \(M=M_N\ge2\) is a deterministic integer bound for \(C\). In the native application one may use the established short-trace Fejér cap \(M=O(N/\log N)\) (TRACE113; explicitly used in TRACE1129). Choose \(M\) of order \(N/\log N\), not the possibly much smaller exact maximum. One may instead use \(M=N\) without invoking this cap. The results below do not compute \(H_N\) or the signed canonical complement.

**Theorem.** For any fixed \(B>0\), \(N^{-B}\le\epsilon<1/4\), the actual full primitive-cardinality coefficients \(B_j(\theta,1,X)\) of the physical counting marker determine \(H_N\), up to absolute error \(O(\epsilon)\), using infinitesimal jets of order at most
\[
 r=\left\lceil \frac{\sqrt M}{2}\log(2/\epsilon)\right\rceil
\]
 and only cardinalities \(0\le j\le r\). This holds at the ordinary two-radius smoothing scale \(a=N^{-B-3}\), with no uniform integrability hypothesis and no orbit randomization. Moreover \(r+1\) real marks suffice, with the explicit conditioning cost below. In particular for fixed accuracy the degree is \(O(\sqrt{N/\log N})\), instead of the \(N^2\)-scale cardinalities of the full parity shell reconstruction. The earlier quadratic readout TRACE2279 proves the order-two case, not this uniform growing-order statement.

There is an exact information-theoretic obstruction in the opposite direction: consider *all abstract laws* supported on \(\{0,\dots,M\}\) of mean exactly one. Any deterministic estimator using only moments through degree \(d\) with uniform absolute void error at most \(1/16\) must satisfy
\[
 d-1\ge \frac{\sqrt{M-1}}{4e\pi}.
\]
This holds even for nonlinear estimators and exact moments. Thus the general moment/cardinality approach has a sharp square-root degree threshold at fixed accuracy. The lower bound is for abstract laws (not a claim that arbitrary such laws occur on the native map). It is not a lower bound for arbitrary noninfinitesimal cardinality measurements.

## 1. Exact growing-order physical jets

As in the physical quadratic cardinality theorem (SHA 59af2c5ff4369822b7f9037c561f639426902aff1d7cff33929335f28c213e1d), let \(C_a\) be the actual two-radius smoothed count, \(\Phi=\pi(C_a-1)=\sum_\gamma v_\gamma(X)\), and
\[
 \mathcal E_\theta(z,X)=\lim_{D\to\infty}\prod_{d_\gamma\le D}
 [b_\gamma(\theta)+z(e^{i\theta v_\gamma(X)}-b_\gamma(\theta))],
 \qquad B_j=[z^j]\mathcal E_\theta .
\]
The two-radius kernel is nonnegative, so \(0\le C_a\le M\) and its normalized first moment is one; the exact count-sharpening estimate is \(\mathbb E|C_a-C|\le C_0 a\). These facts are those used in TRACE1129 and TRACE2279. At \(\theta=0\) each factor has value one, and its coefficient of \(z\) vanishes. For every finite \(N,a\), each \(B_j(\theta,X)\) is therefore divisible by \(\theta^j\) in its Taylor series at zero. This follows for finite products immediately, and for the actual all-lap product by the same locally uniform analytic limit as in TRACE2279; in detail its logarithm is \(iz\theta\Phi+O(|\theta|^2\sum_\gamma M_\gamma^2)\), with \(M_\gamma=\sup|v_\gamma|\) and \(\sum_\gamma M_\gamma^2\ll1+\log(N/a)\). The grouped linear sum is the actual signed trace; only the second-order remainder is absolutely summed. For each fixed \(N\) the identity holds for **every** finite derivative order. Thus
\[
 F_r(t,X)=e^{it/M}\sum_{j=0}^r B_j(t/(\pi M),X),
 \quad F_r^{(k)}(0,X)=i^k(C_a/M)^k,\quad 0\le k\le r.
\]
There is no loss through a hidden high-cardinality coefficient. This is simply the Taylor truncation of \(e^{it/M}\mathcal E_{t/(\pi M)}(1,X)=e^{it C_a/M}\) and holds uniformly in all actual marks.

The analytic control is also uniform in growing \(r\): on \(|t|\le\rho\) for a sufficiently small fixed \(\rho>0\), \(|z|\le2\), the logarithm bound is
\[
 C_1 \rho + C_1 \rho^2(1+\log(N/a))/M^2 =O_B(1).
\]
Here \(M\asymp N/\log N\), \(a=N^{-B-3}\); for the surviving \(N\)-independent small dimensions constants may be enlarged. The factors' logarithms use the near-one branch, as in TRACE2279. Consequently \(|B_j|\le C_B2^{-j}\) by Cauchy in \(z\), and \(|F_r|\le C'_B\) on the disk regardless of \(r\).

## 2. Bounded polynomial void filter

Write \(T_r\) for the Chebyshev polynomial \(T_r(\cos\vartheta)=\cos(r\vartheta)\). Define
\[
 P_r(c)=\frac{T_r((M+1-2c)/(M-1))}{T_r((M+1)/(M-1))}.
\]
Then \(P_r(0)=1\), \(|P_r(c)|\le1\) on \([0,M]\), and on \([1,M]\)
\[
 |P_r(c)|\le 2\exp(-2r/\sqrt M).
\]
Indeed the denominator is \(\cosh(r\,\operatorname{arcosh}((M+1)/(M-1)))\), and that inverse hyperbolic cosine is \(\log((\sqrt M+1)/(\sqrt M-1))\ge2/\sqrt M\), by the integral or series for \(\operatorname{artanh}\); on \([0,1]\) the numerator is between one and the denominator by monotonicity of \(\cosh\). Thus \(|\mathbb E P_r(C)-H_N|\le\epsilon\).

For completeness a self-contained derivative bound avoids any reliance on an additional approximation theorem. For any polynomial \(P\) of degree \(r\) on \([0,M]\) with sup norm \(S\), write \(q(\theta)=P(M(1+\cos\theta)/2)\), a degree-\(r\) trigonometric polynomial. By the maximum modulus principle applied to \(z^r q(\theta)\) and its reversed polynomial, \(|q(\theta+iy)|\le S e^{r|y|}\). Cauchy on the circle of radius \(1/r\) about a real \(\theta\) yields \(|q''|\le2er^2 S\). Since \(q'(0)=q'(\pi)=0\), \(|q'(\theta)|\le2er^2S\min(\theta,\pi-\theta)\). On \([0,\pi]\) the sine is at least \(2\min(\theta,\pi-\theta)/\pi\), so
\[
 \|P'\|_{\infty,[0,M]}\le 2\pi e r^2 S/M.
\]
The case \(r=0\) is trivial. Applying this bound and the physical smoothing estimate gives
\[
 |\mathbb E P_r(C_a)-H_N|\le\epsilon+ C_2 a r^2/M,
\]
hence \(O(\epsilon)\) on the stated range of \(\epsilon\).

Write \(P_r(c)=\sum_{k=0}^r p_k(c/M)^k\). The coefficient \(\ell^1\) norm is at most \(15^r\): the affine argument \((M+1-2M x)/(M-1)\) has coefficient \(\ell^1\) norm at most seven for \(M\ge2\), so the recurrence \(T_{j+1}=2x T_j-T_{j-1}\) gives the bound by induction, and the denominator is at least one. Therefore the exact finite-degree readout is
\[
 \int\sum_{k=0}^r p_k i^{-k} F_r^{(k)}(0,X)\,dX/N=\mathbb E P_r(C_a).
\]
All derivatives concern the original full signed coefficients, not a phase-averaged or comparison spectrum.

### Real finite marks and precision

Define \(\Delta_h^k F(0)=h^{-k}\sum_{\ell=0}^k(-1)^{k-\ell}\binom{k}{\ell}F(\ell h)\). If \(rh\le\rho/2\), repeated integration gives \(\Delta_h^k F(0)=\int_{[0,1]^k}F^{(k)}(h\sum u_i)d\mathbf u\), so
\[
 |\Delta_h^kF_r(0)-F_r^{(k)}(0)|\le C_B k h (k+1)!(2/\rho)^{k+1}.
\]
This uses Cauchy on the radius-\(\rho/2\) complex disk and the uniform bound in §1. The error in the readout is at most \(C_B' 15^r rh(r+1)!(2/\rho)^{r+1}\) after choosing \(\rho\le1\). Choose \(h\) positive to make this at most \(\epsilon\), for instance the minimum of \(\rho/(2r)\) and \(\epsilon/[C'_B15^r r(r+1)!(2/\rho)^{r+1}]\) with \(C'_B\) dominating the preceding constant. Only \(r+1\) real marks, each using all cardinalities at most \(r\), are needed. The price is severe: \(\log(1/h)=O_B(r\log(r+2)+\log(1/\epsilon))\), and a uniform additive error \(\eta\) in each \(F_r\) value can be amplified by at most \(15^r \max(1,2/h)^r\). This is an exact controlled readout, **not** a numerically cheap or uniformly stable sampling claim.

## 3. Sharp lower bound for arbitrary moment estimators at known intensity

For \(1\le q\le M\) let \(\mu_q=(1-1/q)\delta_0+\delta_q/q\). All laws on \(\{0,\dots,M\}\) of mean one are mixtures of these laws, using mixing weights \(w_q=q\Pr(C=q)\). Their moments of order \(k\ge1\) are \(\mathbb E C^k=\sum_q w_q q^{k-1}\), and void probability is \(\sum_qw_q(1-1/q)\).

Let \(\mathcal P_{d-1}\) be the real polynomial evaluations of degree at most \(d-1\) on integer points \(1,\dots,M\), and \(f(q)=1-1/q\). In this finite-dimensional normed space, the distance \(E=\inf_{R\in\mathcal P_{d-1}}\|f-R\|_\infty\) equals the worst indistinguishable void discrepancy divided by two. To see the lower, norm duality (or finite linear programming duality) yields a real signed vector \(\nu\) annihilating the polynomial evaluations, \(\|\nu\|_1=1\), \(\sum\nu_q f(q)=E\) when \(E>0\). Since constants are in the polynomial space, its positive and negative parts have masses \(1/2\). The two probability vectors \(2\nu^+,2\nu^-\) define count-law mixtures with identical moments through order \(d\) and void difference \(2E\). If \(E=0\) there is no obstruction. The converse follows by simply integrating any approximating polynomial. Thus even a nonlinear moment estimator cannot have smaller uniform error than \(E\).

Suppose an estimator of error at most \(\epsilon_0=1/16\) exists. Then some \(R\) of degree \(s\le d-1\) approximates \(1/q\) on all \(q=1,\dots,M\) to error \(\epsilon_0\) (subtract the approximant of \(f\) from one). Its values on the integer lattice are at most \(1+\epsilon_0\) in modulus and \(|R(1)-R(2)|\ge1/2-2\epsilon_0\). In the cosine coordinate on \([1,M]\), \(q(\theta)=R((M+1)/2+(M-1)\cos\theta/2)\), adjacent lattice nodes have angular separation at most \(\pi/\sqrt{M-1}\): use \(|\cos a-\cos b|\ge2((a-b)/\pi)^2\) for \(0\le a\le b\le\pi\). Cauchy's first-derivative estimate from the previous complex trigonometric argument gives \(|q'|\le e s S\), \(S=\|q\|_\infty\). With \(\kappa=e\pi s/\sqrt{M-1}\), if \(\kappa<1\) then
\[
 S\le1+\epsilon_0+\kappa S,
 \qquad 1/2-2\epsilon_0\le\kappa S.
\]
Thus \(\kappa\ge(1/2-2\epsilon_0)/(3/2-\epsilon_0)>1/4\). If \(\kappa\ge1\) that conclusion is automatic. This proves the claimed lower, including \(d=1\) which cannot meet the tolerance. The Chebyshev upper and this lower give matching square-root order for constant tolerance. No assumptions about physical realizability of the indistinguishable abstract laws or closeness of their actual primitive phases enter the lower.

## 4. Boundaries

The all-order infinitesimal reconstruction uses only the unchanged native coefficients and the known native Fejér cap. It is an informational compression of the measured void from charged-cardinality jets, not a new estimate of the actual signed interference or a proof of BGS. In particular a genuine uniform evaluation of the resulting growing collection of marked coefficients remains missing; retaining only fixed order makes no worst-case uniform void guarantee even given exact intensity. The super-Heisenberg endpoint cancellation TRACE1129 does not address these fixed-window jets. No limiting value of \(H_N\) or \(V_N\) is asserted.
