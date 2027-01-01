# Continuum atomic majorization of coherent return power, equality rigidity and an unconditional true-port deficit

**Companion to a2b2cc4e.** For any finite circle inner Schur functions \(S_N\) with \(S_N(0)=0\), \(1\le d_N=\deg S_N\le N\), put \(b_{k,m}=[z^m]S_N^k\), \(\mu_{k,N}=\sum_m|b_{k,m}|^2\delta_{m/N}\) and \(\nu_N=\zeta(2)^{-1}\sum_{k\ge1}k^{-2}\mu_{k,N}\). These are the genuine positive single-port response measures of the parent notes for the physical compression. For every weak limit \(\nu\) and every \(r\)-element set \(A\subset(0,\infty)\),
\[
              \boxed{\quad \nu(A)\le {1\over\zeta(2)}
                             \sum_{j=1}^r j^{-2}.\quad}              \tag{1}
\]
This holds with arbitrary density loss, unobserved gauge, lack of spatial ergodicity and singular boundary winding. No simple finite Bessel argument can bound a cluster of distinct microscopic frequencies that collapse onto the same real frequency; the proof below does. For arbitrary deterministic ports (1) is sharp simultaneously for all \(r\): \(S_N=z^{d_N}\), \(d_N/N\to c>0\), gives atoms \(kc\) of weights \(k^{-2}/\zeta(2)\). A single positive atom saturates only this carrier-wave limit with its entire harmonic sequence. For a genuine Haar port and for almost every single frozen native fixed-design port, exact saturation is IMPOSSIBLE; e.g. for all \(1/2\le c\le2\),
\[
                 \zeta(2)\nu(\{c\})\le 1-10^{-36}.                  \tag{2}
\]
The minute explicit constant is deliberately conservative; the strict gap, independent of dimension and input, concerns a **positive continuum frequency** of the isolated coherent channel, not the original cold pair value. The probability may still accumulate at zero. There is no assumption of native BGS or phase-stationarity anywhere in (1),(2).

## 1. Construct the actual stationary limiting boundary observable

Use radians in this proof: the unfolded period is \(2\pi N\), so a unit-intensity phase label on the previous cycle scale has intensity \(1/(2\pi)\) here. At one uniform angle \(\theta\) form the stationary unit-modulus random field
\[
             W_N(t)=S_N(e^{i(\theta+t/N)}) .
\]
By Parseval \(W_N^k\) has translation spectral probability \(\mu_{k,N}\) with radian frequency convention, and \(\int x\,d\mu_{k,N}= k d_N/N\le k\). In particular \(\mathbb E|W_N(t+h)-W_N(t)|^2\le 2 |h|\) from \(1-\cos x\le |x|\). Bounds are uniform in the arrays/directions (and may be averaged if desired). On any compact interval the expected fractional Sobolev norm squared of order \(0<s<1/2\) is uniformly bounded: integrate this difference estimate against \(|h|^{-1-2s}\), and use \(|W_N|=1\) at larger displacements. Compact embedding of this fractional Sobolev space into \(L^2\) on a bounded interval gives tightness in \(L^2_{\rm loc}\) by a diagonal exhaustion; equivalently approximate by piecewise averages on a mesh of width \(\epsilon\), whose expected squared approximation error is \(O_I(\epsilon)\). Take a weak limit \(W\) jointly along any desired \(\nu_N\) subsequence. It is translation stationary, \(|W(t)|=1\) almost everywhere, and boundedness gives the corresponding local convergence for all powers. On this stationary path space define \(F\) as the almost-sure value of the one-sided local Lebesgue differentiation limit at \(t=0\). This exists by stationarity and Fubini applied to the pathwise differentiation theorem; \(F(\theta_t\omega)=W_\omega(t)\) jointly for almost every \((t,\omega)\). The shift representation on the resulting \(L^2\) probability space is strongly continuous, by continuity of path shifts and density of bounded continuous tests.

After a further subsequence each \(\mu_{k,N}\) converges since its first moment is at most \(k\); \(\nu=\zeta(2)^{-1}\sum k^{-2}\mu_k\) by summable weights. Every \(\mu_k\) is precisely the translation spectral measure of \(F^k\). For example compute the squared mean of \(\int h(t)W_N(t)^kdt\) for every compact smooth \(h\) as \(\int|\widehat h(x)|^2d\mu_{k,N}(x)\), and pass on both sides by bounded local convergence. Polarization and approximate identities give the claimed identification, including mass at zero. Thus we do not equate exact finite atoms with limiting spectral eigenspaces.

For \(P_y(t)=y/[\pi(y^2+t^2)]\), disk analyticity gives \((P_y*W_N)^k=P_y*(W_N^k)\) at every \(y>0\): Fourier modes are nonnegative and their multiplier is \(e^{-y m/N}\), i.e. evaluation at \(e^{-y/N}\) in the disk. Local \(L^2\) convergence passes this identity to \(W\) at fixed positive height, with tails bounded by \(\int_{|t|>R}P_y\); it suffices to do so at integer positive heights. As \(y\to\infty\), \(P_y*F\to \mathbb E(F\mid{\cal I})=:a\) in \(L^2\) by the spectral multiplier \(e^{-y|x|}\) and projection onto frequency zero, \({\cal I}\) the invariant sigma field. Boundedness permits taking powers, so
\[
               \mathbb E(F^k\mid{\cal I})=a^k,\qquad k\ge1 .         \tag{3}
\]
Condition on an ergodic component. Since \(|F|=1\), (3) and Fourier uniqueness identify the conditional marginal as harmonic measure on the circle from \(a\in\overline{\mathbb D}\). It need NOT be Haar. If \(|a|=1\) the field is constant on that component and contributes no positive frequency. Otherwise \(Z=(F-a)/(1-\bar a F)\) has uniform circle marginal on that component, as follows either from conformal invariance of harmonic measure or by expanding this analytic automorphism to see all its positive moments vanish. No spatial independence of the variables \(Z(\theta_t\omega)\) is asserted.

## 2. Rank on each ergodic component after conformal normalization

Fix one positive frequency \(c\). On each ergodic component its shift eigenspace has dimension at most one: the modulus of any eigenfunction is invariant, and the product with the conjugate of another eigenfunction of the same frequency is invariant too. Distinct frequencies have orthogonal eigenspaces. For the given finite set \(A\) let \(P_A\) be the spectral projection in that component; its rank is at most \(r\), and it kills constants. The global spectral mass is the mean of the corresponding component masses. Explicitly for each \(c\), the absolute squared norm of the modulated Cesàro average of \(F^k(\theta_t\omega)\) tends to the mass \(\mu_k(\{c\})\); this holds under each component by the mean ergodic theorem, and the squared norms are bounded by one, so integrate. This also handles a continuum of different ergodic components without choosing uncountably many eigenfunctions.

On a component with \(|a|<1\), write \(F=\phi_a(Z)\) with \(\phi_a(z)=(a+z)/(1+\bar a z)\), and \(c_{k,j}=[z^j]\phi_a(z)^k,\ j\ge1\). The coefficients
\[
                 U_{j,k}=\sqrt{j/k}\ c_{k,j}
\]
are an exact unitary matrix on \(\ell^2(\mathbb N)\). In fact \(\pi^{-1}\int_{\mathbb D}|f'|^2dA=\sum j|[z^j]f|^2\) by polar integration. Composition by a disk automorphism preserves this area integral by change of variables, and its inverse gives surjectivity on this Dirichlet space modulo constants. The basis \(z^k/\sqrt k\) gives the displayed matrix, with constants intentionally removed. This deterministic unitary removes the error in using Bessel directly for non-Haar marginals.

In ordinary \(L^2\) of the component the functions \(Z^j,\ j\ge1\), are orthonormal. Let \(V\) be the corresponding isometry from \(\ell^2\) into that space and \(D={\rm diag}(1,1/2,1/3,\ldots)\). After ignoring the constant killed by \(P_A\), the columns \(F^k/k\) are the columns of \(V D^{1/2} U D^{1/2}\). The analytic power series of \(\phi_a^k\) converges in \(L^2\) of uniform \(Z\), so there is no formal change of basis at a singular measure. Set \(M=D^{1/2}V^*P_A V D^{1/2}\). Then \(0\le M\le D\), \({\rm rank}M\le r\). Its decreasing eigenvalues satisfy \(\lambda_j(M)\le1/j\) by min–max. Trace rearrangement yields
\[
 \sum_{k\ge1}\|P_A F^k\|_2^2/k^2
       ={\rm tr}(D U^* M U)\le\sum_{j=1}^r j^{-1}\lambda_j(M)
       \le\sum_{j=1}^r j^{-2}.                                      \tag{4}
\]
For the middle inequality expand the finite-rank \(M\) into decreasing eigenvalues and telescope projections onto its first \(j\) eigenvectors: any rank-\(j\) projection has \(D\)-trace at most \(\sum_{\ell\le j}\ell^{-1}\) by the diagonal Bessel bound. Thus no trace-class assumption on \(D\) itself is used. Integrating proves (1).

At a single positive \(c\) the same columns with divisor \(\sqrt k\) rather than \(k\) have form \(V D^{1/2}U\); the sum of squared projected norms is \({\rm tr}M\le1\) by rank one and \(M\le D\). This remains true after component integration:
\[
      \sum_{k\ge1}\mu_k(\{c\})/k\le1,\qquad
      \mu_1(\{c\})\ge2\zeta(2)\nu(\{c\})-1 .                        \tag{5}
\]
The second inequality uses \(k^{-2}\le(2k)^{-1}\) for \(k\ge2\). Put \(\delta=1-\zeta(2)\nu(\{c\})\). Stationary spectral calculus gives for every \(t\)
\[
 \mathbb E|F(\theta_t\omega)-e^{ict}F(\omega)|^2\le8\delta .          \tag{6}
\]
At saturation \(\delta=0\), \(W(t)=e^{ict}F\) a.s. as a path, with uniform marginal \(F\) by stationarity and \(c>0\); then \(\mu_k=\delta_{kc}\) and all of \(\nu\) is determined. Necessarily \(c\le1\) there by the lower semicontinuity of the first frequency moment of \(\mu_{1,N}\). This is a true positive-frequency quasimonochromatic rigidity, not an assertion about atom zero.

## 3. Genuine fixed-design/Haar mark noise excludes equality, quantitatively

For the single frozen native port of 63e45eb4 (or for Haar under the full experiment), the original marked input in angular radian variables is \({\cal M}_N=\sum_i e_i\delta_{-N(\theta+\arg\lambda_i)}\) periodically, \(e_i=N|\langle v,\psi_i\rangle|^2\). The common origin supplies exact marked intensity \(1/(2\pi)\) for every frozen port and spectral array. Take the joint local limit \({\cal M}\) along the preceding path subsequence; its intensity is at most \(1/(2\pi)\). By the local frozen moment argument, conditional on its unweighted limiting input the marks per label are fresh Exp(1) with sums at repeated poles. In particular for every fixed bounded interval \(I\) its mass law conditional on a label count \(m>0\) is Gamma\((m,1)\); the zero-count branch has mass zero. For positive \(b_0-\epsilon>0\),
\[
                \Pr(|{\cal M}(I)-b_0|\le\epsilon)\le2\epsilon,        \tag{7}
\]
since every integer-shape gamma density is bounded by one (convolve the Exp density of sup norm one with a probability).

Let \(W_y(t)=P_y*W(t)\). Wherever \(W_y(t)\ne1\),
\[
        2\pi (P_y*{\cal M})(t)=\Re[(1+W_y(t))/(1-W_y(t))].           \tag{8}
\]
Indeed the prelimit right side is exactly the Poisson extension of the rank-one spectral probability at \(r=e^{-y/N}\). In these radian coordinates the one-label kernel converges to \(2y/(y^2+t^2)\); its uniform common-origin expected far tail is \(O_y(1/R)\) using \(\sum e_i=N\) exactly. Thus both sides identify jointly by local convergence and truncation (first at fixed rational probes, then continuous positive-height extensions on every interval avoiding \(W_y=1\)). This only invokes the positive part of the Herglotz transform; no real Hilbert gauge at infinity is assumed. The possible event of a constant limiting \(W\equiv1\) is never used in (8).

At exact saturation \(W_y=e^{-cy}e^{ict}F\). Its Cayley real part in (8) is the periodic Poisson kernel of the lattice of roots \(e^{ict}F=1\); by positive Poisson boundary recovery \({\cal M}\) has mass \(1/c\) per lattice site of spacing \(2\pi/c\). Equivalently every fixed interval of that length has exactly mass \(1/c\) almost surely (endpoints are nonatoms by stationarity). This contradicts (7), already without the quantitative estimate next. Dark labels, nontrivial multiplicities and escaped density do not repair the contradiction.

For concreteness take \(1/2\le c\le2,\ I=[0,2\pi/c]\) of length \(L<13\), \(y=10^{-3}\). Convolving (6) in \(t\) by \(P_y\) gives \(\mathbb E|W_y(t)-Z_y(t)|^2\le8\delta\), \(Z_y=e^{-cy}e^{ict}F\). Both functions are Lipschitz in \(t\), with total Lipschitz constants at most \(1/y+c\le1002\): differentiate \(P_y\) of \(L^1\) derivative \(2/(\pi y)\), and use \(|W|\le1\). Set \(\eta=2\cdot10^{-10}\). A mesh of \(I\) with spacing \(\le\eta/(2\cdot1002)\) has at most \(2+2\cdot13\cdot1002/\eta<1.31\cdot10^{14}\) points. If \(\delta\le10^{-36}\), the probability any mesh discrepancy exceeds \(\eta/2\) is at most \(1.31\cdot10^{14}\cdot32\delta/\eta^2<1/4\). Off that event \(\sup_I|W_y-Z_y|\le\eta\). Now \(1-|Z_y|\ge1-e^{-1/2000}>1/2100\), so the entire interval avoids \(W_y=1\). The Cayley transforms differ by at most \(4\eta\,2100^2\), by their exact difference and the two denominator lower bounds. The target Cayley real part has exact integral \(L\) over \(I\); hence
\[
       |(P_y*{\cal M})(I)-1/c|
         \le 4\eta\,2100^2/c<1/64
\]
on an event of probability \(>3/4\). On the other hand nonnegative intensity \(\le 1/(2\pi)\) gives
\[
 \mathbb E|(P_y*{\cal M})(I)-{\cal M}(I)|
 \le(1/\pi)\int \min(L,|s|)P_y(s)ds
 \le {y\over\pi^2}[\log(1+(L/y)^2)+2]<1/256 .
\]
Here the translated step-function \(L^1\) difference is \(2\min(L,|s|)\); the second bound follows by explicit integration and \(\arctan u\le u\). A Markov cut at \(1/32\) loses at most \(1/8\). Thus \({\cal M}(I)\) would lie within \(1/16\) of \(1/c\) with probability \(>5/8\), whereas (7) bounds this by \(1/8\). Contradiction proves (2). The same proof gives some explicit positive gap on any prescribed compact positive \(c\)-range by first choosing \(y\) for that range. One may use the weaker exact-equality contradiction at arbitrary \(c>0\) without tracking a constant.

**Narrow-band meaning and boundary.** If finite centers tend to distinct positive \(c_1,\dots,c_r\) and widths shrink to zero, the finite limsup mass in their union is also bounded by (1) on ANY such subsequence, by weak compactness and then fixed closed enlargements with vanishing radius. The explicit scalar deficit applies similarly for centers tending to \([1/2,2]\) on the good true port. This is not a bound for a band of fixed positive width, for an atom at zero, or for original unheated eigenvalue correlations. The physical truth of the phase-blind self-averaging and total Abel upper test remains separate. The proof uses harmonic measure, stationary spectral projections, classical conformal invariance of Dirichlet area, and the physical finite-design local marks already established in the companions.
