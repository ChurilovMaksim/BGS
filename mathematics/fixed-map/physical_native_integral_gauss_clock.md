# An integral Gauss obstruction on all odd dimensions for the native maximal unit-charge sector

**BGS-TRACE-465 (scoped).**

Use the unaveraged original native model and notation of the [prime obstruction](physical_native_prime_unit_charge_nonvanishing.md). On each odd dimension \(N\), let \(S(\alpha)\) be \(N^m\) times the signed subtotal of the indicated exact occupation patterns, for positive and conjugate native closed words of **equal total length** \(m\) on either side. Their number and individual clocks can be different. The physical point is \(\alpha=N10^{-80}\). A unit pattern has \(h\) distinct blocks of charge \(+1\), \(h\) of charge \(-1\), and \(s\) neutral blocks, with \(t=2h+s\) total blocks. Repeated slots in a block are allowed. Maximal discrepancy of two \(m\)-cycles is the single pattern \(h=m,\ s=0\) of all \(2m\) slots distinct.

* **All odd dimensions; arbitrary same-parity selection.** Choose any nonempty family of unit patterns with \(h\ge2\) and the **same parity of** \(s\). The choices may depend on \(N,m\); there is no requirement that \(s,h\), slot incidence, or the sizes of the equality blocks otherwise agree. For all sufficiently large odd \(N\), uniformly for
\[
        2\le m\le(1/4-\epsilon)\log N/\log\log N,
\]
the family's true signed subtotal at \(\alpha=N10^{-80}\) is nonzero. This covers the full two-word maximal simple-disjoint sector, and all simple-word pairs sharing any single fixed number of sites with \(h\ge2\). It also covers all repeated/common histories of either neutral-block parity, when that collection is nonempty. The unrestricted sum between opposite parities is not inferred.
* **Both parities, including the complete all-unit aggregate.** If \(\gcd(b,N)^2\mid N\) for all \(1\le b\le m\), then at the same clock range every complete slice with exactly \(h\ge2\) unit charges of each sign and arbitrary repetitions/common visits, and also the **whole sum over every positive** \(h\) (the original nonzero unit-only subtotal), are nonzero. This includes **all odd prime powers** in the stated window, with no exception depending on the prime base and no harmonic-residue test: if \(N=p^v\ge m^2\), then automatically \(2v_p(\gcd(b,N))\le v\). Other examples include \(m\)-rough odd \(N\), or odd dimensions divisible by the square of the odd part of \(\operatorname{lcm}(1,\ldots,m)\).
* The conclusions concern **exact nonannihilation** at the genuine nonzero algebraic kick, not sign, magnitude, independence or ramp asymptotics. On the entire Heisenberg band no assertion of this kind for every odd dimension follows. The [prime half-Heisenberg density theorem](physical_native_prime_unit_charge_nonvanishing.md), which tolerates exceptional clocks at each prime, is different. The new proof does not extrapolate a nonzero bare magnitude to fixed physical coupling.

## Algebraic-integer remainder after the one- and two-block flats

Expand distinctness for each exact pattern by the partition Möbius function on its \(t\) blocks. For each coarsening with \(k\) blocks, the unrestricted bare sum has action \(e_N(\bar8 z^T H z)\), where \(H\) is the pullback of the signed-edge matrices \(\left(\begin{smallmatrix}-3&1\\1&-3\end{smallmatrix}\right)\), with the original edge signs. Write \(d=\operatorname{rank}_{\mathbb Q}H\). The integer kernel is saturated: the quotient by it embeds in the free image of \(H\). A basis of the kernel extends to a unimodular basis in which \(H=0\oplus H'\) by congruence, with \(H'\) a nonsingular integer \(d\)-square matrix; use determinant 1 for the empty part. The complete quadratic sum, divided by \(N\), is of the form
\[
              (\sqrt N)^{2k-d-2} i^{\ell}\sqrt{g},\qquad
              g=|\ker(H'\bmod N)|\mid |\det H'| .                         \tag{1}
\]
Indeed the kernel variables give \(N^{k-d}\). At an odd prime power one diagonalizes \(H'\) by invertible congruence over the residue ring. A pivot of least valuation can be chosen among diagonals after replacing a pair of basis vectors by their sum if only an off-diagonal entry achieves the minimum; here 2 is a unit. Every other row contribution is divisible by the pivot's uniformizer power, so clearing uses only a unit division after that power is removed. Recurse on the complement, allowing a zero block modulo the current modulus. For one diagonal coefficient, removing its gcd with the modulus reduces to the standard primitive odd quadratic Gauss sum, of absolute value the square root of the reduced modulus and normalized phase in \(\{1,-1,i,-i\}\). This follows by the quadratic Gauss evaluation, or by prime-power recursion \(G_{p^v}(a)=pG_{p^{v-2}}(a)\) for unit \(a\) and \(G_p(a)^2=(\frac{-1}p)p\). The same holds for any odd modulus by CRT, with twists by units. The resulting total squared absolute value of the nonsingular-part sum is \(N^d g\), and the normalized phase is again a fourth root of unity. Finally \(g\) divides \(|\det H'|\) by integer Smith normal form. No replacement of an odd composite by a prime field is involved.

The exponent in (1) is at least \(k-2\), hence at least 1 whenever \(k\ge3\). For \(k=1\) the two total lengths balance, the phase is zero, and this normalized sum is 1. For a two-block cut \(B\mid B^c\), with \(b\) the net charge of one side, translating both labels sends the bare action to itself minus \(ub(z_B-z_{B^c})\). For \(b=0\), the constant shift is a null direction of the rational Hessian (the full polynomial is translation invariant), so \(d\le1\) and (1) again contains a factor \(\sqrt N\). For \(b\ne0\) the Hessian is nonsingular over \(\mathbb Q\) because in translated/difference variables the form has nonzero mixed term and vanishing translated-variable square. The actual normalized two-label sum is exactly
\[
 L_N(b,r_B)=\sum_{\substack{u\bmod N\\bu=0}} e_N(-\bar4 r_B u^2),       \tag{2}
\]
where \(r_B\) is the number of positive marked runs minus the number of negative marked runs, with 0 for constant-color cycles; this is the native run formula in [the CRT note](physical_native_composite_unit_crt_residue.md). Fix one orientation for the cut; complementing changes \(b\) to \(-b\) without changing (2). In particular \(L_N=1\) if \(|b|=1\), and \(|L_N|\le \gcd(b,N)\le m\).

Hence for each pattern and any family, with \(\mathcal O_{\rm alg}\) the ring of all algebraic integers,
\[
                   S(0)/N=C_0(N)+\sqrt N\,\eta,\qquad \eta\in\mathcal O_{\rm alg}.       \tag{3}
\]
Here the constant is the sum over its exact patterns of
\[
 (-1)^{t-1}(t-1)!+(-1)^{t-2}\sum_{B\mid B^c:\,b\ne0} (|B|-1)!(t-|B|-1)! L_N(b,r_B),  \tag{4}
\]
with unordered nonempty cuts. This is a **specified Gauss grading**, not a unique polynomial interpolation in dimension. Equivalently, (1) specifies a polynomial in a formal variable \(X\), evaluated only at \(X=\sqrt N\), with all coefficients integral algebraic. For fixed \(m\) the family of such polynomials is finite: the possible \(g\)'s divide fixed discriminants. More explicitly the gcd of the rank-size minors of \(H\) is \(|\det H'|\), by unimodular invariance. Every nonzero such minor is bounded by \(4^{4m}\) since its row \(i\) has absolute sum at most \(4n_i\), where \(n_i\) is its number of edge-end incidences, and \(\sum n_i=4m\); apply Hadamard and \(4n_i\le4^{n_i}\) for \(n_i\ge1\). This optional bound is not needed to prove (3) or to get the uniform clock.

Every conjugate of (4), for the entire selected family, has absolute value at most
\[
                        B_m=m(2m)^{2m+1}.                                                    \tag{5}
\]
Indeed the total absolute partition Möbius weight for the coarsenings of a \(t\)-block pattern is \(t!\) (permutations by cycles); the total over all possible patterns is at most \(\sum_{t=1}^{2m}{2m\brace t}t!\le\sum_t t^{2m}\le(2m)^{2m+1}\). Each constant contribution or its conjugate has absolute value at most \(m\), by (2). If \(C_0(N)\ne0\) and \(\sqrt N>B_m\), (3) cannot vanish: otherwise all conjugates of the **nonzero algebraic integer** \(C_0/\sqrt N=-\eta\) have absolute value strictly less than 1, contrary to its nonzero integral norm. If \(C_0\) is a rational integer, the sharper arithmetic criterion is \(N\nmid C_0^2\) because \(C_0^2/N\in\mathcal O_{\rm alg}\cap\mathbb Q=\mathbb Z\) under vanishing. In particular for squarefree \(N\) with integer constant, \(N\nmid C_0\) suffices. The claimed growing-clock range follows directly from (5). Finally a nonzero bare subtotal is nonzero at every nonzero real algebraic \(\alpha\) by the [FM-008 Lindemann–Weierstrass transfer](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences).

## Nonzero rational projection of the constant on all odd dimensions

Inside a common finite Galois extension, take the normalized trace to \(\mathbb Q\), i.e. the average of all field conjugates. For every \(b\ne0\), the rational projection of \(L_N(b,r_B)\) is nonnegative. Put \(g=\gcd(|b|,N)\), write \(u=(N/g)v\) in (2), and remove the gcd of the resulting quadratic coefficient with \(g\). This expresses (2) as a **positive integer** multiple of a primitive quadratic Gauss sum on an odd modulus \(l\). When \(l\) is a square the latter is \(+\sqrt l\) by the even prime-power recursion (including \(l=1\)). When \(l\) is nonsquare it belongs to \(\{\pm\sqrt l,\pm i\sqrt l\}\), all with rational trace zero, by (1)'s elementary Gauss evaluation. This proves the claimed sign without assigning every term a positive real value.

For a unit pattern with \(h\) charges of each sign and no neutrals, the sum of the cut weights \((|B|-1)!(2h-|B|-1)!\) with \(|b|=1\) is \((h!)^2\operatorname{Cat}_h\): orient to charge \(+1\), choose \(j+1\) positive and \(j\) negative marked blocks, \(0\le j<h\). The binomial choices times the two factorial weights divided by \((h!)^2\) give \(\operatorname{Cat}_j\operatorname{Cat}_{h-1-j}\); their sum is \(\operatorname{Cat}_h\). After dividing by \((2h-1)!\), this mass equals \(2h/(h+1)\). Adding \(s\) neutral blocks does not change the ratio with \((t-1)!\): the normalized cut weight is the beta integral \(\int_0^1 x^{|B|-1}(1-x)^{t-|B|-1}\,dx\); summing membership of all neutral blocks inserts \((x+1-x)^s=1\). Thus the rational projection of (4) multiplied by \((-1)^s\) is at least
\[
                              (t-1)!\,(h-1)/(h+1)>0 \quad (h\ge2).                         \tag{6}
\]
All patterns of a chosen neutral-count parity contribute the same strict sign to this rational projection, independently of time-slot incidence and all prime factors of \(N\). This proves the first assertion. Expression (6) is a statement about an auxiliary algebraic integer, not a physical sign estimate.

## Complete all-unit aggregate when small torsion has trivial quadratic phase

If \(\gcd(b,N)^2\mid N\) for \(1\le b\le m\), then every \(u\) in (2) has \(u^2=0\bmod N\); hence (2) equals \(\gcd(N,b)\) for \(b\ne0\). For \(2h\) distinct charged slots with no neutral blocks denote (4) by \(K_{h,N}\), now a positive integer for \(h\ge2\) and zero at \(h=1\). The value with every \(\gcd\) replaced by 1 is \((2h-1)!(H_h-1)\) over \(\mathbb Q\), as follows from the pure unit-count identity modulo all primes \(p>2h\) in the companion (the cut sum is an integer independent of the prime). The corrections of the actual gcds admit a sign-controlled generating function.

Use the functions \(J,B,G,W\) of [the aggregate residue proof](physical_native_aggregate_unit_charge_residue.md); let \(W_*(u)=(1-\sqrt{1-4u})/(1+\sqrt{1-4u})\), so \(W(t)=W_*(tB(t)^2)\) has nonnegative coefficients and linear coefficient 1. For pure charged labels divide cut weights by \((h!)^2\). A cut with oriented net \(b>0\) is uniquely oriented. At its first side the generating function of all possible counts with prescribed net \(b\) is the \(z^b\) coefficient of
\[
 -\log(1-\sqrt u(z+z^{-1})).
\]
Indeed \(i,j\) marked positive/negative labels give coefficient \((i+j-1)!/(i!j!)\) on \((\sqrt u)^{i+j}z^{i-j}\); the opposite side contributes its \(z^{-b}\) coefficient. The product at \(u^h\) restores all arrangements and both factorial weights divided by \((h!)^2\). Factoring \(1-\sqrt u(z+z^{-1})=c(1-wz)(1-w/z)\), \(c=(1+\sqrt{1-4u})/2\), \(w=\sqrt u/c\), gives both mode coefficients \(w^b/b\), hence their product \(W_*(u)^b/b^2\). Since \(\gcd(N,b)-1=\sum_{d|N,d|b,d\ge2}\varphi(d)\) for \(b\ne0\),
\[
 \sum_{h\ge1}\frac{K_{h,N}}{(h!)^2}u^h
   =G(u)+\sum_{\substack{d\mid N\\ d\ge2}}\frac{\varphi(d)}{d^2}\operatorname{Li}_2(W_*(u)^d)                           \tag{7}
\]
through degree \(m\). The integer \(N\) is fixed in (7); only \(d\le m\) can contribute.

We justify inclusion of *all* repetitions and neutral blocks, which cannot be discarded by nonvanishing of the maximal sector. For a unit pattern with \(2h\) charged blocks and \(s\) neutral blocks the binomial/beta integral above applies separately to cuts of each nonzero net \(b\), and the one-block term scales the same way. Hence its constant is \((-1)^s(2h)^{\overline{s}} K_{h,N}\), with superscript denoting a rising factorial. The number of equality patterns on two rooted \(m\)-words with these block counts is
\[
      \frac{(m!)^2}{(h!)^2s!}[t^{m-h}](J'(t))^{2h}(J(t)-1)^s.
\]
Temporarily assign distinct block names within the three charge types. At a charged block one side has \(a+1\) visits and the other \(a\); at an actual neutral block both visit equally and positively. The two multinomial weights then give the displayed coefficient after dividing by permutations within each charge type. Summing \((-1)^s(2h)^{\overline{s}}(J-1)^s/s!=J^{-2h}\) shows that the entire \(h\)-slice constant is
\[
          (m!)^2\frac{K_{h,N}}{(h!)^2}[t^{m-h}]B(t)^{2h}.
\]
By the Riccati sign lemma in the prime note this is nonzero for \(h\ge2\). At \(h=1\) the entire bare subtotal is zero by the dipole constraint. Substituting \(u=tB(t)^2\) in (7) gives the full true all-unit aggregate constant as \((m!)^2[t^m]\) of
\[
              G(tB^2)+\sum_{d\mid N,d\ge2}\frac{\varphi(d)}{d^2}\operatorname{Li}_2(W(t)^d).                                  \tag{8}
\]
The first term has strictly positive coefficients in each degree \(m\ge2\) by the analytic formal-series argument in the aggregate residue proof. Each correction is coefficientwise nonnegative because \(W(t)\) is. Thus the rational **integer** constant (sum (4) of actual patterns) is strictly positive even after summing opposite neutral-count parities. The argument in (3)–(5) now applies, proving the second assertion.
