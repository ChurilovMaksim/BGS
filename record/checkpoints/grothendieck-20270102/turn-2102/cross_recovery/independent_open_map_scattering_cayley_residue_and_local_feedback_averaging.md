# Independent scattering audit and exact aperture-compressed Cayley/slope identity

Source d8b47e8eab1fc2ca201eeb4fec276f5a4adac29c0437193d9e7318d48ee11a94, §§1–3: independent analytic PASS. Full colligation is unitary by commuting Q,G and Q²+G²=I. Internal loop x=z x' gives S; polarized conservation gives the stated defect kernel. Differentiating in w gives positive S* z S'(z), with sign as stated. BB*=I−AA* telescopes after cyclic trace, stability guarantees convergence. Feedback determinant order is correct by Sylvester identity. Sherman–Morrison gives the stated rank-one difference with two factors (I+Q)^−1; t=1−2β and u_eff=(z+it)/(z−it), so dz=t dz_eff. Decoupled channels and rank issues are properly scoped. FUP gives the stated geometric block tail, not statistics.

## Exact Cayley conjugacy, all finite dimensions

Set T=I+Q, L=G T^−1, D_eff=L²=(I−Q)/(I+Q). Write R_A(z)=(I−zA)^−1, R_U(z)=(I−zU)^−1. For z where both resolvents exist,

    (I−S(z))^−1 = T^−1 + z L R_U(z) U L.                         (1)

Indeed I−S=T−z G R_A U G; Woodbury gives the second resolvent of I−zA−z U G T^−1 G=I−zU, since A+U G T^−1 G=U. Consequently, since 2T^−1−I=L²,

    i(I+S)(I−S)^−1 = L i(I+zU)(I−zU)^−1 L.                    (2)

This is exact even if L has a kernel, off the finite closed pole set. It is an actual compression of the physical matrix cot transform, not merely a one-port scalar.

For z on the unit circle at a closed eigenvalue, let E=ker(I−zU), W=ker(I−S(z)). The map E→W, ψ↦y=Lψ, is an isomorphism: the actual colligation with u=v=y yields x=ψ=z R_A B y, while v=Gψ−Qy=y. Conversely y∈W defines ψ=z R_A B y, with Gψ=(I+Q)y hence y=Lψ; the internal closed equation gives ψ∈E. In particular injectivity on E holds even if L has a kernel, by stability and the loop relation. The delay of the root source satisfies, exactly,

    <Lψ,T_S(z)Lφ>=<ψ,φ>, ψ,φ∈E.                               (3)

This follows from T_S=B*R_A*R_A B and z-unit modulus. Thus the delay form on the crossing space is the inverse aperture compression in coordinates given by the isometry L|_E (P_E L² P_E)^−1/2. More explicitly its eigenvalues as a compressed form equal reciprocals of the positive eigenvalues of P_E D_eff P_E on E. This statement includes multiplicity and uses no gaps. The physical marked residues of (2) are exactly L P_E L; no uncontrolled eigenvector-independence assumption.

## Narrow scalar feedback average can preserve the local law

General theorem under an explicit relative QE input: assume d_N=Tr D_eff/N>0 and, for T_N finite,

    ||(1/T_N) Σ_{t<T_N} U^−t(D_eff/d_N−I)U^t||_{2,N}=r_N=o(1).

Assume T_N/(N d_N²)→0. For scalar feedback K=e^{iχ}I, U_χ=U fχ(Q), fχ(q)=(q+e^{iχ})/(1+q e^{iχ}). Its instantaneous right selfadjoint phase generator is

    Hχ=(1−Q²)/(1+Q²+2Q cosχ)=D_eff+O(χ²)                        (4)

in op norm uniformly |χ|≤1/2. Also ||Uχ−U||≤C|χ|. For |χ|≤b_N=L_N/(N d_N), choose L_N→∞ slowly so L_N r_N→0, L_N² T_N/(N d_N²)→0, L_N b_N²/d_N→0. Such choice exists when d_N≫N^-2/3 (e.g. inverse iterlog), in addition to stated T premise. Telescoping Uχ powers shows its T-average of D_eff/d_N−I differs from that for U by ≤C T_N |χ|/d_N in op norm. Therefore every Uχ eigenbasis satisfies

    (1/N)Σ |<ψ_j,(Hχ/d_N−I)ψ_j>| ≤ r_N + C(T_N |χ|/d_N + χ²/d_N).   (5)

Choose continuous real eigenphase lifts θ_j(χ), following the analytic finite-dimensional unitary branches on the compact χ interval (local analytic selfadjoint logarithm plus Rellich, with patches at cuts); at almost every χ, their derivatives are diagonal entries of Hχ in a compatible orthonormal eigenbasis. The formula holds at multiplicity by diagonalizing the crossing compression. From (5), integration yields

    sup_|χ|≤b_N (1/N) Σ_j N |θ_j(χ)−θ_j(0)−d_Nχ| = o(1).        (6)

Now integrate the uniform physical origin, matching these labels after translating by d_Nχ. For each compactly supported smooth local test f on the scaled circle, the L1 difference of the point integrals is bounded by C_f (1/N)Σ_j N|θ_j(χ)−θ_j(0)−d_Nχ| (the integral of a translated f against Lebesgue costs its L1 variation times shift). The same holds for bounded Lipschitz cylinder tests and bounded Laplace tests f≥0. Since the origin is uniform, the deterministic common shift is irrelevant. Hence the local laws of U and Uχ are asymptotically equal in these convergence-determining tests, uniformly on the narrow feedback range. Averaging over any distribution in this range preserves the original weak-law target. This conditional theorem is not a full phase average and does not infer a scattering level correlation. Actual applicability requires relative QE for D_eff (not merely for unrelated P). In the hard-aperture Q=I−P case D_eff=P exactly. For smooth genuine Q, one can transfer actual symbol calculus and relative QE to the positive symbol (1−q)/(1+q) only with the verified product/remainder and area bounds. The abstract identities (1)–(3) require none of these additional inputs.

A fixed-radius actual smooth aperture avoids any rate assumption on shrinking-ball QE: if Q_N is the physical AW quantization of a fixed smooth q∈[0,1] with ∫(1−q)>0, fixed-symbol product calculus gives D_eff=Op((1−q)/(1+q))+o_op(1). Indeed multiply the proposed quotient by I+Q_N and use the smooth product calculus; inversion costs at most one. The normalized trace tends to d=∫(1−q)/(1+q)>0. Fixed-time Egorov and trace calculus for the actual native U identify the normalized HS norm of each fixed T average with the classical area time average of the centered quotient, which tends to zero by area ergodicity (same argument as maintained recentered-holonomy-symbol-and-qe.md §QE). Choose T_N→∞ slowly by diagonal selection with T_N/N→0. This verifies all hypotheses of the narrow feedback averaging theorem for this genuine physical family, whenever its open contraction is separately known stable for invoking the scattering interpretation. No claim that every smooth aperture satisfies the stated superpolynomial FUP follows from QE; they are independent premises.
