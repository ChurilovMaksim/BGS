# Independent audit: native quotient-coset offset cancellation

**PASS on exact source** `e33699b2ae3c36e957e3226bcc0ec4efdcc796e55dfbd625c1f38aa257222689` (`native_quotient_offset_network_cancellation.md`). No mathematical blocker found. Scope remains one selected coarse coset per clock, not the unmarked sum or geometric distinctness.

## Analytic review

- Character restriction to the basis-carrier subgroup sends the annihilator of K exactly onto the annihilator of its intersection with that subgroup. Extension by triviality on K is well-defined precisely because the restricted character kills the intersection, and the extension theorem applies thereafter. Uniform finite-group fibres and the unimodular basis map give the stated index; the Cauchy square root of the two indices is correct. There is no assumed independence on the smaller image.
- Both the hidden-vs-basis intersection and hidden-source kernel use the original all-other-slot product, which annihilates all other input roots by their own clock. Each chosen hidden coordinate has nonzero integer row coefficient and lies in the claimed bounded kernel; the integer monic Bezout factor replacement is valid on its own fixed group. Counting any representing hidden tuples gives the stated upper bound with possible nonunique representations, not an injectivity claim.
- A visible isolated slot remains whenever any slot is isolated. The coset slack has a hidden-root expression, and every hidden slot is different from the visible index, so the same product kills it as well. The affine restricted fibre bound is exact. The extra intersection loss has the exponent H(s−1)δ|F| after taking the geometric mean of the two bounds; the one restricted slot costs an additional H(s−1)δ and gains (H−κ)a0/2. With |F|≤q the chosen δ yields the claimed strict margin. Invoking a small L2 in a basis and a small sup outside it both improve the bound.
- If no isolate exists, F is empty. Connected components of the gcd graph are parametrized by one integer clock plus the finitely many bounded ratio labels on tree edges. The count O(N^floor(s/2)) follows. Generic all-isolated count is also correct: each edge fixes a bounded ratio with O(N^(s−1)) tuples, followed by a fixed union over pairs.
- For fully hidden nonbasis slots on generic clocks, the full finite hidden map has fibres of the kernel size, so the source size divided by the kernel size gives the image lower bound even though the carrier may have giant LCM. On primitive hidden supports each fibre has at most that same size. Fixing an actually feasible visible tuple, all hidden root choices remain in the coset and generate that many distinct fine offsets; this is a count of feasible root selections, not a claim about nonzero signed scalar subtotals. Primitive counts are comparable to D_m by proper-divisor count. The exponent in (6) is strictly positive by the chosen δ. No hidden assumption about the signed root sums was used.

## Independent verification receipt

Verified exact maintained script SHA `aac063d9001dd24f7d46f7072b82d444d9e8779fe1734978b372ef8f2d595660`, stdout SHA `a8817be003abfd07a88a7f551649616e43128eb68f8984185a00e036a49ae4c6`: rerun exit 0, 28 quotient Fourier controls including heterogeneous subgroup indices and 168 toral coset fibre checks, 28 grid cases. The script's Fourier check is floating complex numerical arithmetic as advertised; the finite subgroup enumerations/cardinalities are exact. `python -O` correctly rejects with the repository's exact assertion-policy message.

Lean `NativeQuotientOffsetNetworkFinite.lean` SHA `37ec38fcfb51eed206cccc203e0936c6b92cf399ec428e27e0d06fc23bb94a64`, output SHA `68935004948260a0cd7ef1bb1772c6846629168d4d293cc052c579b63f55485a`: independently compiled using Lean 4.33.1; all six printed theorems use only stated standard axioms (or none), no sorryAx. The finite inequalities are truthfully marked as algebraic kernels, not a claimed formalization of the W6 analysis.

Additional independent controls (separate direct implementation using exact adjugate-generated full toral kernels rather than a coarse grid, and integer Gaussian Fourier arithmetic):

```
actual roots (3, 4, 1, 2) |K| 32 kernel 4 primitive accessible offsets 28 primitive choices 112
actual roots (2, 3, 1, 4) |K| 128 kernel 36 primitive accessible offsets 128 primitive choices 4480
actual roots (1, 3, 2, 4) |K| 128 kernel 288 primitive accessible offsets 128 primitive choices 31360
actual toral fibre controls 18
independent exact Gaussian-integer coset Fourier/bounds 27
```

Each full-root check verified exact image×kernel cardinality, primitive-accessible count≥primitive-source count/kernel size, hidden-vs-basis kernel membership and count, and visible affine annihilator constancy. The extra 27 Gaussian integer cases independently checked exact Fourier identity after denominator clearing and the squared product of intersection indices and root L2/sup factors. These finite controls do not establish the analytic pressure input or asymptotic independent clock counts; those were reviewed analytically above. No errors found.
