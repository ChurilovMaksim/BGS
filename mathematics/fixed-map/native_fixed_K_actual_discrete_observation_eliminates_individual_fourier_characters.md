# Actual fixed-K discrete observation: every nonconstant individual Fourier character changes under the genuine native nonlinear map

**Companion to BGS-TRACE-2001.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Concrete native discrete result.** At any fixed residual alphabet K≥3, the exact discrete G0 translation fixes many nonconstant Fourier characters, and the previous fixed-K note exhibits a positive spectral alias obstruction to using the continuous subgroup average. Here we prove that the *genuine* discrete G1 map at time 1/K does not preserve any nonconstant individual Fourier character even up to a scalar eigenphase. This uses the literal nonzero τ and two independent actual first-jet stripes, with a uniform small-time remainder proportional to 1/K. It is not a gap on arbitrary Fourier superpositions or a proof of discrete pair invariant uniqueness/quantum charge support.

## 1. Statement and native uniform first-order displacement

Let $G_1^s=K_1 T_w^s K_1^{-1}$ be the exact physical one-point group of TRACE1917, with w=(-4,3), $T_w^s(z)=z+sJw$, $K_1$ the native transformed fixed-time kick at literal τ=10^-80. Keep the actual ordinary phase convention of that theorem. For any integer K≥3 write s=1/K. For every integer v≠0 the Fourier character e_v(z)=exp(2π i v·z) fails to be an eigenfunction of pullback by the actual discrete G1^s: there is no constant unit-modulus λ with $e_v(G_1^s z)=\lambda e_v(z)$ on the torus (equality almost everywhere also impossible by continuity). In particular none of the nonconstant fixed G0 finite-grid alias labels is itself a joint invariant/eigen-character. We establish the quantified real Fourier displacement coefficient estimate
\[
        \max_{l\in\{k_*,w+k_*\}}|\widehat{(v\cdot\Delta_s)}(l)|
                             \ge \tau s|v|/4000,                 \tag{1}
\]
where k*=(7,−5), and the actual periodic displacement Δ_s is defined by the exact smooth lift
\[
                        G_1^s(z)=z+sJw+\Delta_s(z).                \tag{2}
\]
These are uniform all K≥3 statements (not a limit in K).

Let B be the actual one-shore transformed Hamiltonian kick vector field with the fixed time/sign for K1 absorbed, so on its periodic lift $K_1(z)=z+\tau B(z)+E_\tau(z)$. The maintained native flow estimate of TRACE1917 §1 gives ||E_τ||_{C²}≤20 M²τ² and ||K_1^{-1}−Id||∞≤Mτ, where M=10^16 controls B and its first three derivatives. Reversing the fixed kick orientation changes only the sign B. For fixed s the lift of G1 uses $K_1(K_1^{-1}z+sJw)$. Subtract the exact identity $K_1(K_1^{-1}z)=z$. This gives
\[
 \Delta_s(z)=\tau[B(K_1^{-1}z+sJw)-B(K_1^{-1}z)]
           +E_\tau(K_1^{-1}z+sJw)-E_\tau(K_1^{-1}z).
\]
The final difference has size at most 20 M²τ² |s||Jw|. Replacing K1^-1 z by z in the difference of B costs at most $M|s||Jw|\,||K_1^{-1}z-z||$ using the integral of DB along the translated segment and the bound on D²B. Thus for 0<s≤1/2, using |Jw|=5,
\[
              \|\Delta_s-\tau(B(\cdot+sJw)-B)\|_\infty
                         \le 200 M^2\tau^2 s.                    \tag{3}
\]
The critical small factor s in the second-order literal τ error comes from comparing the two translated kick arguments, not from separately Taylor-expanding a rapidly varying Fourier character. No factor K² enters this displacement estimate. The lift and differences are smooth periodic in z, including torus seams.

## 2. Two independent literal stripes eliminate every single Fourier character

TRACE1917's exact one-shore first jets identify the two transformed h1 coefficient labels l1=k*=(7,−5), l2=w+k*=(3,−2), with actual magnitudes 1/400 and 1/200 respectively (the literal ordinary generator coefficients c_(1,−1),c_(1,0)). For the transformed Hamiltonian vector field B=(2π)^−1 J\(\nabla\)h1 up to fixed sign, \(\widehat B(l)=\pm i Jl\,c_l\). The two integer vectors are unimodular: determinant of l1,l2 is one in absolute value, and each determinant of w,l_i has absolute value one. Their Euclidean lengths are √74 and √13, so the matrix with rows (J l1)^T,(J l2)^T has Frobenius norm √87<10 and determinant magnitude 1; its inverse norm is ≤10 by the two-dimensional adjugate formula. For any v∈R² this implies max_i |v·J l_i|≥|v|/20. Choose such an i. Also |e(l_i·sJw)−1|=|e(±s)−1|≥4s for 0<s≤1/2 by the elementary chord inequality. The coefficient at l_i of the main term in (3) after taking dot product v thus has modulus at least
\[
                 \tau \frac{|v|}{20}\frac1{400}\,4s=\tau s|v|/2000.
\]
The remainder coefficient is bounded by the sup estimate $200 M²\tau² s|v|$. At τ=10^-80, M=10^16, this is strictly less than τ s|v|/4000. Therefore (1) holds uniformly for all nonzero real v and the prescribed s, in particular arbitrarily large integer v; only the smooth *map* displacement is Taylor-expanded, not e_v. This is the actual literal mixed Fourier coefficient content, not a generic nonlinearity assumption.

If a nonzero integer v gave e_v∘G1^s=λ e_v then by (2), exp[2π i v·Δ_s(z)] would equal the constant λ exp(−2π i s v·Jw). The real smooth periodic v·Δ_s is continuous on the connected torus, hence if its exponential is constant it is itself constant (its image lies in a discrete real lattice translate). This contradicts (1). The result is exact for every integer K≥3, including composite K, and continuous equality follows from almost everywhere equality for continuous functions. Conjugating G1 by any fixed physical translation (the low-coset observation shift) merely translates Δ_s and multiplies each nonzero Fourier coefficient by a unit scalar, so the same exclusion holds for every low coset shift parameter, with the same bound.

## 3. What this does and does not settle

The fixed-residual-alphabet obstruction note SHA29fccc7f… exhibits a fixed Fourier f=e(Ku·z) exactly invisible to the G0 discrete average while killed by its continuous analogue. The actual *second* observation (G1 at time 1/K) changes this character, and in fact changes every nonconstant individual Fourier character, so the earlier exact bare-alias construction alone cannot yield an actual common invariant Fourier eigenvector. The result also eliminates a pure Fourier-character invariant of the full actual discrete group, regardless of affine eigenphase choices.

However the discrete subgroup average gap requires controlling arbitrary superpositions and near-invariant high modes, possibly with singular invariant measures; non-invariance of each separate Fourier character does not imply absence of an invariant combination or a uniform coercive bound. No discrete pair spectral gap, class-pairing charge theorem, or true near-survivor norm gap is asserted. In particular it would be incorrect to infer the full trace moment or a deterministic pin from (1). This supplies a concrete native elimination mechanism for the simplest exact alias sector and identifies the next need as coherent Fourier-combination control (or a genuine discrete dynamical invariant law), not just an appeal to generic nonlinearity.

**Dependencies.** Actual G1 conjugation and literal h1/B first-jet Fourier stripes and uniform flow C² estimates in TRACE1917 §1; ordinary physical Weyl/flow convention; fixed-residual alphabet alias obstruction note. The signed difference estimate (3) and uniform two-stripe displacement lower bound are direct here. Finite/Lean controls verify the stripe determinant, modulus and small literal remainder arithmetic, not a discrete spectral gap.
