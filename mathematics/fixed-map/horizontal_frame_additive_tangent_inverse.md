# An extensive genuine horizontal frame forces a mesoscopic approximately invariant adjoint subspace carrying the rare Wilson curvature

**Inverse theorem, not an assumed compact model.** On the actual N=41ⁿ, bad-anti-echo converse frame of raw turn-0150 (2f75b7c3), suppose its orthonormal rank r≥cN and its common polynomial-winding squared defect is e²=N^(−1+o(1)). There is a state-determined positive quadratic form on the real *one-body traceless Hermitian* space whose small spectral subspace K(x) has integrated dimension N^(1+o(1)) and captures the actual additive Wilson generator, its bounded-length rotations, and all the growing-depth Ward fields of `growing_derived_curvature.md` in genuine normalized Frobenius norm. This is stronger than an upper bound on covariance effective rank: most **trace mass** of every such covariance is in a *single* low-dimensional ambient space at the same fiber.

Moreover, prescribe in advance any base-independent label law ν from the actual polynomial winding library. It may put fixed total weights on the broad all-base design, the genuine Lie-dispersion law, and individually share a fixed total among any O(log N) designated true windings, including the basis axes and all the growing-index test labels in `permuted_tensor_bott.md` (b7e9d32c…). The base-local conjugations by that same ν are denoted U_g=Ad(g). For every fixed τ>0, outside base mass o(1), there exists a real adjoint subspace V(x) of traceless Hermitian matrices with

    N^(ε/2) ≤ rank V(x) ≤ 2 N^(1+τ),
    E_ν ||U_g P_V U_g*−P_V||_F² / rank V ≤ C N^(−1/12),                     (1)

where P_V is the orthogonal projection in matrix Hilbert space, and ε>0 is the actual rare Wilson variance exponent. Any O(log N) named positive-mixture labels thus each have relative exit ≤O(log N N^(−1/12)); approximation is in the *adjoint* grassmannian, not in physical normalized HS distance to a compact group. The chosen V lies within K in the relative sense Tr(P_V(I−P_K))/rank V≤CN^(−1/12). More precisely a probability-weighted spectrum of such V's captures most of the trace of the diffused genuine curvature covariance, as proved below. V need not contain the starting unrotated curvature direction itself. No additional white noise, Haar substitution or unrelated comparator group is used. This is a geometric consequence required of an extensive surviving frame; we have not shown that such V cannot exist.

## 1. Count all weak additive stabilizers, not only the observable supplied to a covariance inequality

Use the normalized purification Ψ_x=r^(−1/2)Σ_a |a> x_a(x) of the pointwise orthonormal frame. Let ρ_i,ρ_ij be its physical marginals (trace 1). The design and the `schmidt_cap.md` clipping theorem a8ebe245… give numbers η_x≥0 such that ∫η_x²≤N^(−1+o(1)) and, simultaneously for the finitely many physical pairs,

    ||ρ_ij||_F ≤ r^(−1/2)+η_x.

Indeed ρ_ij has a positive subdensity of op≤1/r with trace loss ≤η_x; its Frobenius norm is ≤r^(−1/2) and the residual Frobenius is at most its trace. Take η_x the maximum of the finite root-mean-squared local word defects times two plus the diamond error; the fixed law one-winding design (95669af0…) or the powered all-base design (8218c522…) makes the latter negligible. There is also ∑_i ∫||√ρ_i−I/√N||_F²≤N^(−1+o(1)) by the true constant one-copy HS gap on the square root (07db6fd7… §4); write s_x for that sum before integration. All these estimates are base-integrated from the actual fixed-label inputs. No supremum of a pointwise word defect is taken.

For an arbitrary single traceless Hermitian A, ||A||₂²=tr_N A², form its signed physical Lie derivative J(A)=Σ_i ξ_i A_i, where ordinary or conjugate slot identifications and Lie-derivative signs are the actual collective representation π₂. Define the positive form T on this real Hilbert space by <A,TA>=||J(A)Ψ_x||². Let K=1_[0,1](T), with its real orthogonal projection P_K; all changes of the chart rotate the corresponding matrix coordinates. The following finite estimate holds for every x:

    dim K ≤ C [N²/r + N²(η_x²+s_x)],       ||(I−P_K)A||₂² ≤ ||J(A)Ψ_x||².    (2)

To prove it, on each leg let B_i be the sum of eigenspaces of ρ_i with eigenvalue <1/(2N). Each such eigenvalue costs ≥(1−1/√2)²/N in the squared Hellinger marginal deficit, so Σ rank B_i≤C N s_x. On Hermitian matrices restrict to A_i B_i=B_i A_i=0 for each leg, pulling the condition back with the slot's ordinary or conjugate linear *real* isometry. This costs at most 2N Σ rank B_i real codimensions. On this subspace the sum of the four diagonal terms Tr ρ_i A_i² is ≥2||A||₂². For each cross term, the bilinear form (A,B)↦Tr ρ_ij(A_i⊗B_j) has Hilbert–Schmidt norm as a real superoperator ≤N||ρ_ij||_F: take any Hermitian tr_N-orthonormal basis, whose tensor products divided by N are ordinary Frobenius orthonormal Hermitians. Restriction, selfadjoint-part symmetrization, signs or conjugation isometries cannot increase this bound. The sum of the twelve ordered cross terms has squared HS norm ≤C N²(r^(-1)+η_x²). Off the eigenspaces of its symmetric part with absolute eigenvalue ≥1/2, dimension bounded by four times that HS norm squared, the cross form is at least −||A||₂²/2. Hence T≥3I/2 on a subspace of the required codimension. Min-max proves the dimension bound in (2), and the leakage inequality follows directly from the definition of its spectral projection. The same proof works if the four matrices form an **independent tuple** in a direct sum: use the sum norm on tuples, threshold 1/8 instead of 1, and each diagonal lower ≥1/2. Thus (2) is a simultaneous inverse constraint on mixed additive fields, not just a scalar effective rank.

In particular ∫dim K≤N^(1+o(1)) and every tested family has integrated squared Frobenius distance from K at most its genuine integrated Ward error. There is no assumption that K is exactly Lie closed. For bounded A,B, ||J(i[A,B])Ψ||≤4||A||op ||J(B)Ψ||+4||B||op ||J(A)Ψ||, so bounded representatives of successively narrower Ward cuts do produce near K brackets. Actual masks and normalization are treated in 1565e4a0…, not by clipping a single-leg eigenvalue in the Ward equation.

## 2. Trace concentration for a long adjoint walk with the genuine curvature as its seed

Let D=D_R(x) be the actual traceless real-rectangle Wilson marker, t=tr_N D²≥cN^ε, L=tr_N|D|≤C log N, M=||D||op≤C N^η, η=10^(−8), uniformly by native 72558db8…. Its true four-slot squared Ward error integrates to N^(−4/5+o(1)). Use a first, common all-base true design label h with positive-operator accuracy ≤N^(−10); on real tr_N-Hermitian matrix Hilbert space define a density matrix

    X₀(x) = E_h |hDh*><hDh*| /t.

The Cauchy/rare-trace estimate from 72558db8… gives ||X₀||op ≤ (1+o(1))L²/t ≤ N^(−ε+o(1)) uniformly, and Tr X₀=1. Use the fixed lazy adjoint channel ℒ(X)=(X+E_ν U_g X U_g*)/2, X_j=ℒ^j X₀. It preserves positivity, trace and this operator upper bound. These are bona fide covariances of the actual D under products of genuine gates. For j≤m=floor(N^(1/3)),

    ∫ Tr((I−P_K) X_j) dx ≤ N^(−1/3+2η+o(1)).                               (3)

Indeed every draw is a common product word of length at most m+1, allowing idle steps. For each fixed label from the finite polynomial library the direct-integral vector displacement is ≤e up to a common bounded factor for a compound effective gate. Minkowski/telescoping bounds it by C(m+1)e for that product. For an actual rotated D, pull J through that product, costing at most 4M times this displacement in integrated norm, in addition to the initial Ward defect. After squaring and dividing by the uniform lower bound for t, (2) gives (3), already without the extra power from t. This only uses the polynomial number of *letters in one test* and no assumption on a physically evolving independent-shore sequence.

## 3. Entropy increment, spectral coarea, and all the named gates at once

As X_j acts on at most N² real matrix coordinates, the von Neumann entropy S(X_j) lies between zero and 2log N; it is nondecreasing. All matrices here may be complexified without changing eigenvalues or real spectral subspaces. If the lazy draw takes X to X_g with mean Y, then

    S(Y)−S(X) = E Tr X_g(log X_g−log Y) ≥ E ||√X_g−√Y||_F².

For the last inequality diagonalize the two densities separately, insert squared transition overlaps, and use the scalar inequality a log(a/b)−a+b≥(√a−√b)². Zero eigenvalues follow by continuity, or by the fact that Y supports the inputs for almost every draw. Since the identity receives probability 1/2, triangle bounds E_ν||U_g√X U_g*−√X||_F² by a fixed multiple of this entropy increment. Integrate and sum j<m: there is a *single* j<m, independent of x, with integrated nonlazy cost ≤C log(N)/m.

Write X=X_j and P_u=1_{X>u}, u≥0. The measure rank(P_u)du has total 1; its average relative leakage outside K is exactly Tr((I−P_K)X). For any orthogonal action U on the real matrix space, diagonalizing X and summing squared entries gives

    ∫ ||U P_u U*−P_u||_F² du
       = Σ_ab |x_a−x_b| |U_ab|²
       ≤ 2 ||U√X U*−√X||_F.

Here Cauchy is applied after factoring x_a−x_b; the total (√x_a+√x_b)² sum is ≤4Tr X. Thus under the joint base/coarea probability dx·rank(P_u)du the mean relative nonlazy adjoint leakage is ≤C√(log(N)/m)≤N^(−1/6+o(1)), and the mean relative leakage outside K is bounded by (3). These estimates do not require a covariance eigengap or a uniform condition number for a selected basis.

Small ranks <N^(ε/2) cost at most N^(ε/2)||X||op=o(1) of this coarea probability. At a base where dim K≤N^(1+τ), the thresholds having rank(P_u)>2N^(1+τ) have rank P_u≤2 Tr(P_u(I−P_K)); integrate and use (3). The other bases have total mass ≤N^(−τ+o(1)) by (2). Finally Markov at N^(−1/12) for each of the two relative leakages makes their exceptional coarea mass o(1). Therefore a set of joint mass 1−o(1) satisfies all the rank/leakage statements. In particular outside base mass o(1) there is such a threshold, selected measurably by the finite spectral list; for most bases the good thresholds even have coarea probability 1−o(1) in the usual in-probability sense. This proves (1). The rank must tend to infinity polynomially and remains far below the full traceless dimension N²−1, no matter how ill-conditioned the raw marker orbit may be. For a finite number of prescribed laws mix them once with fixed positive weights; use weights ≳1/log N for an O(log N) Bott dictionary, so (1) controls *each* entry with at most a logarithmic loss.

**What the inverse still lacks.** This result manufactures actual nearly normalized subspaces of the adjoint operator space from the extensive frame, with polynomial error and true curvature spectral weight. (1) does not say the nearly preserved operator space is associative or self-normalizing, nor that the true physical gates are close to its *exact* normalizer. Taking adjoints cancels central scalar phases, so simply taking the trace-log Bott index of the induced conjugation action cannot restore the native primitive one-body index. The earlier compact/tensor Bott exclusions do apply if a physical matrix-algebra/tensor model at their stated error is actually obtained; that last stability or an independent adjoint escape for (1) has not been proved. Neither the posterior comparison process, positivity across many current cells nor growth of normalized Lie *energy* alone fixes this point. No claim of d_eff>N, r=o(N), signed Half, or weak Sine₂ is made.
