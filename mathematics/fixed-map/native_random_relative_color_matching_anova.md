# Fixed random relative color matching: exact coherent alternating decomposition and two-clock leading covariance

**Claim:** BGS-TRACE-1127.

Let \(U\) be the actual \(U_N\) or any unitary, with orthogonal equally sized color projections \(P_\chi\), \(1\le\chi\le k\), summing to identity. Write \(\mathcal V=\operatorname{Ad}(U)\). For permutation \(\sigma\), let \(\Pi_\sigma X=\sum_\chi P_\chi X P_{\sigma(\chi)}\). For one fixed uniformly random permutation \(\sigma\), kept throughout the trajectory, put \(F_m(\varepsilon)=\mathbb E_\sigma\operatorname{Tr}_{HS}[(I-\varepsilon\Pi_\sigma)\mathcal V]^m\), \(0\le\varepsilon\le1\). This is an analytical averaging device; it is not the physical map. The original trace is \(|\operatorname{Tr}U^m|^2\). The complete difference has the fixed-rank Schur timed bound independently of \(\sigma\), hence so does its average, in the canonical normalization.

## Exact decomposition

For a color word \(\mathbf x=(x_1,\ldots,x_m)\), let \(a_{\mathbf x}=\operatorname{Tr}(P_{x_m}U\cdots P_{x_1}U)\). The doubled trace equals the sum over \(\mathbf x,\mathbf y\) of \(a_{\mathbf x}\overline{a_{\mathbf y}}\prod_j[1-\varepsilon\mathbf1_{\sigma(x_j)=y_j}]\), since the individual color mask acts diagonally on the basis refined by these projections. The sum over physical internal labels is coherent in each amplitude \(a_{\mathbf x}\), regardless of the color rank.

Let \(J\) be the \(k\times k\) all-ones matrix and \(E_0\) the rank-one projector onto constants in \(\mathbb C^k\), \(E_1=I-E_0\). Let \(P_{\mathrm{inv}}\) be the orthogonal average projector for the simultaneous action of the same color permutation on all \(m\) tensor coordinates. The averaged kernel above is exactly
\[
 (J-\varepsilon I)^{\otimes m} P_{\mathrm{inv}}.
\]
Indeed compose the tensor of the matrix with entries \(1-\varepsilon\mathbf1_{x=y}\) with a simultaneous permuter, and average. \(P_{\mathrm{inv}}\) commutes with each \(E_0,E_1\) slot projection. For \(S\subset [m]\) put \(E_S\) equal to \(E_1\) on S and \(E_0\) off S. The exact expansion is
\[
 F_m(\varepsilon)=\sum_{S\subset[m]}(k-\varepsilon)^{m-|S|}(-\varepsilon)^{|S|}
          \|P_{\mathrm{inv}}E_S a\|^2 .
\tag{1}
\]
The term \(S=\varnothing\) is \((1-\varepsilon/k)^m|\operatorname{Tr}U^m|^2\). All size-one terms vanish: a single centered coordinate has no invariant vector. Coefficients in each level have a prescribed alternating sign, not an absolute bound on individual trajectory amplitudes.

More explicitly, integrate out unselected coordinates coherently. For cyclically selected dates with positive gaps \(r_1,\ldots,r_t\) summing to m, the reduced amplitude on the t coordinates is
\[
 A_{\mathbf r}(\mathbf x)=\operatorname{Tr}(P_{x_t}U^{r_t}\cdots P_{x_1}U^{r_1}).
\]
The projection onto constant coordinates outside S inserts exactly the factor \(k^{-(m-t)}\) in its squared norm. Hence the corresponding summand in (1) is
\[
 (1-\varepsilon/k)^{m-t}(-\varepsilon)^t
 \big\|P_{\mathrm{inv},t}E_1^{\otimes t}A_{\mathbf r}\big\|^2 .
\tag{2}
\]
Without \(E_1^{\otimes t}\), the exact norm is
\[
 \big\|P_{\mathrm{inv},t} A_{\mathbf r}\big\|^2
  =\sum_{\pi\vdash[t]} \frac{|S_\pi(\mathbf r)|^2}{(k)_{|\pi|}},
 \quad
 S_\pi(\mathbf r)=\sum_{\operatorname{eq}(\mathbf x)=\pi} A_{\mathbf r}(\mathbf x),
\]
omitting partitions with more than k blocks. This is simply the invariant vector constant on each orbit of assignments. It does not impose a probability law on complex path amplitude products.

## Exact two-mark sector

For \(t=2\), the invariant centered subspace is the line spanned by the array \(\delta_{xy}-1/k\) with squared norm \(k-1\). For two gaps \(r,s\), let
\[
 C(r,s)=\sum_\chi\operatorname{Tr}(P_\chi U^r P_\chi U^s)-k^{-1}\operatorname{Tr}U^{r+s}.
\]
Thus the full two-mark contribution at clock m is
\[
 (1-\varepsilon/k)^{m-2}\frac{\varepsilon^2 m}{2(k-1)}
       \sum_{r=1}^{m-1}|C(r,m-r)|^2 .
\tag{3}
\]
The factor \(m/2\) counts the two cyclic orderings of each unordered marked pair; by cyclicity \(C(r,s)=C(s,r)\). This term is nonnegative for \(\varepsilon\) real. In particular signs of the unmarked damping and two-mark terms oppose in the hard difference; controlling the latter requires actual two-clock information and cannot be inferred by a crude one-hit rank bound.

For native isotropic colors from a finite torsion Weyl group \(\mathcal K\) of order k, \(\sum P_\chi X P_\chi=k^{-1}\sum_{a\in\mathcal K}W_a^*XW_a\), so
\[
 C(r,s)=k^{-1}\sum_{a\in\mathcal K\setminus\{0\}}\operatorname{Tr}(W_a^*U^r W_a U^s).
\tag{4}
\]
This is an exact actual unmodified two-clock coherent covariance. In an eigenbasis of U,
\[
 C(r,s)=\sum_{j,l} e^{i(r\theta_j+s\theta_l)} W_{jl},\qquad
 W_{jl}=\sum_\chi|\langle\psi_j,P_\chi\psi_l\rangle|^2-k^{-1}\delta_{jl}.
\tag{5}
\]
The weights are nonnegative (diagonal by Cauchy), symmetric, with each row sum \(1-1/k\). Consequently \(|C(r,s)|^2\) is both entrywise nonnegative and positive definite on \(\mathbb Z^2\). It is not a product of one-clock moments. Actual short mixed-Weyl estimates apply to (4) only on the logarithmic square, so the positive Fejér rectangle majorant there gives only an \(O(N^4/H^2)\) bound for the unnormalized square sum over an \(N\times N\) box \(H\asymp\log N\). In (3) and canonical \(N^{-2}\) normalization for \(k\asymp N\), this is not small; a bound of order \(N^2\) for that square sum is the natural scale for the two-mark term. The all-state maximal-color concentration bounds also imply \(W_{jl}=o(1)\) uniformly by \(\sum_\chi p_{j\chi}p_{l\chi}\le\max_\chi p_{j\chi}\), not the needed \(O(1/N)\) intensity.

The averaged kernel is generally indefinite: invariant centered tensors of order three exist for \(k\ge3\), and (1) has a genuinely negative third level. For example project the tensor \(\sum_x e_x^{\otimes3}\) onto all centered coordinates; it is invariant and nonzero since its contraction against a centered vector with entries \(2,-1,-1,0,\ldots\) is nonzero. Thus classical Bonferroni inequalities on complex full amplitudes cannot justify dropping the higher terms. Equation (1) identifies an exact aggregate, with no known native cancellation of its higher levels. Independent freshly chosen permutations at each time would give just the t=0 term by \(\mathbb E\Pi_\sigma=I/k\); that is a different product, not a way to control the fixed hard relative sector or the true map.


## Uniform complex attenuation disk, exact derivative, and why Bernstein loses the scale

For any fixed relative permutation and \(|z|<1\), use \(G_\sigma(z)=\Pi_\sigma(I-z\mathcal V)^{-1}\Pi_\sigma\). For every complex \(\varepsilon\) with \(|1-\varepsilon|\le1\), the attenuated operator \((I-\varepsilon\Pi_\sigma)\mathcal V\) is a contraction. For \(\varepsilon\ne0\) in this disk, \(\Re(1/\varepsilon)\ge1/2\), so \(G_\sigma(z)+(1/\varepsilon-1)I\) is strictly accretive by \(\Re G_\sigma>I/2\). The exact analytic logarithm of the determinant ratio, vanishing at \(z=0\), is
\[
 L_\varepsilon(z)=\operatorname{Tr}_{\Pi_\sigma}\log[G_\sigma(z)+(1/\varepsilon-1)I]
                  -r\log(1/\varepsilon),\quad r=\operatorname{rank}\Pi_\sigma .
\]
Each logarithm is taken on the right half-plane. The imaginary part is bounded by \(\pi r\), because the first sum of eigenarguments lies within \(\pm\pi r/2\) and so does the normalizing term. The same coefficient extraction against the timed kernel of \(L^1\) norm \(O(N)\) now gives a uniform \(O(r/N)\) bound on the true canonical difference polynomial, throughout the whole disk \(|1-\varepsilon|\le1\). This is also uniform for the permutation average. The point \(\varepsilon=0\) lies on the boundary of this disk; Cauchy or Bernstein yields only \(O(N)\) for its derivative at zero, even though the value is zero there. Indeed for any degree-\(d\) bounded polynomial on this disk, the elementary outward bound \(M(1+1/d)^d\) follows by the exterior reciprocal polynomial maximum principle, giving derivative bound \(e d M\) on a radius-\(1/d\) circle about zero.

The exact derivative of the averaged canonical difference at zero is
\[
 \left.\frac{d}{d\varepsilon}N^{-2}\sum_m\omega(m/N)
      (|\operatorname{Tr}U^m|^2-F_m(\varepsilon))\right|_{\varepsilon=0}
 =\sum_m\omega(m/N)\frac{m}{k}|q_m|^2 .
\tag{6}
\]
This follows either from (1), since \(t=1\) is absent, or directly from averaging the linear insertion with \(\mathbb E_\sigma\Pi_\sigma=I/k\). Thus a uniformly bounded derivative would prove a nontrivial actual \(O(1)\) bound on the canonical unmarked statistic. The complex disk estimate alone does not.

## A sharp logarithmic obstruction to bounding the nonlinear levels from the short color inputs

This structured comparison is not the literal native map; it is a decisive counterexample to the proposed abstract inference from perfect short color compression, exact permutation symmetry levels, and holomorphy on the attenuation disk. It shares the actual maximal rank-one color coordinates along even n. It does not assert preservation of the detailed analytic native kick or full mixed-Weyl displacement hypotheses.

Let \(d\to\infty\), \(\ell_d=(41^{2d}+1)/2\) odd, and choose positive odd \(s_d\) nearest to \(\ell_d/(2d)\). Put \(n_d=2d s_d\), \(N_d=41^{n_d}\). Then \(n_d=\ell_d+O(d)\), so \(\ell_d\asymp\log N_d\), and \(\ell_d\mid N_d+1\) since \(s_d\) is odd. The constant \(\ell_d/\log N_d\) can instead approach any prescribed positive constant by scaling \(s_d\). Use the finite-field norm-one subgroup construction of the Schur hard bound note, §5, now taking a generator of order \(\ell_d\) in the norm-one torus over \(\mathbb F_{N_d}\). All nonidentity short powers \(0<|j|<\ell_d\) are exactly entry-flat \(N_d^{-1/2}\) in the actual comb color coordinates, and their exact equal-color compression is just the projection onto identity. All nonzero field Weyl orbits have length \(\ell_d\) and each touches the modulation line at most once. The full trace is consequently
\[
 |q_m^*|^2=
 \begin{cases}1,&\ell_d\mid m,\\ N_d^{-2},&\ell_d\nmid m.\end{cases}
\]
Its complete unmarked canonical statistic diverges:
\[
 V_N^* \sim \frac{N}{\ell_d}\int\omega(s)\,ds
       =\frac83\,\frac N{\ell_d}.
\]
The complete hard equal-color signed correction is instead finite. Exactly \(N-1\) nontrivial Weyl cycles are hit by the matching projector; killing a vertex makes their compressed return traces vanish. Thus
\[
 d_m^*=1+(N-1)\ell_d\ \mathbf1_{\ell_d\mid m},\qquad
 N^{-2}\sum_m\omega(m/N)d_m^*\longrightarrow\tfrac83 .
\]
For arbitrary fixed relative \(\sigma\), and also after averaging \(\sigma\), the uniform complex disk \(O(1)\) bound from the preceding section still applies to this comparison. But for any fixed \(0<\varepsilon\le1\) the zeroth-level damping in the averaged canonical correction is
\[
 \sum_m \omega(m/N)[1-(1-\varepsilon/N)^m]|q_m^*|^2
 \sim \frac N{\ell_d}\int\omega(s)(1-e^{-\varepsilon s})\,ds .
\]
This diverges, while the actual averaged fixed-permutation correction stays bounded. Therefore the exact higher symmetry levels necessarily cancel a divergent \(t=0\) damping contribution in this perfectly short-flat comparison, with no numerical or rounding argument. Likewise (6) is of order \(N/\ell_d\), despite the uniform complex attenuation disk bound. This sharply blocks recovering a bounded unmarked statistic via control of the higher levels from only identical short color compression, flatness, and complex \(\varepsilon\) boundedness. The missing native input concerns coherent long-time pair and higher color covariance, not short input precision.


There is an even sharper obstruction to treating the first nonzero nonlinear term individually. At each \(m\) divisible by \(\ell=\ell_d\), exact Weyl covariance and the irreducibility of the field Weyls imply \(U_*^m=\zeta_m I\). Consequently
\[
 C(r,m-r)=\zeta_m\left(\sum_\chi |(U_*^r)_{\chi\chi}|^2-1\right)
          =\zeta_m(N-1)\mathbf1_{\ell\mid r}.
\]
The nonmultiple case uses exact flatness, and a multiple is scalar. Formula (3), summed over the m multiples alone, gives the following lower bound on the positive two-mark term for each fixed \(0<\varepsilon\le1\):
\[
 (1+o(1))\frac{\varepsilon^2}{2}\left(\frac N\ell\right)^2
 \int \omega(s)s^2e^{-\varepsilon s}\,ds .
\]
Thus it is itself quadratically divergent on the same comparison, despite the bounded total hard correction. This is an exact cancellation requirement among higher signed levels, not just between the leading damping term and a modest correction.

## Full native-grid short mixed Weyl tests can also be retained by a monomial gauge (comparison only)

One may strengthen the short comparison without assigning the *field* Weyl labels to the native torus labels. Keep the actual maximal rank-one color basis as above. Independently sample a uniform permutation \(S\) of those basis vectors and a diagonal unitary \(D=\operatorname{diag}(e^{i\phi_x})\) with iid uniform phases. Define the comparison \(U'=SD U_* D^*S^*\). Its spectrum, exact short entry flatness, equal-color compressions, and all previous size conclusions are unchanged. Retain the native physical Weyl matrices \(W_a\), \(a\in(\mathbb Z/N)^2\); they are monomial in this basis, by their exact permutation of torsion characters. If their color displacement is zero they are diagonal; otherwise their color permutation is a nonzero translation of the character group and has no fixed points. Those two properties are preserved by any permutation \(S\). Nonidentity native Weyls always have trace zero and are orthogonal.

Consider the physical short test
\[
 Z=\operatorname{tr}_N(W_a^*(U')^r W_b (U')^{-s}),
 \qquad 0<|r|+|s|<\ell .
\]
The identity/identity case \(a=b=0\) and \(r=s\) is excluded, as it is identically 1 for every map; if both labels vanish and \(r\ne s\), the absolute result is \(1/N\) by the field spectrum. If one of \(r,s\) is zero, use native Weyl group multiplication and exact flatness of the remaining power: trace of a flat unitary times a monomial Weyl has normalized absolute value at most \(N^{-1/2}\). If just one Weyl label is zero, cyclicity reduces the test to a single monomial Weyl against the power \(r-s\); for \(r=s\) its trace is zero, and otherwise exact flatness applies because \(0<|r-s|<\ell\).

It remains to consider both nonidentity Weyls and both nonzero clocks. Condition on \(S\). In the trace expansion with \(A=S^*W_a^*S\), \(B=S^*W_bS\), a term has entries \(A_{ij}(U_*^r)_{jk}B_{kl}(U_*^{-s})_{li}\) and diagonal-phase factor \(e^{i(-\phi_i+\phi_j-\phi_k+\phi_l)}\). Its expectation is zero unless the two multisets \(\{i,k\}\) and \(\{j,l\}\) agree. If one monomial is diagonal and one is deranged, no term survives. If both are deranged, the only possibility is \(j=k,l=i\), at most N terms, each of absolute value \(1/N\) before the factor \(1/N\) for normalized trace. So the conditional expectation is \(O(1/N)\). If both are diagonal, use the random permutation average: their two centered diagonal arrays give expected product \(\alpha=(1/N)\operatorname{Tr}(W_a^*W_b)\) at the same coordinate, and \(-\alpha/(N-1)\) at distinct coordinates. At each pair the product of the two flat power entries has modulus \(1/N\), so the total normalized expectation is at most \(2/N\).

For concentration, replacing a single diagonal phase or transposing two assigned color labels changes \(SD\) by rank at most two and hence each conjugated power by an operator of rank at most four and norm at most two. The change of the normalized trace of the product is therefore \(O(1/N)\) uniformly, by telescoping the two unitary power factors. Reveal the independent phases and then the coordinates of the uniform permutation; for the latter, two choices of the next unused label are coupled by a transposition of those labels among all completions. The bounded-difference martingale has \(2N\) increments \(O(1/N)\), so real and imaginary parts have tail \(C\exp(-cNt^2)\) for deviation \(t\). Union over \(N^4\) native Weyl pairs and \(O(\ell^2)\) signed clock pairs with \(t=N^{-1/4}\). For all sufficiently large N in the chosen subsequence there are deterministic realizations obeying \(O(N^{-1/4})\) on this *entire actual-grid* two-clock list, even for near-cell labels, with the exact identity/identity equal-clock exception and the stated short corridor. This is stronger than needed for logarithmic two-clock scalar decay, and uses no long comparison equating the true arithmetic kick to a field operator.

The conjugated comparison still factors as \(K'M_N\) with the actual metaplectic \(M_N\) and a block-flat unitary \(K'=U'M_N^*\). It is not asserted that this kick is given by the literal fixed \(A_N\), that any parametric two-distinct-kick family is preserved, or that its genuine Heisenberg trajectories match the native ones. The comparison shows that full short physical-grid two-clock trace information, even together with exact short comb flatness and the permutation/complex-attenuation structure, does not control the long fixed-permutation nonlinear correction.
