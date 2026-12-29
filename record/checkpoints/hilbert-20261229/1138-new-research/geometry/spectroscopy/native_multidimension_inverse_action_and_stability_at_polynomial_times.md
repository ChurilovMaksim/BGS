# Inverse action and stability from labelled quantum returns at polynomial times

The observation is the **complex trace of every compatible Bloch return**, with its label and calibrated common origin, at a finite list of odd dimensions. The map, perturbation and time are the same in every observation. There is no classical action in the input. All windings, including imprimitive ones, are recovered simultaneously. This is not a reconstruction from the spectrum of the zero fibre alone.

Let \(G=L^m,\ L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(Q_m=\mathbb Z^2/(G-I)\mathbb Z^2\), \(e(u)=\exp(2\pi i u)\), \(h_D=(2\pi D)^{-1}\), and \(F\) be the actual corrected-symbol map at the literal coupling \(10^{-80}\). For every \(n\in Q_m\) there is one marked fixed point \(x_n\) of \(F^m\): in the bare dynamics it is \((G-I)^{-1}n\bmod\mathbb Z^2\), and the deck-equivariant structural conjugacy sends it to the physical root. The unknowns are the **level-one winding action** \(A_n\in\mathbb R/\mathbb Z\) and its positive unstable multiplier \(\Lambda_n>1\) for the entire return. The action is the critical value of the odd-trace source (9.3) plus \(n_q n_p/2\), modulo one; equivalently the critical edge sum minus \(n_pq_0\). This normalization is invariant under change of representative and cyclic rotation. No simplicity or separation between different action values is assumed.

**Theorem.** For every fixed \(r\ge1\) there are at most \(2(r+2)\) odd dimensions \(D=a(N+1)-1\), with positive integers \(a\) depending only on \(r\), and fixed integer exponents \(w_D\), constructed below. From their labelled return spectra at any one positive integer time \(m\), explicit Fourier inversion, products and one real inverse yield estimates
\[
 \sup_{n\in Q_m}\left(
   |\widehat u_n-e(A_n)|+
   |\widehat\ell_n-\log\Lambda_n|
 \right)\le C_r(1+m)N^{-(r+1)}.                                      \tag{1}
\]
Here and throughout the bounds hold for all sufficiently large odd \(N\), independently of \(m\). Thus at the genuine Heisenberg dates, even at any prescribed polynomial scale \(m\le N^b\), every individual action and log multiplier are recovered to any prescribed inverse power by choosing fixed \(r\). The number of dimensions does not grow with \(N\); the number of characters per dimension grows as \(|Q_m|=(3+2\sqrt2)^m+(3+2\sqrt2)^{-m}-2\). This is an inverse statement with exponentially large, accurately labelled data, not a practical polynomial-cost algorithm.

**Three-level version.** For \(r=1\) use \(N,2N+1,4N+3\), with exponents \(2,-5,2\). At \(m\asymp N\) the error is \(O(N^{-1})\), not merely \(O(1)\). A diverging individual subprincipal phase of size \(O(m/N)\) need not be unwrapped, identified, or silently neglected.

## 1. What the observations give, including the phase

At odd \(D\) use \(R_k=(-1)^{Dk_qk_p}\mathcal T_k\) and the literal finite metaplectic convention. For each \(\chi\in\widehat Q_m\) take the trace \(t_{D,m,\chi}\) of the physical \(m\)-step return (the fibre need not be preserved by one step). Use the same scalar per edge as the zero-fibre \(M_D\); explicitly the matrix on a plane-character fibre is \(\zeta_D^m V_{h_D}^m|_{\chi}\), \(\zeta_D=e((3D-1)/8)\). Even the known metaplectic phase must not be discarded. The exact character formula gives
\[
 b_{D,n}=|Q_m|^{-1}\!\sum_{\chi\in\widehat Q_m}
   \overline{\chi(n)}\,\zeta_D^{-m}t_{D,m,\chi}
    =\mathfrak T_{h_D}(R_{-n}V_{h_D}^m).                              \tag{2}
\]
Indeed the comb projector is \(\sum_k\overline{\chi(k)}R_k\); replacing \(k=-n\) gives the coefficient \(\chi(n)\); the invariant character is constant on winding cosets and the translated cells tile the plane. Orthogonality gives (2) without a coprimality assumption. This uses the last section of [physical dense winding mass and sign](physical_dense_winding_mass_and_sign_20261202.md) and §§4,5,7,8 of the [odd trace identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md). A plane sector means its convergent coherent integral, equivalently the specified Fresnel value, not a Hilbert-space trace of a plane unitary. The literal twisted return can alternatively be evaluated by the exact translated-word formula in [winding spectral readout](winding_spectral_readout_20261203.md).

On the positive-real Planck axis the contour identity, including its Jacobian, yields
\[
 b_{D,n}=e(D A_n)\lambda^{-m/2}
 \operatorname{Tr}\big[K_s(F^{m-1}x_n)\cdots K_s(x_n)\big],
 \quad s=\sqrt {h_D},\quad\lambda=3+2\sqrt2.                          \tag{3}
\]
The remaining scalar here is exactly one: the odd-comb scalar was removed in (2), and the normalization is \(C_h\sqrt h(1-i)\lambda_0=\lambda^{-1/2}\), \(C_h=e^{i\pi/4}/\sqrt{8\pi h}\), \(\lambda_0=2\sqrt\pi/\sqrt\lambda\). The boundary half-sign is included in \(A_n\). See the [Gaussian cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md) (GC) (1.5)–(1.6), (4.1),(4.8); the [exact amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md) (EA); and [exact Wiener sector transport](physical_native_exact_wiener_sector_harmonics.md) W3–W6. Those statements alone do not extract a level-one action from quantum data.

## 2. Uniform finite logarithmic jets, including the transverse return

There are complex coefficients \(c_k(n,m)\), independent of dimension, with \(|c_k(n,m)|\le C_k(1+m)\), such that for every fixed \(r\)
\[
 b_{D,n}=e(D A_n)\exp\!\left[
     -\log(\Lambda_n^{1/2}-\Lambda_n^{-1/2})
     +\sum_{k=1}^r c_k(n,m)D^{-k}+\mathcal E_{r,D,n}\right],
 \qquad |\mathcal E_{r,D,n}|\le C_r(1+m)D^{-(r+1)}.                 \tag{4}
\]
This is an equality with a bounded complex remainder in the exponent, not merely an absolute approximation to a coefficient that may be exponentially small.

Here is the all-orders justification. EA §§5–6, in particular the differentiated convergent real-\(h\) Dyson series, proves uniform actual derivatives of the exact one-edge amplitude of **every fixed order** into a fixed holomorphic spatial strip. This is stronger than the two explicit low-order constants there; no convergent Taylor series in \(h\) is asserted. For each fixed \(J\), the real-\(s\) edge in GC has in trace norm
\[
 K_s(x)=\sum_{j=0}^J s^j K^{[j]}(x)+O_J(|s|^{J+1}),               \tag{5}
\]
uniformly on the real base. In the straight part of its contour \(z=(1-i)sY\), divide the centered phase by \(s^2\) by using its integral Hessian; derivatives of every fixed order in real \(s\) are bounded by polynomials of \(|Y|\) by spatial Cauchy. The real part after multiplication by \(i\) is \(\le-c|Y|^2\) also at every intermediate real Taylor parameter. Apply Taylor with remainder to the exponential and to \(B_{s^2}\) (EA), including the fixed spatial derivatives and weights in GC (4.2). The bound is \(C_J |s|^{J+1}(1+|Y|)^{C_J}e^{-c'|Y|^2}\). On the complementary saturated contour \(|Y|_\infty\ge a/|s|\), GC (2.5) gives \(e^{-c a|Y|_\infty/|s|}\), so all polynomial factors from the fixed \(Y\) derivatives are absorbed and the omitted Taylor Gaussians have the same beyond-all-fixed-orders bound. The trace-norm inequality GC (4.2) proves (5). Thus neither differentiability of the full operator in \(h\) nor a complex-\(h\) uniform strip is needed.

Apply (5) to both normalized fixed graph equations of GC §5. At each order solve \((I-T)v_j=\text{known}\) in bounded continuous sections, where the derivative of the zeroth graph has norm \(<.172\), and analogously for the dual linear-functional graph. The truncated polynomial has \(O_J(|s|^{J+1})\) defect by the denominator gap; contraction controls the solution by that defect divided by \(1-.172\) (or a slightly smaller contraction margin in a fixed neighborhood). This gives uniform finite jets for the scalar \(\gamma_s\), the residual \(\mathcal B_s\) and \(D_s=\mathcal B_s/\gamma_s\) in trace norm for the operator residuals. Products, scalar inverses and \(\log\gamma_s\) preserve these finite expansions, since \(|\gamma_s-1|<.0002\). At all small real \(s\), \(\|D_s\|_1<.22\).

Factoring the transverse contribution **without dropping it** gives the logarithm of the factor after the action in (3):
\[
 H_m(s)=-\tfrac m2\log\lambda+
 \sum_{j=0}^{m-1}\log\gamma_s(F^j x_n)+
 \log\!\left(1+\operatorname{Tr}\!\prod_{j=m-1}^{0}D_s(F^j x_n)\right).
                                                                         \tag{6}
\]
All logarithms of near-one scalars are the branches at one; in particular this specifies a logarithm for every \(m\), without assuming the entire product lies near one. The final logarithm has jets through degree \(J\), with remainder \(O_J(.4^m |s|^{J+1})\), uniformly even for the short orbits. To see it, substitute the degree-\(J\) Taylor polynomial \(P_s(x)\) of \(D_s\) into the product. For complex \(|s|\le d_J\) this **polynomial** has trace norm \(<.3\) by the gap at zero and the uniform coefficient bounds; this statement is not about the true complex-\(s\) kernel. Telescoping costs \(C_Jm(.3)^{m-1}|s|^{J+1}\) for the real product and its log. The logarithm of the polynomial product trace plus one is analytic on that disk, bounded by \(2(.3)^m\); Cauchy bounds its Taylor remainder on \(|s|<d_J/2\). Both terms are \(O_J(.4^m |s|^{J+1})\). The sum of the one-edge log expansions costs \(O_J(m |s|^{J+1})\), not a higher power of \(m\). By GC (8.1)–(8.2) and uniqueness of both graphs, \(\gamma_s\) is even and \(D_{-s}=\mathcal R D_s\mathcal R\), \(\mathcal R f(y)=f(-y)\). Hence the last log is also even: its trace is unchanged by conjugating the whole product. Use \(J=2r+1\); substitute \(s^2=(2\pi D)^{-1}\). At zero the exact determinant identity GC (9.1)–(9.3) gives \(e^{H_m(0)}=1/\sqrt{|\det(I-DF^m(x_n))|}=1/(\Lambda_n^{1/2}-\Lambda_n^{-1/2})\); \(H_m(0)\) is real since the ground scalar is positive and the true transverse term there is real with modulus \(<1\). This proves (4), simultaneously for all \(m,n\). Retaining that transverse factor prevents a spurious nonvanishing error at bounded \(m\).

## 3. Integer phase extrapolation at odd levels

For \(b\ge2\) set
\[
 P_{b,r}(X)=(X-b)\prod_{s=1}^r(b^sX-1)=\sum_{j=0}^{r+1}p_{b,j}X^j,
 \qquad d_b=-P_{b,r}(1)=(b-1)\prod_{s=1}^r(b^s-1).
\]
Use levels \(D_j=b^j(N+1)-1\). Every one is odd. The moment identities are
\[
 \sum_j p_{b,j}D_j=d_b,\quad
 \sum_j p_{b,j}=-d_b,\quad
 \sum_j p_{b,j}b^{-jt}=0\quad(1\le t\le r).
\]
The first uses \(P_{b,r}(b)=0\); the third uses \(P_{b,r}(b^{-t})=0\). For \(1\le k\le r\), expand \(D_j^{-k}\) through degree \(r\) in \(1/(N+1)\); the coefficient of degree \(t\ge k\) is \(\binom{t-1}{k-1}b^{-jt}\). The finite sum is \(O_r(N^{-(r+1)})\) for each selected radix. If \(d_2=1\) retain only radix 2. Otherwise choose radix \(b=d_2\); every prime dividing \(d_2\) divides neither \(b-1\) nor \(b^s-1\). Thus \(\gcd(d_2,d_b)=1\). Combine these two lists with any Bezout coefficients for 1, adding weights of repeated levels. The resulting integer weights satisfy
\[
 \sum_D w_DD=1,\quad \sum_D w_D=-1,\quad
 \left|\sum_D w_DD^{-k}\right|\le C_r N^{-(r+1)}
 \quad(1\le k\le r).                                                 \tag{7}
\]
They can be large; no estimate uniform as \(r\to\infty\) is claimed. At \(r=1\) the polynomial is \(2X^2-5X+2\), and
\[
 2/N-5/(2N+1)+2/(4N+3)=(7N+6)/(N(2N+1)(4N+3)).
\]

All \(b_{D,n}\ne0\) by (6). With \(\eta_{D,n}=b_{D,n}/|b_{D,n}|\), compute
\[
 \widehat u_n=\prod_D\eta_{D,n}^{w_D},\qquad
 \widehat v_n=\sum_D w_D\log|b_{D,n}|,\qquad
 \widehat\ell_n=2\operatorname{arsinh}\!\big(e^{\widehat v_n}/2\big).
\]
Integer powers here do not choose a phase branch. Substitute (4) and (7). The phase error in the exponent and \(\widehat v_n-\log(\Lambda_n^{1/2}-\Lambda_n^{-1/2})\) are each \(O_r((1+m)N^{-(r+1)})\). The displayed real inverse has derivative at most 2 on all of \(\mathbb R\). Also \(|e^{iu}-1|\le |u|\) for real \(u\). This proves (1).

## 4. Limits of the inference

Among two odd affine levels \(a_iN+b_i\), integer fixed exponents independent of \(N\) cannot both retain fundamental frequency \(1\) and kill a general order-\(m/D\) phase to \(O(m/N^2)\). With different slopes the equations \(\sum w_i a_i=\sum w_i/a_i=0\) force both exponents zero. With equal slopes \(\sum w_i=0\) and the two odd dimensions differ by an even integer. This is a fixed-monomial worst-case obstruction, not an impossibility for arbitrary estimators exploiting further physical information. Pure tower multiples of \(N\) have a common harmonic divisor \(N\) in the leading action: the linear carriers alone do not distinguish \(A\) from \(A+1/N\).

The Fourier readout uses exponentially many characters and potentially exponential absolute precision. If each complex trace has absolute error at most \(\epsilon\), the error in each (2) is at most \(\epsilon\). If \(\epsilon\le \frac12\min_D |b_{D,n}|\), phase normalization and real logarithms add at most \(C_r\epsilon/\min_D|b_{D,n}|\) to (1). From the exact \(\gamma\) bounds, \((1-.22^m)\lambda^{-m/2}(1-.0002)^m\le |b_{D,n}|\le(1+.22^m)\lambda^{-m/2}(1+.0002)^m\). No fixed-origin DFT of intensities in place of complex traces is justified. The [level-one amplifier](physical_native_exact_geometric_level_one_amplifier.md) instead *inputs* classical actions as marks; the present theorem estimates them from labelled spectra. Neither result determines the unmarked zero-fibre Heisenberg signed remainder, the canonical plateau, or Sine₂.
