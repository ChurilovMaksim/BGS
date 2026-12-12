# Exponential cancellation inside native site occupation: independent block entries and the complex Ginibre moment

**BGS-TRACE-668.** Exact forced signed compensation within equal position occupations at physical Heisenberg clocks.
**Scope.** Original odd-dimensional position matrix \(U=U_N\), literal \(\tau=10^{-80}\), every integer \(m\) in a compact positive Heisenberg band; no boundary average or change of any path amplitude. We compute positive and negative **signed** subtotals separated by a Boolean rule on ordered rooted word pairs. In particular these are not total variation estimates. The cancellation takes place already within equal occupation. It does not estimate that sector after cancellation to ramp accuracy, let alone prove a spectral limit.

## 1. Actual words; quantitative theorem

Use the conventions of BGS-TRACE-447 (physical_native_equal_occupation_ramp.md):
\(A(x)=\prod_{j\bmod m}U_{x_{j+1},x_j}\), \(n(x)\) the vector of site counts, and \(S(E)=\sum_{(x,y)\in E}A(x)\overline{A(y)}\).
For \(\mathcal E=\{n(x)=n(y)\}\) the exact identity
\[
 0\le S(\mathcal E)=\mathbb E|\operatorname{Tr}[(D U)^m]|^2\le N^2                         \tag{N1}
\]
uses just one diagonal \(D\) of independent uniform circle phases, the same at every step, and unitarity. This is a calculation device: membership does not involve any phases.

Fix \(1\le L\le m\), \(R=\lfloor m/L\rfloor\). Starting at 0, split the rooted word into \(R-1\) ordinary consecutive words of length \(L\), followed by a distinguished word of length \(L+(m\bmod L)\). In \(\mathcal B_L\) the two distinguished words agree **in order**, and the ordinary words agree as multisets of complete ordered words. The distinction is retained even if \(L\mid m\). Periodicity and repeated words cause no extra copies. Thus \(\mathcal B_L\subset\mathcal E\), and \(B_L=S(\mathcal B_L)\ge0\) by grouping amplitudes by their record and summing squared moduli.

Here is a general finite-dimensional estimate. Put \(P_{ab}=|U_{ab}|^2,\ J_{ab}=1/N\), and assume
\[
 \max P_{ab}\le C/N,\qquad \|P-J\|_{2\to2}\le\delta<1.
\]
For our actual map we may take \(C=5,\ \delta=10^{-60}\) for all sufficiently large odd \(N\), by BGS-FM-021 (position_chain_mixing.md, §§1–3): the four-branch amplitude is at most \(2(1+2\cdot10^{-66})/\sqrt N+O(N^{-3/2})\), and the limsup of the norm is at most \(10^{-64}\). This gives no effective onset.

For \(L\ge4,\ N>C\) set
\[
 \epsilon=C\delta^{L-3},\qquad M=\frac{N(C/N)^{L-1}}{1-\epsilon}.
\]
When \(\epsilon<1,\ RM\le1/2\),
\[
 e^{-R^2M}(1-\epsilon)^R W_R\le B_L\le(1+\epsilon)^R W_R,\qquad
 W_R=\frac{N}{R(R+1)}\left[\prod_{j=1}^R(1+j/N)-\prod_{j=1}^R(1-j/N)\right].              \tag{N2}
\]
In the variant with equal lengths and no distinguished word, replace \(W_R\) by \(RW_R\). Both bounds are relative even when the subtotal is exponentially large.

## 2. Why block phases are enough

Give each word \(w=(a,\ldots,b)\) of color \(c\) (ordinary or distinguished) a separate independent uniform circle variable \(z_{c,w}\). For its length \(\ell\), set
\[
 X^{(c)}_{ba}=\sum_{w:a\to b}z_{c,w}\prod_{j=0}^{\ell-2}U_{w_{j+1},w_j}.
\]
Every entry of both matrices is independent of the others: their word sets are disjoint or differently colored. Their laws are circular. The intervening edges are exactly the remaining factors \(U\), so
\[
 B_L=\mathbb E|\operatorname{Tr}(U X^{(d)}(U X^{(o)})^{R-1})|^2.                       \tag{N3}
\]
Indeed equality of phase exponents on the two sides is precisely the record test, not a sum over witnesses. One ordinary matrix is reused, not resampled. The variance of each entry is \(V=(P^{\ell-1})_{ba}\). Factor \(P^{\ell-1}-J=P(P^{\ell-3}-J)P\); every row and column of \(P\) has Euclidean norm \(\le\sqrt{C/N}\). Hence \(|NV-1|\le\epsilon\).

For a single entry \(X=\sum c_w z_w\), use probabilities \(p_w=|c_w|^2/V\le M\). Multinomial expansion yields, for \(d\) sampled counts from \(r\) independent draws with those probabilities,
\[
 \frac{\mathbb E|X|^{2r}}{r!V^r}=
 \mathbb E\Big[\frac1{\prod_w d_w!}\Big]\in
 \left[\prod_{j=0}^{r-1}(1-jM),\,1\right]\subset[e^{-r^2M},1]\quad(0\le r\le R).          \tag{N4}
\]
The lower estimate keeps just collision-free samples and uses \(\log(1-x)\ge-2x\) up to \(1/2\). Collect the holomorphic trace in (N3) as an ordinary polynomial in these **independent entries**. Different exponent vectors are orthogonal by circularity, including the repeated-matrix case. Every monomial has total degree \(R\), hence sum of squared exponents at most \(R^2\). Applying (N4) and the variance bounds termwise to squared coefficient moduli sandwiches (N3) as in (N2) with reference value the same expression for iid centered circular complex Gaussian entries of variance \(1/N\). Left multiplication by \(U\) preserves this Gaussian law independently in each color. This avoids any absolute summation over exponentially many defective pairings. The same comparison works for every homogeneous holomorphic polynomial in independent colored word matrices of lengths at least \(L\), with the corresponding Gaussian reference (the seams \(U\) can be absorbed for polynomials in \(UX^{(c)}\)).

## 3. Evaluation of the reference

For a complex Ginibre matrix \(G\) with that variance write \(Z_R=\mathbb E|\operatorname{Tr}G^R|^2\). Wick pairing between the slots and conjugate slots is a permutation \(\pi\); each matched entry equates both endpoints. For the cycle \(\sigma=(1\cdots R)\), the two bijections on endpoints are \(\pi,\sigma\pi\sigma^{-1}\), leaving \(\#\mathrm{cyc}(\sigma\pi^{-1}\sigma^{-1}\pi)\) free labels. Thus
\[
 Z_R=\sum_{\pi\in S_R}N^{\#\mathrm{cyc}(\sigma\pi^{-1}\sigma^{-1}\pi)-R}.
\]
One distinguished independent matrix restricts to \(\pi(R)=R\). Postcomposition by powers of \(\sigma\) preserves the exponent and cycles the image of \(R\) freely, giving \(Z_R/R\) exactly.

The complex Ginibre polynomial and its hyperbolic-sine scaling are known; see [Many-body quantum chaos and emergence of Ginibre ensemble, eqs. (5)–(8)](https://arxiv.org/pdf/2207.12390), at unit variance parameter. The comparison with literal Boolean path sectors above is distinct. Here is a self-contained evaluation. Complex Schur coordinates \(G=V(\mathrm{diag}(z)+T)V^*\), \(T\) strictly upper triangular, give eigenvalue density proportional to \(|\Delta(z)|^2\prod_i e^{-N|z_i|^2}\). Indeed away from the null repeated-spectrum set, after fixing order and quotienting column phases, the flag is unique. With \(\Omega=V^*dV\), lower entries \(i>j\) of \(V^*dG V\) are \((z_j-z_i)\Omega_{ij}+\sum_{k<j}\Omega_{ik}T_{kj}-\sum_{k>i}T_{ik}\Omega_{kj}\), triangular by decreasing \(i-j\). The other entries have identity differential in \(z,T\) at fixed flag, giving precisely the squared Vandermonde Jacobian; the Gaussian weight separates.

Against \(Ne^{-N|z|^2}d^2z/\pi\), let \(p_j(z)=\sqrt{N^j/j!}\,z^j\). The normalized determinant of \(p_0,\ldots,p_{N-1}\) divided by \(\sqrt{N!}\) has squared norm one by orthogonality and accounts for the eigenvalue law. Multiplication by \(\sum z_i^R\) replaces one column at a time by \(z^Rp_j=\sqrt{(j+R)!/(j!N^R)}p_{j+R}\), summed over columns by determinant expansion. Repeated columns vanish; the surviving determinants are orthogonal. Hence
\[
 Z_R=N^{-R}\sum_{j=\max(0,N-R)}^{N-1}(j+R)!/j!=R W_R,                                  \tag{N5}
\]
the last step by telescoping rising factorials. The product with minus signs vanishes when \(R\ge N\).

## 4. Forced compensation at the physical clock

Take \(0<a\le m/N\le b<\infty\) fixed. For constant \(L\ge4\) satisfying \(\epsilon<1/2\), \(R^2M=O_b(1)\) and \(RM=o(1)\). Writing \(u=R/N,\ F(u)=(1+u)\log(1+u)-u\), the products in (N2) give
\[
 \log W_R=NF(u)+O_{a,b,L}(\log N)
\]
by a monotone Riemann sum (the minus product is zero or exponentially smaller). Since \(F(u)\ge u^2/[2(1+u)]\), every sufficiently large **fixed** \(L\) gives \(B_L\ge e^{cN}\) for some \(c>0\), by \(2\epsilon=o_L(1/L)\). In particular on \(1/10\le m/N\le10\), take **\(L=4\)**: eventually \(1/50\le u\le5/2\), \(F(u)\ge1/17500\), and \(2u\epsilon\le25\cdot10^{-60}\), so \(B_4\ge e^{N/20000}\). This is a lower bound, not an exact exponent at fixed length. Thus, uniformly,
\[
 -B_L\le S(\mathcal E\setminus\mathcal B_L)\le -B_L+N^2,\qquad
 -B_L\le S(\mathrm{all}\setminus\mathcal B_L)\le -B_L+N^2.                             \tag{N6}
\]
Both are real by exchange symmetry. In particular the opposite signed subtotal *inside identical site counts* is \(-B_L(1+O(N^2e^{-cN}))\). The second inequality follows from \(|\operatorname{Tr} U^m|^2\le N^2\). This statement identifies actual signed pieces whose huge size cancels; it supplies no lower bound for the unselected result.

## 5. Moving length and nested positive layers

At \(aN\le m\le bN\), if \(L\to\infty,\ L=o(\sqrt N)\), then \(R^2/N\to\infty\), \(R/N\to0\). The ratio of the minus to plus products in (N2) is \(\le\exp[-R(R+1)/N]\), while the logarithm of the plus product is \((1+o(1))R^2/(2N)\). The log prefactor costs only \(O(\log(R^2/N))\). Since \(\epsilon L=o(1)\), the log comparison error \(O(R\epsilon+R^2M)=o(R^2/N)\). Thus
\[
 \log B_L=(1+o(1))m^2/(2NL^2).                                                        \tag{N7}
\]
More precisely, for every fixed \(K,A>0\), on **any** polynomial clock \(1\le R\le N^K,\ L\ge C_{K,A}\log N\) one has \(B_L=W_R(1+O(N^{-A}))\) by (N2). In particular for \(L=\lceil C_{K,A}\log N\rceil,\ \sqrt N(\log N)^{3/2}\ll m=o(N\log N)\) where the first ratio tends to infinity and \(K\ge1\), (N7) holds again and (N6) forces superpolynomial-size signed cancellation. For \(R/\sqrt N\to u>0\) the reference tends to \(\sinh(u^2/2)/(u^2/2)\); for \(R=o(\sqrt N)\),
\[
 W_R=1+\frac{R(R+1)(R-1)(R-2)}{24N^2}+O(R^8/N^4).
\]
Indeed \(W_R=\sum_{p\ \mathrm{odd}} e_p(1,\ldots,R)N^{1-p}/e_1(1,\ldots,R)\) with \(e_p\) elementary symmetric; \(e_p\le e_1^p/p!\) bounds the tail.

There is actual nesting: \(\mathcal B_{dL}\subset\mathcal B_L\) for every integer \(d\ge2\) with \(dL\le m\). Just split each ordinary word into \(d\) ordinary words; the two identical last words contribute identical ordinary lists and a final distinguished word. For \(R\ge3,\ r=\lfloor R/d\rfloor\ge1\),
\[
 W_R-W_r\ge\tfrac12(W_R-1)\ge 1/(2N^2).
\]
Indeed for each \(3\le p\le r\), \(e_p(1,\dots,R)/\binom Rp\) increases with \(R\) by averaging ordered subset products when adjoining a largest element; thus the ratio \(e_p(1,\dots,R)/e_p(1,\dots,r)\) is at least \((R/r)^p\), while the \(e_1\) ratio is at most \((R/r)^2\). For \(p>r\) the smaller term is zero. Equation (N2) consequently gives
\[
 S(\mathcal B_L\setminus\mathcal B_{dL})=(W_R-W_r)(1+O(N^{2-A}))                          \tag{N8}
\]
on the polynomial-clock logarithmic-length range above, \(A>2\), uniformly in \(d\). In particular these are genuine positive signed layers, followed at the full site-occupation resolution by the forced compensating remainder in the large-growth regime. No claim of sign monotonicity for arbitrary set differences or arbitrary block sizes is needed.
