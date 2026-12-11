# At odd primes no nonscalar finite-site-phase dephasing is isospectral

**BGS-TRACE-456 (scoped).**

Let \(N\ge7\) be prime and let \(q\ge1\) be any integer coprime to \(N\). Set \(U_N(\alpha)=e^{i\alpha A_N}M_N\) for the actual native generator and any real algebraic \(\alpha\), including the fixed physical \(\alpha=N10^{-80}\). If \(D=\operatorname{diag}(\xi_x)\) with \(\xi_x^q=1\), and \(U_N(\alpha)\) and \(\omega D U_N(\alpha)\) have the same spectrum with multiplicities for some \(|\omega|=1\), then
\[
                            D=\omega^{-1}I .
\]
In particular pure phase-only masks from any fixed finite palette of roots of unity cannot generate nontrivial isospectral copies of this native matrix, even through an arbitrary basis-changing unitary and even allowing a global phase. This is stronger than coordinate-monomial rigidity but uses the prime modulus and finite phase alphabet. It neither estimates spectral distances nor covers arbitrary real phases or phase alphabets with \(N\mid q\).

## Determinant fixes the global phase field; trace reduces exactly to the bare matrix

Equality of determinants gives \(\omega^N\prod_x\xi_x=1\), hence \(\omega^{Nq}=1\). Since \(N,q\) are coprime, write \(\omega=\omega_q \zeta_N^b\), where \(\omega_q^q=1\), \(\zeta_N=e^{2\pi i/N}\), and \(b\) is a residue. Put \(\eta_x=\omega_q \xi_x\). These coefficients belong to \(\mathbb Q(\zeta_q)\).

Equality of traces at a nonzero real algebraic \(\alpha\) transfers exactly to \(\alpha=0\): the difference
\(\operatorname{Tr}((\omega D-I)e^{i\alpha A_N}M_N)\)
is a finite exponential polynomial in \(\alpha\) with algebraic coefficients and algebraic distinct frequencies after grouping. As in the [coordinate rigidity proof](physical_native_coordinate_monomial_rigidity.md), [Lindemann–Weierstrass](https://arxiv.org/pdf/2306.14352) forces every grouped coefficient to vanish. If the initial \(\alpha\) is zero no transfer is needed. On the bare diagonal \(M_{xx}=N^{-1/2}\zeta_N^{a x^2}\), with \(a=-\bar2\) nonzero, so the trace identity is
\[
      \sum_{x\bmod N}\zeta_N^{a x^2}
       =\zeta_N^b\sum_{x\bmod N}\eta_x\zeta_N^{a x^2}.
\]
No simplicity assumption, fixed-map asymptotic, or smallness assertion about the physical coupling is used.

## Cyclotomic comparison with the translated quadratic residue set

Put \(S=\{a x^2:x\in\mathbb F_N\}\), including zero, so \(|S|=(N+1)/2\). Translate exponents into the representatives \(0,\ldots,N-1\) and take the difference of the two polynomials evaluating to zero at \(\zeta_N\). Its coefficients lie in \(\mathbb Q(\zeta_q)\). The minimal polynomial of \(\zeta_N\) over this field is \(1+z+\cdots+z^{N-1}\), because the compositum is \(\mathbb Q(\zeta_{Nq})\) and multiplicativity of the cyclotomic degree for coprime arguments gives relative degree \(N-1\). Thus all coefficients of that polynomial difference are equal.

At least one exponent is outside \(S\cup(S+b)\), so this common coefficient is zero. For \(b=0\) this is immediate. For \(b\ne0\), let \(\chi\) denote the quadratic character, with \(\chi(0)=0\). The indicator of \(S\) is
\[
 I_S(u)=\tfrac12\left(1+\chi(a^{-1}u)+\mathbf1_{\{u=0\}}\right).
\]
The quadratic correlation \(\sum_u\chi(u)\chi(u-b)=-1\) follows by completing the square and counting \(y^2=x^2-b^2\): equivalently \((x-y)(x+y)=b^2\), which has \(N-1\) solutions, since each nonzero first factor determines the other and \(2\) is a unit. Expanding the above indicators now gives
\[
 |S\cap(S+b)|
   =\frac{N+1+\chi(a^{-1}b)+\chi(-a^{-1}b)}4
   \ge\frac{N-1}{4}>1.
\]
Since \(|S\cup(S+b)|=N+1-|S\cap(S+b)|\), the complement is indeed nonempty.

Consequently the coefficients on each side of the bare trace identity must match. The left support is exactly \(S\), every listed coefficient being a strictly positive integer (one at zero and two elsewhere). The right support is contained in \(S+b\), because some phase sums may cancel. Equality forces \(S\subseteq S+b\), hence equality of these finite sets. A proper nonempty subset of a prime cyclic group cannot be invariant under a nonzero translation, so \(b=0\). Finally the unique preimage of zero gives \(\eta_0=1\), and each nonzero square pair gives \(\eta_x+\eta_{-x}=2\). Both phases have modulus one; equality forces both to be one. Therefore \(\omega=\omega_q\) and \(\xi_x=\omega^{-1}\) for every coordinate, as claimed.

**Fixed algebraic field, including a global phase.** Suppose the unit phases lie in a number field \(K\) linearly disjoint from \(\mathbb Q(\zeta_N)\), with no finite-alphabet requirement. The determinant gives \(\omega^N\in K\), in particular \(\omega\) is algebraic, and the same trace transfer applies. The bare quadratic sum \(G=\sum_x\zeta_N^{a x^2}\) is nonzero: \(|G|^2=N\) by the invertible change \(x-y,x+y\). Consequently the bare trace identity gives \(\omega=G/\sum_x\xi_x\zeta_N^{a x^2}\in K(\zeta_N)\). Put
\[
       \kappa=\omega^N/\operatorname{Norm}_{K(\zeta_N)/K}(\omega)\in K .
\]
Because \([K(\zeta_N):K]=N-1\) and \(\omega^N\in K\), taking the \(N\)-th power shows \(\kappa^N=\omega^N\). Thus \(\omega=\kappa\zeta_N^b\), with \(|\kappa|=1\), and the same translated-residue proof applies to \(\eta_x=\kappa\xi_x\in K\). For any fixed \(K\) the disjointness holds at all sufficiently large primes \(N\): discard primes ramified in \(K\), and use the total ramification of \(N\) in the prime cyclotomic field (seen from the Eisenstein polynomial \(\Phi_N(X+1)\)); every nontrivial cyclotomic subfield then ramifies at \(N\). The separate [5-adic trace-injectivity theorem](physical_native_algebraic_diagonal_trace_injectivity.md) removes the fixed-field restriction at nonzero algebraic kick for all \(7\nmid N\), without a primality hypothesis.

**Restriction at the bare map.** The field restriction cannot simply be dropped at \(\alpha=0\). At every odd \(N\), the simultaneous translation \(x,y\mapsto x+b,y+b\) in \(M_N\), followed by a diagonal conjugation with entries \(e_N(\bar2 b x)\), multiplies the result entrywise by \(e_N(-b x-\bar2 b^2)\), a nonscalar row mask of \(N\)-th roots when \(b\ne0\). This gives a true bare isospectral example outside the coprime alphabet scope, not an example at the nonzero physical kick.
