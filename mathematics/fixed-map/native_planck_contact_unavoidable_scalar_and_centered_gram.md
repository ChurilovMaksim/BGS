# The unavoidable scalar in physical Planck-cell contacts: exact all-degree separation in the full signed trace pair

**Scope.** The full literal trace pair, not absolute individual path amplitudes. An intersection of even a specified bounded-degree graph of dates can be erased at fine-label resolution by the asynchronous Gabor estimate (exact companion 9890da4f6352a40379df326386f23fc14b9162be919faa04a6bf831b836ea903). At true Planck resolution a nonnegative obstruction already appears at *every* order, for the easiest fixed temporal matching and on these same physical traces. There is a second, exactly isolable obstruction for the complete all-dates complex Gaussian occupation tilt (companion 86f9895692af0b37cd8bafdde1d84092a20b6380f3afe5b7dea6e479a52fbb83). Neither is based on making or estimating a random substitute for the original spectrum. An asymptotically positive lower bound on the unheated canonical band is not assumed or proved; the deterministic bounds are **relative to its actual value**.

## 1. Scalar capacity of a positive spatial relation

Let U be the physical N-dimensional unitary of TRACE556 (the algebra in fact holds for any unitary). Let X be its N² discrete Gaussian labels, E_x=|g_x><g_x|/N, sum E_x=I, and A(w)=Tr(E_(w_m)U ... E_(w_1)U) for a rooted m-date cyclic word. Exactly sum_w A(w)=p_m=Tr U^m. Given a Hermitian PSD spatial kernel B on X, put J=11*, all entries one, and
$$
 t=t(B)=\max\{u\ge0:B-uJ\succeq0\},\qquad C=B-tJ.
$$
If 1 is outside the range of B then t=0. Otherwise t=1/(1*B^+1), with the Moore–Penrose inverse on its range. Indeed B≥uJ iff v*Bv≥u|1*v|² for every v. A component of 1 in the nullspace precludes u>0; on the range substitute B^(1/2)v and apply exact norm duality to B^(-1/2)1. The residual C is PSD as a kernel even if its entries change sign.

Two physical examples:
* Partition X into M nonempty cells and take B(x,y)=1 on a common cell, zero otherwise. For any v, v*Bv=sum_cells |sum_(x in cell) v_x|². Cauchy–Schwarz gives t=1/M, and equality is attained by choosing v_x reciprocal to the size of its own cell. No equal-cell-size or divisibility hypothesis. Partition the two coordinate residues into consecutive runs of length ceil(sqrt N), shortening the final one; M=ceil(N/ceil(sqrt N))²=N+O(sqrt N), each relation row has O(N) labels, and its nonzero pairs have torus distance O(N^(-1/2)). This is the actual Planck-area partition also used in the recovered coarse component packet (4173d432656e2c582c052729b73055f81c3dd5287bb77e65550786f8a55fd744).
* B(x,y)=|<g_x,g_y>|² is the positive Gram kernel of g_x tensor conjugate(g_x), with nonnegative entries. B1=N1 by the exact Weyl tight frame; t=1/N follows from orthogonal decomposition into constants and their complement, or the formula above. This is the smooth physical Planck-localized example (not a hard bounded-degree indicator).

## 2. Every order of a prescribed synchronous hard-contact matching

For J₀ a subset of h distinct rooted dates, put D_B(J₀)=sum_(w,v) A(w) conjugate(A(v)) product_(i in J₀) B(w_i,v_i). The same formula and results hold if v_i is everywhere replaced by v_(i+l) for one fixed cyclic offset: rotate the root of the entire second word, preserving its trace amplitude. Write a_J for the conjugate of the marginal signed-amplitude vector on the dates J, obtained by actually summing all other labels to I. In particular |sum a_J|²=|p_m|². The synchronous date identification is important: in arbitrary date permutations the two marginal arrays need not coincide. With the convention D_C(empty)=|p_m|², exact finite tensor multiplication gives
$$
 D_B(J_0)=\sum_{S\subset J_0} t^{h-|S|}D_C(S),
 \qquad D_C(S)=a_S^* C^{\otimes |S|} a_S\ \ge0.                       \tag{1}
$$
For S empty the displayed convention replaces the tensor with the squared total amplitude. Indeed B=tJ+C; each factor J has all entries equal to one, so both corresponding indices sum out, precisely producing the S-marginal on each shore. No sign has been assigned to individual words. The nonnegative terms in (1) are norms of complete physical sums, not probabilities that individual trajectories make contact.

Consequently, for **every** h=1,...,m,
$$
 \sum_{|J_0|=h}|D_B(J_0)|\ \ge {m\choose h}t^h|p_m|^2,\qquad
 \sum_{J_0\ne\varnothing}|D_B(J_0)|\ \ge [(1+t)^m-1]|p_m|^2.         \tag{2}
$$
The synchronized response polynomial K_B(z)=sum_J z^|J| D_B(J) admits the sharper exact factorization
$$
 K_B(z)=(1+tz)^m K_C(z/(1+tz)),                                          \tag{3}
$$
where the form without a denominator is sum_S z^|S|(1+tz)^(m-|S|) D_C(S); thus it holds also as a polynomial identity across 1+tz=0. For z≥0, K_B(z)≥(1+tz)^m |p_m|². More generally, replacing z by a different z_i at each date factors the corresponding product with the individual (1+t z_i).

At linear clocks m/N→u>0 the two Planck examples have Nt→1. For fixed h the relative lower coefficient in (2) tends to u^h/h!, and the full relative lower factor tends to e^u-1. Thus this all-intersection erasure cannot hold together with a nonvanishing full native band at true Planck resolution, even for one prescribed degree-one graph of matching dates. In particular for the canonical nonnegative w=16(1-4|u-3/2|)_+², the normalized weighted sum of absolute nonempty intersections is at least (exp(5/4)-1-o(1)) times the *actual* V_N. At other spatial resolutions the scalar parameter is m/M, not just the largest cell diameter. If M≫N this particular obstruction vanishes but no erasure follows. The signed inclusion-exclusion correction for the hard no-contact functional is the alternating evaluation z=-1; (2) alone does not lower-bound its absolute value.

## 3. Complete all-date occupation and exact centering of a quenched perturbation

Let n(w) count visits to actual fine labels, sum n(w)=m, and let s≥0. Write
$$
 Z_B(s)=\sum_{w,v} A(w)\overline{A(v)}
      \exp\big(s\, n(w)^{\mathsf T} B n(v)\big).
$$
Since n(w)^T J n(v)=m² for every pair, one has
$$
 Z_B(s)=e^{s t m^2} Z_C(s),\qquad Z_C(s)\ge |p_m|^2.                  \tag{4}
$$
For positivity, the matrix G_(wv)=n(w)^T C n(v) is a positive Gram kernel even when its off-diagonal entries are not nonnegative. Every entrywise power G^(circ j) is PSD (it is the Gram of tensor powers), so exp entrywise of sG dominates the all-ones matrix. This proves the second inequality and identifies its excess as a sum of genuine nonnegative squared tensor responses of the centered occupations. For the same-cell relation these are equivalently the vectors of coarse visit counts after subtracting m/M in every cell coordinate; no independence or local equilibrium is needed.

Equivalently take a centered circular complex Gaussian field z_x with covariance E z_x conjugate(z_y)=B(x,y), pseudo-covariance zero. Use the same field on all dates and clocks in the generally nonnormal matrix U_z=(sum_x e^(sqrt(s) z_x) E_x)U. Its word expansion and the circular Gaussian identity give E Tr U_z^m=p_m and E |Tr U_z^m|²=Z_B(s). More strongly realize z_x=sqrt(t) ξ+z_x^0, ξ one common standard circular Gaussian, z^0 independent with covariance C. Then U_z=e^(sqrt(st) ξ) U_(z^0) pathwise. This supplies (4) and the precise scalar source of the obstruction. For s=λ/N, λ>0 fixed, either physical Planck example has the exact mean-square response
$$
 E|\operatorname{Tr}U_z^m-p_m|^2
       \ge [e^{\lambda t m^2/N}-1]|p_m|^2 .                             \tag{5}
$$
On the native tent band its normalized w-weighted sum is at least (exp(25λ/16)-1-o(1)) V_N. For fine independent labels (B=I, |X|=N²) the capacity is only 1/N², so the scalar lower factor tends to zero, consistent with the dense fine-label theorem, not a proof of it. A common *unitary* real random phase would cancel in |Tr|²; (5) concerns the stated holomorphic perturbation, not an obstruction for all unitary noises.

A wider temporal version: if W is a Hermitian PSD m-by-m temporal covariance, the word kernel G_W(B)(w,v)=sum_(ij) W_ij B(w_i,v_j) is PSD (features are sums of the tensor products of temporal and spatial Gram vectors). It differs from G_W(C) by the constant t(1*W1) for every pair. Formula (4) holds for the entrywise exp tilt with m² replaced by 1*W1. No general PSD claim is made for an arbitrary weighted graph. The hard-product and dense all-pairs formulas above use distinct constructions.

**Boundary.** Planck-scale deletion of *whole connected components supported on boundedly many cells* in the separate coarse determinant-ratio expansion does not delete single inter-shore contacts inside arbitrarily large components of the full trace-pair expansion. There is no contradiction. The theorem isolates exactly what scalar covariance must be removed before centered coarse contacts could inform the unmarked limit. It does not evaluate their residual, fix the value of V_N, prove Sine₂, or impose a sign on an arbitrary asynchronous hard-erasure difference.
