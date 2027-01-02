# Extensive actual negative ordinary-root modes on the Planck Weyl band

**Candidate native theorem.** Use the exact actual terminal mark F_{m,k}(x) of TRACE1524 and its Planck expansion from c089dbcc and 5e55c374, with m proportional to N and a fixed Fourier square K_N={k∈Z²: |k_i|≤κ√N} (κ>0 fixed within the verified Planck expansion range). Its dimension M_N∼4κ²N. Let
    l_k=Σ_{y ordinary period-m roots} β_m(y) F_{m,k}(y),
    D_{kl}=Σ_y |β_m(y)|² F_{m,k}(y) overline(F_{m,l}(y)),
    R=l l*−D.
Here D is the **ordinary-root** diagonal comparator, counting each actual rooted point once including repeats. It is not the same-geometric orbit grouping used for canonical J₂. Then
    ||D−I_{M_N}||_op→0,                                    (1)
and R has at least M_N−1 negative eigenvalues with magnitudes 1+o(1), uniformly throughout the fixed proportional clock corridor. In particular its negative spectral mass is (at least) (1−o(1))M_N, forced for the actual signed ordinary-root covariance independently of the unmarked trace. This is an extensive-dimensional Planck mark version of negative interference, distinct from the fixed-profile occupation Mehler covariance. No result about the canonical geometric diagonal or the unmarked e_0 direction follows.

## 1. Leading Planck chirp is an asymptotically unitary Fourier family on area
Put ε=N^-1/2, ξ=ε k, and use the exact leading phase
    φ_k(x)=e^{2πik·x} exp[−iπ ξ^T Q(x)ξ],
    Q(x)=sym(P_s(x)J)
from c089dbcc. The true periodic stable projection Q is bounded C¹ (TRACE1524 adapted graph contraction and derivative bound), which suffices; no stronger smoothness of the stable foliation is assumed. The distinction from treating all near-root relative phases as random is essential.

Choose a fixed large periodic ξ box containing |ξ_i|≤κ and a smooth real periodic extension q(x,ξ) of ξ^T Q(x)ξ on that square (multiply the polynomial by a smooth cutoff supported inside the box and periodize). Then a(x,ξ)=exp(−iπ q(x,ξ)) has modulus one everywhere. Every fixed derivative in ξ has uniformly bounded C¹ norm in x, because q is linear in Q. Expand in the ξ Fourier series
    a(x,ξ)=Σ_{ℓ∈Z²} a_ℓ(x)e^{2π i ℓ·ξ/L}
where L is the fixed box period. Integration by parts in ξ shows Σ(1+|ℓ|)^j ||a_ℓ||_{C¹}<∞ for every fixed j. For ordinary torus Fourier functions define A_ε by
    A_ε e_k = a(x,ε k)e_k = Σ_ℓ M_{a_ℓ} T_{εℓ/L} e_k,
where T_v is torus translation. This is a norm-convergent operator on L²(dx). In A_ε*A_ε the packet products are T_{−εℓ/L} M_{bar a_ℓ a_j} T_{εj/L}. Move the left translation beyond the multiplier: its op error from the C¹ multiplier is ≤C ε |ℓ| ||bar a_ℓ a_j||_{C¹}. The double sum of these errors is O(ε). The remaining product is exactly the quantization of |a(x,ξ)|²=1, hence
    ||A_ε*A_ε−I||op≤C ε.                                   (2)
This explicit translation proof avoids using an inapplicable smooth pseudodifferential calculus for only C¹ stable slopes. Restrict its columns to K_N; their area Gram is I+O(ε) in op norm, not merely entrywise almost orthogonality.

## 2. Actual positive periodic transfer and finite corrected terminal marks
The leading Gram entries are smooth/Hölder physical tests with fixed Hölder norm ≤C N^C uniformly on K_N×K_N, since derivatives of characters are ≤C√N, and Q is C¹. Apply the genuine exponentially equidistributed positive stability-weighted periodic measure from weighted_periodic_equidistribution.md and the already established positive mass comparison (3480e014, 1496, literal ratio e237bacb as applicable): for proportional m the leading Gram for the stability measure differs from area Gram entrywise by C N^C e^-cm. With M_N=O(N) this is o(1) in operator norm. The actual literal squared amplitude weights differ from their positive stability weights by uniform relative O(m/N²)+exp tails; compare the positive Gram by Loewner inequalities, not by multiplying entrywise error by M_N. Equivalently for the corrected coefficient convention of c089dbcc the same true positive diagonal comparison is already available. Thus the leading synthesis A_root mapping ℓ²(K_N) to L² of the finite positive actual root measure has ||A_root* A_root−I||op→0 and bounded norm.

At bounded ξ, the exact finite terminal mark expansion of c089dbcc is
    F_{m,k}(y)=φ_k(y)[1+Σ_{j=1}^3 ε^j Σ_{|ν|≤3j} b_{jν,m}(X_y) ξ^ν]+R_{m,k}(y)
with all coefficients fixed-order bounded on the actual root library, and |R_{m,k}(y)|≤C ε^4+O(e^-cm poly N); replacing periodized finite stable projection by its true value is within the same errors. This is the verified bounded-ξ specialization of the Planck expansion, not a new unproved expansion in literal h. Multiplication by a bounded root function has bounded norm on the positive root measure. Each correction synthesis is exactly multiplication by b_{jν} composed with A_root and the bounded diagonal Fourier-index multiplier ξ^ν, hence the finite correction operator sum is O(ε). The remainder synthesis is bounded by its HS norm ≤C √M_N ε^4√μ_root(T²)+exp tails=o(1), since μ_root total is 1+o(1). This proves (1) for the actual full terminal marks themselves, without applying a coherent external Gaussian tail to an unsigned exponential pair count.

## 3. Extensive signed negative spectrum
The exact complete covariance is the rank-one positive matrix l l*, so after subtracting the genuine ordinary-root diagonal, R=l l*−D. On l^⊥, (1) gives R quadratic form ≤−(1−o(1))I. Rank-one min–max/interlacing and D≤(1+o(1))I imply M_N−1 negative eigenvalues of R, each magnitude between 1−o(1) and 1+o(1). Thus true signed negative mass is at least (1−o(1))M_N. This is extensive (order N) rather than any fixed number of modes. It is unaffected by using Weyl adjoints and conjugate basis convention consistently. No angular root expectation over an auxiliary ensemble is introduced.

By 5e55c374 full operator reconstruction, the vector of actual physical marked traces l_phys,k=Tr(W_k U^m) on this same band differs from l by ℓ² O(1) at proportional m (Parseval from universal operator error O(1/N)), but we need not replace l in the exact signed covariance assertion. The rank-one negative conclusion would also hold if one replaced l by l_phys as a different comparison matrix; that does not make the difference a small signed pair error.

## 4. Scope: geometric diagonal and missing scalar
The canonical unmarked coherent direction k=0 gives R00=|p_m|²−1+o(1), not |p_m|²−m. The missing same-geometric-root reorganization includes root rotation terms because a Weyl terminal mark is not cyclic invariant as a function of its base point. Therefore (1)–(3) cannot be asserted for the canonical J₂ geometric comparator without a separate long periodic classical autocorrelation analysis of these nonconstant marks. Even on this ordinary-root operator, its at most one positive exceptional direction l can have large magnitude and arbitrary projection onto k=0. The extensive forced negative spectrum describes actual native signed interference on a Planck Weyl frame, but does not estimate p_m, centered coherent energy at CUE precision, J₂, or Sine₂. The remaining positive-direction phase cancellation is exactly the original central challenge.
