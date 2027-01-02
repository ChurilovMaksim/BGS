# The only non-Haar conditional phase laws below the Planck displacement scale are rational combs of genuine periodic scars

**Fixed native system, with a new classification.** Let \(U=U_N\) be the original unheated nonlinear map at its literal coupling \(10^{-80}\), \(F\) its actual ordinary-convention classical map, \(G_y\) its normalized physical coherent grid and \(W_k\) its ordinary Weyls. Angles below are in **turns**. Choose any sequence of genuine normalized eigenvectors \(U\psi_i=e(\theta_i)\psi_i\), any sequence \(R_N\to\infty\), \(R_N/\sqrt N\to0\), and any fixed nonnegative nonzero \(f\in C_c^\infty(\mathbb R^2)\). The real space translation of \(W_k\) has size \(O(R_N/N)=o(N^{-1/2})\). Form the probability on the circle
\[
 \nu^{f}_{i,N}={1\over R_N^2 Z_N}\sum_{k\in\Omega_N,j}
       f(k/R_N)|\langle\psi_j,W_k\psi_i\rangle|^2\,\delta_{\theta_j-\theta_i},
 \qquad Z_N=R_N^{-2}\sum_k f(k/R_N)\longrightarrow\int f.
\]
Use centered labels, or periodize \(f\); these coincide eventually on its compact support. There is no randomization of the unitary, twisting of its boundary, or averaging over eigenvectors, clock origins, or dimensions. The deterministic displacement sum defines a marked observable of the *one* native spectrum. For any orthonormal eigenbasis its measure is independent of basis choices in output multiplicities.

Every weak subsequential limit of these conditional laws has the exact form
\[
 \boxed{\quad (1-\sum_{p\ge1}a_p)\,d\theta+
                    \sum_{p\ge1}a_p\,{1\over p}\sum_{r=0}^{p-1}\delta_{r/p}.\quad}        \tag{1}
\]
The nonnegative weights arise from actual periodic points of \(F\) of primitive period \(p\); nothing here asserts a positive weight occurs. On the true \(41^n\) tower the Haar-angle coefficient is bounded **below by a system constant** \(c_*>0\) uniformly over all input eigenstates and every such rate of divergence \(R_N\), even arbitrarily slow. All odd levels for which the cited native fixed-time wavepacket and hyperbolic input hold give the bare classification (1) without needing the tower erasure bound. Weights can lose mass between spatial scales. They do not refer to an assumption that all semiclassical measures are Liouville.

At fixed \(R_N\), the classification is universal in the *shape* of the displacement gate: for any two prescribed gates \(f,g\) as above, \(\sup_i d_{\rm BL}(\nu^f_{i,N},\nu^g_{i,N})\to0\), allowing all unit eigenvectors in degenerate spaces. There is no continuous nonuniform phase density and no singular continuous component in any of these limits. In particular **absence of an atom at phase difference zero** in a subsequential limit is equivalent to that limit being exactly Haar-angle, though no information about intervals of the unfolded \(1/N\) scale follows merely from weak convergence. For any \(N/(R_N^2\log N)\to0\) in the sub-Planck regime, Haar-angle is the unconditional limit for every individual eigenstate uniformly. At the critical scale \(R_N\asymp\sqrt N\) the stronger direct logarithmic angular resolution theorem 80434396 applies to fixed rescaled profiles without the expansion argument below.

## 1. Physical fixed-clock identity at moving displacement scale

Use the normalized one-body coherent synthesis \(A(h)=N\int h(y)|G_y\rangle\langle G_y|\,dy\) on the unit-area torus, with \(G_y\) constant on the true grid cells; \(\mu_{i,N}\) is the corresponding honest probability \(N|\langle G_y,\psi_i\rangle|^2dy\). For all nonzero *fixed* integers \(d\), fixed not merely modulo a power of \(N\), we have
\[
 \int e(d\theta)\,d\nu^f_{i,N}
   =\int H_{f,R_N}\!\left(J(F^{-d}y-y)\right)\,d\mu_{i,N}(y)
       + O_{f,d}(R_N/\sqrt N+R_N^2/N),                               \tag{2}
\]
where \(H_{f,R}(t)=(R^2Z_N)^{-1}\sum_{k} f(k/R)e(k\cdot t)\).
The harmless fixed torus lattice isometry \(J\) and inverse-time direction come from the physical correspondence between Weyl displacements and scalar characters; reversing both conventions does not affect (1).

Here are operator-norm details valid for *any* \(R_N=o(\sqrt N)\), not just \(N^\delta,\delta<1/2\) fixed. Write \(V u(y)=\sqrt N\langle G_y,u\rangle\), an exact isometry. The matrix \(V U^d V^*\) has kernel \(N\langle G_x,U^dG_y\rangle\) with true normalized fixed-clock bound \(C_{d,L}N(1+\sqrt N\,{\rm dist}(x,F^d y))^{-L}+O_{d,M}(N^{1-M})\) for any prescribed fixed \(L,M\). This is FM013's normalized finite polynomial-Gaussian propagation, off-center version justified in 824cfe0e §3; fixed smooth center transport moves grid rounding by \(O_d(N^{-1})\). The corresponding frame kernel is the \(d=0\) case. Multiplying by \(h(x)-h(F^d y)\) costs a Lipschitz factor times that distance. For \(L>4,M>3\), Schur row and column integrals of the resulting absolute kernel are \(O_d({\rm Lip}(h)/\sqrt N)\), using preserved volume for a row integral and the fixed distance tail. Pre/postcompose with \(V^*,V\) to get
\[
 \|A(h)U^d-U^d A(h\circ F^d)\|
      \le C_d{\rm Lip}(h)/\sqrt N .
\]
The same argument for the \(V V^*\) commutator gives
\(\|A(h)A(g)-A(hg)\|\le C\|h\|_\infty {\rm Lip}(g)/\sqrt N\).

For each \(|k|\le C_fR_N\), there is the ordinary character \(\chi_k(y)=e(k\cdot Jy)\) with \(A(\chi_k)=\alpha_k W_k\), up to a harmless unit convention for each \(W_k\). Indeed translating coherent grid cells and using the adjoint Weyl characters yields exactly the one-dimensional Weyl mode; the modulus of its multiplier is \(|\langle G_0,W_kG_0\rangle|\) times the modulus of the normalized grid-cell character average, equal to a product of sinc factors. The true Gaussian formula in native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md §2 gives \(|\alpha_k|=1+O_f(R_N^2/N+e^{-cN})\) uniformly; all arbitrary phase choices cancel in \(W_k^* \cdots W_k\). Combining the last three estimates at fixed \(d\) yields
\[
 W_k^* U^d W_k U^{-d}
   = A(\overline{\chi_k}(\chi_k\circ F^{-d}))
        +O_{d,f}(R_N/\sqrt N+R_N^2/N)
\]
uniformly on the gate. The left when tested on the input eigenvector is its genuine output Fourier harmonic at \(k\), with its own initial eigenphase removed. This proves (2). Poisson summation supplies
\[
 H_{f,R}(t)= Z_N^{-1}\sum_{n\in\mathbb Z^2}\widehat f(R(n-t)),\qquad
 |H_{f,R}(t)|\le C_{f,L}(1+R\,{\rm dist}(t,0))^{-L}
\]
after increasing the Schwartz decay in the replica sum; \(H_{f,R}(0)=1\) exactly. No sign hypothesis on \(\widehat f\), or time-uniform high derivatives of \(F^d\), is needed.

## 2. Tangent invariance rules out all nontrivial profile at each periodic atom

Take any subsequence where the circle law converges. Refine it so the Husimi measures converge weakly to a probability \(\mu\), and for each periodic point \(z\) the rescaled local finite measures converge vaguely on \(\mathbb R^2\) to \(\sigma_z\). Explicitly test \(h(R_N(y-z))\) in a fixed injective coordinate ball about \(z\), with any cutoff equal to one near its center, against \(\mu_{i,N}\), for compactly supported smooth \(h\). Weak-star sequential compactness, separability, and countability of the periodic points (each fixed-time fixed set is finite for the genuine Anosov map) allow a common refinement; mass may escape to infinity in these local limits.

For any smooth compact test \(h\), fixed order Egorov above with \(h_N(y)=h(R_N(y-Fz))\), cut off in a local chart, gives
\(\int h_N(y)d\mu_{i,N}-\int h_N(Fy)d\mu_{i,N}=O_h(R_N/\sqrt N)=o(1)\);
this uses exact invariance of the eigenstate density matrix. Only \(y\) within \(O_h(1/R_N)\) of the *unique* \(z\) contributes to the second term because \(F\) is a diffeomorphism. In \(v=R_N(y-z)\), \(R_N(Fy-Fz)=DF(z)v+O_h(1/R_N)\) uniformly on this bounded support. Therefore
\[
           \sigma_{Fz}=DF(z)_*\,\sigma_z .
\]
If the least period is \(p\), the finite positive \(\sigma_z\) is invariant under the hyperbolic linear map \(DF^p(z)\) on \(\mathbb R^2\). Its only recurrent point is zero: every vector with nonzero unstable coordinate escapes forward, while every nonzero stable vector tends to zero and is not recurrent to its original position. By Poincaré recurrence for a finite invariant measure, or by disjoint fundamental annuli on these linear orbits, **\(\sigma_z=w_z\delta_0\)**. In particular \(w_z=w_{Fz}\), and it is not permissible to replace an unknown local eigenstate measure by a Gaussian. The above argument shows it is a scalar atom at this magnified scale or has escaped from it. Also \(w_z\le\mu(\{z\})\): compare any fixed scaled ball with an arbitrarily small fixed closed macroscopic neighborhood and use weak convergence, then shrink. For each fixed \(b>0\), the mass of \(B(z,b/R_N)\) tends to \(w_z\) along this refinement since the limiting tangent measure gives no mass to that circle. The same statements hold with grid-center rather than continuous cell labels, since \(R_N/N\to0\).

For \(d\ne0\) fixed, \(F^{-d}y-y\) vanishes at exactly finitely many nondegenerate periodic points. On the compact exterior of small disjoint neighborhoods its circular distance from zero is bounded below. Inside a neighborhood of a root \(z\) it dominates \(c_d{\rm dist}(y,z)\) by the inverse function theorem. Thus in (2) scaled radii \(|v|>B\) contribute at most \(C_{d,L}(1+B)^{-L}+o(1)\) after summing the fixed finite neighborhoods. On \(|v|\le B\), smooth convergence of the rescaled displacement and the compact Schwartz Fourier limit give a bounded continuous integrand tending to \(\widehat f(-J(DF^{-d}(z)-1)v)/\int f\). It equals one at the support \(v=0\) of the actual tangent measure. Let \(B\to\infty\) to obtain the exact Fourier law
\[
             \lim \int e(d\theta)\,d\nu^f_{i,N}
                    =\sum_{F^d z=z}w_z,\qquad d\ne0.                 \tag{3}
\]
The zero coefficient is one. Sum \(w_z\) over all points of primitive period \(p\) to obtain \(a_p\), with \(\sum_p a_p\le1\) by domination by the atoms of \(\mu\). The uniform \(p\)-comb has \(d\)-th Fourier coefficient \(1_{p\mid d}\); probabilities on the compact circle are determined by these coefficients. This proves (1), including independence of the chosen gate on every same refined subsequence. Uniform bounded-Lipschitz shape independence follows by contradiction, extracting a common Husimi/tangent subsequence from any allegedly offending states. Only the aggregate weights for each period, not individual orbits of that same period, are recoverable from the phase law.

## 3. Uniform Haar fraction, critical shoulder, and a converse selecting the scale

On the \(41^n\) tower invoke the previously proved *original map* robust Weyl-frame erasure theorem (native_robust_weyl_frame_polynomial_erasure_and_quasistationary_motion_final.md, (1)–(2)). For an exact individual eigenvector and the fixed genuine coherent seed as the other probe it assigns mass at least \(c_*>0\) outside any collection of up to \(\max(N^{-1/2},q/N)^{-\alpha}\) finite-label balls of radius \(0\le q\le aN\). Choose \(q\) comparable to \(N/R_N\), allowing fixed factors and grid rounding. This tends to infinity, \(q/N\to0\), and the number of permitted balls tends to infinity. Thus for **each** finite list of distinct periodic roots, the true total mass in their \(b/R_N\) balls is at most \(1-c_*\) for large \(N\). Pass to the tangent limit, and then exhaust the countable set of all periodic points. This gives \(\sum_p a_p\le1-c_*\), with no multiplication of \(c_*\) by the number of roots. In particular the Haar-angle component is positive even at arbitrarily slowly diverging displacement scale; this is not deduced from semiclassical ergodicity of *most* eigenstates.

If \(N/(R_N^2\log N)\to0\), short true coherent dispersion and the associated spectral Bessel bound give \(\sup_y|\langle G_y,\psi_i\rangle|^2\le C/\log N\) uniformly in all actual eigenvectors. The mass in any fixed-radius scaled ball is then at most \(C_b N/(R_N^2\log N)\to0\). All \(w_z\) vanish; compactness gives true uniform Haar-angle convergence. Without this rate, absence of periodic atoms in all possible input Husimi limits is likewise sufficient. The two angular limits are not unfolded finite Haar \(U(N)\) correlation functions.

Conversely, suppose a sequence of actual eigenstates has Husimi limit \(\mu\) with atoms on genuine periodic points. One can choose some deterministic \(R_N\to\infty,\ R_N=o(\sqrt N)\) along that subsequence slowly enough that **all** these atoms are retained, \(w_z=\mu(\{z\})\), simultaneously. Enumerate the countably many periodic points. Select radii \(s_t\downarrow0\) with negligible boundary mass for the first \(t\) points at each of the finitely many scaled radii \(s_t/l,\ 1\le l\le t\), such that all these ball masses differ from their atom mass by at most \(1/t\); this follows by continuity from above and countability of exceptional radii. By weak convergence, for all sufficiently late indices the analogous actual masses at those finitely many fixed balls are within another \(1/t\). Choose increasing index cutoffs also ensuring \(1/s_t=o(\sqrt N)\), e.g. \(1/s_t\le\sqrt N/t\) on block \(t\). On that block put \(R_N=1/s_t\). Every fixed small scaled ball about every periodic point captures its full atom in the limit, giving the assertion by §2. Accordingly non-Haar conditional laws at **some selectable** arbitrarily slow sub-Planck scale are genuinely equivalent to the possibility of periodic scarring in the original deterministic eigenstates. This is not a claim that a given atom survives an arbitrary preassigned faster magnification or that a native scar has been constructed.

**Boundaries and priority.** The marked phase-difference test uses true eigenstates of the *same* Floquet map and averaging over physical Weyl displacements; TRACE425 instead concerns changing the actual Hamiltonian parameter and typical Breit–Wigner overlap between *different* propagators. The elementary tangent recurrence argument, coherent positivity, and uniqueness of Fourier coefficients are not new general principles. We prove their combined consequence for every native state and all diverging sub-Planck radii; 80434396 dealt directly with a fixed full-Planck gate using a different twisted-frame mechanism. A finite list of \(k\)'s with \(R_N\) bounded is not covered; neither is a claim that the original unweighted eigenangle process converges to Sine₂, that the canonical \(V_N\to8/3\), or that its unresolved signed contribution has been computed. The scalar zero atom in (1) is a macroscopic marked phase-difference atom of a weak limit, not the finite-\(N\) count of equal eigenvalues.
