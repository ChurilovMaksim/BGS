# Two passive interior spectra suffice: exact finite inversion, and a cold triple-return theorem with multiplicities

Use TWO independent genuine complex Haar rank-one openings of the **same prescribed unheated unitary**, at the same common angular origin. Observe their compression eigenvalues, not either port's eigenvectors, weights or transfer phase. We give two different theorems with different proofs:

1. In finite dimension $N\ge2$, the two full complex compression spectra determine the exact original characteristic polynomial almost surely, with no spacing or precision hypothesis in the exact-data statement. One exact compression need not suffice even up to a common rotation.
2. In an arbitrary genuine common-origin cold subsequential limit, observing just the joint law of TWO **strictly interior resonance point measures** determines the complete original unmarked point-process law and, off vacuum, its shared escaped Hilbert tag jointly. This is not a continuous-limit inference from finite polynomial coefficients; the finite formula involves information at depths or distances not retained on a single local chart. No small-gap/no-loss assumption is used. On simple configurations the support is reconstructed pathwise from the two rows. At a multiple site the integer weight is in general identified *in distribution* by deconvolution, not from two individual Gamma samples at that one site.

## 1. Finite exact inversion by paraorthogonal completion

Write $\lambda_j$ for the original eigenvalues with multiplicity, $P(z)=\prod_j(z-\lambda_j)$, $p=P(0)=(-1)^N\det U$. For $Q$ of degree at most $N-1$ let $Q^*(z)=z^{N-1}\overline{Q(1/\bar z)}$, using the SAME reversal degree even for differences with vanishing leading coefficient. In a true port $a$ the monic compression polynomial is $Q_a(z)=\sum_j w_{a,j}Q^{(j)}(z)$, $Q^{(j)}=P/(z-\lambda_j)$, by the complementary minor/cofactor identity. For every $j$,
\[
 p (Q^{(j)})^*=-\lambda_j Q^{(j)},\qquad
                   P=z Q_a+p Q_a^*.                                    \tag{1}
\]
Indeed $1-\bar\lambda_m z=-\bar\lambda_m(z-\lambda_m)$ and the weights are real of sum one. For $D=Q_1-Q_2\ne0$, one has $zD+pD^*=0$, determining $p$ uniquely by any nonzero reversed coefficient. The following simpler observable version requires only one full spectrum and the trace and determinant of the other:
\[
 \det U =
 \frac{\det C_1-\det C_2}{\overline{\operatorname{Tr}C_2-\operatorname{Tr}C_1}}.
                                                                         \tag{2}
\]
Indeed $s_a=\langle v_a,Uv_a\rangle=\sum w_{a,j}\lambda_j$, $\operatorname{Tr}C_a=\operatorname{Tr}U-s_a$, $\det C_a=\det U\,\overline{s_a}$. If $U$ is not scalar a real projection of its spectral values is nonconstant; the corresponding nonconstant linear image of the Haar weight simplex has a nonatomic distribution. Thus $s_1-s_2\ne0$ almost surely. If $U=\lambda I$ all observed eigenvalues equal $\lambda$ and recovery is immediate, for $N\ge2$. The expressions are equivariant under rotation of the shared coordinate.

One port is genuinely insufficient for an almost surely correct exact single-observation procedure uniformly over deterministic sources. For Haar $U(2)$ and a fixed (equivalently independent Haar) port, left multiplication by $I+(e^{i\phi}-1)vv^*$ leaves its entire compression fixed and preserves the Haar law, while rotating the missing determinant. In fact for the scalar compression $\mu\ne0$ a.s., (1) gives $P=z^2-(\mu+p\bar\mu)z+p$. The magnitude of the trace varies with the free determinant phase on a set of full conditional support, so even the relative gap is not identifiable from that single sample. A uniformly correct deterministic-source decoder would also work after averaging the source over Haar, a contradiction. This is not a claim that the **probability law** of a single opening at every common-origin ensemble is noninjective.

The finite determinant phase is not automatically well-conditioned if $U$ nearly scalar or two observed returns coincide closely. There is a native finite scale for successful pairs: put $\sigma^2=1-|\operatorname{tr}_N U|^2$. Choose a real projection of the centered spectral labels with variance at least $\sigma^2/2$ under the uniform label law, with projected values $a_j$ of mean zero. For $Z=\sum_j w_j a_j$, simplex integration gives $\mathbb E Z^2=\sum a_j^2/[N(N+1)]$ and
\[
 \mathbb E Z^4=\frac{3(\sum a_j^2)^2+6\sum a_j^4}
                         {N(N+1)(N+2)(N+3)}\le9(\mathbb E Z^2)^2 .
\]
These formulas follow by expanding powers and using $\mathbb E\prod w_j^{k_j}=(N-1)!\prod k_j!/(N-1+\sum k_j)!$. For two independent rows, $\mathbb E(Z_1-Z_2)^4\le24(\mathbb E Z^2)^2$ and $\mathbb E(Z_1-Z_2)^2=2\mathbb E Z^2$. Paley--Zygmund at half the second moment yields probability at least $1/24$ of $|s_1-s_2|\ge\sigma/\sqrt{2(N+1)}$. With $O(\log(1/\eta))$ independent pairs this scale is attained with probability $1-\eta$. For the literal native map the maintained fixed first-trace bound gives $\sigma^2=1-O(N^{-2})$. This is a conditioning guarantee for the determinant phase, not a simultaneous perturbation bound on all polynomial roots and not a replacement of robust shallow-only/noisy estimators.

## 2. Why the unknown two cold phases are observable from interior zeros alone

Use the true canonical marked-field compactification in the cold passive-replica theorem and Neumann d67a6082/63e45eb4. Write $X=\sum_{t\in S}m_t\delta_t$ and let $c$ be the common escaped scalar in the regularization there. Conditional on $X,c$, independent Haar rows have independent fields
\[
 H_i(z)=H^0(z)+2i\sum_{x\in S}(G_{i,x}-m_x)/(z-x),
       \qquad G_{i,x}\sim\Gamma(m_x,1),\qquad W_i=(H_i-1)/(H_i+1).       \tag{3}
\]
The strictly interior observed zeros are those of $W_i$. The two-row conditional independence holds with a single shared origin and tag, by the finite-list normalized exponential representation and the fixed-row union bound on the centered Hilbert tails, as in the passive-replica source §1. The locally meromorphic inner field $W_i$ has zero exponential carrier by d67a6082; in particular this uses genuine continuous labels, not just analyticity of an arbitrary inner map. Therefore its interior zero measure determines a normalized Blaschke boundary function $B_i$ up to one constant unit multiplier, since there is no other singular factor. One may normalize at the standard height $i$ (almost surely not a zero); convergence of normalized products is measurable and their real boundary values are continuous by meromorphic extension across the finite real line. The precise choice of multiplier never affects equalities of values at different real times.

Consider the continuous curve
\[
               t\ \longmapsto\ (B_1(t),B_2(t))\in\mathbb T^2 .
\]
Every true site maps to the *same* pair of values since $W_i(t)=1$ precisely when $t\in S$, by the positive nonzero pole residues in (3). Off $S$ each field is finite in the Herglotz coordinate, and its Cayley value cannot be 1. The decisive assertion is that, conditionally almost surely, **no three distinct real times off $S$ have the same pair value**.

To prove this fix $X,c$ with at least two distinct sites $a,b$. Condition also on all marks except the four independent, absolutely continuous variables $G_{i,a},G_{i,b}$, $i=1,2$. At three different off-site times $t_1,t_2,t_3$, equal values of each $W_i$ are equivalent to equal $H_i$ since the Cayley map is injective. Subtract the actual boundary values, so the common additive constants and regularizers cancel. One obtains for each row and each $h=2,3$ the linear equations
\[
       \sum_{x\in S}\frac{G_{i,x}}{(t_1-x)(t_h-x)}=0.                   \tag{4}
\]
These sums and their time derivatives converge locally uniformly off the support: $\sum_x G_{i,x}/(1+x^2)<\infty$ almost surely, conditionally by the finite mean-intensity summability of $\sum m_x/(1+x^2)$. The $2$-by-$2$ coefficient block for $a,b$ is invertible: in the column for $x$ the row-2/row-3 ratio is $(t_3-x)/(t_2-x)$, different at $a,b$ since $t_2\ne t_3$. Thus the four unconditioned marks must be equal to a specified vector depending locally $C^1$ on **just three real parameters** $t_1,t_2,t_3$. Its image has four-dimensional Lebesgue measure zero: exhaust the open admissible time triples by countably many compact small cubes with bounded derivatives, then cover each image by $O(\delta^{-3})$ balls of radius $O(\delta)$. The four-mark density charges no such image. This deals with the uncountable triple choice and uses neither pointwise-null-event union nor imaginary degrees of freedom mistaken for independent real ones. A triple containing one site and a nontarget time is impossible already by the exact $W_i=1$ test.

A stationary locally finite point process cannot have a finite **nonempty** support with positive probability: conditioning on this translation-invariant event would give a translation-invariant probability law for the leftmost point of that finite set. Thus off vacuum there are infinitely many distinct sites. It follows pathwise that $S$ equals the complete set of times belonging to some triple return of this two-row curve. Measurability needs no enumeration of uncountably many equalities: on three bounded closed intervals with pairwise positive distance, take the minimum of the continuous sum of squared pair discrepancies; it is zero exactly when a triple exists. Rational compact windows and their enlargements/separations test the closed hit set, and recover the locally finite support. Any measurably selected site $t$ in it gives $W_i=B_i/B_i(t)$, hence both full true $H_i$ and their residues without ever measuring either Schur phase. On vacuum both zero lists are empty; conversely nonempty support produces nonconstant $W_i$ (the zero exponential factor prevents nonconstant zero-free alternatives). To implement the reconstruction, first declare a pair of empty zero lists vacuum, not the spurious triple returns of two constant normalized Blaschke functions.

## 3. Multiplicity-law deconvolution, the escaped tag, and the actual unheated criterion

Given recovered $(S,H_1)$, the second recovered row still equals its **true** independently marked field, not a re-sample biased by an external calibration. Its recovered residues give $G_{2,t}$ for every site. For any finite measurably $S$-enumerated distinct sites and $0<z_j<1$,
\[
 \mathbb E\!\left[\exp\!\left(-\sum_j(z_j^{-1}-1)G_{2,t_j}\right)
                 \,\middle|\,S,H_1\right]
    =\mathbb E\!\left[\prod_j z_j^{m_{t_j}}\,\middle|\,S,H_1\right].    \tag{5}
\]
Use conditional independence given $X,c$ and the Gamma Laplace transform, then condition down. The multivariate generating function on an open cube determines all its integer-mass coefficients; rational arguments and uniqueness suffice. Measurable enumeration by increasing distance to zero and a sign tie rule, or by rational windows, then determines the **joint law** of $X,H_1$ on the entire nonvacuum event. In particular no pair moment, no no-loss prior, and no simplicity of the limiting array are necessary. Having only one Gamma draw per row at an individual site does not rationally determine its integer shape pathwise; the distributional conclusion is deliberate.

In the regularization
\[
 H^0(z)=ic+2i\sum_x m_x\big[(z-x)^{-1}+x/(1+x^2)\big]
\]
one has
\[
 c=\Im H_1(i)+2\sum_x(G_{1,x}-m_x)x/(1+x^2).                           \tag{6}
\]
Given $X,c$ the centered independent residue sum converges almost surely in increasing $|x|$ by its summable conditional variances. It is consequently a measurable function of the identified joint $X,H_1$, up to null sets; its law jointly with $X$ is determined. On vacuum an arbitrary purely imaginary constant gives exactly the same empty observations, so it cannot be claimed recovered. Formula (5), not a claim that two regularized residue sums have the same hidden value, is essential.

**Unheated implication.** If the common-origin JOINT two-port interior resonance law of the actual $U_N$ tends to the corresponding genuine CUE/Sine two-port law, then the original unheated rooted weak law tends to unit Sine. For any tagged base sublimit, the two actual rows have (3), and their interiors converge on compact subsets by Hurwitz. Apply the reconstruction above to identify the unmarked sublimit. The same implication holds for any other reference true cold law. This test is strictly about two jointly rooted interior point processes from independent probes of the same matrix; comparing two independently rooted one-port marginals, two histograms of radial depths, or an arbitrarily chosen pair of mathematical fields does not qualify. The actual equality of the native two-port limiting law, and the extra tail integrability needed for its unbounded signed canonical observable, are NOT established. Prior TRACE-2036 already recognizes the specific Sine reference from the one-port open law $\mathcal D_1$ (including deterministic ports). The two-row novelty is identification of **arbitrary** cold input laws and their nonvacuum augmentations, not a new one-port Sine recognition claim or a necessity of two rows for that special target. The all-replica boundary detector remains useful because it reads multiplicities via probabilities on vertical layers rather than exact triple equality. The finite exact polynomial argument and the continuous real-time triple-return mechanism should not be conflated.
