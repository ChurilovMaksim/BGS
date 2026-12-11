# The entire native nonzero unit-only coherent sum has a positive integer obstruction

**BGS-TRACE-462 (scoped).**

In the notation of [the prime unit-charge theorem](physical_native_prime_unit_charge_nonvanishing.md), let \(S_{\rm one}(\alpha)=\sum_{h=1}^m S_{\mathcal D_{m,h}}(\alpha)\): all occupation-difference vectors whose nonzero entries are precisely \(\pm1\), **summed coherently over every allowed number of unit discrepancies**, and no zero-charge term. This is the original signed subtotal, multiplied by \(p^m\). Arbitrary common visits are allowed. A statement that each slice is usually nonzero does not establish that their sum is ever nonzero.

There is an explicit **positive integer** \(R_m\) for every \(m\ge2\), independent of dimension, such that for every prime \(p>2m\),
\[
 S_{\rm one}(0)/p\equiv R_m\pmod{1-\zeta_p},\qquad
       p\nmid R_m\quad\Longrightarrow\quad S_{\rm one}(p10^{-80})\ne0.                 \tag{1}
\]
For \(m=2,3,4,5,6\) the integers are \(3,46,1884,112796,10229220\). The implication is exact for every nonzero real algebraic kick (not a continuity assertion at zero). The integer is a residue certificate, **not the original physical subtotal**, and its positivity says nothing about the sign or asymptotic size of that subtotal.

Two unconditional ranges follow from \(0<R_m\le H_m(2m)^{2m+1}\), where \(H_m\) here is the ordinary rational harmonic number. First, for every sufficiently large prime \(p\) and **every** clock \(2\le m\le(1/2-\epsilon)\log p/\log\log p\), the physical subtotal does not vanish. Second, for primes \(p\in[P,2P]\) and clocks \(2\le m\le M\), \(2M<P\), the fraction of potentially exceptional (prime,clock) pairs is \(O(M\log(2M)/P)\). In particular nonvanishing has density one whenever \(M=o(P/\log P)\), including all fixed powers \(P^{1-\epsilon}\). By Markov's inequality, when this bound tends to zero, the fraction of failed clock certificates tends to zero for a set of primes of relative density one within each dyadic interval. This latter averaging counts exact nonzero certificates; it is not averaging observables or producing a form-factor limit. It does not cover the full aggregate at fixed positive Heisenberg density. The density-one half-Heisenberg result for the *maximal* slice remains separate.

## Exact generating function

Summing (5) of the companion over \(1\le h\le m\), valid modulo every \(p>2m\), gives
\[
 R_m=(m!)^2[t^m]G\bigl(tB(t)^2\bigr),\quad
 B=J'/J,\quad J(t)=\sum_{n\ge0}t^n/(n!)^2,\quad
 G(u)=\sum_{h\ge1}\frac{\binom{2h}h}{2h}(H_h-1)u^h.                                    \tag{2}
\]
The individual substitution terms need not have the same sign. To see the rational expression is an integer, use instead the sum, over exact equality patterns of \(2m\) labeled time slots that realize a nonzero unit-only charge, of \((-1)^{t-2h}(t-1)!(H_h-1)\). Here \(t\) is the number of blocks and \(2h\le t\) the number of charged ones. Each summand is an integer because \(j\le h\) divides \((t-1)!\). Every such pattern has the displayed residue for every \(p>2m\) by the companion. This integer and the rational expression (2) agree mod infinitely many primes (at which its denominators are units), so are equal as rational numbers. The absolute-value bound is immediate: \(t!\) times the number of set partitions of \(2m\) slots into \(t\) blocks counts surjections onto \(t\) labels and is at most \(t^{2m}\). Summing over \(t\le2m\) and bounding \(|H_h-1|\le H_m\) gives the advertised height. For \(R_m\ne0\) there are at most \(\log R_m/\log P=O(m\log(2m)/\log P)\) prime divisors at least \(P\). Summing over \(m\), then using the prime number theorem for \([P,2P]\), proves the prime-clock density statement.

## Why the whole integer is positive

All statements below are exact identities of rational formal power series about zero. Define
\[
 D=J^2-4t(J')^2=1-\sum_{n\ge1}\frac{3n-1}{n+1}\binom{2n}n\frac{t^n}{(n!)^2},\qquad
 W=\frac{J-\sqrt D}{J+\sqrt D},\qquad X=1-(J+\sqrt D)/2 .                               \tag{3}
\]
The formula for \(D\) follows by Vandermonde convolution: the degree \(n\) coefficients of \(J^2\) and \(t(J')^2\), multiplied by \((n!)^2\), are \(\binom{2n}n\) and \(\binom{2n}{n-1}\), respectively. The coefficients of \(-\sqrt D\) at positive degrees are positive; they are at least \(-[t^n]D/2\) by expanding \(\sqrt{1-v}\) with nonnegative \(v=1-D\). This lower bound is \(\ge[t^n]J\) for \(n\ge1\), with equality only at \(n=1\). Hence \(X\) is coefficientwise nonnegative and \(X(0)=0\). Thus \(W\) has nonnegative coefficients and \([t]W=1\), since its numerator does, apart from its vanishing constant, and its denominator is \(2(1-X)\).

The stronger assertion \([t^n]\log(1+W)>0\) holds for all \(n\ge1\). Indeed \(\log(1+W)=\log J-\log(1-X)\). The Riccati recurrence in the companion gives \([t^n]\log J=(-1)^{n-1}b_{n-1}/n\) where \(0<b_k\le1\); induct on \((k+1)b_k=\sum_{i+j=k-1}b_i b_j\). Odd coefficients already have the correct sign. At \(n=2\), \([t^2]X=3/4\). At even \(n\ge4\), use the single linear term \(2t\) in \(v=1-D\) in the expansion of \(1-\sqrt{1-v}\). This gives
\[
 [t^n]X\ \ge\ \tfrac12\left(2^{1-n}\operatorname{Cat}_{n-1}-(n!)^{-2}\right)>1/n.
\]
Indeed \(2^{1-n}\operatorname{Cat}_{n-1}\ge5/8\) for \(n\ge4\) by the Catalan ratio, and \((n!)^{-2}\le1/576\). Finally \(-\log(1-X)\) dominates \(X\) coefficientwise. This proves the claimed log positivity at every degree.

Set \(u=tB^2=W/(1+W)^2\). For a free variable \(u\), put \(b=\sqrt{1-4u}\). The central binomial generating function and the harmonic identity give
\[
 \sum_{h\ge1}\binom{2h}h H_h u^h=\frac2b\log\frac{1+b}{2b}.
\]
One proof is to integrate \(((1-4u)^{-1/2}-(1-4us)^{-1/2})/(1-s)\) on \(0\le s\le1\) using \(v=\sqrt{1-4us}\); the integral becomes \((2/b)\int_b^1dv/(v+b)\). It holds analytically near zero and hence as formal series. On substituting \(b=(1-W)/(1+W)\), this yields
\[
 G(u)=\operatorname{Li}_2(W)-\log(1+W),\qquad
 (1+W)\frac{dG}{dW}=\sum_{k\ge1}\left(\frac1k+\frac1{k+1}\right)W^k .                 \tag{4}
\]
For example differentiate (2), multiply by \(2u\), and use \(d\log u/dW=(1-W)/(W(1+W))\); the zero constants fix the integral. The second identity gives the derivative with respect to \(t\) as the product of \(d\log(1+W(t))/dt\) and the displayed positive series in \(W(t)\). The first factor has positive constant term and is coefficientwise positive; the second has strictly positive coefficients in each degree \(\ge1\) since \([t]W=1\). Thus \([t^m]G(tB^2)>0\) for every \(m\ge2\), proving the claim. The first coefficient \(m=1\) is zero, consistently with the exact dipole selection rule.
