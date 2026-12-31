# Singular Gibbs coordinates obstruct a bounded common quantum flux: actual power growth of the supercritical same-sign generators

**New principle and actual statement.** The genuine literal fixed map has structural conjugacy $h$ carrying physical area to a non-Haar ergodic Gibbs measure $\mu$ of the bare linear cat. Its strict entropy deficit implies local one-dimensional marginal singularity along **both** stable and unstable eigenaxes. A vector-valued finite measure absolutely continuous with respect to such a measure cannot be nonzero and distributionally divergence-free. In the actual deformed Weyl algebra, trace invariance of a conjugation gives an approximate divergence equation, but the growing Bott indices give a nonzero constant flux. This forces growth of the normalized-HS quantum commutator generators. The growth holds for the **common same-sign symmetrized** generators relevant to the mixed two-tape observations, not just for a single physical sign. We prove a strictly positive power lower bound, with exponent allowed to depend on the very small literal entropy deficit. This does not yet show that the noncentral generators generate independent sign-class Lie actions or a four-physical-endpoint spectral gap; no native BGS/J2 closure is claimed.

## 1. Native inputs, notation and theorem

Use the scalar-free deck coordinates and exact family $H_a(x)$ from SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a, at base $x=0$ below. In these coordinates the principal fixed-label character is $e(a\cdot F(y))$, where $F=F_0\circ h'$ is the actual structural conjugacy to the appropriate integral cat, $F_0$ the fixed linear character-coordinate change; let $\mu=F_*m_{\rm area}$. Stable/unstable and entropy statements transfer under this fixed invertible linear change. The true conjugacy and its Hölder/Gibbs coding are the established native ones, not a smooth conjugacy assumption. Write $H=\log\lambda$, $\chi=h_\mu(L^{\mathsf T})<H$. The strict inequality follows from the actual distinct periodic unstable multipliers and pressure strict convexity, proved in `native_holonomy_subcritical_multiplicativity_and_critical_curvature.md` and the explicit literal entropy deficit records. No numerical evaluation of the tiny positive difference is needed. The native mixing Gibbs coding (TRACE1296, TRACE1878) supplies the relative block estimate and the exact Hölder Gibbs potential, recalled below.

Use the fast multiplication SHA81400a45 and its growing bound (2) of SHAfa1f6cbed. Put $\varepsilon_N=(1+\log N)^2N^{-b_*}$, $b_*>.99$. Fix a literal $1/2<\alpha<2b_*-1$, e.g. $.8$. Choose growing integer labels $l=l_N$ with $|l|\asymp N^\alpha$, for instance an elementary winding boosted by $j=\lfloor\alpha\log_\lambda N\rfloor$ (up to a fixed offset). For the two fixed unit axes $f_i=e_i$ write
\[
 C_{l,i}=H_l H_{e_i}H_l^*H_{e_i}^*,\quad K_{l,i}=-i\log C_{l,i},\quad Z_i={N\over |l|}K_{l,i} .
\]
All principal logs are on the true radius-$1/2$ ball by the growing Bott source SHA70830682. Define $Z_i^-$ identically using $-l,-e_i$ with the same scale $N/|l|$ (in particular the same signed determinant), and set $Y_i=(Z_i+Z_i^-)/2$. The exact index theorem gives mean vector
\[
             (\operatorname{tr}_NY_1,\operatorname{tr}_NY_2)
                    ={2\pi\over |l|}(s(l,e_1),s(l,e_2)),            \tag{1}
\]
where $s(l,e_i)=-\det(l,e_i)$ in this ordinary-deck convention. Its Euclidean norm is a fixed positive number ($2\pi$ if $|l|$ is Euclidean). The operator bounds of the growing multiplication give $\|Z_i\|+\|Z_i^-\|\le C N^{1-b_*}(1+\log N)^2$. We prove
\[
 \boxed{\quad \left(\|Y_1-\operatorname{tr}_NY_1 I\|_{2,N}^2+
                     \|Y_2-\operatorname{tr}_NY_2 I\|_{2,N}^2\right)^{1/2}
                   \ge c N^\beta,\qquad \beta>0\ \text{fixed}.\quad}       \tag{2}
\]
Here $\beta$ depends on the literal map, the strict entropy deficit, and chosen fixed exponents, but not on l in the stated scale or N. On boosted axes with both determinant components of comparable nonzero size (as follows from irrational unstable slope), each $Y_i^0$ is a fixed-sized rescaling of the common $B_{l,e_i}$ Lie generator of the preceding common-source SHA f4d5939e. Thus (2) forces at least one of those genuine common same-sign generators to grow by a positive power, not just stay nonzero. The exact paired near-mode constraints remain those proved there.

## 2. Singular local stable and unstable marginal projections from the genuine Gibbs deficit

Choose a finite, sufficiently fine Markov partition for the bare linear hyperbolic toral automorphism (conjugate to the one already used by the native Gibbs code), with diameter below the no-wrap scale. Its boundary is a finite collection of stable and unstable intervals. Under the structural conjugacy, these lie on actual stable and unstable curves of the smooth physical Anosov map; they have physical area zero. Hence the coding is unique outside a $\mu$-null set and the Markov cylinder law can be used without boundary mass. We use only the standard Gibbs cylinder probability and relative mixing estimate already established for this actual measure (TRACE1296, TRACE1878); the relevant projected singularity follows directly as follows.

Let $\varphi$ be the true Hölder potential in the bare Markov code, the pressure-normalized transported negative unstable Jacobian. Its Gibbs law has $P(\varphi)=0$, $\int\varphi=-\chi$; equivalently the centered potential controls cylinder log-probabilities up to a fixed bounded Gibbs error. For any fixed $\epsilon>0$ the probability of a future length-n cylinder with mass $<e^{-(\chi+\epsilon)n}$ is $\le C_\epsilon e^{-c_\epsilon n}$ for large n. This follows by the following direct use of the native positive relative Gibbs decoupling (as in TRACE1878 §2). Uniformly approximate the bounded Hölder potential by a fixed-radius cylinder observable within $\epsilon/16$, and center it by its exact mean. Its real exponential moment at small signed t is at most $e^{C t^2}$ by the bounded-variable power expansion. Separate sample dates into finitely many residue classes with gap g larger than the cylinder diameter. The actual relative Gibbs estimate bounds the multiplicative cost of separated positive factors by $(1+C'e^{-c'g})^{\#\text{factors}}$ uniformly in all preceding block lengths. Choose t sufficiently small and the fixed g sufficiently large that the cost and quadratic moment cost fit within $t\epsilon/16$ per sampled date. Generalized Hölder across the fixed residue classes and exponential Markov in both directions give an exponentially small deviation probability at $\epsilon/2$. Absorb the bounded Gibbs cylinder log error and initial n. The same probability estimate holds for past length-n cylinders by stationarity of the actual Gibbs code. This uses the genuine native Gibbs measure, not an independent-letters surrogate.

At most $e^{(\chi+\epsilon)n}$ future cylinders can have at least the stated mass. Each such future cylinder, within its initial Markov rectangle, projects onto the expanding eigenaxis in an interval of length $C\lambda^{-n}$. Indeed two points of a common future cylinder stay within the same small rectangles for dates $0,\ldots,n-1$. Their short lifted differences satisfy the exact linear recurrence without lattice jump, so their expanding component at date zero is at most $C\lambda^{-n}$ by the last date. The analogous past cylinders project onto the contracting eigenaxis in intervals of this same length by the inverse recurrence. Therefore in any fixed small linear coordinate rectangle, each one-dimensional marginal projection has a finite union of intervals $\mathcal I_n$ with total Lebesgue length at most
\[
                    C e^{-(H-\chi-\epsilon)n}                       \tag{3}
\]
outside of which its projected physical measure has mass at most $C e^{-c_\epsilon n}$. For a chart intersecting several Markov rectangles or lift choices, the finite translations add only fixed factors to the length/count, and bad mass is bounded by the same global bad-cylinder event. This proves both marginal projections are singular by Borel--Cantelli (choose $0<\epsilon<H-\chi$ and take the eventual-membership set of these unions). It gives the quantitative typical-square projections actually needed below and is stronger than merely knowing $\dim\mu<2$.

For insight, the following elementary no-current lemma needs only the qualitative singularity just proved. In a local product coordinate chart $(s,u)$ suppose $\nu_s,\nu_u$ are finite signed measures absolutely continuous with respect to $\mu$ and distributionally divergence-free: $\int\partial_s\phi\,d\nu_s+\int\partial_u\phi\,d\nu_u=0$ for every compactly supported smooth test. Fix any smooth compactly supported $\psi(u)$ and define $m_s(ds)=\int\psi(u)\nu_s(ds,du)$. Its distribution derivative is the finite measure $\pi_s(\psi'\nu_u)$, by the divergence equality against separable tests. A finite measure on an interval whose distribution derivative is a finite measure must be absolutely continuous with locally BV density: a local cumulative primitive of the derivative measure is a bounded BV function, and remainder of the original distribution after subtracting that function has zero derivative, hence is a constant distribution. But $m_s$ is supported on the singular stable marginal null set of $\mu$ in this chart, and is therefore zero. Varying $\psi$ and product tests gives $\nu_s=0$ in the chart; the identical argument gives $\nu_u=0$. Cover by finitely many charts to conclude the vector measure is zero. In particular no nonzero flux vector measure absolutely continuous with respect to this literal Gibbs measure can be distributionally divergence-free. No differentiability of the structural conjugacy and no geometric-measure-theory current decomposition theorem are needed.

## 3. Quantitative approximate Fourier divergence of the actual common generators

Let $R=N^\eta$ with a sufficiently small fixed $\eta>0$. For every integer $a=(a_1,a_2)$ with $|a|_\infty\le R$, the fast growing multiplication bound and axis-power telescope give $H_a$ within $C R^2\varepsilon_N$ of a scalar times the word $P_a=F_1^{a_1}F_2^{a_2}$ with $F_i=H_{e_i}$. The scalar is the ordinary deck product phase and is harmless in the trace identity below. The commutator of the fixed $F_1,F_2$ has op norm $O(\varepsilon_N)$, including its ordinary scalar Weyl commutator $O(1/N)$. Cyclic rotations of a word with at most $2R$ signed axis factors therefore return to the original word up to $O(R^2\varepsilon_N)$ by adjacent swaps of the same two fixed unitaries and their inverses.

Put $k_N=C N^{\alpha-b_*}(1+\log N)^2$. We have $H_l F_i H_l^*=C_{l,i} F_i$, $C_{l,i}=I+i K_{l,i}+O(k_N^2)$, with $\|K_{l,i}\|\le k_N$ (negative powers use $F_i^{-1}(I-iK_{l,i}+O(k_N^2))$). For a word of length $L\le2R$, expand its conjugated product to first order in the exact unitary relative factors: the remainder costs $O(L^2 k_N^2)$ by two applications of the ordinary unitary telescope (or differentiate the product of exponentials and bound its second derivative by the square of the sum of generator norms). The exact trace of the conjugated word is unchanged. Cycle the one insertion $K_{l,i}$ to the front of its trace, then reorder the remaining cyclic rotation of the fixed axis word as above, paying $O(R^2\varepsilon_N)$ per product in op norm. Thus
\[
 0= i\sum_i a_i\operatorname{tr}_N(K_{l,i}P_a)
            +O(R^2 k_N^2+R^3 k_N\varepsilon_N).
\]
After scaling by $N/|l|$, and replacing $P_a$ by the scalar multiple of $H_a$ using its $O(R^2\varepsilon_N)$ comparison and $\|Z_i\|\le C N^{1-b_*}(1+\log N)^2$, obtain
\[
 \left|\sum_i a_i\operatorname{tr}_N(Z_i H_a)\right|
 \le C(1+\log N)^4\big(R^2 N^{\alpha+1-2b_*}+R^3 N^{1-2b_*}\big).       \tag{4}
\]
There is no multiplication of Fourier errors over the exponentially long observational clock. The above trace expansion concerns only these bounded-degree fixed-axis test words. For the negative counterpart with $-l,-e_i$, use the corresponding negative word and get the identical estimate with $Z_i^-$ and $H_{-a}$. Conjugate the trace and use Hermiticity of $Z_i^-$ plus $H_{-a}^*=H_a+O(R^2\varepsilon_N)$ from the growing-pair product at $(a,-a)$. This adds at most the second remainder in (4), proving the same estimate for the actual common $Y_i=(Z_i+Z_i^-)/2$. Because $\alpha<2b_*-1$ strictly, choose $\eta>0$ sufficiently small that the two powers in (4) remain strictly negative even after multiplying by $R^2$. There is $c_1>0$ with
\[
 \max_{|a|_\infty\le R}\left|\sum_i a_i\operatorname{tr}_N(Y_iH_a)\right|\le N^{-c_1},
                    \qquad 2\eta<c_1/2 .                         \tag{5}
\]
Make $\eta$ smaller if necessary for the independent fixed-character Gram comparison (12) of the native deformed-Weyl proof SHA ff4dcfdc: choosing its logarithmic cutoff first, then this slow polynomial window, gives entry error $\le N^{-c_2}$ for all $|a|,|b|\le R$ with $4\eta<c_2/2$. This Gram estimate is used only to compare fixed-character trigonometric test polynomials, not to approximate the supercritical generator by a principal symbol.

## 4. Quantitative absence of a bounded common divergence flux on the physical Gibbs-coordinate measure

For any smooth scalar torus test p, write its ordinary trigonometric Fourier coefficients as $\widehat p(a)$, and define the linear functionals with fixed frequency truncation
\[
 \mathcal Q_N(p)=\sum_{|a|_\infty\le R}\widehat p(a)H_a,\qquad
 L_{i,N}(p)=\operatorname{tr}_N(Y_i\mathcal Q_N(p)).                 \tag{6}
\]
Thus $L_{i,N}(1)=\operatorname{tr}_NY_i$ exactly. Put $M_N=(\|Y_1\|_{2,N}^2+\|Y_2\|_{2,N}^2)^{1/2}$. The Gram entry comparison and Cauchy--Schwarz give for any p
\[
 \|\mathcal Q_N(p)\|_{2,N}\le\|p\|_{L^2(\mu)}+\|p-\Pi_Rp\|_\infty
                  +N^{-c_2/2}\sum_{|a|_\infty\le R}|\widehat p(a)|,                 \tag{7}
\]
where $\Pi_R$ is the usual Fourier truncation. We use elementary positive-square Gram algebra, not a bound for unbounded noncommuting polynomials. Also (5), multiplied by the Fourier coefficients of a smooth test \(\phi\), implies
\[
 |L_{1,N}(\partial_1\phi)+L_{2,N}(\partial_2\phi)|
       \le C N^{-c_1} R^2\|\phi\|_\infty=O(N^{-c_1/2})\|\phi\|_\infty .                    \tag{8}
\]
This is the actual quantitative Fourier divergence equation with no unproved continuity of a limiting generator.

Choose a finite smooth partition of unity $\{\chi_j\}$ supported compactly inside small linear coordinate rectangles of stable/unstable axes of the bare map. In each chart write its coordinates $(s,u)$, and denote the fixed dual coordinate vectors by $\gamma_s,\gamma_u$, so $\nabla\phi=\gamma_s\partial_s\phi+\gamma_u\partial_u\phi$. Define $L_s=\gamma_s\cdot (L_{1,N},L_{2,N})$ and $L_u$ similarly. They obey (7) with factor $C M_N$, as follows directly from (6). Equation (8) applies to $L_s(\partial_s\phi)+L_u(\partial_u\phi)$ for a smooth compactly supported chart test extended by zero to the torus. All these coefficients and the finite partition are fixed. The same argument can be used in each direction; we describe s.

Take $n=\lfloor\kappa\log N\rfloor$ for a sufficiently small fixed $\kappa>0$ to be chosen. From §2 let $\mathcal I_n$ be the stable-direction typical projection union in the chart; its support length is at most $C e^{-g n}$ with $g=H-\chi-\epsilon>0$, and its complement in the chart has $\mu$-mass $\le C e^{-c_G n}$ with $c_G>0$. Construct a smooth one-coordinate cutoff $0\le\zeta_n\le1$ equal to one on $\mathcal I_n$, with support length at most $C e^{-g n}$ and derivatives through any fixed order k bounded by $C_k\lambda^{kn}$. To see this explicitly, enlarge each of the typical intervals by a constant times $\lambda^{-n}$, and convolve the union's indicator on the real axis with a smooth compactly supported mollifier of mass one and radius a small fixed multiple of $\lambda^{-n}$. The support length bound uses only their count, and the derivative bound follows from the derivative $L^1$ norm of the mollifier; no factor for the number of overlaps is needed. Outside the chart this cutoff may be continued on the coordinate line, since the following test is compactly supported in the chart.

Let $\chi(s,u)$ be the arbitrary fixed partition bump in this rectangle. Choose a smooth compactly supported density $\rho(s)$ of integral 1 inside the s-interval of the chart. Set
\[
 b_n(u)=\int \chi(s,u)\zeta_n(s)\,ds,\qquad
 \phi_n(s,u)=\int_{s_{\rm left}}^s [\chi(t,u)\zeta_n(t)-b_n(u)\rho(t)]\,dt .          \tag{9}
\]
The integrand has zero whole-interval integral, so $\phi_n$ is compactly supported smoothly within the chart, including the u-boundaries of the support of $\chi$. Since the s-support of the cutoff has the above length,
\[
 \|\phi_n\|_\infty+\|\partial_u\phi_n\|_\infty\le C e^{-g n},\qquad
 \|\chi-\partial_s\phi_n\|_{L^2(\mu)}\le C(e^{-c_G n/2}+e^{-g n}).     \tag{10}
\]
Indeed on the typical projection $\zeta_n=1$, the only difference from $\chi$ is $b_n\rho=O(e^{-g n})$; the bounded remainder is supported on the bad projection mass. Differentiating (9) through any fixed order K gives bounds $C_K e^{C_K' n}$ for $\phi_n$ and its first derivatives; all sup norms of the first derivatives and $\chi$ are bounded independently of n. Extension as a torus bump retains these bounds, since the chart and its linear coordinates are fixed.

For completeness choose a fixed integer derivative order K sufficiently large (e.g. 8 after bounding coordinate constants). For each of the test functions $p$ in (10), repeated Fourier integration by parts on the torus bounds its truncation error $\|p-\Pi_R p\|_\infty\le C_K R^{2-K}e^{C_K' n}$. The same follows for $\phi_n$. Choose the fixed $\kappa>0$ sufficiently small after $\eta,K$ so that $\kappa C_K'<\eta(K-2)/2$. Then this error is $O(N^{-\eta(K-2)/2})$ and $N^{-c_2/2}$ times their Fourier $\ell^1$ truncated sums is $O(N^{-c_2/2+2\eta})$ because the sup norms are bounded and there are $O(R^2)$ terms. Together with (7),(8),(10) there exists a positive $\beta_0$ depending only on the fixed native constants and these choices such that
\[
 \begin{split}
 |L_s(\chi)|
 &\le |L_s(\chi-\partial_s\phi_n)|+|L_u(\partial_u\phi_n)|
         +|L_s(\partial_s\phi_n)+L_u(\partial_u\phi_n)|\\
 &\le C M_N N^{-\beta_0}+C N^{-c_1/2}.                             \tag{11}
 \end{split}
\]
For instance $\beta_0$ can be any sufficiently small positive number below the fixed minima $\kappa c_G/2,\kappa g,\eta(K-2)/2,c_2/2-2\eta$, absorbing floors and constants. Repeat swapping s,u using the analogous past/future typical projection. Because the partition is finite and its sum is exactly one, also after the same truncation, summing (11) gives
\[
          |(L_{1,N}(1),L_{2,N}(1))|\le C M_N N^{-\beta_0}+o(1).      \tag{12}
\]
The two fixed dual-coordinate vectors form a real basis, so their component bounds imply the original vector bound. By (1) the left side is a fixed positive constant. Hence $M_N\ge c N^{\beta_0}$. Its scalar means are bounded by (1), so subtracting the scalar components leaves (2), after a fixed adjustment of constants and, if desired, a smaller positive exponent. This uses **both** one-dimensional projection singularities, not just singularity of the total structural measure. The proof controls explicit smooth tests; no measure-valued limit of growing quantum generators is assumed.

## 5. Relation to the mixed-sign spectral problem and boundaries

The common generator constraint from the preceding source applied to each fixed axis now gives common traceless Lie directions whose one-body normalized HS energy is at least a genuinely growing power. The growth is forced by the literal classical entropy deficit, rather than a fixed very small coherent trace-anchor constant; it persists even if a candidate proof tried to make the noncentral generators bounded after normalization. The same proof with only $Z_i$ gives the corresponding individual-sign result; keeping $Y_i$ is essential for the common generator application. Combined with (5) of the common even/odd source, these directions are available on an actual mixed two-tape near mode without a surrogate phase ensemble. But nonzero (or growing) one-body generator energy does not prove that its commutator representation on an arbitrary highly entangled four-endpoint vector has a dimension-uniform gap. In particular scalar flux itself cancels from each adjoint action; our proof obtains noncentral energy growth but does not yet establish a condition forcing a near-mode's endpoint-conditional directional currents to have nonzero net flux. That additional step, or a quantitative independent-sign Lie span, remains open. No original canonical signed residual, fixed-microtime BGS premise or weak Sine2 law is asserted.

**Dependencies and attribution.** Actual conjugacy characters/Gram comparison: SHA ff4dcfdc; fast fixed and growing multiplication and index: SHA81400a45, SHAfa1f6cbed, SHA70830682; common pairing companion SHA f4d5939e. Actual literal pressure/entropy deficit: `native_holonomy_subcritical_multiplicativity_and_critical_curvature.md`, `native_literal_entropy_dimension_deficit.md`, and earlier pressure jet source cited there. Genuine Gibbs Markov coding and positive relative mixing estimate: TRACE1296, TRACE1878 (including its separated-cylinder proof), with the standard Gibbs cylinder probability of the same true potential. The elementary no-current argument and its quantitative test construction are proved here; no unverified general theorem about Fourier differentiation of singular measures or regularity of h is assumed. The finite/Lean checks certify finite scalar derivative algebra and quantitative cutoff bookkeeping, not the native asymptotic or four-endpoint gap.
