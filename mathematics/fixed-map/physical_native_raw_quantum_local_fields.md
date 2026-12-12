# Physical local fields and their macroscopic marks

12 December 2026. Addendum for independent review to **bgs_20261212_raw_quantum_local_difference.md** (L), using **bgs_20261212_raw_annular_bessel.md** (B) and R, C there. Same original literal map, \(m\asymp N\) with odd N. All statements are pointwise in N and clock within the stated bands unless otherwise indicated.

## F1. Strong spatial approximation

Let K be any Schwartz function on \(\mathbb R^2\) with compactly supported Fourier transform; use L's \(K_N\). Write
\[
    B_{K,m}(z)=\sum_{x\in\operatorname{Fix}(F^m)}
                          \beta_m(x)K_N(x-z),
    \qquad A_m(z)=\langle\varphi_z,U_N^m\varphi_z\rangle .
\]
Choose each amplitude's common phase to give the unmodified trace exactly. Then
\[
             \|B_{K,m}-\widehat K(0) A_m\|_{L^2(\mathbb T^2)}
                          \le C_K/\sqrt{\log N}.                            \tag{F1}
\]
This is a law for the actual signed local field in area mean square, without dividing by absolute mass. To prove it the coefficients of \(e(-n\cdot z)\) on the respective sides are \(\widehat K(n/\sqrt N)a_n\) and \(\widehat K(0)e^{-\pi |n|^2/(2N)} b_n\) in L §L2. On any fixed ball of radius \(A\sqrt N\) the **squared** \(\ell^2\) norm of \(a-b\) is \(O_A(1/\log N)\), by squaring and summing the annular differences in the proof of (L4) and using the single low ball there. Replacing a by b therefore has this squared cost. The remaining multiplier difference vanishes at zero, is \(O_K(|\xi|)\) there and rapidly decreases at infinity. Its squared dyadic suprema sum to a bounded constant as in L §L3; apply (B1) and use the Gaussian tail beyond \(N^{3/4}\). Parseval proves (F1). The constant is bounded for families with common Fourier support, uniform sup and first derivative bounds on \(\widehat K\).

## F2. Transport of the coherent amplitude as a field

For sufficiently small fixed c and every integer \(1\le j\le c\log N\),
\[
       \|A_m\circ F^{\pm j}-A_m\|_2
                            \le C\sqrt{j/\log N}.                          \tag{F2}
\]
This holds at arbitrary integer m. Let \(X=U_N^m\), with normalized Hilbert–Schmidt norm one and \(QX=X\) in B's notation, and let P project onto Weyl radius \(r\le R=\sqrt N\) in B2's adapted radius. The isometric classical embedding \(\iota(W_n)=e(n\cdot z)\) satisfies
\[
                \|A_m-\iota(PX)\|_2\le C/\sqrt{\log N}.
\]
Indeed in the interior of the square window the coefficient of \(e(-n\cdot z)\) in the latter is \(\mathbf1_{\{r(n)\le R\}} b_n\). Compare this with the Gaussian multiplier in L §L3, using (B1) on dyadic layers, where the multiplier difference has summable squared suprema, and the exponentially small alias tail. Both multipliers equal one at zero.

As in B §B2, the entire low-band input here obeys
\[
  \|\iota(Q^j P X)-(\iota(PX))\circ F^{-j}\|_2\le C N^{-1/5}.
\]
For clarity this comparison uses **all** output frequencies. The reference \(H^a\) norms of the classical orbit, including kick intermediates, are at most \(C_a^{j+1}N^{a/2}\). R5's forcing bound \(CN^{-2}\|f\|_{H^3}+C N^{1-a}\|f\|_{H^a}\) and the metaplectic truncation bound \(C N^{-a}\|f\|_{H^a}\), summed over the steps with \(a=10\), suffice on reducing c. No symbol comparison for the full high-frequency X is required.

For both signs, \(Q^{\pm1}\) maps frequencies \(r\le T\) to \(r\le 8T\) up to operator norm \(Ce^{-c_0T}\) for \(1\le T\le N/100\). Indeed in B2's path bound now drop the cone condition and use the uniform cutoff \(k\le10^{-4}T\) on the number of kick shifts. The good paths satisfy the upper bound, and the bad paths pay the same geometric series since the input radius is \(\le T<10^4 k\). Choose c so \(8^j\le N^{1/10}\). By telescoping, the commutator \(Q^jP-PQ^j\) acting on radii \(\le8^{-j}R\) has norm \(O(e^{-c_1 N^{2/5}})\), and the same holds on radii \(>8^jR\) by adjoints. On the intervening band X itself has squared norm \(O(j/\log N)\) by (B1) on its \(O(j)\) dyadic layers. Using \(QX=X\) we conclude
\(\|Q^j P X-PX\|_{2,\mathrm{av}}\le C\sqrt{j/\log N}\). This proves (F2), the opposite sign following also by area invariance.

## F3. Uniform macroscopic decorrelation

Let \(m_1,\ldots,m_d\) be any fixed number of clocks, possibly varying with N. For a Lipschitz g on the physical torus and Lipschitz function \(\Psi\) on the product of d closed complex disks of radius 2, write \(Y(z)=\Psi(A_{m_1}(z),\ldots,A_{m_d}(z))\). Uniformly over the clocks,
\[
 \left|\int gY-\int g\,\int Y\right|
    \le C_d \|g\|_{\mathrm{Lip}}\,\|\Psi\|_{\mathrm{Lip}}\,
                       \frac{1+\log\log N}{\sqrt{\log N}} .                \tag{F3}
\]
These Lipschitz norms include sup norms. This estimate applies also to arbitrary normalized Lipschitz functions of the actual fields \(B_{K_i,m_i}\) for \(m_i\asymp N\), permitting constants depending on the fixed windows, provided the function on their arguments is globally Lipschitz; use (F1) and Cauchy–Schwarz to replace them by \(\widehat K_i(0)A_{m_i}\). No independence among the different clocks is asserted.

Subtract the mean of g. For \(g_j=g\circ F^j\), area mixing implies \(\|\sum_{j\in I}g_j\|_2\le C\|g\|_{\mathrm{Lip}}\sqrt{|I|}\) for every consecutive interval I, by summing its exponentially bounded correlations (R15). Set \(Y_j=Y\circ F^j\). Choose q a power of two in \([c\log N/2,c\log N]\). By (F2) the \(L^2\) increment of \(Y_j\) between dates j and k in \([0,q)\) is at most \(C_d\|\Psi\|_{\mathrm{Lip}}\sqrt{|j-k|/q}\). By invariance it suffices to bound
\[
                       q^{-1}\sum_{j=0}^{q-1}\int g_j Y_j .
\]
Start with \(Y_0\) throughout, and refine successively into \(2^l\) equal time blocks, replacing Y on each block by its left-end value. At level l the changes are constant as functions of the time index within each block and have \(L^2\) norm at most \(C_d\|\Psi\|_{\mathrm{Lip}}2^{-l/2}\) up to an absolute factor. Pair with the sum of the g's on that block. The total cost is at most
\[
 C_d\|g\|_{\mathrm{Lip}}\|\Psi\|_{\mathrm{Lip}}
              q^{-1}2^l\sqrt{q/2^l}\,2^{-l/2}
   = C_d\|g\|_{\mathrm{Lip}}\|\Psi\|_{\mathrm{Lip}}/\sqrt q .
\]
The initial constant block obeys this bound too. Summing \(1+\log_2 q\) levels gives (F3).

## F4. A marked local law, allowing two independent clocks

For two clocks \(m,m'\asymp N\) let
\[
        C_{m,m'}=\int A_m(z)\overline{A_{m'}(z)}\,dz .
\]
For every smooth test \(G\) on the product torus and K as in F1,
\[
 \boxed{\displaystyle
 \begin{split}
 N^{-1}\!\!\sum_{x\in\operatorname{Fix}(F^m),\,y\in\operatorname{Fix}(F^{m'})}
  \beta_m(x)\overline{\beta_{m'}(y)}\,G(x,y)K_N(x-y)
    =\widehat K(0) C_{m,m'}\int_{\mathbb T^2}G(z,z)\,dz
        +O_{G,K}\!\left(\frac{1+\log\log N}{\sqrt{\log N}}\right).
 \end{split}}                                                                \tag{F4}
\]
Here 'independent clocks' means individually chosen integers with no restriction on their relation. In particular \(m=m'\) is allowed, giving \(C_{m,m}=C_{N,m}(0)\) of L. Every fixed mark with zero **diagonal area integral** then gives an \(o(N)\) signed sum even when K is a positive local test. The same assertions hold for distinct primitive orbits. The unmarked single-clock estimate of L has the stronger error \(O_K(1/\log N)\). At both clocks, if K has integral zero, (F1) alone yields the improved \(O_{G,K}(1/\sqrt{\log N})\) error in (F4).

For proof choose a Schwartz J with smooth compactly supported Fourier transform equal to 1 on the support of \(\widehat K\) and at zero. For one mode \(G(x,y)=e(l\cdot x+r\cdot y)\), Fourier series in the variable z give the left side exactly as
\[
 \int \left[\sum_x\beta_m(x)e(l\cdot x)K_N(x-z)\right]
         \overline{\left[\sum_y\beta_{m'}(y)e(-r\cdot y)J_N(y-z)\right]}\,dz .
\]
Indeed \(\int K_N(x-z)\overline{J_N(y-z)}dz=K_N(x-y)/N\). For \(|l|,|r|\le\sqrt N\) take out \(e(l\cdot z),e(-r\cdot z)\) respectively. The remaining fields have windows \(K(v)e(l\cdot v/\sqrt N)\), \(J(v)e(-r\cdot v/\sqrt N)\), since periodic lifts change integer phases by one. They fall into a common family for (F1), with integrals \(\widehat K(0)+O_K(|l|/\sqrt N)\) and \(1+O_J(|r|/\sqrt N)\). The product therefore equals in integral
\[
 \widehat K(0)\int e((l+r)\cdot z) A_m(z)\overline{A_{m'}(z)}\,dz
       +O_{K,J}\!\left(\frac1{\sqrt{\log N}}+\frac{|l|+|r|}{\sqrt N}\right).
\]
Apply (F3) with the product function \(\Psi\); the g factor costs \(C(1+|l|+|r|)\). These errors sum against the rapidly decreasing Fourier coefficients of G. For the tail \(\max(|l|,|r|)>\sqrt N\), use the exact all-character cap for \(\beta_m\) with (A4) of **bgs_20261212_actual_phase_encounter_array.md**, giving \(|a_n|\le C(1+|n|)^2\) at every frequency. The exact integral for a mode of G is a Fourier sum of \(O_K(N)\) terms involving \(a_{n+l}\) and the conjugate coefficient at \(n-r\) for \(|n|\le C_K\sqrt N\); hence its magnitude on the tail is at most \(C_K(1+|l|+|r|)^6\). The smooth G tail thus costs an arbitrarily large negative power of N. This proves (F4) on the complete populations.

For a discarded imprimitive shore, its normalized marked Fourier coefficients for a mode of G are bounded by \(C/N\) at every frequency by R7's absolute mass bound. The corresponding norm on the \(O_K(N)\) relevant frequencies is \(O_K(N^{-1/2})\). The other shore has bounded norm for \(|l|,|r|\le\sqrt N\) by (L4) on a slightly enlarged ball; the large-frequency tails are treated exactly as above. For two primitive roots belonging to the same orbit necessarily \(m=m'\), when L §L4 applies unchanged with the extra bounded factor G. This proves all restrictions.

These estimates concern signed spatial fields on the actual phase-space torus and their smooth marks. In particular the constants \(C_{m,m'}\) are **not** asserted to vanish at every pair of clocks; Cauchy gives only \(|C_{m,m'}|\le\sqrt{C_{m,m}C_{m',m'}}\) and the all-start average in L.
