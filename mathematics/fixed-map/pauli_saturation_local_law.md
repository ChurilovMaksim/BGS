# Local universality under vanishing fermionic excitation density

**Status:** general theorem, not an assertion of the native BGS eigenangle law. This extension of the near-saturation idea prompted by §§54–56 of the supplied cumulative research manuscript allows arbitrary correlated mixed fermionic states, particles outside the reference subspace, a noncommuting local probe, and no local occupation moments beyond the mean.

## 1. Dimension-free comparison of counting functionals

Let H be a separable complex Hilbert space, P a finite-rank orthogonal projection of rank d, Q=I−P, and ρ a density operator on the antisymmetric n-particle space. Its one-particle matrix γ is normalized by Tr γ=n and 0≤γ≤I. For any positive contraction T on H write

    Lρ(T) = Tr ρ ∧^n(I−T),
    LP(T) = det_PH(I_PH−PTP|_PH).

Define the nonnegative local particle and hole costs

    a = Tr(γ Q T Q),   b = Tr((P−PγP)T).

**Theorem 1.** For all such inputs,

    |Lρ(T)−LP(T)| ≤ 2√a+b.                     (1)

There is no rank factor. More precisely, for T₀=PTP,

    0 ≤ Lρ(T₀)−LP(T) ≤ b,
    |Lρ(T)−Lρ(T₀)| ≤ 2√a.                    (2)

### Remove external excitations without estimating higher moments

Regard ρ as supported in the antisymmetric subspace of H^{⊗n}. Put D_t=P+tQ, K_t=D_t T D_t, 0≤t≤1. Then 0≤K_t≤I. The polynomial F(t)=Tr ρ (I−K_t)^{⊗n} satisfies

    −F'(t) = Σ_j Tr ρ (QT D_t+D_t T Q)_j R_j,
    R_j = ∏_{i≠j}(I−K_t)_i.

The subscript denotes the tensor slot; R_j commutes with operators on j. Hilbert–Schmidt Cauchy–Schwarz for T^{1/2}_j Q_j R_j^{1/2}ρ^{1/2} and T^{1/2}_j D_{t,j} R_j^{1/2}ρ^{1/2}, also across j, yields

    |F'(t)| ≤ 2 [Σ_j Tr ρ (QTQ)_j R_j]^{1/2}
                [Σ_j Tr ρ (K_t)_j R_j]^{1/2}.

The first sum is ≤a since 0≤R_j≤I. The second is ≤1 **as an operator inequality**: for fixed commuting slot contractions K_{t,j}, the sum is the exactly-one-success term in the expansion of ∏_j(K_{t,j}+I−K_{t,j})=I. Every term is nonnegative. Integration on [0,1] proves the second estimate of (2). The bound does not require the state to commute with P or with T, nor any local second moment.

### Remove internal holes by the Pauli principle

Diagonalize T₀ on PH, with eigenvalues t_i∈[0,1] and λ_i=1−t_i, i=1,…,d. On QH the operator I−T₀ is identity. In the corresponding fermionic occupation basis on PH, each occupied subset J contributes ∏_{i∈J}λ_i; no assumption on diagonal form of ρ is needed because the observable is diagonal in this decomposition (the remaining Q factor acts as identity). Each subset is counted with its positive occupation probability, so

    0 ≤ ∏_{i∈J}λ_i−∏_{i=1}^{d}λ_i
      = ∏_{i∈J}λ_i(1−∏_{i∉J}(1−t_i)) ≤ Σ_{i∉J}t_i.

The expectation on the right is Σ_i t_i(1−⟨e_i,γe_i⟩)=b. This proves (2) and (1). For n=0 the same argument works with empty products and the derivative sum zero. Infinite H is harmless: finite rank P, bounded operators, trace-class ρ and γ; the differentiated tensor expression is a finite polynomial in bounded operators.

## 2. Arbitrary correlated states near a filled Fourier sea

On the circle of length N, H=L²(R/NZ,dx). Let P_N project onto d_N consecutive normalized plane waves e^{2πikx/N}/√N, with d_N/N→1, and let ρ_N be ANY density on ∧^{n_N}H with n_N/N→1. Define

    r_out,N = Tr γ_N Q_N,
    r_hole,N = d_N−Tr γ_N P_N.

These are nonnegative, and r_hole−r_out=d_N−n_N. Assume r_out/N→0 (equivalently r_hole/N→0). Measure positions in ρ_N, translate by one independent uniform common origin X, and lift periodically to R. For every fixed f≥0 continuous compactly supported, put v=1−e^{-f}. For N exceeding the support diameter, its shifted periodic lift v_X defines T_X=M_{v_X}. Uniform translation gives exactly

    E_X T_X = N^{-1}(∫_R v) I,

so Jensen applied to (1) yields

    |E_{X,ρ_N} exp(−⟨f,ξ_N⟩) − LP_N(M_v)|
    ≤ 2√[(r_out,N/N)∫v] + (r_hole,N/N)∫v.      (3)

The determinant is unchanged by translation because P_N commutes with translations. The filled sea is a projection DPP. Its kernel after a harmless gauge multiplication is

    K_N(x,y)=sin(π d_N(x−y)/N)/(N sin(π(x−y)/N))
      → sin(π(x−y))/(π(x−y))

locally uniformly, including the diagonal, by d_N/N→1. The Fredholm expansion converges to the sine determinant by Hadamard, with term majorant (2∫v)^k/k! for large N. Tightness uses the common-root intensity n_N/N. Laplace functionals characterize the local law. **Therefore all these arbitrary states have weak Sine₂ limit.** No restriction on the dimension of QH, or the energy of the external particles.

Equation (3) is a genuinely local comparison from one-body excitation density, despite arbitrary many-body entanglement. More generally (1) proves convergence to any projection determinantal limit whenever the two local costs vanish for the probes, including a nonuniform reference projection.

## 3. Strong moment version within a nearly filled hard band

If γ_N Q_N=0, positivity implies ρ_N is supported in ∧^{n_N}PH (since expectation of the positive outside number is zero). For bounded f≥0 with compact support and z≥0, T'=M_{e^{zf}−1}≥0 and the position moment generating function is the expectation of ∧^{n_N}(I+PT'P). Diagonalizing the compression as above, all products now have factors λ_i≥1. For each J,

    0 ≤ ∏_{i=1}^d λ_i−∏_{i∈J}λ_i
      ≤ ∏_i λ_i Σ_{i∉J}(λ_i−1).

Here ∏_i λ_i≤exp Tr(PT'P)=exp((d_N/N)∫(e^{zf}−1)) independently of N. After origin averaging the difference is bounded by that constant times (r_hole/N)∫(e^{zf}−1). In particular all fixed local counts admit bounded exponential moments of every linear order, uniformly in N, so all local mixed moments converge to Sine₂; approximate interval indicators using the intensity and moment bounds. A positive external density is not required for failure of moments: o(N) arbitrarily concentrated external particles can create rare large clusters while preserving (3).

## 4. Native interface and limits of the claim

For a deterministic unitary matrix, its eigenangles with a common random origin are NOT automatically the position measurement of a near-filled Fourier sea. One must construct actual approximating fermionic states whose local Laplace functionals approach the deterministic spectrum AND whose excitation density is o(N), or prove equivalent local costs directly. The first requirement must be checked at the microscopic scale, not by global weak angle equidistribution. Narrow independent wavepackets can incur large external excitation density. Thus (3) supplies an explicit quantitative and model-independent mechanism of universality; no claim that its hypotheses already hold for the fixed BGS operator. The original signed J₂/Half remain open. No uniform high-moment claim with external excitations alone.

## 5. Attribution and scope

The filled-sea DPP and its sine limit are classical; see F. D. Cunden et al., *Free Fermions and the Classical Compact Groups*, J. Stat. Phys. (2019), doi:10.1007/s10955-018-2029-6, §2 (the projection DPP). The exterior-power expectation is standard. The compared quantity here is the explicit difference of counting Laplace functionals for a completely arbitrary correlated state, bounded only by the two one-body excitation costs. The key estimate is the noncommuting interpolation and exactly-one-hit operator inequality in §1. Priority of this particular bound is not asserted without a broader literature audit.

## 6. Sharp limitation of the external-particle exponent and certificates

The square-root scale in (1), without common-origin averaging or further assumptions, cannot be improved to O(a+b). Take n=d=1 in H=C², P=|e₁⟩⟨e₁|, T=|+⟩⟨+| with +=(e₁+e₂)/√2, and ψ=√(1−ε)e₁+√ε e₂. Then a=b=ε/2 and |Lρ(T)−LP(T)|=√(ε(1−ε)). This is a genuine coherent cross term absent in a block-diagonal state.

The independently designed finite replay check_pauli_saturation.py constructs compound matrices directly for arbitrary mixed and pure states at dimensions 2 through 7 (597 fixtures, including 273 simultaneously noncommuting state and probe cases). The hole, external and full comparison and centered finite-difference derivative estimates all passed; five adverse controls ε=10⁻²,…,10⁻¹⁰ reject a linear bound by ratios 9.95 to 99999.99. Numerical margins at exact equalities are at floating-point roundoff. PauliSaturationFinite.lean proves six rational scalar witnesses, including the exactly-one-hit and union estimates by arbitrary-list induction; compiled by Lean 4.33.1 with only its three usual reported axioms (propext, Classical.choice, Quot.sound). This is not a formalization of the infinite-dimensional trace or of the local weak limit.
