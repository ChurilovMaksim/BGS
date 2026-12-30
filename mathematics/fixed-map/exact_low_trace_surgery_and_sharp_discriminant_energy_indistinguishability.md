# Exact low-clock spectral surgery and its full discriminant cost: microscopic-law and sharp-energy indistinguishability

**General finite theorem.** Take any simple multiset of \(N\) circular points \(z_j=e(x_j)\), \(x_j\in\mathbb R/\mathbb Z\), \(e(x)=\exp(2\pi ix)\), \(p_m=\sum_jz_j^m\) (unnormalized) and \(D=N\log N-\log|\operatorname{Disc}\prod_j(z-z_j)|\). Let \(1\le H<N/2\) and prescribe arbitrary complex target powers \(t_1,\ldots,t_H\). Put
\[
 A=\max(1,\max_{1\le m\le 2H}|p_m|),\qquad B=\max_{1\le m\le H}|t_m-p_m|/m,\qquad W=1+A+B .
\]
There are absolute constants \(c,C>0\). If \(H^3 W/N\le c\), there exists an increasing smooth circle diffeomorphism \(\Phi(x)=x+u(x)/N\), with \(u\) a real trigonometric polynomial of degree at most \(H\), such that:
\[
 \sum_j u(x_j)=0,\quad\ \sum_j e(m\Phi(x_j))=t_m\ (1\le m\le H),
 \quad\|\Phi'-1\|_\infty\le C H^2 B/N=:\epsilon<1/2.                              \tag{1}
\]
In particular the determinant and every prescribed complex power sum are fitted **simultaneously exactly**, simplicity is preserved, and all initial elementary coefficients determined by those powers are fitted. The transformed discriminant deficit \(D'\) obeys the precise low-frequency cost law
\[
 \boxed{\quad D'-D=\sum_{m=1}^H\frac{|t_m|^2-|p_m|^2}{m}
                          +O(H^6 W^3/N).\quad}                                  \tag{2}
\]
The remainder is absolute and requires **no minimum gap or occupancy estimate**, even for nearly coincident points. If the starting spectrum has multiplicities instead, (1) still holds and preserves them; the difference of the two infinite discriminants in (2) is not asserted.

Under one common uniform origin, the count vectors of the old and new unfolded point processes in any finite collection of intervals \((a_i,b_i]\) admit a coupling in which
\[
 \Pr(\text{any count differs})\ \le\ C\epsilon\Big(1+\sum_i(|a_i|+|b_i|)\Big).         \tag{3}
\]
Thus every fixed-window weak point-process law is invariant along sequences with \(\epsilon\to0\), regardless of the initial weak law or count tails. There is also uniform comparison of fixed-size vectors with endpoints \(o(1/\epsilon)\).

For subpower \(H,W=N^{o(1)}\), the absolute error in (2) is \(N^{-1+o(1)}\), and \(N^{-1}(D'-D)\to0\). At the \(\sqrt N\) scale even a leading \(D'/N-D/N\) can be prescribed by low modes without affecting fixed-window weak laws (precisely §5). These are general comparison spectra made by a commuting spectral reparametrization, not a physical perturbation theorem for the fixed map.

**Native sharp indistinguishability consequence.** For the original all-odd fixed-coupling matrices \(U_N\), there exist two deterministic simple *comparison* families at every large odd \(N\) with all three of the following properties:
* their determinants are exactly \(\det U_N\);
* their actual complex powers \(p_m\) are exactly \(\operatorname{Tr}U_N^m\) for every \(1\le m\le H_N\), where \(H_N\) can be any prescribed \(O(\log\log N)\), or \(\lfloor c_0\log N\rfloor\) for sufficiently small absolute \(c_0>0\);
* both satisfy \(D_N/N\longrightarrow1-\gamma\), the sharp necessary sine-process discriminant density (\(\gamma\) Euler's constant).

One comparison family converges to Sine₂; the other converges to a shifted two-periodic unequal-gap crystal, which is not Sine₂. The single uniform origin is the only randomness in either final sequence. They exactly share the literal dimension echo's entire short-clock data when it occurs, but are not the literal native map and cannot decide its actual weak law. Even the sharp discriminant *value*, without scale control or more microscopic data, does not repair this insufficiency. This strengthens the previously proved special near-clock exact-prefix repair in native_sharp_unit_void_band_bound_and_unique_cluster_mechanism.md and its logarithmic-cost companion: the present surgery acts on arbitrary spectra satisfying the indicated moment cap, determines the full discriminant change to absolute vanishing error at subpower scales, and allows matching the native prefix and sharp sine energy with two genuinely different weak laws. No new priority claim on generic moment-inverse methods or on the sine energy constant.

## 1. Exact nonlinear moment inverse preserving the determinant inside the parameterization

Work in the real Banach space \(\mathbb C^H\) with the sup norm, and for \(v\in\mathbb C^H\) put
\[
 \widetilde u_v(x)=\frac{1}{2\pi i}\sum_{\ell=1}^H
                 [v_\ell e(-\ell x)-\bar v_\ell e(\ell x)],\qquad
 u_v(x)=\widetilde u_v(x)-\frac1N\sum_j\widetilde u_v(x_j).
\]
These functions are real. Centering is done **inside** the parameterization, not after power fitting, so \(\sum_j u_v(x_j)=0\) exactly and
\[
 \|u_v\|_\infty\le C H\|v\|_\infty,\qquad
 \|u_v'\|_\infty\le H(H+1)\|v\|_\infty .
\]
The constant subtracted has magnitude at most \(HA\|v\|_\infty/(\pi N)\). For \(1\le m\le H\), define
\[
 G_m(v)=\frac1m\sum_j e(mx_j)[\exp(2\pi i m u_v(x_j)/N)-1].
\]
The linear part before centering is
\[
 \frac1N\sum_{\ell=1}^H[v_\ell p_{m-\ell}-\bar v_\ell p_{m+\ell}],
\]
where \(p_{-k}=\bar p_k\) and \(p_0=N\). It equals \(v_m\) plus an off-diagonal error of norm when divided by \(\|v\|_\infty\) at most \(2HA/N\). The extra constant-centering term \(-2\pi i p_m (\sum_j\widetilde u_v(x_j)/N)/N\) costs at most \(2HA^2/N^2\le2HA/N\), since \(A\le N\).

For real \(s,t\), \(|(\exp(is)-1-is)-(\exp(it)-1-it)|\le \max(|s|,|t|)|s-t|\), by integrating the derivative \(i(e^{ix}-1)\) on the real segment. Therefore on a ball \(\|v\|_\infty,\|w\|_\infty\le R\) the nonlinear remainder in \(G_m(v)-G_m(w)\) after dividing by \(m\) as in its definition is at most \(C H^3 R\|v-w\|_\infty/N\), uniformly in \(m\). Thus
\[
 \operatorname{Lip}(G-I)\ \le C(HA+H^3 R)/N.                                      \tag{4}
\]
Let \(b_m=(t_m-p_m)/m\), so \(\|b\|_\infty=B\). If \(B=0\) use the identity. Otherwise take \(R=2B\); the hypothesis with \(c\) sufficiently small makes the displayed Lipschitz constant \(\le1/2\). Since \(G(0)=0\), the map \(v\mapsto b-[G(v)-v]\) is a contraction of the closed ball of radius \(2B\) into itself. Its unique fixed point there satisfies \(G(v)=b\) and
\[
 \|v-b\|_\infty\le C(HA B+H^3B^2)/N.                                             \tag{5}
\]
Use \(u=u_v\). Its derivative bound makes \(\Phi\) a diffeomorphism: the lift has degree one and positive derivative. It keeps roots distinct and its determinant factor is exactly \(e(\sum_j u(x_j)/N)=1\). This proves (1); Newton's finite identities give the initial elementary coefficients.

## 2. The exact cotangent identity in the first variation

Let \(f(s)=-\log|2\sin(\pi s)|\) off the integers. In the ordered-pair convention \(D=N\log N+\sum_{i\ne j}f(x_i-x_j)\). Choose the shorter signed lift \(d=x_i-x_j\) with \(0<|d|\le1/2\) (either sign at the tie) and put \(\Delta=(u(x_i)-u(x_j))/N\). Periodicity and the derivative bound on \(u/N\) give \(|\Delta|\le\epsilon|d|\). The segment \(d+\theta\Delta\), \(0\le\theta\le1\), has \(|d+\theta\Delta|\) between \((1-\epsilon)|d|\) and \((1+\epsilon)|d|\le3/4\). Its sine modulus is bounded below by \(c'|d|\) for an absolute \(c'>0\); this handles the seam and the antipodal tie uniformly. Taylor's theorem for
\(f'=-\pi\cot\pi s\), \(f''=\pi^2\csc^2\pi s\), \(|f'''|\le C'|\sin\pi s|^{-3}\) gives a remainder bounded by \(C'\epsilon^3\) per ordered pair. Hence
\[
 D'-D=\mathcal T_1+\mathcal T_2+O(N^2\epsilon^3),
\quad
 \mathcal T_1=-\frac{\pi}{N}\sum_{i\ne j}(u_i-u_j)\cot\pi(x_i-x_j),\quad
 \mathcal T_2=\frac{2\pi^2}{N^2}\sum_{i\ne j}\frac{|u_i-u_j|^2}{|z_i-z_j|^2}.
                                                                                  \tag{6}
\]
There is no gap denominator in the remainder.

For \(\ell>0\) use the exact finite polynomial identity
\[
 P_\ell(z,w)=\frac{(z^\ell-w^\ell)(z+w)}{z-w}
        = z^\ell+w^\ell+2\sum_{a=1}^{\ell-1}z^{\ell-a}w^a .                       \tag{7}
\]
Its diagonal value is \(2\ell z^\ell\), so summing over **ordered distinct pairs** gives
\[
 \sum_{i\ne j} P_\ell(z_i,z_j)= 2(N-\ell)p_\ell+
                                2\sum_{a=1}^{\ell-1}p_a p_{\ell-a}.              \tag{8}
\]
The cotangent is \(i(z_i+z_j)/(z_i-z_j)\); the negative mode is the conjugate of the corresponding cotangent expression, and the constant term of \(u\) cancels. Inserting the positive coefficient \(-\bar v_\ell/(2\pi i)\) and negative coefficient \(v_\ell/(2\pi i)\) in (6) accordingly yields exactly
\[
 \mathcal T_1=\frac{2}{N}\Re\sum_{\ell=1}^H\bar v_\ell
                    [(N-\ell)p_\ell+\sum_{a=1}^{\ell-1}p_a p_{\ell-a}].
\]
Since \(\|v\|_\infty\le2B\), this is \(2\Re\sum_\ell\bar v_\ell p_\ell\) plus an absolute error \(O(H^2 B(A+A^2)/N)\). This cancellation is the reason an estimate by the naive \(N^2\epsilon\) would be much too large. It retains all pairs, no truncation by distance.

## 3. Quadratic variation is the harmonic half-derivative energy

The Laurent polynomial \((u(z)-u(w))/(z-w)\) has frequencies in \([-H,H]\) in each circle variable and coefficient \(\ell^1\) norm at most \(C H^2B\). For positive powers use the geometric difference quotient; for negative powers use \(z^{-\ell}-w^{-\ell}=-(z^\ell-w^\ell)/(z^\ell w^\ell)\). Its constant term in \(u\) cancels. Consequently the function
\[
 Q(z,w)=|(u(z)-u(w))/(z-w)|^2
\]
extends continuously to the diagonal, has integer Laurent frequencies in \([-2H,2H]^2\), and coefficient \(\ell^1\) norm \(\le C H^4B^2\). These facts do not use point separation. With \(\mu=N^{-1}\sum_j\delta_{z_j}\), every nonconstant monomial \(z^a w^b\) in this support has \(\mu\otimes\mu\) integral of modulus at most \(A/N\), since one of \(a,b\) is nonzero and the other normalized coefficient has modulus at most one. Subtract the diagonal, of contribution at most \(\|Q\|_\infty/N\). This proves
\[
 \left|N^{-2}\sum_{i\ne j} Q(z_i,z_j)-\int Q(z,w)\,dz\,dw\right|
                  \le C H^4 B^2(A+1)/N,                                        \tag{9}
\]
where \(dz,dw\) are normalized Haar circles.

By integrating the common rotation first, the Haar integral contains only equal Fourier grades of \(u\). For each nonzero integer \(\ell\), the integral of
\(|e(\ell x)-1|^2/|e(x)-1|^2\) on the circle is \(|\ell|\): it is the squared \(L^2\) norm of the finite geometric polynomial (for negative grades use modulus). Therefore
\[
 2\pi^2\int Q(z,w)\,dz\,dw
    =2\pi^2\sum_{\ell\ne0}|\ell|\,|\widehat u(\ell)|^2
    =\sum_{\ell=1}^H \ell |v_\ell|^2.                                            \tag{10}
\]
Restoring \(\mathcal T_2\) by (9) and the cubic remainder in (6), and using \(\epsilon\le C H^2 B/N\), gives
\[
 D'-D=2\Re\sum_{\ell=1}^H\bar v_\ell p_\ell+\sum_{\ell=1}^H\ell|v_\ell|^2
   +O\!\left([H^2 B(A+A^2)+H^4 B^2(A+1)+H^6 B^3]/N\right).
\]
The replacement \(v=b=(t-p)/m\) costs at most \(C(H A+H^2 B)\|v-b\|_\infty\), bounded by \(C H^6 W^3/N\) using (5). Finally
\(2\Re(\bar b_\ell p_\ell)+\ell|b_\ell|^2=(|t_\ell|^2-|p_\ell|^2)/\ell\).
This proves (2) with the asserted polynomial error.

## 4. Count-law transport with a single origin

Let \(X\) be uniform and first use \(Y=\Phi(X)\) as the new origin. Its pushforward law differs in total variation from uniform by at most \(\frac12\int|\Phi'-1|\le\epsilon/2\) (change variable by \(\Phi\)). Choose lifts of the endpoints \(a,b\) in unfolded units. The preimage of the new endpoint \(Y+a/N\) differs from \(X+a/N\) by at most \(2\epsilon|a|/N\), because the map and its inverse are Lipschitz with derivatives within multiplicative \(1+O(\epsilon)\) of one and agree at the origin. The same holds for \(b\). Thus a count difference can occur only if an old spectral point, using periodic copies, lies in the two strips around these old endpoints of respective half-widths \(2\epsilon|a|,2\epsilon|b|\) in unfolded units. The expected number there is at most \(4\epsilon(|a|+|b|)\), because the common-origin intensity is exactly one, independent of spectral arrangement. The union bound over the intervals, followed by maximal coupling of \(Y\) to Haar, proves (3). No point pairing by probability weights or independent origins is used. Convergence of all fixed bounded interval count vectors suffices for weak convergence, since constant intensity gives tightness on compact windows and stationary finite-intensity limits have no points at deterministic endpoints.

## 5. Sharp regime and fixed-map comparison families

For \(H,W=N^{o(1)}\), the right-hand harmonic sum in (2) has absolute magnitude \(N^{o(1)}\), since \(|p_m|\le A\), \(|t_m|\le A+HB\), and its error is \(N^{-1+o(1)}\). Thus \(D'/N-D/N\to0\). If instead \(H\) is fixed, \(A=o(\sqrt N)\), \(t_1=s\sqrt N\) for fixed complex \(s\), and all other targets unchanged, (2) has error \(O(N^{1/2})\) and \(D'/N-D/N\to |s|^2\) with \(\epsilon=O(N^{-1/2})\). The exact normalized discriminant density can thus increase by an arbitrary prescribed nonnegative constant at fixed microscopic law. This is the \(\sqrt N\) scale for a single low trace, not a claim about a high-band atom.

Now apply TRACE-113, the literal uniform trace cap \(|\operatorname{Tr}U_N^m|\le C_0 a_*^m\) for all sufficiently large odd \(N\) and all \(m\ge1\), fixed \(1<a_*<\sqrt\lambda\). For \(H_N=O(\log\log N)\) the native prescribed target powers are subpower. The argument also permits \(H_N=\lfloor c_0\log N\rfloor\) with \(0<c_0<1/(10\log a_*)\): if the comparison starting moments \(A\) are subpower, then \(B\le O(N^{c_0\log a_*})\), the error in (2) is \(o(1)\), and the harmonic cost is \(o(N)\). Even using the actual native spectrum as the starting spectrum for surgery with this range of \(H_N\) is allowed, as \(A\le C_0 a_*^{2H_N}\le C_0 N^{2c_0\log a_*}\) gives the same absolute-error regime. At logarithmic clocks these are power bounds, not asserted subpower bounds.

For a simple baseline with Sine₂ weak law and \(D/N\to1-\gamma\), use the deterministic selection from CUE in the sharp weak-Sine discriminant density theorem (source native_discriminant_count_energy_sharp_sine_floor.md, independently audited, SHA 8dba8ea9d14e012d54fab331459d4357e39cb696fb5c5be64e6a48f2baffb97d). Recall its selection proof: for each fixed finite set of compact Laplace tests, the spatial common-origin average of a CUE sample has variance \(O(1/N)\) by the negative covariance of disjoint-support determinantal Laplace factors (positive block determinant inequality), and expectation tending to the sine determinant. The mean nonnegative energy \(D/N\) tends to \(1-\gamma\), so for any \(\delta>0\) the event \(D/N\le1-\gamma+\delta\) has positive lower probability. Add the event \(\max_{m\le 2H_N}|p_m|\le(\log N)^2\); its probability tends to one by the exact CUE identity \(\mathbb E|p_m|^2=m\) for \(m\le N\) and the union bound \(O(H_N^2/(\log N)^4)\). A finite-tests intersection has positive probability; diagonalize as \(\delta\downarrow0\) and increase the convergence-determining tests. The sharp necessary lower bound for weak Sine₂ then gives the opposite inequality on \(D/N\). Choose deterministic realizations, simple with probability one. This adds the short-moment cap to that theorem's construction without claiming any new CUE energy evaluation.

For an explicitly different simple baseline on odd \(N=2K+1\), set \(a=(2/\pi)\arcsin(e^{-(1-\gamma)})\in(0,1)\). Take the union of the two \(K\)-point clocks \(\{j/K\}\), \(\{j/K+a/(2K)\}\), \(0\le j<K\), and a single extra point \(1/(2K)\). All points are distinct. Their normalized local common-origin law in unfolded units tends to a uniform translate of the dimer crystal \(2\mathbb Z\cup(2\mathbb Z+a)\). Indeed the repeating pattern has period \(N/K\to2\) and gaps tending to \(a,2-a\); its one extra point meets a given bounded test window with probability \(O(1/N)\). This is not the sine law: a window of fixed length \(0<L<a\) contains at most one crystal point, whereas the sine factorial second moment \(\int_{[0,L]^2}(1-|\sin\pi(x-y)/(\pi(x-y))|^2)\,dx\,dy\) is strictly positive. In this unmodified comparison baseline \(p_m=e(m/(2K))\) for \(1\le m<K\). The product of circular chord lengths is explicit by factoring the two monic polynomials \(z^K-1\), \(z^K-e^{i\pi a}\) and the additional linear factor with its root to the \(K\)-th power equal to \(-1\). Thus the discriminant modulus exactly equals
\[
 K^{2K}\,|1-e^{i\pi a}|^{2K}\,4\,|-1-e^{i\pi a}|^2 .
\]
The normalized deficit tends to \(\log2-\log|1-e^{i\pi a}|=-\log\sin(\pi a/2)=1-\gamma\), including the exact extra-factor cost. This verifies both the prescribed energy density and the opposite local law at odd dimensions.

Rotate each baseline by a common angle to match the determinant of the actual \(U_N\) exactly (there is always such an \(N\)-th root of the determinant ratio). This leaves all power moduli, the discriminant, and the common-origin weak law unchanged. Then use (1) to fit every native \(t_m=\operatorname{Tr}U_N^m\), \(m\le H_N\), preserving this determinant throughout. The bounds above give (3) and \(D'/N-D/N\to0\); both weak limiting laws and their identical energy density therefore survive. These comparison spectra have the exact same initial Newton identities and literal dimension echo short traces, not just approximate scalar or absolute powers. They show why knowledge at the indicated clock scale, even together with the total sharp energy density, is insufficient to identify the native weak limit. No claim is made that they realize the fixed classical dynamics, the actual unmarked Heisenberg band, or the native higher-order trace constraints.

**Trust boundary.** The accompanying finite controls check the exact moment algebra, winding-independent pair expansion, circle chord remainder and polynomial supports, plus actual low-degree nonlinear fits and odd dimer discriminants. Lean formalizes bounded algebraic kernels only, not the analytic contraction, the common-origin weak law, or the discriminant asymptotic in the native map.
