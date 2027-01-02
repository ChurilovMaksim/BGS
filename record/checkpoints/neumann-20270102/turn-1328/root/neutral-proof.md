# Beyond uniform hyperbolicity: exact arithmetic clock and full Bloch-relative fidelity for every ergodic analytic toral degree

**Provisional companion to 7f038aea, 17fb05ef and 952dfda6.** Let \(A\in \mathrm{Sp}(2s,\mathbb Z)\) with \(A\equiv I\pmod2\) have **no root-of-unity eigenvalue**, but permit eigenvalues on the unit circle, repeated irreducible factors, and rational Jordan extensions. This is ergodicity of the bare toral automorphism, not an assumption of uniformly hyperbolic or ergodic *perturbed* dynamics. Apply any fixed analytic Hamiltonian quantization sequence as in 7f038aea with genuinely non-affine classical map \(G=A\circ\phi\). Use the same physical odd toral Weyl/comb exact covariance on the actual returning Bloch fibres. Let H be its bare twist action, \(C=H^T\), and f run over the distinct rational irreducible factors of C. For a root λ_f of f, put
\[
        D_f(m)=\left|\mathrm{Nm}_{\mathbb Q(\lambda_f)/\mathbb Q}(\lambda_f^m-1)\right|,
        d_f=\deg f,\qquad
        \mathfrak D(m)=\min_f D_f(m)^{1/d_f}.
\]
All D_f(m) are nonzero positive integers, so this clock can be specified exactly by the characteristic factor resultants, without small-divisor phase assumptions. Uniformly for every positive integer m, the true dual mesh length obeys
\[
             c_A\mathfrak D(m)\le R_m\le C_A\mathfrak D(m).               \tag{1}
\]
Consequently the simultaneous physical twist cell / bare mod-N displacement variation is asymptotically uniform for every fixed rectangle partition **if and only if** \(\mathfrak D(m)/N\to\infty\). Whenever this exact arithmetic criterion holds, the genuine full relative process fidelity satisfies
\[
   |\Gamma_m|^{-1}\sum_{\chi\in\Gamma_m}
      \left|N^{-s}\operatorname{Tr}(B_{m,\chi}^*F_{m,\chi})\right|^2\longrightarrow0.       \tag{2}
\]
In particular (2) holds uniformly on all true Heisenberg bands of D_N=N^s (and every m/log N→∞), even for a nonhyperbolic ergodic bare symplectic automorphism and no assumptions on the Lyapunov exponents of G. The implication to (2) is not an equivalence or a closed zero-twist spectral universality theorem. It does not impose a new random perturbation or vary the physical strength.

## 1. Exact dual length from field norms without hyperbolic gap assumptions

The lower proof of 7f038aea §1 goes through verbatim with the actual positive D_f(m) replacing the exponential estimate: in a finite rational invariant composition filtration for C, take the least index i containing a nonzero integer vector q. Its projection x on this irreducible quotient is nonzero and lies in a fixed integral-denominator fractional number-field lattice. Thus \(|\mathrm{Nm}(x)|\ge c>0\). The projection of \((C^m-I)q\) is \((\lambda_f^m-1)x\ne0\). Each field embedding of that projection is a fixed bounded real-linear function of \((C^m-I)q\); product gives \(\|(C^m-I)q\|^{d_f}\ge c_f D_f(m)\). The quotient choice handles rational Jordan extensions irrespective of neutral roots. The upper proof of 952dfda6 chooses, for any minimizing f, an actual simple rational invariant subspace of type f inside \(\ker f(C)\). Its full-rank integral lattice maps under C^m−I into the genuine dual image lattice, with covolume multiplied by D_f(m). The elementary half-ball lattice pigeonhole argument on this fixed-dimensional subspace yields a nonzero point of length at most \(C_fD_f(m)^{1/d_f}\). There are finitely many f, so both constants can be chosen uniformly in m, even when the minimizing factor changes. The proof uses no Diophantine lower estimate for \(\lambda_f^m-1\).

Apply the exact sufficiency smoothing of 7f038aea §2 and the sharp primitive character exclusion converse 17fb05ef, which require only nonsingularity of H^m−I over the reals. In particular at bounded \(\mathfrak D(m)/N\) a fixed small cell loses an order-one reference mass in a suitable varying character-residue test, even if the total returning-sheet count grows faster than N^{2s}. This is a genuine anisotropic mesh obstruction, not a claim about spectral phase amplitudes.

For the stated large-clock consequence one can directly use D. A. Lind, *Dynamical properties of quasihyperbolic toral automorphisms*, ETDS 2 (1982), 49–68, §4 Lemma 4.1 pp. 55–57, [DOI](https://doi.org/10.1017/S0143385700009573): for an ergodic integer unimodular automorphism C, its nonzero image lattice (C^m−I)Z^d avoids a ball of exponentially growing radius for all sufficiently large m. This is the strong form, whose proof at neutral eigenvalues uses the Gelfond estimate, not the weak subsequence form. The exact original published PDF was directly checked. Equivalence of the paper's adapted norm and the Euclidean norm gives R_m≥c e^{ε_A m} and hence the claimed superlogarithmic consequence. Alternatively its equation (4.2), the subexponential lower bound for each unit-modulus non-root-of-unity algebraic eigenvalue, gives
\[
 \log R_m= m\min_f h_f/d_f+o(m),\quad
 h_f=\sum_{f(\lambda)=0}\log^+|\lambda|>0,
\]
by (1) (positivity follows from Kronecker's standard algebraic-unit criterion, or the exponential lower bound just cited). At neutral roots the exact excess uses D_f(m), not the hyperbolic simplified formula αm−log N. The earlier entropy indicator is classical; neither Lind nor Fannjiang–Wołowski's different noisy dissipation result asserts (2).

## 2. Analytic relative propagator nontranslation without an expanding/contracting centralizer assumption

The sole extra classical step needed beyond 7f038aea is that every fixed nonzero iterate G^r is non-affine. Suppose G^r is an affine torus automorphism \(T(x)=A^r x+b\). Since G commutes with T, write the lift \(G(x)=Ax+h(x)\), h periodic, and obtain
\[
                  h(Tx)-A^r h(x)=c
\]
for a fixed vector c (using a constant integer deck correction). Integrate over Haar, since T preserves Haar; subtract the mean of h to get \(h_0(Tx)=A^r h_0(x)\), with zero mean. For each nonzero Fourier label k, the orbit \(k_j=(A^{rT})^j k\) for j∈Z has distinct integer vectors: equality at two indices would give a root-of-unity eigenvalue of A^T. Therefore \(|k_j|\to\infty\) as \(|j|\to\infty\), because there are only finitely many bounded integer vectors. The Fourier equation gives
\[
          \widehat h_0(k_j)=\zeta_j A^{-rj}\widehat h_0(k),\qquad |\zeta_j|=1 .       \tag{3}
\]
(The phase is the product of the actual affine shift factors; no ergodic random phase is assumed.) By the Riemann–Lebesgue lemma the left tends to zero in both directions. An invertible finite-dimensional matrix has no nonzero vector whose two-sided orbit tends to zero: by complex Jordan decomposition, a component with modulus >1 grows in one direction, one with modulus <1 in the other, and a modulus-one component is either bounded away from zero or grows polynomially in at least one direction. Projections onto its generalized eigenspaces are fixed bounded maps, so cancellation between distinct components cannot evade this. Hence \(\widehat h_0(k)=0\) for each nonzero k, and h_0=0 by Fourier uniqueness. G would be affine, a contradiction. This proof survives arbitrarily large elliptic Jordan blocks; no nonlinear dynamical ergodicity or hyperbolicity of G was used. Analyticity of the actual maps then excludes agreement of a relative classical r-step map with a translation on any positive-volume set unless identical.

All of the fixed-time physical Weyl/comb estimates and the trace-null partition argument of 7f038aea §3 now hold, giving uniform o(1) largest Weyl amplitude for every fixed positive r. The true residue character Parseval, exact cyclic Fejér on the common H-permuted field and adaptive per-sheet coefficients remain verbatim (§4). Together with the exact mesh criterion this proves (2). In the neutral case there is no reliance on a hyperbolic short return trace formula or on classical mixing beyond the arithmetic bare lattice.

**Prior and scope:** Lind's strong result and its exact unit-eigenvalue condition, the arithmetic factor norm and elementary lattice pigeonhole are prior ingredients. New proposed scope is the exact determinant-dependent two-sided dual length and the resulting full actual Bloch-relative monodromy fidelity for arbitrary ergodic toral symplectic degree and analytic non-affine G, without hyperbolicity of either. The criterion is iff for joint cell/residue variation, sufficient only for bare-relative fidelity; failure of this mechanism cannot be promoted to a universal failure of (2). No result here determines the original unreferenced fixed-physical-τ BGS Sine2, J2 or signed Half. Finite and Lean kernels below are bounded obligations, not a formalization of this full analytic proof.
