# Actual canonical charge-resolved signed pair decomposition with exact 41-adic same-orbit calibration

**Literal scope.** Main `fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb`; original odd tower N=41^n, literal τ=10^-80, original W6 coefficients β_(N,m) on G_m=Fix(L^m); canonical weight w(u)=16(1−4|u−3/2|)_+². Uses the independent-reviewed exact positive-diagonal Fourier compression a981960c12dac0f3e99fe9a56cf38045999c8a5209f7153e66d2d8b04747f9a9 and its arithmetic companion dd325c9fe91ddfc67c9b853b07c767ae65cee399120a748ee78d096cd059c53a. This applies those results to the literal direct J₂, with an explicit remaining physical trace family. In particular NO equivalence of nonzero rational physical twist with pin zero, NO estimate of the full signed residual, and NO proof of BGS is claimed.

## 1. Exact signed finite quotient and genuine physical twists

Let β^pr be true geometric least-period-m restriction, extended by zero on G_m. Define

    C_m(v)=Σ_(x∈G_m) β^pr(x+v) overline(β^pr(x)),
    D_m(v)=Σ_(x∈P_m, 0≤j<m, L^j x−x=v) |β(x)|²,
    R_m(v)=C_m(v)−D_m(v).

Primitivity makes reroot j unique for each ordered pair on one geometric orbit. Thus R_m is exactly the original mutually distinct primitive ordered-pair signed contribution. The positive diagonal D_m has total mZ_m where Z_m=Σ_P |β|²=1+O(e^-cm), by TRACE1249. Then (TRACE2279/direct signed decomposition) J₂,N=N^-2Σ_m w(m/N)Σ_v R_m(v), and V_N=4+J₂,N+o(1).

Set Q_m=G_m/NG_m and π_m:G_m→Q_m. The finite dual Q_m^ is the subgroup of characters of G_m killed by N. The symplectic winding duality of TRACE1972 §1 identifies it with the PHYSICAL compatible twist subgroup H_m=Θ_m[N], Θ_m=ker(R^m−I:T²→T²), R=T^T. For each q∈Q_m write ν_m(q)=(π_m)_*D_m(q)/(m Z_m). The true compatible physical return is V_(θ,m), as in TRACE502/522 (and TRACE1239 plane realization). Its actual trace modulus is the full W6 Fourier modulus; an overall unit scalar from the plane metaplectic convention cancels in the square. For every θ, the restriction error |sum_full β χθ−sum_primitive β χθ|=O(e^-cm) uniformly on the compact Heisenberg band by the actual all-character repeated-root bound TRACE684(W17), μ divisor inversion. Character restriction to G_d still has Wiener norm one, so this is not an absolute imprimitive mass argument. The full twisted trace ≤N, and hence replacing the primitive square by the full square costs O(N e^-cm). After finite character inversion, for every q and every bounded adaptive test J:Q_m→C,

    (π_m)_*R_m(q) = |H_m|^-1 Σ_(θ∈H_m) overline(χθ(q)) |Tr V_(θ,m)|² − mZ_m ν_m(q) + O(N e^-cm), (1)

    Σ_v J(π_m v) R_m(v) = Σ_q J(q) [|H_m|^-1 Σ_θ overline(χθ(q)) |Tr V_(θ,m)|² − mZ_m ν_m(q)] + O(||J||∞ N^3 e^-cm). (2)

The sign or complex conjugation convention for the winding pairing is fixed by choosing χθ(v) to be the multiplier in the plus Fourier transform; changing convention conjugates it throughout. The per-point Fourier inversion and bounded test hold because |H_m|=|Q_m|≤N². This is the actual full physical trace of each compatible twist, not an ordinary projective scalar character on the coordinate cover.

**Coordinate warning essential to (1).** TRACE502 explicitly uses physical θ in π_θ(E_v)=e(θ·v/N)W_v. TRACE522 uses cover x with θ=Nx (mod1), and endpoint h=N(R^m−I)x. The zero-physical-twist conjugacy at x=j/N from `pinned-compatible-surgery.md` therefore has θ=0, not θ=j/N. Averaging over unprojected cover periodic points x∈Θ_m samples only NΘ_m on the physical twist torus, not all Θ_m; this is explicitly warned in TRACE522 §2. In (1), physical θ∈Θ_m[N] generally has cover lift of denominator N², and is not conjugate to pin U_N^m. Mistaking the two would incorrectly delete the entire full nonzero Q_m charge sum. The exact previously controlled radical G_m[N] is the annihilator of NΘ_m and is not NG_m. Formula (1) keeps the required actual distinct physical trace family.

## 2. Arithmetic positive diagonal at every individual charge and twisted return

If 5 does not divide m the quotient is trivial and ν_m=δ0. If 5|m, put a=min(n,1+v_41(m)), p=41. Exact elementary matrix lift: L^5−I=p B, det B a unit mod p; modulo p the two eigenvalues 10,37 have order 5. Thus Q_m≅(Z/p^a)^2 and the exact law of π_m(L^j−I) under the uniform root quotient is uniform on the full Q_m when 5∤j, and on p^min(a,1+v_p(j))Q_m when 5|j, including image zero at j=0. As the order of L mod p^a is d_a=5p^(a−1)|m, this gives the true weighted diagonal mixture from dd325c9f, with arbitrarily small superpolynomial TV error:

    ν_m=(4/5)Unif(Q_m)+Σ_(b=1)^(a−1) [(p−1)/(5p^b)] Unif(p^b Q_m)+[1/(5p^(a−1))] δ0 + O_D(N^-D). (3)

The error is uniform all m on the band and can be upgraded to a relative per-charge bound as in dd325c9f. In particular

    ν_m(0) = [(p+1)p^-a+(4−p)p^-2a]/5 + O_D(N^-D) = [42·41^-a−37·41^-2a]/5+O_D(N^-D). (4)

For q≠0 with exact minimum p-valuation v∈{0,…,a−1}, its probability is (4/5)p^-2a + Σ_(b=1)^v [(p−1)/(5p^b)]p^-2(a−b) = [4−p+p^(v+1)]p^-2a/5 + O_D(N^-D). Thus the positive actual diagonal is constant, at this precision, on exact valuation classes of the displacement charge. The order-41^c character Fourier is

    Σ_q χθ(q) D_m(q) = mZ_m/(5·41^(c−1)) + O_D(N^-D), θ≠0, ord θ=41^c. (5)

Here D_m(q) on the left denotes the pushed-forward unnormalized D_m; the power D can be reduced from the arbitrary power established in (3) to absorb m. This arithmetic fraction comes from the geometric cyclic rerooting, not a random orbit assumption. At θ=0 the Fourier value is exactly mZ_m. The physical θ clock dynamics by R has exact period d_c=5·41^(c−1), dividing m, by the same matrix valuation. In the plane fibre model (TRACE1239) or actual compatible return cocycle, V_(θ,m) is projectively (V_(θ,d_c))^(m/d_c) since the fibre returns at d_c. Therefore at *every* such compatible rational physical twist,

    Σ_v χθ(v) R_m(v) = |Tr (V_(θ,d_c))^(m/d_c)|² − m/d_c + O_D(N^-D). (6)

This identifies the diagonal subtraction as the natural return exponent m/d_c, not m. In the canonical band m/N∈[5/4,7/4], all nonzero θ here have m/d_c<N; (6) is the corresponding CUE ramp contrast for that genuine distinct return unitary, not its evaluation. The zero twist has N-dimensional return at d=1 and actual canonical plateau contrast. The order of θ on the rational torus and on the dual group are the same under exact winding duality, which is an isomorphism of finite abelian groups.

## 3. Complete canonical clock aggregation and exact residual constants

Put

    A_N=N^-2 Σ_m w(m/N) (1/|H_m|) Σ_(θ∈H_m) |Tr V_(θ,m)|²,
    J₂,N^0=N^-2 Σ_m w(m/N) Σ_(v:π_m v=0) R_m(v),
    J₂,N^*=N^-2 Σ_m w(m/N) Σ_(v:π_m v≠0) R_m(v).

These are exact once-counted disjoint subsets of the original direct geometric distinct pair sum. By (1), W17, Z_m=1+O(e^-cm) and ∫_0∞u w(u)du=4,

    J₂,N^0 = A_N − 144584/43075 + o(1),
    J₂,N^* = V_N − A_N − 27716/43075 + o(1),                     (7)

and J₂,N^0+J₂,N^*=J₂,N. To verify the constants: m not divisible by5 has density 4/5 and ν_m(0)=1. For fixed a≥1 and sufficiently large n>a, the clocks satisfying 5|m, 1+v_p(m)=a have density (p−1)/(5p^a). For a finite fixed set of arithmetic progressions, bounded Lipschitz w(u)u gives the weighted Riemann sum N^-2Σ_m m w(m/N) times that density, with O_a(N^-1) error. The omitted valuation tail a>A lies in multiples of 5p^A, hence costs at most C(p^-A+1/N) after this normalization because 0≤ν_m(0)≤1. This also handles the clipped top a=n; no uncapped count is asserted there. Sending first N→∞ and then A→∞, the zero-charge average coefficient is

    c0 = 4/5 + (p−1)/25 [ (p+1)/(p²−1) + (4−p)/(p³−1)]
       = 36146/43075.

The displayed constants are 4c0 and 4(1−c0); exact fractions and integral are elementary. On this band ∫ w=8/3, hence the desirable J₂→−4/3 would imply the sum in (7) tends to −4/3; it does not by itself identify A_N or either component. One cannot replace A_N by V_N using the cover conjugacy (see coordinate warning).

An optional stronger joint criterion, not established here, is that the true pin and all relevant fixed rational-return ramp tests converge with enough tail control in the arithmetic conductor sum. Under that premise the A_N term can be determined directly from (5), adding a plateau subtraction only for θ=0. This premise is a new physical spectral demand, not a consequence of the positive diagonal equidistribution or the old full compatible-grid conditional energy. The exact formulas (1)–(7) isolate the remaining family and calibrate its true geometric weights; they are not estimates of these unknown full physical trace terms.
