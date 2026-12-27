# Exact Gauss–Radau obstruction to a better moment-only microscopic CDF or atom bound

**Companion to BGS-TRACE-1790.** Classical endpoint Gauss–Radau quadrature with direct proof: sharp 1/(k+1) atom among exact degree-2k Exp moment matches, all nodes ≤k(k+1), uniqueness and first missing order. Uniform moment-only approximation cannot improve o(1/r), including approximate no-atom/smoothed support. Artificial finite positive measure only; no actual native atom or native sharp rate.

**General finite positive-measure result.** This is an elementary sharpness attachment to the exact Laguerre character/relative polynomial-square Gram theorem `native-harmonic-laguerre-gram-small-ball.md` SHA 3959ac25ce5ed6810a2089b88b4a10e643493ca231e1f4904815aee56e26e01f. It is not a claim that the actual native trace distribution has an atom, is the constructed quadrature, or has any particular CDF deviation at the physical pin. The mechanism is the classical endpoint Gauss–Radau quadrature, with a direct proof here, not a priority claim for quadrature or Christoffel theory.

Let \(\mu(dx)=e^{-x}1_{x\ge0}dx\) be the Exp(1) distribution and \(L_j(x)=\sum_{d=0}^j(-1)^d\binom jd x^d/d!\) the ordinary orthonormal Laguerre polynomials. Write
\[
 Q_k(x)=\sum_{j=0}^kL_j(x),\qquad p_k(x)=Q_k(x)/(k+1)
 \quad(k\ge1).
\]
They have \(Q_k(0)=k+1\), \(p_k(0)=1\) and \(\int p_k^2d\mu=1/(k+1)\) by orthonormality.

**Theorem.** Among all probability measures \(\nu\) on \([0,\infty)\) whose first \(2k\) moments agree exactly with Exp(1),
\[
 \sup_\nu \nu(\{0\})=\frac1{k+1}.
 \tag{1}
\]
The supremum is attained by a positive measure on exactly \(k+1\) nodes, namely zero and the k distinct positive roots of \(Q_k\). All its nodes lie in \([0,k(k+1)]\). The measure is unique among those attaining (1). In particular uniform CDF approximation to the continuous Exp(1) law cannot have error \(o(1/r)\) solely from matching moments through degree \(r\): for every integer \(r\ge2\) take \(k=\lceil r/2\rceil\) in the construction and obtain Kolmogorov distance at least \(1/(k+1)\).

*Proof.* The immediate upper bound at exact moments is
\[
 \nu(\{0\})\le\int p_k(x)^2\,d\nu(x)
             =\int p_k(x)^2d\mu(x)=1/(k+1),
\]
since \(p_k(0)=1\), the integrand is nonnegative, and its degree is \(2k\).

For every polynomial f of degree ≤k, orthonormal expansion and \(L_j(0)=1\) give the exact reproducing identity
\[
 \int Q_k(x) f(x)d\mu(x)=f(0).
\]
Therefore \(Q_k\) is orthogonal against the positive measure \(x\,d\mu(x)\) to all polynomials of degree <k, by choosing \(f(x)=xg(x)\). Its degree is k with real coefficients. For completeness, if it had fewer than k sign-change roots in \((0,\infty)\), multiply it by the product of those distinct sign-change roots' linear factors. This has degree <k and makes the product of the two polynomials have a constant sign on \((0,\infty)\), nonzero except at finitely many points. Its integral against \(x d\mu\) is nonzero, contradicting orthogonality. Thus Q_k has exactly k distinct roots in \((0,\infty)\) and all are simple. Its leading coefficient is \((-1)^k/k!\), next coefficient \((-1)^{k-1}(k+1)/(k-1)!\), using the highest two contributions of the explicit Laguerre list. Their sum by Viète is \(k(k+1)\). Because all roots are positive, each is at most that sum.

Set \(x_0=0\) and the other k nodes \(x_i\) to these roots. Let \(\ell_i\) be the Lagrange cardinal polynomials of degree k, and define \(w_i=\int \ell_i d\mu\). For any polynomial f of degree at most \(2k\), divide by \(x Q_k(x)\):
\[
 f(x)=x Q_k(x) g(x)+R(x),\qquad \deg g<k,\quad \deg R\le k .
\]
The first term integrates to zero by the weighted orthogonality, and vanishes at every node. The remainder is exactly \(\sum_i R(x_i)\ell_i(x)\), so
\[
 \int f\,d\mu=\sum_{i=0}^k w_i f(x_i).
 \tag{2}
\]
Apply (2) to \(f=\ell_i^2\) to obtain \(w_i=\int \ell_i^2d\mu>0\). Applying to f=1 gives total weight one. Thus \(\nu_k=\sum_i w_i\delta_{x_i}\) is an actual positive probability measure with the required moments. In particular \(\ell_0=Q_k/Q_k(0)=p_k\) and \(w_0=\int p_k^2d\mu=1/(k+1)\). This attains (1). Equality in the initial inequality forces any other maximizing measure to have support away from zero only at the roots of p_k; its individual node weights are fixed by the degree-k Lagrange moments. Therefore the maximizer is unique. \(\square\)

As an optional exact check at the first missing order, the recurrence
\[
 x L_j=-(j+1)L_{j+1}+(2j+1)L_j-j L_{j-1}
\]
implies \(\int x Q_k^2 d\mu=k+1\): in the tridiagonal quadratic form all consecutive equal coefficients cancel, leaving only the last Dirichlet term \(k+1\). On every quadrature node \(xQ_k^2=0\). Its leading coefficient is \(1/(k!)^2\) at degree \(2k+1\). Since all lower moments match exactly,
\[
 \int x^{2k+1}d\mu-\int x^{2k+1}d\nu_k
   =(k+1)(k!)^2>0 .
 \tag{3}
\]
This makes clear both why degree \(2k\) is exact and why the same fixed quadrature does not automatically match degree \(2k+1\).

## Approximate moment Gram, no-atom variant, and the actual trace support

Let \(G_k(\nu)\) be the degree-k Laguerre polynomial-square moment Gram against a probability law \(\nu\) on \([0,\infty)\). If \(\|G_k-I\|\le\epsilon\), the same upper argument gives
\[
 \nu(\{0\})\le (1+\epsilon)/(k+1).
\]
The constructed quadrature has \(G_k=I\) exactly. Thus even a *perfect* relative Gram at degree k cannot improve the order of the atom estimate or the uniform CDF error without information beyond those moments. This applies to the moment-only scale in the previous Laguerre small-ball bound and any upcoming CDF estimate using solely the corresponding finitely many trace moments. It says nothing about optimal error for the particular native dynamics, whose extra structure may exclude these artificial extremizers.

The same order obstruction persists under an approximate Gram premise even if one requires no atom at zero (or an absolutely continuous law). For fixed k translate each quadrature node by a positive δ, choosing δ smaller than the smallest positive node/4 and \(1/[8(k+1)]\). At x=2δ exactly the translated zero node contributes, of weight \(1/(k+1)\), whereas \(1-e^{-2\delta}\le2\delta\). Mean-square Gram entries are polynomial moments, so as δ→0 the translated Gram tends to identity in operator norm in this fixed finite dimension. Thus for **any** strictly positive prescribed tolerance ε one may take δ sufficiently small to satisfy that tolerance while retaining Kolmogorov error ≥\(1/[2(k+1)]\) and no atom at zero. If a continuous density is required, spread each translated point over a closed interval of radius δ/4 by a smooth nonnegative normalized bump. The supports remain strictly positive, at x=2δ the first cluster is wholly included and the other clusters excluded for sufficiently small δ, and all finitely many moments converge to the original quadrature moments as δ→0. This variant need not match exact moments, which is not asserted.

In the trace application the actual squared modulus is bounded by \(N^2\). The exact quadrature support already lies in \([0,k(k+1)]\subset[0,N^2]\) throughout the growing-degree corridor \(k=o(N^{1/6})\) for large N. Translations and tiny spreads can remain in the same allowed support interval. Thus merely adding that deterministic support bound does not cure the moment-only CDF obstruction.

## Verification and novelty boundaries

Classical Gauss–Radau, Christoffel functions and Laguerre polynomials are standard. This attachment is the explicit finite endpoint extremizer and exact order-sharpness interpretation in the actual paper's Laguerre-Gram setup; there is no assertion of novelty for the quadrature rule. The companion rational replay verifies the reproducing polynomial coefficients and weighted orthogonality, leading-root sum, exact integral polynomial-remainder identities through degree \(2k\), node-zero weight and the nonmatched moment (3), without computing approximate algebraic roots. The proof of positivity of all nodes/weights and existence for all k is the printed orthogonality/Euclidean-division argument, not a finite numerical inference. The current native result remains compatible with an exact nowhere-zero trace, and a stronger native CDF estimate might require additional dynamical or higher-moment inputs.
