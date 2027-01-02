# Exact rank-only full cross-Gram secular reflection for the induced hard return

**General exact finite identity (no signed evaluation).** For any finite unitary U, genuine orthogonal aperture P rank r and Q=I−P, ρ(A=QUQ)<1, the actual induced unitary return V(z) on |z|=1 admits a single rank triangular reflection for its entire same-origin Fourier cross Gram, not merely diagonal form factor. The unmarked open determinant cancels EXACTLY inside every raw rank term, so one may use the original bivariate physical D(z,w), but must not impose a simultaneous independent physical-degree ceiling (counterexample 575147c4). This is separate from Jan1's two-shore marker identity for a single physical ceiling.

Let D(z,w)=det(I−z(Q+wP)U), c_i(z)=[w^i]D(z,w), h_j(z)=[w^j]D(z,w)^−1 (j<0 gives0). Schur says D(z,w)=c_0(z)det(I−wV(z)), c_0(z)=det(I−zA), nonzero on |z|=1. Hence, writing d_i(z)=[w^i]det(I−wV), H_j(z)=[w^j]det(I−wV)^−1,

  d_i=c_i/c_0, H_j=c_0 h_j,    d_i H_{k−i}=c_i h_{k−i}.           (1)

Since V(z) is exactly r-unitary on the WHOLE unit circle, d_i=d_r overline{d_{r−i}}, |d_r|=1 pointwise. Let p_k(z)=Tr V(z)^k for k≥1, and set p_0=0 for the derivative identity (the constant r in ordinary Fourier counts is separate). Exact log derivative gives p_k=−Σ_i i d_i H_{k−i}. For arbitrary finitely supported weight ω(k,l) on nonnegative return clock pairs define W=∫ Σ_{k,l} ω(k,l)p_k(z)bar p_l(z) dθ/(2π), z=e^{-iθ}. Then

 W=∫ Σ_{k,l≥0, i+j≤r}
       c_i(z) bar c_j(z) h_{k−i}(z) bar h_{l−j}(z)
       [ij ω(k,l)+1_{i+j<r}(r−j)(r−i) ω(k+g,l+g)] dθ/(2π),
       g=r−i−j.                                                    (2)

Indeed at a fixed z the upper rank terms biject from strict lower by (k,l,i,j)↦(k+g,l+g,r−j,r−i). The denominator indices k−i and l−j remain exactly unchanged. The complex numerator base d_i bar d_j is unchanged under reflection by common top phase cancellation. The multiplier becomes (r−j)(r−i), weight both clocks shifted by same g. Equality seam retained once. Then (1) cancels both copies of open determinant even inside the raw terms. For k=0 or l=0 the direct coefficient automatically vanishes when required; keeping zero clock in lower sum is essential because reflected term may be nonzero. No conjugation symmetry of ω needed. Every sum is finite for finitely supported ω after shifts.

Since spectral radius A<1, each h_j(z) is analytic in a neighborhood of closed disk (finite derivatives in w at0 have poles only at roots of c_0). Thus termwise θ integration in (2) is exact common physical clock Fourier pairing: each base integral equals

 Σ_{m≥0} Σ_{a,b≥0} c_{a,i} bar c_{b,j}
                 h_{m−a,k−i} bar h_{m−b,l−j}.

This m sum has no independent a+b≤N constraint. Coefficients decay for fixed finite N beyond the rational analytic radius, and Fourier pairing justified absolutely. Importantly the rank reflection uses pointwise d_r(z) phase cancellation only on |z|=1, and therefore only the full common m sum (or the same integrand), not a claim that each individual physical-clock summand is preserved. An extra arbitrary physical weight w(m/N) inside this summed expression cannot be moved through the rank reflection without a separate localization/evaluation. This is why the exact induced Gram (2) is cleaner than trying two simultaneous physical/rank ceilings on a physically clock-weighted statistic. No relation of induced local weak law to original unbounded pair statistics is assumed.

The full cross k,l version is relevant to fixed-target-zero induced local tests, where no independent target angle has been introduced; diagonal k=l alone is insufficient. The rank-only reflection is exact but its selected signed coefficient sums remain to be estimated in the actual native map. The mixed-aggregate counterexample 575147c4 blocks forcing simultaneous physical ceiling by fiat; this theorem does not prove a plateau or eliminate mixed physical degrees in a weighted physical-clock statistic.
