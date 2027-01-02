# Individual, not averaged, sub-Planck displacements: the true eigenphase law is Haar plus a coherent periodic-orbit Fourier fingerprint

Work in the exact notation and hypotheses of **af25cd6a**: \(1\ll R=R_N\ll\sqrt N\), a genuine Floquet eigenstate \(U\psi_i=e(\theta_i)\psi_i\), and nonzero nonnegative \(f\in C_c^\infty(\mathbb R^2)\). Now use **only one** physical displacement at a time:
\[
       \eta_{i,k,N}=\sum_j|\langle\psi_j,W_k\psi_i\rangle|^2\,\delta_{\theta_j-\theta_i}.
\]
It is a probability, no average of matrices defining it. Write \(\pi_N(k)=f(k/R)/(R^2Z_N)\) only to specify what fraction of the individually tested, deterministic finite Weyl labels is exceptional. In particular any asymptotic property of \(\pi_N\)-probability one gives at least one actual single displacement, and all but \(o(R^2)\) labels in any compact region on which \(f\) is bounded below. The exceptional labels can depend on the input state.

Refine any sequence of inputs and dimensions to a subsequence with the scalar tangent weights \(w_x\) at the countably many true periodic points as constructed in af25cd6a §2. Let \({\cal O}\) be a primitive orbit with period \(p\), \(x_l=F^l x_0\) in its cyclic order, \(a_{\cal O}=p w_{x_0}\). Let \(J\) be the actual Weyl-character isometry of that proof. Form the **explicit single-label probability**
\[
 {\cal M}_{k}= (1-\sum_{\cal O}a_{\cal O})\,d\theta+
 \sum_{\cal O} a_{\cal O}\sum_{h=0}^{p-1}
 \left|{1\over p}\sum_{l=0}^{p-1} e(k\cdot J x_l)\,e(hl/p)\right|^2\delta_{h/p}. \tag{1}
\]
The sign of \(h\) here is for \(\int e(d\theta)\,d\eta\) and \(F^{-d}\) in af25cd6a (2); use the conjugate sign when reversing the physical convention. The discrete Parseval identity makes each orbit's weights sum to one, and changing its starting point does not change them.

**Strong conclusion.** For every nonzero fixed Fourier clock \(d\) one has the actual mean-square law
\[
  \sum_k\pi_N(k)\left|\widehat\eta_{i,k,N}(d)
          -\sum_{x\ {\rm periodic}} w_x\ e\big(k\cdot J(F^{-d}x-x)\big)\right|^2
       \longrightarrow0 .                                                     \tag{2}
\]
Hats in (2) mean integration against \(e(d\theta)\). Equivalently \(\sum_k\pi_N(k)d_{\rm BL}(\eta_{i,k,N},{\cal M}_k)^2\to0\) on this same subsequence. Thus even for almost every **individual** attained shift, all nonuniform phase response is confined (in the weak metric) to explicit periodic combs of actual classical scars, with possible nonuniform orbit-character weights. Giving every individual orbit a uniform comb before averaging \(k\) is in general wrong: its Fourier powers, not independent random phases, occur. On the genuine tower the common Haar portion of (1) is at least the native constant \(c_*>0\) of af25cd6a. If there are no surviving periodic tangent weights, almost every single shift is asymptotically Haar-angle. In the shoulder \(\sqrt{N/\log N}\ll R\ll\sqrt N\) that conclusion is unconditional, uniform in every actual individual input eigenvector. There is no claim of a single good \(k\) simultaneous for all \(N\) eigenvectors or of any microscopic unmarked Sine law.

## 1. Moving packets of positive mass can only be at a genuine periodic base, with no escaping center in tangent coordinates

Let \(\mu_N=\mu_{i,N}\) be the positive physical coherent measure. For each fixed iteration \(r\), af25cd6a's fixed-time coherent Schur estimate implies approximate invariance for *arbitrary moving* Lipschitz cutoffs of slope \(O(R)\), with uniform error \(C_r R/\sqrt N=o(1)\). Suppose some balls \(B(y_N,C/R)\) have \(\liminf\) mass \(b>0\), \(C\) fixed. Pass to \(y_N\to y\). For any fixed \(r\ge0\), the ball \(B(F^r y_N,C_r'/R)\) has mass at least \(b-o(1)\): push forward a smooth upper cutoff equal to one on the first ball, supported at radius \(2C/R\), and use the fixed derivative/Lipschitz bound and approximate invariance. If \(y\) has at least \(M>1/b\) distinct forward iterates, their moving neighborhoods are disjoint for large \(N\), impossible. It follows that \(y\) is periodic, with period at most \(1/b\).

Write its period as \(p\). If along a further subsequence \(R\,{\rm dist}(y_N,y)\to\infty\), choose the tangent directions of \(y_N-y\) converging to a unit \(v\). For every fixed \(M\), the \(M\) vectors \((DF^p(y))^j v,\ 0\le j<M\), are distinct by hyperbolicity. Taylor expansion at fixed \(M\) hence implies the \(F^{jp}y_N\) are pairwise separated by a positive \(M\)-dependent constant times \({\rm dist}(y_N,y)\gg1/R\). Their \(C_{jp}'/R\) balls are once again disjoint, contradiction for \(M>1/b\). Thus every positive concentration of moving radius \(C/R\) must, after subselection, have its center within \(O(1/R)\) of a true periodic point. The tangent-limit theorem af25cd6a gives \(w_y\ge b\). This last conclusion uses a closed *bounded* tangent ball and the fact its measure limit is \(w_y\delta_0\); without the moving-center exclusion it would not follow.

In particular, for any fixed \(\epsilon>0\) remove the disjoint balls \(B(x,\delta/R)\) for the finitely many \(x\) with \(w_x\ge\epsilon\), where \(\delta>0\) is an arbitrarily small fixed constant. Write \(\mu_N^{\rm rem}\) for the remaining subprobability. For each **fixed** radius multiplier \(C\),
\[
 \limsup_N \sup_y \mu_N^{\rm rem}(B(y,C/R))\le\epsilon.                 \tag{3}
\]
If not, a moving residual ball with mass \(b>\epsilon\) would yield an original concentrating ball and thus a removed periodic point \(x\) with \(w_x\ge b\) within bounded scaled distance. The residual mass in any bounded tangent disk about \(x\) minus \(B(x,\delta/R)\) tends to zero, since the positive tangent measure is \(w_x\delta_0\), contradiction. This argument uses original-state invariance rather than claiming that a sharply excised remainder is invariant.

## 2. Finite covering and the squared gated Fourier estimate

For each fixed \(d\ne0\) the displacement \(\Delta_d(z)=J(F^{-d}z-z)\) is a smooth finite-sheet covering of the torus. Indeed in the fixed adapted chart of the literal small nonlinear kick, the derivative of every genuine forward date preserves the same strict unstable cone with expansion at least 5 (native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md §3; TRACE2218). Thus **each** derivative of a positive \(r\)-iterate maps the fixed cone strictly into itself. Acting on its compact interval of projective slopes yields a fixed slope, and the expanding cone gives a derivative eigenvalue of modulus \(>1\) along it (iterate the single derivative repeatedly in the same fixed frame, or use longitudinal expansion). Area preservation gives the reciprocal modulus for its other eigenvalue, so 1 is not an eigenvalue, at any base, including nonperiodic bases. The negative-iterate derivative is the inverse of such a matrix at its other base. Hence \(D\Delta_d\) is nonsingular everywhere. Compactness and the inverse function theorem yield a finite covering, with a fixed sheet count \(D_d\) and bounded inverse-chart derivatives for this \(d\). In particular all inverse images of a small radius \(B/R\) ball can be enclosed in at most \(D_d\) radius \(C_{d,B}/R\) balls. Merely knowing hyperbolicity at periodic points alone would not have justified this global assertion.

Put \(\gamma_N=(\Delta_d)_*\mu_N^{\rm rem}\). By (3), its maximum mass in any radius \(B/R\) ball has limsup at most \(D_d\epsilon\) for each fixed \(B\). For an arbitrary positive subprobability \(\gamma\) on the torus,
\[
  \sum_k\pi_N(k)\left|\int e(k\cdot t)d\gamma(t)\right|^2
    =\iint H_{f,R}(t-u)d\gamma(t)d\gamma(u)
    \ \le\ \sup_t\gamma(B(t,B/R))+C_{f,L}(1+B)^{-L}.                 \tag{4}
\]
The expression on the right of the equality is real nonnegative by the sum-of-squares on the left; the inequality follows by taking the absolute of the elementary kernel, \(|H|\le1\) and its uniform Schwartz tail. No sign or factorization of \(H\) is assumed.

For each of the finitely many removed points \(x\), all \(|k|\le C_fR\) see its ball output equal to \(e(k\cdot\Delta_d(x))\) times the ball mass with absolute error at most \(C_{d,f}\delta\) times that mass. Its ball mass tends to \(w_x\). The omitted orbit-model atoms of individual weight \(<\epsilon\) contribute at most \(\sum_{0<w_x<\epsilon}w_x\to0\) as \(\epsilon\downarrow0\) by summability. Finally af25cd6a's *pre-summation* operator comparison gives
\[
 \widehat\eta_{i,k,N}(d)=\int e(k\cdot\Delta_d(z))\,d\mu_N(z)+O_{d,f}(R/\sqrt N+R^2/N)
\]
uniformly in the gated labels. Apply (4) to the remainder, and let \(N\to\infty\), \(B\to\infty\), then \(\delta,\epsilon\downarrow0\). This proves (2). For an orbit, its contribution equals \(w_x\sum_l e(k\cdot J(x_{l-d}-x_l))\), exactly the \(d\)-th Fourier coefficient of its portion of (1) by the finite cyclic autocorrelation identity. This also fixes the sign convention there. The zero coefficients agree identically. On the compact circle the unit bounded-Lipschitz test ball has finite uniform nets; approximate each net function uniformly by a fixed trigonometric polynomial and apply (2) to finitely many coefficients. Uniform boundedness then proves the stated mean-square bounded-Lipschitz convergence.

**The actual distribution of the remaining phases is also determined.** Under the empirical gated physical labels \(k\), for each finite list of orbit points \(x\) the vectors \((e(k\cdot Jx))_x\) converge in law to Haar on the closed compact subgroup generated by the image of the **same** lattice \(\mathbb Z^2\), not to independent phases in general. Indeed the integral of each character is \(H_{f,R}(\sum n_x Jx)\), which tends to zero unless this torus point is zero, in which case it is one. The countable (metrizable) product statement follows by compactness and its cylinder characters. The map from the orbit phases to probability measures in (1) is continuous by summability of the orbit weights and the finite trigonometric formulas. Hence the empirical laws of the individual \(\eta_{i,k,N}\), viewed as probabilities on probabilities, converge to the pushforward of this true subgroup Haar law by (1). This describes actual deterministic displacement sampling only, not a random-phase assumption about the quantum map. Averaging the model over the subgroup kills \(e(k\cdot J(x_{l-d}-x_l))\) whenever the sites differ, recovering the exact uniform \(p\)-combs of af25cd6a.

## 3. Quantitative near-critical collar and a population bound at every scale

For the true shoulder with \(N/(R^2\log N)\to0\), the physical eigenstate bound \(\sup_y|\langle G_y,\psi_i\rangle|^2\le C/\log N\) implies \(\mu_N(B(y,s))\le C N s^2/\log N\) at every center (the measure here is the equal-cell continuous extension). Push forward by the finite covering; each of the dyadic annuli in (4) costs at most \(C_d N\,4^j/(R^2\log N)\) times Schwartz weight \(C_{f,L}2^{-Lj}\); a trivially bounded macroscopic exterior is also \(O_{d,f}(R^{-L})\). Thus at every fixed \(d\ne0\), for every individual input state on all native levels where the dispersion holds,
\[
 \sum_k\pi_N(k)|\widehat\eta_{i,k,N}(d)|^2
 \le C_{d,f}\!\left(\frac{N}{R^2\log N}+\frac{R^2}{N}+R^{-2}\right)              \tag{5}
\]
for large \(R=o(\sqrt N)\), whether or not its right side is already small. We used the **square** of the uniform fixed-\(d\) Egorov error when bounding the squared absolute Fourier coefficient. Consequently almost all the individual single Weyls give Haar-angle weak law uniformly over the choice of eigenstate in this shoulder, e.g. \(R=\sqrt N/(\log N)^{1/4}\) has \(O_{d,f}((\log N)^{-1/2})\) second moment per fixed nonzero harmonic. Again the negligible exceptional label set can depend on the state.

For the *averaged* \(\nu^f_{i,N}\) at every \(1\ll R\ll\sqrt N\), a separate quantitative population statement is available (independent observation of the fundamental lane). Indeed \(N^{-1}\sum_i\mu_{i,N}\) equals area exactly in every orthonormal eigenbasis. The fixed-clock identity of af25cd6a and the nondegenerate fixed-point neighborhoods give
\[
 {1\over N}\sum_i |\widehat\nu_{i,N}^f(d)|\le C_{d,f}\big(R^{-2}+R/\sqrt N+R^2/N\big).
\]
In particular a density-one set of inputs has averaged Haar-angle law at every prescribed such mesoscopic radius, with the displayed fixed-mode population bound. This is separate from the individual-k squared estimate (5). A named small physical shift, an individual state at an arbitrary slower radius without the scar analysis, the unmarked microscopic point process and the original signed \(J_2\) cannot be concluded from the population statement. All these results are for genuine eigenstates of the unchanged fixed map; no claim of native periodic scarring or of a prize-level solution of BGS is being made.
