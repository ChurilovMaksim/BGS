# Dihedral extension: even a uniform phase-sensitive one-adjoint gap can coexist with a signed extensive mixed rank

**Scope.** Strengthens `general_correlated_monomial_signed_rank_and_scalar_ladder_obstruction.md` SHA d64ac57a45e8ac5938f098b6362d024ee053e3362b9e263aab050c394b565539 to include the new genuine projective one-adjoint condition in micro_universality (`native_projective_traceless_one_adjoint_gap_by_boosted_trace_phase_transport.md`). This comparator works for every odd N, including the 41^n tower. It has no literal native leaf composition, structural Fourier anchors tied to the prescribed labels, or native rare curvature law. It is not a BGS counterexample.

## 1. Correlated affine permutations

Let N odd, s uniform Z_N, ε uniform {−1,+1}, and independent diagonal Haar phases D_a,D_b, independent also of s,ε. Write P_(s,ε) e_i=e_(ε i+s) and use paired actual finite-dimensional unitaries

    U=P_(s,ε) D_a,    V=P_(−s,ε) D_b.

For each ε the shift s is full uniform. Each marginal is an exact one-design. Averaging the paired conjugation over phases dephases both copies; averaging over affine maps makes the diagonal pair coordinate (i,j)→(εi+s, εj−s). The orbit is described exactly by t=i+j modulo inversion t↦−t. Consequently the paired mean is an orthogonal projection with rank (N+1)/2 in the full End H⊗End H. Its constant sector is scalar-scalar, while every zero-mean f(i+j) satisfying f(t)=f(−t) has both partial traces zero. The mixed traceless-traceless invariant rank is (N−1)/2, entirely swap-even. Thus for every h≥1,

    Tr(S Φ_00^h)=(N−1)/2.                                          (1)

The full mixed near-unit rank is extensive, not o(N), despite the strong conditions below.

## 2. Arbitrary-phase one-adjoint gap

Use ordinary HS-unit traceless matrices X,Y, with diagonal and offdiagonal decompositions X_d+X_o, Y_d+Y_o. The conjugation preserves the two subspaces and the trace-zero diagonal part. For arbitrary per-label phase weights |α|≤1,

    |E α <Y,Ad U X>|² ≤ E |<Y,Ad U X>|².

Averaging D_a first kills the cross between diagonal and off-diagonal matrix elements and all different ordered off-diagonal pairs, since their phase characters e(a_i−a_j) (i≠j) are distinct. Hence the offdiagonal contribution is

    E_(s,ε) Σ_(i≠j)|X_ij|² |Y_(εi+s,εj+s)|²
       ≤ N^−1 ||X_o||² ||Y_o||²,                                   (2)

because for each i,j and each ε the N target pairs are distinct. Use the same estimate even if some particular orbit under both ε values overlaps; no independence among matrix coordinates is needed.

On the diagonal Hilbert space, Fourier basis η_k(i)=N^−1/2 e(k i/N) gives P_(s,ε) η_k a phase times η_(εk). The diagonal traceless subspace has only k≠0, and breaks into disjoint 2D blocks {k,−k} because N odd. If X_d=Σ_(k≠0)x_k η_k, Y_d=Σ y_k η_k, then averaging s conditional ε kills cross terms with distinct resulting Fourier frequency. Thus

    E_(s,ε)|<Y_d,P_(s,ε)X_d>|²
      = (1/2) Σ_(k≠0)|x_k|² (|y_k|²+|y_(−k)|²)
      ≤ (1/2)||X_d||² ||Y_d||².                                  (3)

Combining (2),(3), using N≥3 and nonnegative masses summing to one on each side, gives E|<Y,Ad U X>|²≤1/2. Supremum over X,Y yields the exact dimension-uniform projective norm bound

    sup_(|α|≤1) ||E α Ad U||_(traceless→traceless) ≤ 1/√2.          (4)

Same for V. This is stronger than an inverse-log-squared gap. It is the new feature beyond the correlated cyclic example, where diagonal characters furnish projective unit vectors. No choice or coherence of the phases α is restricted.

## 3. Other strong tests remain

For the ordinary or crossed fundamental pair U⊗V or U⊗conj(V), independent diagonal phases still imply E|<y,R x>|²=(1/2N)Σ_(s,ε,i,j)|x_ij|² |y_(εi+s,εj−s)|²≤1/N. Consequently the arbitrary-phase fundamental crossed/positive norm is ≤N^-1/2. The averaged conjugation dephases and every diagonal orbit has size at least N, hence any two rank-d projections have normalized flow ≤d/N, exactly as before.

For arbitrary terminal contraction A, conditional on s,ε, Tr(AU) is the Steinhaus sum Σ_i A_(i,εi+s) e^(ia_i), with C_(s,ε)=Σ_i |A_(i,εi+s)|²≤N and Σ_s C_(s,ε)=||A||_HS²≤N for each fixed ε. Sections 3 of the cyclic proof therefore apply conditional ε and then averaged: E|Tr(AU)|²≤1; fixed real r>1, E|Tr(AU)|^(2r)≤ceil(r)! N^(r−1); normalized adjacent ratio ≤ceil(r+1)!/N, uniformly r≤c loglog N and every A. Finite phase distribution of order q>2ceil(c loglog N+2) has every cited phase orthogonality identity and moment estimate unchanged. The gate support also includes a primitive clock-shift Bott pair if q is a multiple of N, but this is not the literal native label relation.

This explicit model demonstrates that strengthening the one-adjoint gap from unphased to arbitrary-phase, by itself or together with the existing scalar ladders, crossed projective gaps and uniform polynomial-rank small-set expansion, cannot prove the near-unit singular rank criterion for the signed physical paired trace. The remaining obstruction is a common nonabelian affine permutation action with two-dimensional diagonal harmonic constituents and extensive signed matched diagonal sectors. Actual noncommutative native topology/geometry, or an exact signed covariance mechanism distinguishing the prescribed opposite-fiber library, must supply the missing information.
