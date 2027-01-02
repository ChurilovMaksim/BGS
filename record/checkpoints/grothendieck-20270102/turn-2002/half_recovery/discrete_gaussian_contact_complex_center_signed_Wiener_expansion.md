# Direct finite-grid complex-center stationary expansion with signed Wiener remainder (narrow strip, growing Taylor order)

**General theorem.** This strengthens the centered continuum result 43e5ceca by treating a genuinely parameter-dependent complex stationary center on a fixed real grid patch. It avoids applying Poisson to a sharp local boundary. A narrower polynomial strip N^-a with a<1/2 close to 1/2, plus Taylor degree N^δ instead of log N, controls the complex-center Gaussian growth directly. It does not assert that the original modular BGS sum has already been reduced to the fixed patch and centered data, or that its signed word estimate extends to this strip.

## 1. Hypotheses and scale choice

Use the E-valued analytic centered data (Φ,ψ,A) and the near-bare fixed-strip Hessian smallness, convex real class, localized date dependence of 43e5ceca §1. Add a center ζ(X)∈C^d to E (holomorphic parameter, uniformly bounded Wiener norm and same exponentially localized date dependence). For real admissible data, ζ is real and lies in a fixed bounded real convex box B0. Choose a fixed rectangular real patch B containing B0 with positive fixed interior margin; all u=ξ−ζ for ξ∈B lie strictly inside the stationary analytic domain, and for all real admissible tuples ψ(u)≥c|u|² on this difference box. The finite grid patch {k/N∈B} is fixed, independent of parameters. This latter condition can be arranged via a fixed real chart margin but is not automatic for a global modular sum. Centered phase/guard have identically zero constant and linear coefficients, including in the full independent-date algebra.

Define

    I_N^disc(Θ,ζ)=N^-d Σ_{k∈Z^d:k/N∈B} A(k/N−ζ) exp[iN Φ(k/N−ζ)−L ψ(k/N−ζ)].

Choose fixed β∈(0,1/6), say 1/12. Let δ>0 sufficiently small, in particular 2δ<β and the fixed-algebra factorial condition in §5 below. Then choose 0<a'<a<1/2 with a close enough to 1/2 and a' small enough that

    γ=1+a'−2a < δ,    2δ<2β−a',    a>1/2−β .              (1)

These inequalities are compatible because δ can first be arbitrarily small. Set ρ=N^-a, L=N^{1−a'}, J=ceil(N^δ), t=N^-1/2+β. For complex data in E-balls of fixed small multiple of ρ about admissible real tuples, Im ζ=O(ρ), Re ζ remains inside B's fixed margin. Let u=x+iy with x=k/N−Re ζ and |y|=O(ρ).

## 2. Complex-center growth and real-grid Taylor comparison

Uniform centered analytic bounds give

    Re(iN Φ(u)−L ψ(u)) ≤ −c L |x|² + C Nρ|x| + C Nρ² + C Nρ |x|²
                        ≤ −c' L|x|² + C N²ρ²/L.

Indeed compare Φ,ψ with a real admissible parameter tuple at the real argument x: their parameter perturbations vanish to degree two, and analytic argument displacement y costs O(ρ|x|+ρ²) by the centered derivative bound. Since Nρ=o(L) by a>a', absorb the last quadratic perturbation and use Young's inequality for the linear growth. The same estimate holds for the exact quadratic Gaussian with K=LQ−iNH, Q=ψ''(0), H=Φ''(0). Thus the extra imaginary-center growth is at most exp(C N^γ). The actual finite sum outside |x|≤t is bounded by O(exp(−cN^{2β−a'}+C N^γ)), with the normalized number of grid terms O(1).

On |x|≤t, |u|≤2t by a>1/2−β. Expand amplitude and centered cubic remainders to degree J; let T_J amplitude polynomial and R_J degree 3 to J combined exponent remainder as in 43e5ceca. Uniform coefficient analytic norm gives omitted tails ≤C(Ct)^(J+1) times at most N in the exponent, and |R_J|≤CNt³=o(1). The truncated exponential Σ_{q<J}R_J^q/q! has error ≤e^{|R_J|}|R_J|^J/J!. After multiplying the full quadratic factor, total normalized discrete error on the small region is exp(−c N^δ log N+C N^γ), negligible by (1). There is no contour shift of the original finite patch sum. Its holomorphic dependence on the center follows simply from the fixed summation domain and uniform analytic domain margin.

## 3. Extend the Gaussian polynomial lattice sum, then Poisson exactly

Put P=T_J Σ_{q<J}R_J^q/q!, with total degree O(J²), total coefficient ℓ¹ bound exp(C J² log N) (loose but sufficient). Replace the local small-region approximating grid sum by the entire lattice sum

    G_N=N^-d Σ_{k∈Z^d} exp[-(k/N−ζ)^T K(k/N−ζ)/2] P(k/N−ζ).

The added terms all have |x|>t, since the fixed B margin contains the t-ball about Re ζ. The absolute Gaussian estimate from §2 extracts exp(−cLt²+C N^γ). The remaining normalized shifted lattice Gaussian moments of degree k≤O(J²) have bound exp(Ck log(2+k)) uniformly: compare each lattice cell of side 1/N (which is much smaller than Gaussian scale L^-1/2) with the integral using (|x|−C/N)^2≥|x|²/2−C'/N², and polynomial (1+|x|+O(ρ))^k≤C^k(1+|x|)^k. Since L≥1, the continuous absolute moments satisfy the stated coarse factorial bound. Now exp(CJ²logN) and the moment count are dominated by exp(−cN^{2β−a'}) via (1). Thus the extension has negligible uniform holomorphic error, even though no Poisson estimate for the actual sharp patch boundary is claimed.

Only for the entire Gaussian polynomial lattice sum apply exact Poisson:

    G_N=Σ_(ell∈Z^d) e^{-2πiN ell·ζ} 𝓕[exp(−u^T K u/2)P(u)](N ell)

(sign of shift phase follows Fourier convention, modulus unaffected). For complex ζ the identity follows by analytic continuation from real ζ: both entire shifted Gaussian lattice and Poisson series converge locally uniformly, or equivalently shift the Gaussian contour with decaying horizontal sides. This is safe only for the entire Gaussian polynomial, not the original patch. On the specified parameter balls Re K≥cL and ∥K∥≤CN, ∥K^-1∥≤C/N by complex near-H0 invertibility. The exact Gaussian transform has factor exp(−2π² η^T K^-1 η). Its real quadratic form in real η has lower bound cL|η|²/N², since Re K^-1=K^{-*}(Re K)K^-1 in Hermitian form and the minimum singular value of K^-1 is ≥c/N. Polynomial Fourier derivative factors have degree ≤O(J²), coefficients growth ≤exp(C J² log N), and at η=N ell are bounded by that factor times (1+|ell|)^{O(J²)}; this follows from repeated differentiation of the quadratic Gaussian and ∥K^-1∥≤C/N. Thus every nonzero alias is summable with bound

    exp(C J² log N) (1+|ell|)^{O(J²)} exp(−cL|ell|²+C Nρ|ell|).

Since Nρ=o(L) and J²logN=o(L), their sum is exp(−c'L). The zero alias is exactly the continuum Gaussian polynomial moment S_{N,J} of 43e5ceca. Combining §§2–3 gives uniform bound exp(−c N^δ log N) on the holomorphic remainder I_N^disc−S_{N,J} on the specified E-balls. This is stronger than needed before the active-core Wiener conversion.

## 4. Full independent-date signed Wiener transfer

Apply 43e5ceca §3 E-valued localized holomorphic functional calculus to the enlarged tuple including center ζ. The exterior core cutoff radius O(log N) makes the full E-valued Wiener tail O(ρ) with arbitrarily small constant; the finite-core holomorphic evaluation remains within the parameter balls, since the core real data are convex averages of admissible tuples. Cauchy/polarization gives l-linear Taylor bounds E_N(C/ρ)^l with E_N=exp(−c N^δ log N), and Bochner Fourier contour shifts cost exp(C log² N) for the core. Summing the full exterior-tail Taylor expansion retains superpolynomial smallness in a fixed fraction cρ of the Wiener strip. Thus this is a full signed relative remainder, not a pointwise small error summed against exponential unsigned root weights.

## 5. Fixed formal degrees suffice in the full algebra

The Gaussian moments and polynomial coefficients are exactly those of 43e5ceca §4; the center no longer appears in the zero Poisson alias. The full fixed-strip bound at total degree k is N^-d/2−k/6 exp(C k log(2+k)). Here maximum degree O(J²) now equals O(N^{2δ}). Choose δ so small that 2Cδ<1/84 (possible before choosing a,a' in (1)). Then for sufficiently large N the exponential factor is at most N^{k/42}, giving N^-d/2−k/7 uniformly at every retained degree. Hence all k≥K(D) may be discarded in the full fixed algebra at O(N^-D), and one obtains an arbitrary prescribed fixed-degree signed stationary expansion for the original finite patch with a shrinking-strip Wiener remainder O(N^-D). The large J is only a proof device to overcome complex-center growth, not part of the final fixed expansion.

**Unresolved native premises.** Need actual full-grid discrete contact reduction to a fixed real patch with positive margin for all real centers, exact centered stationary phase/guard identities and E-valued localized date dependence, original amplitude/history ratio and literal W6 deck consistency. Crucially this proof uses a narrow strip ρ=N^-a with a arbitrarily near but below 1/2, not the larger strip a<1/8 often used in the continuum argument; the actual signed corrected word estimate must be proved at that strip (ρ≫N^-1/2 is plausible but not asserted to suffice by itself). The comparison does not imply a native stationary alias theorem until those prerequisites are met. Nor does it identify a framed signed contraction with the exceptional independently localized scalar cubic. This is a general discrete stationary tool with an explicit scale tradeoff, not J₂ or Sine₂ closure.
