# Exact individual phase Fourier weights of the finite neutral two-hole sector

**General exact refinement of the known harmonic mean.** In the full finite signed neutral two-hole character block of `gauge_free_levy_two_hole_harmonic_mean.md`, retain the actual hole translation i rather than only the cot-level averaged generator. The phase Fourier weight distribution of a genuine Haar rank-one reflection has explicit positive left/right tails, with exact finite rising/falling factorial factors. This gives another concrete coefficientwise interface to native signed phase-flatness; no actual native sum is evaluated.

Use the uncentered sea S={0,…,N−1}, integer M>n≥1, d=M−n<N, i,i+d∈S, upper exterior u=i+M≥N, lower exterior v=i−n<0. Put D=n−i=−v≥1, E=i+M−N+1=u−(N−1)≥1, and define the neutral frequency set A=(S\{i,i+d})∪{u,v}. The exact normalized one-coordinate character f_A(z)=χ_A(diag(z,1,…,1))/dim χ_A is the probability generating Laurent polynomial of integer weight W. Haar central reflection at phase φ multiplies χ_A(U) by f_A(e^(iφ)) exactly (Schur's lemma). Its coefficients p_k=P(W=k) are nonnegative and total one; mean W=0 by neutrality. The confluent Weyl alternant identity, already proved in the cited harmonic mean source §1, is

    f_A(z)=(N−1)! (z−1)^(−(N−1)) Σ_(a∈A) z^a / ∏_(a'≠a)(a−a').

For every integer j≥1 the exact weight tails are

    p_(−j)= C (N−1) (D−1)_(j−1)^fall / (D+N−1)_(j+1)^fall,     1≤j≤D,
    p_j   = C (N−1) (E−1)_(j−1)^fall / (E+N−1)_(j+1)^fall,     1≤j≤E,
    p_(−j)=0 for j>D, p_j=0 for j>E,       C=n M/(M+n).         (1)

Here (x)_k^fall=x(x−1)…(x−k+1), (x)_0=1. The probability of zero is the remaining mass. In particular

    P(W<0)=C/(D+N−1),   P(W>0)=C/(E+N−1),                    (2)
    E[−W·1_(W<0)]=E[W·1_(W>0)]=C/N.                         (3)

The last equality recovers the maintained exact generator eigenvalue −2π E|W|=−4π nM/[N(M+n)], independent of hole translation; individual phase Fourier coefficients (1),(2) do depend on it.

## Proof of all formulas

Expand (z−1)^−(N−1)=(-1)^(N−1)Σ_(l≥0) binom(N+l−2,l) z^l in |z|<1. The only exterior negative exponent in A is v=−D, so the coefficient of z^−j can only come from this unique exponent and must vanish if j>D. Its reciprocal-product denominator has sign (−1)^(N−1), canceled by the denominator expansion. Its modulus is exactly

    ∏_(a'≠v)|v−a'|=(M+n) ∏_(s=0)^(N−1)(D+s)/(nM),

because the two deleted factors are D+i=n and D+i+d=M, and the added upper difference is u−v=M+n. Thus for 1≤j≤D

    p_(−j) = (N−1)! binom(N+D−j−2,D−j) nM /
                             [(M+n) ∏_(s=0)^(N−1)(D+s)].

Write the numerator factorial ratio as (N−1)(N+D−j−2)!/(D−j)!, denominator as (D+N−1)!/(D−1)!. Cancel to obtain the first formula (1). For positive weights use the contragredient character, whose frequency set A^*=(N−1)−A is obtained by reversing each exponent. Its normalized rank-one character is exactly f_A(z^−1): reverse the alternant row order and simultaneously conjugate all single-variable phases; the common sea shift cancels in the ratio. Its lower exterior depth is E and the two deleted factors are M,n in the opposite order, so the same computation gives the second formula.

For the negative probability mass sum, P(W<0)=[z^−1] f_A(z)/(1−z). Only v contributes as above, now with binomial coefficient binom(N+D−2,D−1). The same signs and product denominator simplify to C/(D+N−1), proving (2) and its positive analog by duality. For the negative first moment, [z^−1] f_A(z)/(1−z)² has coefficient multiplication −k for each negative exponent k, so it equals E[−W 1_(W<0)]. The binomial is binom(N+D−1,D−1), giving exact C/N as in the maintained harmonic mean proof. The two sides agree by neutrality. This proves (3). All statements are finite and include the low-clock/edge holes without approximation.

## Microscopic limit and honest physical interface

If n/N→n_0>0, M/N→M_0>0, D/N→d_0≥0, then for every fixed j≥1 the negative phase coefficient converges to

    p_(−j) → [n_0 M_0/(n_0+M_0)] · (1+d_0)^−2 · [d_0/(1+d_0)]^(j−1),

where at d_0=0 use exponent0=1, and positive coefficients similarly with E/N→e_0. This follows directly by dividing the finite falling products by their powers of N; if D<j along some dimensions p_(−j)=0 and the stated limit still holds for j>1 at d_0=0. Thus the fixed phase weights at high clocks are generally nonzero smooth functions of the translated hole depth. They are not independent of i and cannot be replaced by the cot mean (3) when testing actual fixed phase harmonics.

In the maintained complete signed two-hole expansion of one positive ratio, multiplying each true χ_A(U_N) by (1) is precisely the corresponding nonzero phase Fourier mode of the Haar-rank-one averaged ratio, with the original antisymmetric clock coefficients retained. The source matched reference is rotation-invariant, but actual unmatched signed character sums at these smooth depth weights are not evaluated. Exact native torsion/positive diagonal uniformity does not identify this hole-depth variable (a spectral polynomial/Krylov index, not a physical orbit winding residue). In contrast the cot-integrated harmonic mean (3) loses i exactly and preserves the entire prior complementary-clock cancellation. This distinction prevents a false inference of actual phase flatness from a prior matched or positive-diagonal result. For complete fixed higher-order ratio products there are additional multi-hole sectors; (1) directly covers only the exact one-ratio/two-hole sector.
