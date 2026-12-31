# Actual sharp monitored matched-unoriented parity sector and coherent dephasing gap

**Theorem, scope.** Let K=P Ad(U_N⊗U_N) P be the literal sharp relative-aperture transfer on the two HS tapes in the original Half conventions, including the scalar identity for this theorem, S the exact tape swap. In center-relative Hilbert coordinates select at each date the center Kraus cross labels d=e OR d=−e (subtract their common zero once), retaining the actual intermediate sharp P. The resulting exact selected operator L_P has

    Tr(S L_P^h)=1+o(1), h~N.

More generally for K_t=t K+(1−t)L_P, the same signed conclusion holds when (1−t)N/log N→∞, uniformly on compact positive Heisenberg clock band. The actual unaltered K at t=1 is NOT evaluated. This is stronger than the uncompressed positive diagonal parity 2cosh selected sector, because the original intermediate P is present; its remaining coherent cross d≠±e is precisely the missing component. The full scalar/traceless flags of original K need not be invariant under all individually selected factors, so do not equate this selected full-aperture trace minus one to an independently selected all-traceless formula without an additional check.

## 1. Exact center-relative E,F,Z and parity

Use the center-relative decomposition from the parity Kraus companion, ordinary sign converted consistently to periodic Weyl labels. Ũ=Σ_d R_d⊗W_d^(2)M₂, R_d=R_-d, sum R_d*R_d=sum R_dR_d*=I. The full adjoint transfer is the coherent sum over d,e of center cross maps X↦R_d X R_e* tensor relative cross (W_d M₂)Y(W_e M₂)*. Define

    E = Σ_d Ad_Rd ⊗ Ad_(W_d M₂),
    F = Σ_d Ad_Rd ⊗ [Y ↦ W_d M₂ Y M₂* W_d],
    Z = Ad_R0 ⊗ Ad_M₂.

Then E is the d=e selected part, F is d=−e, common overlap Z. In physical relative HS, right parity J_R(Y)=Y R with R the relative coordinate parity (R²=I), unitary selfadjoint in operator Hilbert space; R commutes M₂ and conjugates W_d to W_-d. Thus F=J_R E J_R exactly, without demanding independent d or replacing actual phases. S in original tape operator space becomes I_center⊗Ad_R, not just right multiplication. All E,F,Z and P commute S.

P=I_center⊗P_G with G actual symmetric relative Weyl label aperture (centered 2d in the original physical bounds); G contains zero and |G|/N²≤ρ<1 uniformly (fixed literal tiny aperture). Denote E_P=P E P, F_P=P F P, Z_P=P Z P. The exact selected L_P=E_P+F_P−Z_P.

E maps relative Weyl label a→Ta with center map E_{Ta} from the exact relative-character Kraus interface. For a≠0 the prior TRACE2052 uniform relative-character gap gives ||E_a||≤θ<1; E_0 is unital trace preserving with same traceless gap. Thus E_P fixes ψ=I_center⊗I_rel (normalized HS unit), E_P*ψ=ψ, and ||E_P|ψ⊥||≤θ. F=J_R E J_R has invariant φ=J_Rψ, the uniform (unimodular phase) relative-label vector times scalar center; |<W_b,J_R W_a>|=1/N exactly in periodic doubled convention, by Tr(R W_v)=1 (odd N). Thus ||Pφ||²=|G|/N²≤ρ and for every v∈P,

    ||F_P v||²≤θ²||v||²+(1−θ²)|<v,φ>|²
      ≤θ_P²||v||², θ_P=sqrt(θ²+(1−θ²)ρ)<1.

No scalar invariant of F lies in the sharp small aperture.

## 2. True low-coordinate/low-Fourier cross gap

Use the independently proved polynomial relative-character block norm envelope ||E_a||≤C(1+|center(2a)|)^−c and its inverse. For any small fixed b>0, write E=E_low+E_high by source label cutoff |center(2a)|≤N^b (factor2 a bijection), with high op O(N^-cb). Because E block-permutes a→Ta, low part has both input and output coordinate sets of size O(N^{2b}) (fixed T changes only constant radius). The adjoint has the same reversed property. F_low=J_R E_low J_R has input/output right-parity Fourier sets J_R Π_B. Any coordinate-projector to such Fourier-set overlap has op ≤sqrt(|A||B|)/N≤C N^{2b−1}, since all relative matrix entries of J_R have modulus1/N; tensor center identity adds no factor. P commutes all coordinate cuts; overlap with P inserted is no larger. Therefore all mixed products

    ||E_P F_P||, ||F_P E_P||, ||E_P* F_P||, ||E_P F_P*|| ≤C N^-κ

for b small fixed, κ>0. The adjoints used here are ordinary Hilbert-space operator adjoints, and high estimates are actual uniform block envelope, not rank from ambient frame.

Let Q0=I−|ψ><ψ| on ran P. A=Q0 E_P Q0, B=Q0 F_P Q0. Since E_P, E_P* exactly fix ψ, A*B=Q0 E_P*F_P Q0 and A B*=Q0 E_P F_P* Q0, so both small. Norm of A≤θ, B≤θ_P. By the block column [A;B] and its row-Gram matrix,

    ||A+B||² ≤||A*A+B*B||+2||A*B||
       ≤max(||A||²,||B||²)+||AB*||+2||A*B|| ≤θ_P²+o1.

Z_P norm≤||R0||op²≤Nγ=O(N^-1/2), γ actual prior one-kick purity. Thus D=Q0 L_P Q0 has uniform strict OP contraction κ0<1 for all sufficiently large N. This is stronger than merely a fixed-power gap and is for exact full sharp aperture.

## 3. Scalar couplings and actual selected spectral/signed trace

Fψ is the normalized HS vector Σ_d R_dR_d*⊗W_{2d}; thus ||Fψ||²=Γ_center by exact Weyl orthogonality (2 invertible). Likewise ||F*ψ||²=Γ_center, and Zψ,Z*ψ norms≤sqrt Γ. Exact ψ scalar matrix element <ψ,Fψ>=γ=<ψ,Zψ> since Tr W_{2d}=0 unless d=0. Thus block L_P in ψ⊕ψ⊥ is [1 b; c D], ||b||,||c||≤C sqrt Γ, D norm≤κ0. The actual power IPR companion gave Γ=O(N^-1−d_*). For z outside fixed r∈(κ0,1), resolvent (z−D)^-1 uniformly bounded. Schur determinant scalar f(z)=z−1−b(z−D)^-1 c differs from z−1 by O(Γ). Rouché near1 and on exterior region gives exactly one eigenvalue λ outside r, λ=1+O(Γ), all rest inside r. The corresponding eigenvector has nonzero ψ component, hence belongs to S-even since S commutes and ψ even. Jordan blocks do not contribute to trace powers beyond their eigenvalue multiplicity. Therefore

    Tr(S L_P^h)=λ^h+O(N⁴ r^h)=1+o1

uniform h on fixed positive Heisenberg clock band. No operator-norm approximation to actual K is claimed.

## 4. Coherent interpolation

K preserves ψ for K and K*, contraction on ψ⊥. In K_t=tK+(1−t)L_P let ε=1−t. Scalar remains1; offdiagonal blocks εb,εc, comp D_t op≤1−cε. For |z|≥r_t=1−cε/2, resolvent≤2/(cε). Schur correction O(εΓ); on circle near1 radius cε/4 it is negligible relative radius. Exactly one S-even outer eigenvalue λ_t=1+O(εΓ), rest inside r_t. Thus

    Tr(S K_t^h)=λ_t^h+O(N⁴ exp(−c ε h/2))=1+o1

when ε N/logN→∞. Exact t=1 not controlled. Physically this interpolation weights inter-unoriented cross labels d≠±e by t at every monitored date without changing the others; this is a path-coherence deformation, not the original map or the isotropic Brownian heat law.

## 5. Arbitrarily placed sparse exact dephasing dates

Choose n actual dates among h∼N at which insert L_P; keep K at all other dates. For fixed aperture both share ψ scalar1; K has no ψ/complement couplings. Any cyclic binary ψ/complement path in the trace that ever switches must switch at selected dates. All-complement term bounded by N⁴ κ0^n, all-ψ exactly1. Each of k excursions into complement has entry/exit factors O(sqrt Γ) each and comp contraction κ0 for its interior selected dates, all intervening K comp contractions. Thus absolute mixed contribution bounded by (CΓ)^k times κ0 to total internal selected-complement dates. Reroot at an entry switch, choose excursion starts among n selected dates and sum each interior selected length independently by geometric 1/(1−κ0), ignoring exclusions only enlarges bound. There are at most binom(n,k) start sets (cyclic ordered start/exit uniquely specified by positive lengths); rank1 excursion factorization, no ambient dimension. Tape swap at seam passes through by commutation, ψ even. Hence total mixed≤exp(CnΓ)−1=o1 since n≤h=O(N). Thus for n≥C log N with sufficiently large fixed C (arbitrary spacing)

    Tr(S actual marked chronological word)=1+o1.

For moving symmetric P_t containing zero with density bound≤ρ, each projected E/F block maintains same estimates with input/output aperture; scalar and complement dimensions embed into ambient space, so same finite chronological argument if the exact moving-mask convention is as stated. Do not infer this holds under arbitrary deformations of the literal path set. Bernoulli interpolation can also be estimated by averaging κ0^n, consistent with §4. The obvious remaining issue is to insert these sparse dephasing marks at o(N) signed cost using actual undeformed quantum structure; their exact norm effect on paths is not by itself a signed insertion theorem.

Independent reconciliation analytic PASS §§1–4 including actual sharp aperture, parity, op cross-block estimate, Schur root and interpolation. It verified 15 random actual-form center-relative constructions and 60 interpolation spectral controls (all passed) and exact original mask source TRACE1974. Sparse-date extension is the direct block excursion argument of the Wick worker; independent count review requested. Full original sharp Half at t=1, cross-sector cancellation and J₂/Sine₂ OPEN.
