# Exact bounded-inner phase mixed Ward: weighted crossing phase is the missing signed observable

**Native/algebraic companion to c39439a3.** Use the actual hard aperture P, rank r, no-dark-state U, exact Schur return V(z), inner determinant W(z)=det V(z), and bounded inner determinant F_u(z)=det[(uI−V)(I−uV)^−1] of that source (here W denotes the FULL inner determinant, NOT the zero-winding phase quotient denoted W there). For s≥0 set u=e^(−s/r) and actual bounded reflected phase
    G_s(z)=overline{det(I−uV(z))}/det(I−uV(z)), |z|=1, s>0.
Then F_u=(-1)^r W G_s; G_s unimodular bounded. For original U eigenphases θ_j (simple spectrum for literal model) and p_j=⟨ψ_j,Pψ_j⟩, the exact fixed-N one-sided derivative of its mean at s=0 is
    d/ds E_Θ G_s |_{0+} = −2(-1)^r/r Σ_j p_j overline{W(e^−iθ_j)}.     (1)
At a multiplicity use the trace weight of P on the eigenspace; formula unchanged. Thus the missing mixed bounded phase reflection is governed, infinitesimally, by a genuinely signed **weighted crossing determinant phase**, not merely the positive delay law. We do not interchange this derivative with the N limit.

## 1. Exact derivation and legitimate boundary differentiation

For |z|<1 let D(z,w)=det(I−z(Q+wP)U), t_m=Tr(P U^m). Exact hard Schur gives
    F_u(z)=u^r D(z,u^-1)/D(z,u)
for 0<u<1, with u real near1. For fixed interior |z|=r0<1, D remains nonzero for u in a sufficiently small neighborhood of1. Differentiating its exact log power series w derivative,
    ∂_w log D(z,w)|_{w=1}=−Σ_{m≥1} z^m t_m,
by finite product differentiation and cyclicity. Since F_1(z)=1 inside disk,
    ∂_s F_{e^-s/r}(z)|_{s=0}=−1−(2/r)Σ_{m≥1} z^m t_m.
Here the two signed radial numerator/denominator terms add; prefactor u^r supplies −1.

Although at u=1 the original boundary determinant has poles/zeros at crossings, the mixed bounded integral can be differentiated rigorously at fixed N. W is analytic across closed unit disk because spectral radius A_o<1. Choose r0<1 sufficiently close1 so W analytic on radius 1/r0. Exact coefficient pairing gives
    ∫ F_u(e^{iθ}) overline{W(e^{iθ})} dθ/(2π)
      = ∫ F_u(r0 e^{iθ}) overline{W(r0^-1 e^{iθ})} dθ/(2π).
The right side has no pole near u=1 and can be differentiated uniformly there. Thus define the mean G_s by its bounded phase for s>0 and continuous endpoint from this identity, with derivative
    −(2(-1)^r/r) Σ_{m≥1} t_m overline{W_hat_m}
since W(0)=0 (r≥1). Series absolutely converges at fixed N by exponential Fourier decay of W. Using t_m=Σ_j p_j e^{imθ_j} gives (1). No domination of singular boundary derivative assumed. Lower-order constant term is exactly zero in the pairing.

## 2. Concrete mixed phase obstruction and actual winding scope

In c39439a3 actual open determinant estimate gives W(z)=unit scalar z^N W0(z), with zero-winding W0 unimodular and ||∂θW0||₂/N→0. Consequently W Fourier probability mass near physical frequency N and bounded clock reflection hold. Formula (1) relates that derivative to a weighted original crossing phase, equivalently a linear Fourier pairing of t_m with W_hat_m. The crossing test is not positive, and the known relative QE controls only p_j≈a in normalized mean. In particular
    (1/r)Σ_j p_j overline{W(e^−iθ_j)}
        = (1/N)Σ_j overline{W(e^−iθ_j)}+o(1)
by relative QE and |W|=1; this replaces positive weights accurately, but leaves the actual phases. Polar winding alone does not determine the unweighted crossing sum, since the crossings lie at microscopic angles correlated with W.

For orientation at u=e^-s/r the abstract Haar r-unitary answer for E G_s is 1−u²: numerator secular coefficients elementary e_j, denominator complete symmetric h_j; irreducible character orthogonality leaves only j=0,1. Thus Haar value tends zero, derivative at 0 is 2/r. The actual one-cycle rigid induced comparator satisfies det(I−uV)=1−u^r z^N and uniform z, hence E G_s=1−u^{2r}=1−e^-2s and derivative 2. In that case W(e^−iθ_j)=(-1)^{r−1} at every crossing, so (1) reproduces the nonzero derivative. This contrast does not pretend the comparator is physical. It shows concretely why the bounded phase W reflection or open winding concentration itself cannot entail mixed phase cancellation, even when W is exactly a single Nth Fourier mode.

To infer a native Heisenberg estimate from (1), control of actual scalar marked traces Tr(PU^m) in the phase-specific pairing near original frequency N (and possible Fourier tails with controlled trace bounds) would be required. Relative QE is not enough: it only reduces to unmarked phases at crossings or gives trace error o(N) pointwise. Also an N-uniform derivative bound at s=0 would be needed to relate (1) to a fixed microscopic s limit. The bounded phase mean at positive s, the crossing derivative and canonical J₂ remain uncomputed.
