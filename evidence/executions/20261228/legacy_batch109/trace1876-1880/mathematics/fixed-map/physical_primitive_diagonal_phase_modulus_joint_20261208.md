# Haar phase and Gaussian log-modulus for the primitive diagonal orbit measure

**Scope.** This is a result about the complex geometric orbit amplitudes of the fixed nonlinear kicked cat at \(\tau=10^{-80}\). It is not a result about eigenphases, the spectral form factor, or the BGS pair law. The proof uses fixed angular harmonics only. It does not use a finite-\(h\) complex-base Wiener estimate or assert a Gaussian limit in an individual winding class.

Put \(\lambda=3+2\sqrt2\), \(h_*=\log\lambda\), \(S=\begin{pmatrix}3&4\\2&3\end{pmatrix}\), and \(L=S^{-1}\). Let \(F_m=\mathrm{Fix}(L^m)\) on the two-torus, and let \(F_m^{\rm prim}\) be the labels of least period \(m\). The structural conjugacy identifies these with the corresponding physical periodic roots. For odd \(N\) let \(\beta_{N,m}(x)\) denote the exact complex geometric orbit-sector coefficient of the model, with the normalization of the [exact odd orbit trace](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md). Write \(S_m a(x)=\sum_{j=0}^{m-1}a(L^j x)\) for any additive potential \(a\). Let \(\phi_\tau\) be the pulled-back unstable log-multiplier for the physical inverse map. The unstable products of the forward and inverse maps on a closed orbit agree, by area preservation; that observation allows use of the forward pressure jet below. Define
\[
  p_\tau(t)=P_L(-t\phi_\tau),\qquad \chi_\tau=-p_\tau'(1),
  \qquad \sigma_\tau^2=p_\tau''(1).
\]
Here \(P_L\) is topological pressure. The zero-pressure identity \(p_\tau(1)=0\) is the standard unstable-Jacobian normalization for the physical hyperbolic, area-preserving map, transferred by its structural conjugacy.

**Theorem.** For any sequence of odd \(N\to\infty\) and integers \(N<m<2N\), give \(x\in F_m^{\rm prim}\) its probability proportional to \(|\beta_{N,m}(x)|^2\). Equivalently, give each whole primitive orbit probability proportional to \(m|\beta_{N,m}|^2\). Then
\[
 \left(\arg\beta_{N,m}(x)\bmod 2\pi,\,
       \frac{\log|\beta_{N,m}(x)|+m\chi_\tau/2}{\sqrt m}\right)
 \quad\Longrightarrow\quad
 \operatorname{Haar}(\mathbb R/2\pi\mathbb Z)\otimes
 \mathcal N(0,\sigma_\tau^2/4).
\]
The variance is strictly positive in this model. Numerically the standard deviation is \(69.5184130018\ldots\,\tau\); the quadratic coefficient and a remainder bound are given in §5. The theorem remains unchanged under deletion of any event of vanishing probability in the full primitive diagonal measure. No analogous assertion for an arbitrary positive-density subevent is being made.

## 1. Exact sector inputs and replication in integer dimension

These inputs are local to the geometric trace construction: the [exact coherent/comb trace](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), §§3 and 5–9; the [exact analytic one-step amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md); and the [Gaussian cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), especially (4.8), (5.11), (6.1), (8.6), and (9.5). The latter has a uniform real-\(h\) scalar expansion
\(\gamma_h=\gamma_0+i h\,b\,\gamma_0+O(h^2)\), where \(\gamma_0>0\) and \(b\) is a real continuous function on the label torus. Its rank-one transport has an exponentially small relative transverse remainder and its exact zeroth-order modulus is
\[
   r_m(x)=\lambda^{-m/2}\exp(S_m v(x))
          =\exp(-S_m\phi_\tau(x)/2),\qquad v=\log\gamma_0 .
\tag{1}
\]
The functions in these formulas are pulled back from physical coordinates by the same structural conjugacy, with the normalization from the Gaussian ground state.

For each positive integer \(K\), let \(h_K=(2\pi K)^{-1}\). Use the same plane symbol, physical coupling, and plane metaplectic map at that \(h_K\); denote its exact plane sector coefficient by \(b_{K,m}(x)\). We need the following version of the [all-character comb bound](physical_dense_winding_mass_and_sign_20261202.md#short-self-contained-derivation-of-the-fourier-cap-from-the-public-odd-comb-proof):
\[
  \sup_{\zeta\in \widehat{F_m}}\left|\sum_{x\in F_m}\zeta(x)b_{K,m}(x)\right|\le K
  \quad\text{for \emph{every} integer }K\ge1 .
\tag{2}
\]
Here is why integration over the auxiliary comb does not assume \(K\) odd. For an integer winding \(n=(a,b)\) use
\[
 R_n^{K}=(-1)^{Kab}\mathcal T_n,\qquad
 R_{(a,b)}^{K}f(q)=\exp(2\pi i Kbq)f(q-a).
\]
The operators form an honest abelian lattice representation for integer \(K\), and their metaplectic covariance follows from \(L\equiv I\pmod2\). The periodic plane kick commutes with them. A character of \(\mathbb Z^2/(L^m-I)\mathbb Z^2\), written \(e(\alpha a+\delta b)\) with \(e(s)=e^{2\pi i s}\), gives the fibre map
\[
 (\Theta f)_j= K^{-1/2}\sum_{a\in\mathbb Z} e(-\alpha a)
                      f((j+\delta)/K-a),\qquad 0\le j<K.
\]
It is onto by local test bumps. Periodization gives the induced sesquilinear form, and plane unitarity, covariance, and the character invariance show that the return is unitary in this \(K\)-dimensional fibre. The coherent frame proof integrates the momentum variable over one integer period, so it only uses that \(K\) is an integer; it makes distinct position residues orthogonal and tiles the real position line. The absolutely summable translated Weyl-word expansion of the public coherent trace then unfolds cell by cell, with the lattice character multiplying each sector. This proves (2). The steps that identify this plane formula with the original finite matrix use odd \(N\), but are not used at even auxiliary \(K\). At the original odd \(N\), \(b_{N,m}\) and \(\beta_{N,m}\) differ only by a unit scalar common to all sectors.

For a lift with winding \(n\), the action in the exact trace is independent of \(K\), and the outside sign combines with it into the phase \(e(K A(x))\), where \(A=S_n^{\rm crit}+n_qn_p/2\pmod1\). In fact \(e(Kn_qn_p/2)=(-1)^{K n_qn_p}\). The deck and cyclic identities in the exact trace show that \(A\) is well defined. The real-\(h\) Gaussian input now gives, for \(K\ge N\) and \(N<m<2N\),
\[
 b_{K,m}(x)=c_{K,m}\,r_m(x)\,
       e(KA(x))\,\exp\!\big(i h_K S_m b(x)\big)
       \bigl(1+O(m/K^2+e^{-c m})\bigr),\quad |c_{K,m}|=1 .
\tag{3}
\]
The constant is common to the label. Indeed the logarithm of each scalar relative to \(\gamma_0\) is \(i h_K b+O(h_K^2)\), uniformly; summing over \(m\) clocks gives the error stated. The rank-one remainder in the cocycle contributes the separate \(e^{-c m}\). No approximation of a subprincipal factor of order \(h_K m\) by 1 occurs here. Formula (3) in particular implies
\[
 |\beta_{N,m}|^2=r_m^2(1+O(1/N)),\qquad
 \log|\beta_{N,m}|=\log r_m+O(1/N)
\tag{4}
\]
uniformly on the label group; the coefficients are nonzero for all sufficiently large \(N\).

## 2. A small Wiener norm only at zero Planck parameter

Let \(A(\mathbb T^2)\) be the Fourier \(\ell^1\) algebra, with the analogous norm for Banach-valued Fourier coefficients. Product estimates are the coefficient convolution bounds. Pullback by an integral torus automorphism is isometric, and restriction to \(F_m\) does not increase the norm (Fourier characters that coincide on \(F_m\) merely combine).

For the fixed coupling, the zero-Planck cocycle satisfies
\[
                         \|v\|_A<10^{-3}.
\tag{5}
\]
For clarity, the following verifies (5) without an assertion of differentiability of the structural conjugacy. The same small analytic map estimates as in [the quantitative physical pressure calculation](physical_exact_tripling_pressure_sign.md#explicit-holomorphic-physical-potential-on-a-tiny-disk) give the forward map \(x\mapsto Sx+R_\tau(x)\), with \(R_\tau=O(10^4|\tau|)\) in the original coordinate strip of width \(\rho=10^{-4}\), and the inverse physical derivative \(D\Psi-L=O(10^8|\tau|)\) there. These bounds follow from the small complex-time flow and Cauchy's inequality on the larger fixed strip.

Solve \(u\circ S-Su=R_\tau\circ(\mathrm{id}+u)\) in the real Wiener algebra. The diagonal stable and unstable inverse series have finite norm, less than 20 after change back to original coordinates. On \(\|u\|_A\le\rho/4\), substituting \(x+u(x)\) into a Fourier mode of frequency \(n\) costs at most \(\exp(2\pi|n|_1\|u\|_A)\); the difference of two substitutions gains at most an additional factor \(2\pi |n|_1\|\Delta u\|_A\). The geometric sums of \(e^{-\pi\rho|n|_1}\) and \(2\pi|n|_1 e^{-\pi\rho|n|_1}\) are respectively below \(10^8\) and \(10^{13}\). Thus the graph equation is a strict contraction in that ball, and its solution satisfies \(\|u\|_A<10^{14}|\tau|\). By uniqueness of the small continuous conjugacy it is the one occurring in (1). The same composition estimate gives \(\|D\Psi(\mathrm{id}+u)-L\|_A\le10^{18}|\tau|\).

Write \(a,b_0,c,d\) for the entries of this pulled-back physical derivative, so \(b_0=-4+O_A(10^{18}|\tau|)\). The generating equations give \(F_{qq}=a/b_0,\ F_{QQ}=d/b_0,\ F_{Qq}=-1/b_0\). The Neumann series for \(1/b_0\) and the binomial series for the zero amplitude \(2\sqrt{F_{Qq}}\) show that the Hessian entries and leading amplitude of the kernel (4.3) differ from the fixed quadratic ones by at most \(10^{20}|\tau|\) in \(A\). To pass this to a trace-class Wiener bound, regard the Gaussian kernel as a function of its three Hessian entries in a polydisk of radius \(0.01\) around the fixed Hessian. The real part remains bounded above by \(-I/4\). The weighted-derivative criterion (4.2), applied to this uniformly decaying Gaussian, gives the conservative trace norm bound \(10^{12}\) throughout the polydisk. The Cauchy coefficient bound \(10^{12}100^{|j|}\) therefore permits direct substitution of the three \(A\)-small perturbations into the Taylor series. Including the leading amplitude, this gives \(\|K_0-K_G\|_{A(S_1)}<10^{-8}\) at the literal coupling, where the base has already been pulled back and \(K_G\) is the reference Gaussian.

Finally perform the normalized Gaussian graph transform (5.1) on an \(A\)-valued ground-state complement. The reference Gaussian has complement norm \(\lambda^{-1}\), contributes 1 to the scalar denominator, and composition with the bare base \(L^{-1}\) is isometric. The perturbed numerator and denominator have cost at most \(10^{-8}(1+r)\) on the ball of radius \(r=2.5\cdot10^{-4}\). Neumann inversion gives the same strictly contractive estimates as for the real graph. The unique \(A\) section is thus the unique continuous normalized section; its scalar belongs to \(1+O_A(10^{-8})\). The logarithm power series gives (5). This argument concerns \(K_0\) only.

## 3. The Gaussian marginal under true periodic diagonal weights

For \(t\) near 1 set
\[
   Z_m(t)=\sum_{x\in F_m}\exp(-t S_m\phi_\tau(x)).
\]
There are a complex neighborhood of 1 and \(r<1\) on which
\[
             Z_m(t)=\exp(m p_\tau(t))+O(r^m).
\tag{6}
\]
We give the pressure step explicitly, since ordinary comparability of \(Z_m(t)\) with its pressure exponential would not by itself prove the stated central limit.

Use a rectangular Markov partition for the mixing toral automorphism and the one-sided transfer operator for the pulled-back Hölder potential, after moving the two-sided potential to the future by a cohomology. The transition matrix is primitive: for every pair of rectangle interiors, mixing supplies visits connecting them for all sufficiently large times, and one can choose such a point away from the finite time-boundary union. Here we use [Bowen's Markov-partition theorem](https://doi.org/10.2307/2373370) and the Ruelle–Perron–Frobenius spectral gap and its complex perturbation in [Parry and Pollicott, *Zeta functions and the periodic orbit structure of hyperbolic dynamics*, chapters 2 and 4](https://www.numdam.org/item/AST_1990__187-188__1_0/). The coding is uniformly finite-to-one and one-to-one off the full orbit of the rectangle boundary. Only finitely many periodic orbits can meet that boundary: it lies in finitely many linear stable/unstable leaves, each containing at most one rational toral point, and every periodic point of \(L\) is rational. The weight discrepancy from such orbits is exponential, using \(\phi_\tau>h_*/2\) and \(\operatorname{Re}t\) near 1. It is enough to prove (6) on the mixing code.

For that proof, write \(f_t\) for its one-sided potential, \(\mathcal L_t\) for its transfer, \(\lambda_t=\exp p_\tau(t)\) for the simple analytic leading eigenvalue, and \(h_t,\ell_t\) for right eigenfunction and left functional with \(\ell_t(h_t)=1\). There is a spectral estimate \(\|\mathcal L_t^m-\lambda_t^m h_t\ell_t\|\le C r_1^m\) with \(r_1<1\) on a fixed slightly weaker symbolic Hölder norm. Denote the matching-distance rates for the regularity of \(f_t,h_t\) and for the weaker norm by \(\theta_0,\theta\) respectively, with \(0<\theta_0<\theta<1\); the eigenfunction belongs to the stronger space by the analytic spectral branch there.

For each length-\(j\) cylinder \([w]\), take one allowed future \(z_w\) starting with \(w\). The sum \(\sum_w\mathcal L_t^m{\bf1}_{[w]}(z_w)\) replaces each length-\(m\) periodic future by an allowed future sharing its first \(m+j\) symbols. The resulting weight error is bounded by \(C\theta_0^j Z_m(\operatorname{Re}t)\), by summing the Hölder changes over the first \(m\) clocks. The real periodic partition bound \(Z_m(\operatorname{Re}t)\le C\exp(m p_\tau(\operatorname{Re}t))\) here is just the usual Bowen-cylinder bounded-distortion bound, and can even be replaced near the physical constant potential by the elementary count times the pointwise upper bound on the weights. The operator approximation contributes \(O(r_1^m A_0^j\theta^{-j})\), where \(A_0\) bounds the number of symbols; the cylinder indicators have norm \(O(\theta^{-j})\). Its main term is \(\lambda_t^m\ell_t(h_{t,j})\), with \(h_{t,j}=h_t(z_w)\) on \([w]\). The difference from \(h_t\) in the weaker norm is \(O((\theta_0/\theta)^j)\): within a cylinder the locally constant term cancels, and across cylinders use the sup error \(O(\theta_0^j)\) divided by the weakest separation at length \(j\). Choose \(j=\lfloor\eta m\rfloor\) with \(\eta>0\) sufficiently small, and then shrink the complex \(t\)-neighborhood so the small pressure exponential is dominated by the decay of these interpolation errors. This proves (6), without a periodic prefactor.

At \(t=1\), (6) gives \(Z_m(1)=1+O(r^m)\). The number of nonprimitive labels is at most \(m\lambda^{m/2}\); (1) and the smallness of \(\phi_\tau-h_*\) give their total \(r_m^2\)-mass \(O(e^{-c m})\) (decrease \(c\) to absorb \(m\)). Thus by (4) the actual, normalized primitive diagonal measure differs in total variation by \(o(1)\) from \(e^{-S_m\phi_\tau}/Z_m(1)\) on all \(F_m\).

Under the latter measure, the characteristic function of \((-S_m\phi_\tau+m\chi_\tau)/(2\sqrt m)\) is
\[
     e^{i\xi\sqrt m\chi_\tau/2}
        \frac{Z_m(1+i\xi/(2\sqrt m))}{Z_m(1)}
       \ \longrightarrow\  \exp(-\xi^2\sigma_\tau^2/8).
\tag{7}
\]
Indeed \(p_\tau(1)=0\), \(p_\tau'(1)=-\chi_\tau\), and Taylor expansion of (6) at \(1\) cancels the linear term in the exponent. The \(O(1/N)\) log-modulus replacement in (4) is negligible after division by \(\sqrt m\). This proves the claimed Gaussian marginal.

## 4. Every fixed noncentral mixed Fourier mode vanishes

Fix an integer \(k>0\) and a real \(\xi\). The total \(r_m^2\)-mass is bounded by (6); hence (3) and (4) allow the following comparison in a sum, with absolute error \(O_k(1/N)\) against any pointwise multiplier of modulus at most 1:
\[
 |\beta_{N,m}|^2 e^{ik\arg\beta_{N,m}}
   = c\,b_{kN,m}\,r_m\,
       \exp\!\big(i(k-1/k)h_N S_m b\big)
       \bigl(1+O_k(m/N^2+e^{-c' m})\bigr),\qquad |c|=1.
\tag{8}
\]
This follows because the bare action and winding factor at \(kN\) are the \(k\)-th powers of those at \(N\); the term \(h_N/k\) of the auxiliary subprincipal phase accounts for the subtraction \(1/k\) in the exponent. The error is not multiplied by an unweighted count of roots.

By (1) the desired log-modulus mark can be replaced by \(e^{i\xi(S_m v-m a_0)/\sqrt m}\) with \(a_0=(h_*-\chi_\tau)/2\), again at vanishing absolute cost. For each fixed \(\epsilon>0\), approximate the continuous real \(b\) uniformly to within \(\epsilon\) by a real trigonometric polynomial \(b_\epsilon\). In (8) this costs \(O_k(\epsilon)\) in absolute sum, since \(m h_N=O(1)\) and the diagonal mass is bounded. The remaining multiplier of \(b_{kN,m}\) has Wiener norm bounded by
\[
    \exp\!\left[-m(h_*/2-\|v\|_A)
      +|\xi|\sqrt m\,\|v\|_A
      +C_k\|b_\epsilon\|_A\right],
\]
using (1), the algebra norm estimates, and the isometry of pullback by \(L\). The last two terms are sublinear or constant for fixed \(k,\xi,\epsilon\). Applying (2) to its Fourier expansion bounds the sum by \(kN\) times this exponentially small quantity. First send \(N\to\infty\), then \(\epsilon\downarrow0\). Negative harmonics follow by conjugation with \(\xi\) replaced by \(-\xi\). Primitive restriction changes these bounded tests by \(o(1)\), as in §3. The \(k=0\) modes are (7). Tightness of the second coordinate follows from its Gaussian convergence; the first coordinate lies on a compact circle. Uniqueness of the mixed Fourier transforms on \(\mathbb T\times\mathbb R\) now gives the stated product limit. This proves the theorem without an exact finite-\(h\) Wiener multiplier, and does not give a rate of convergence in angular discrepancy.

## 5. Numerical variance and nondegeneracy

The first physical potential derivative \(B=\partial_\tau\phi_\tau|_0\) is centered for Haar. The explicit unstable-eigenvector calculation in [the physical pressure jet](physical_exact_tripling_pressure_sign.md#model-orientation-exact-jet) gives its Fourier coefficients \((\pi/\sqrt2)(2k^2-l^2)c_{kl}\), with \((l,k)\) the hop-first label and \(c_{kl}\) the coefficients of the [literal kick](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), (2.3)–(2.4). The variance coefficient at the zero-coupling Haar Gibbs state is \(\Sigma_B^2=\sum_{j\in\mathbb Z}\int B(x)B(S^j x)\,dx\). The supported labels satisfy \(|k|\le9,\ |l|\le1\); each nonzero expanding frequency projection lies in absolute value between \(\sqrt2-1\) and \(9\sqrt2+1\). Their ratio \(19+10\sqrt2<\lambda^2\) excludes lag magnitudes \(\ge2\). Direct coefficient multiplication in Gaussian integer units \(4000c_{kl}\) gives 32 nonzero modes, zero-lag sum \(62\,677\,248\,600\), and lag \(+1\) sum \(-56\), from the two pairs \((-1,1)\mapsto(1,1)\) and \((1,-1)\mapsto(-1,-1)\); the negative lag is identical. In particular
\[
   \Sigma_B^2=\frac{62\,677\,248\,488}{16\,000\,000}\frac{\pi^2}{2}
            =19331.23898516675\ldots.
\]
Analytic pressure differentiation at the constant potential gives
\[
 p_\tau(t)=(1-t)h_*+(t^2-t)\Sigma_B^2\,\tau^2/2+O(\tau^3).
\]
Indeed the Haar average of the linear perturbation vanishes, and at order two the first variation of the quadratic potential is linear in \(t\), while the variance of the centered first perturbation supplies \(t^2\Sigma_B^2/2\). The exact normalization \(p_\tau(1)=0\) fixes the linear coefficient.

An explicit remainder can be read from the one-coordinate version of the [complex perturbative pressure disk](physical_exact_tripling_pressure_sign.md#an-explicit-pressure-disk-in-dimension-six). On \(|\tau|\le R=10^{-19}\), \(|t-1|\le1/4\), the normalized one-coordinate potential \(-t(\phi_\tau-h_*)\) has centered code oscillation and sup norm below the already used \(10^{12}|\tau|\) bound: the physical Hölder constant is at most \(3\cdot10^{10}|\tau|\), the coding diameter is at most \(20\lambda^{-j}\) at centered distance \(j\), and \(|t|\le1.25\). Passing to the future costs at most the same factor 100 in that argument. The one-coordinate two-state backward coupling has meeting probability greater than \(0.8\), which is stronger than the three-coordinate bound there, so the same resolvent circle and \(|p_\tau(t)-(1-t)h_*|<0.06\) hold. Haar coding identifies the real pressure by the local Bowen-ball volume and bounded distortion, and analytic continuation identifies its complex extension. Thus Cauchy's inequality in \(t\) gives \(|p_\tau''(1)|<2\) on \(|\tau|\le R\); Cauchy again in \(\tau\) yields
\[
    \bigl|\,p_\tau''(1)-\Sigma_B^2\tau^2\,\bigr|
      \le \frac{2(|\tau|/R)^3}{1-|\tau|/R}
      < 2.1\times10^{-183}
      \quad(\tau=10^{-80}).
\]
The leading coefficient gives \(p_\tau''(1)\approx1.9331\times10^{-156}\), so it is rigorously positive and \(\sqrt{p_\tau''(1)}/(2\tau)=69.5184130018\ldots\). This small variance is in the orbit weight, not a microscopic variance of the quantum eigenangles.

The [exact replay](../../computations/verification/physical_primitive_diagonal_phase_modulus_replay.py) checks the finite Fourier variance coefficient, parity covariance, and the rational remainder comparison. It is not a test of the analytic periodic pressure limit.
