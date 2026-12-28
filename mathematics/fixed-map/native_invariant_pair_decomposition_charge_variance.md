# Actual collective invariant law: exact collision-charge variance identity

**Companion to BGS-TRACE-1929.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Compact all-order classical companion.** Retain the native collective classical diagonal flow groups on \(M=\mathbb T^2\) and the independently proved distinct-pair invariant probability uniqueness: any invariant probability on \(M^2\) giving zero mass to coincidence equals Haar product \(m\otimes m\). This follows from the actual punctured local kernel smoothing and \(L^2\) gap. No higher-order independence assumption is added.

First the only one-point invariant probability is Haar m. Indeed if ν is invariant, ν⊗m is invariant for the diagonal pair action, and it has zero coincidence mass because m is nonatomic: \((\nu\otimes m)\{x=y\}=\int m\{x\}\,d\nu(x)=0\). Pair uniqueness implies ν⊗m=m⊗m, hence ν=m. Now let λ be any invariant pair probability, with coincidence mass a. Its normalized restrictions to coincidence and its complement, whenever their mass is positive, are separately invariant because the two sets are preserved by every flow diffeomorphism. The first is a diagonal lift of the one-point invariant law m; the second is m⊗m by the distinct-pair theorem. Therefore exactly
\[
        \lambda=a\,\operatorname{diag}_*m+(1-a)m\otimes m.                 \tag{1}
\]
Endpoints a=0,1 require no normalization of an empty part.

For any fixed finite number ℓ of labelled points, let μ be any invariant probability under the same diagonal groups on \(M^\ell\). Put \(a_{ij}=\mu\{z_i=z_j\}\) for all i,j, including \(a_{ii}=1\). Let F be any real Haar-centered \(L^2(m)\) function and \(n_i\in\mathbb R\) arbitrary fixed coefficients. The individual marginals are m by one-point uniqueness and each pair marginal is (1). Hence \(\mathbb E_\mu F(z_i)F(z_j)=a_{ij}\|F\|_{L^2(m)}^2\): the pair product term vanishes by centering, the diagonal term equals the displayed norm. The exact universal identity follows by summing:
\[
\begin{split}
 \mathbb E_\mu\left|\sum_{i=1}^{\ell}n_iF(z_i)\right|^2
   &=\|F\|_{L^2(m)}^2\sum_{i,j=1}^\ell n_i n_j a_{ij}\\
   &=\|F\|_{L^2(m)}^2\,\mathbb E_\mu\sum_{C\in\mathcal P(z)}
                           \left(\sum_{i\in C}n_i\right)^2 .              \tag{2}
\end{split}
\]
Here \(\mathcal P(z)\) is the exact equality partition of the labelled points. The second equality is pointwise expansion of the class squares, then finite expectation. The integrals are well-defined since all marginals are m and Cauchy--Schwarz controls products; any m-a.e representative of F gives the same formula. In particular (2) requires no joint independence among three or more distinct points and no conditional measure restrictions on the full partition.

For integer charges \(n_i\), not all zero, and nonzero centered F, define the defect \(D=\mathbb E_\mu|\sum_i n_i F(z_i)|^2\). Every unbalanced partition has sum of squared nonzero integer class charges at least one, or at least two when the total charge is zero. Thus
\[
     \mu\{\exists C: \sum_{i\in C}n_i\ne0\}\le
          \frac{D}{\|F\|_{L^2(m)}^2},                                   \tag{3}
\]
with denominator doubled for total charge zero. This is a quantitative estimate **for already exactly invariant classical laws**, not a uniform estimate for approximately invariant quantum laws without further error control. Arbitrary real charges with fixed ℓ similarly have a minimum positive sum-square over the finitely many unbalanced partitions.

In the actual native model, if μ is also supported on the exact circle relation \(e^{2\pi i v_0\cdot\sum_i n_i z_i}=1\), differentiate the relation along the first backward generator as in the all-fixed-order support theorem. It gives \(\sum_i n_i G(z_i)=0\) almost surely for \(G=v_0\cdot J\nabla\theta_1\). The native direct stripe k*=(7,−5), nonzero literal coefficient and \(v_0\cdot Jk_*=7\), make G smooth nonconstant. With \(F=G-\int G\,dm\), the sum \(\sum_i n_iF(z_i)\) is then the deterministic constant \(-\sum_i n_i\int G\,dm\). Since its expectation is zero by one-point Haar laws, that constant is zero. Hence (2) forces every class charge to vanish almost surely, even without separately assuming zero total charge: if the total is nonzero no such invariant μ exists. For outgoing/incoming charges ±1 this recovers exact multiset pairing support at every fixed tensor order. The proof gives the exact covariance decomposition (2), a classical quantitative defect bound and the stronger abstract charge statement; it does not supply a shrinking tube estimate for quantum near-survivors or a full collective norm gap, static trace or BGS result.
