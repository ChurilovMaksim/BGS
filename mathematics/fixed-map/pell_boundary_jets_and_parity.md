# The Pell linear response is an endpoint effect to all algebraic orders

Claim: **BGS-TRACE-387** (linear response companion).

Use the [strict boundary sign theorem](pell_strict_boundary_signs.md), in particular the actual periodic finite-fibre bare correlation $G_j$, the strict offset $\delta_{j,s}$, and $s=N\bmod r$. The conclusions below concern the **linear response at zero coupling**. They do not predict the sign of the fixed nonzero-coupling statistic in arbitrarily large dimension.

## Exponentially accurate arithmetic boundary expansion

Set $h=r/N$. If $p\ge2$ is an even integer, shifted Euler–Maclaurin and the exact zero period mean give
\[
 L_N=\frac{2}{N^3}\sum_{k=1}^{p}
  \frac{-h^{k-1}f^{(k-1)}(1)}{k!}
  \sum_{j=0}^{r-1} B_k(\delta_{j,s})G_j
   +O\!\left(\frac{r}{N^3h}(3h p^2)^p
             +\frac{\lambda^{-\lfloor N/2\rfloor}}{N^2}\right).      \tag{1}
\]
The shifted rule is applied only on the positive half-line at the strict lower endpoint; the upper endpoint is flat. The Fourier series of the periodic Bernoulli polynomial bounds its remainder by $h^{p-1}2\zeta(p)\|f^{(p)}\|_{L^1(1,2)}/(2\pi)^p$. The [original bump derivative estimate](pell_signed_full_band_edge_response.md) is $\|f^{(p)}\|_\infty\le C\,18^p(p!)^2$ with absolute $C$; $18/(2\pi)<3$. Finally $\sum|G_j|=O(r)$, since only $d=1,3$ contribute and $|G_j|\le278u_d^2$, and the nonperiodic displacement error costs $O(N\lambda^{-\lfloor N/2\rfloor})$ before scaling. This proves (1), with a constant independent of the order $p$ and the odd period $r$.

Choosing $p$ to be the largest even integer below $(12h)^{-1/2}$ leaves an error $O(N^{-2}\exp[-c\sqrt{N/r}])$. Thus the entire microscopic first derivative for the original mask up to a stretched-exponentially small error is encoded in the one-sided **lower** mask jet and finite, signed arithmetic Bernoulli sums. In particular replacing the mask by a Gevrey-two mask flat at both edges would eliminate its algebraic linear response. This last comparison changes the test, not the result for the specified strict mask.

## Keeping or discarding just the first sample really matters on actual prime fibres

For odd prime $r$, $u_r\equiv1\bmod r$: the real component of $(1+\sqrt2)^r$ modulo $r$ follows by the binomial theorem in $(\mathbb Z/r)[\sqrt2]$. Thus the difference in linear responses for $N\le m<2N$ and the original $N<m<2N$ is exactly $2f(1)G_N^{[N]}/N^3$, with native residue $j=1$.

At one step, $a=-2$, $b=-2$ and $a^2-2b^2=-4$, so the Gauss coefficient is $-1/4\bmod N$. Its normalized turn is $1/4-1/(4N)$ when $N\equiv1\bmod4$, and $3/4-1/(4N)$ when $N\equiv3\bmod4$. The Pell recurrence gives $u_r\equiv r\bmod4$ for odd $r$ (on odd indices $u_{r+4}=6u_{r+2}-u_r$, initialized at 1 and 7). The genuine finite displacement converges exponentially to its pure two ends, and the cosine loading there has $O(N^{-2})$ error from its limiting value. Hence
\[
 G_N^{[N]}=(-1)^{(r-1)/2}\,\frac{9\pi^2\sqrt2}{2000}+O(1/N)
 \quad\text{for odd prime periods }r\to\infty.                        \tag{2}
\]
Indeed $\sin[\pi(l^2-2k^2)/2]$ vanishes for $l=0$ and equals $(-1)^k$ for $l=\pm1$. Insert the raw real Fourier coefficients into the quadratic loading: the resulting integer sum of $4000\,\Re(g_{k,l})(6k^2+3l^2-8kl)(-1)^k$ on the two nonzero rows is exactly 288. This gives $288/(16\cdot4000)=9/2000$. The finite residue shift therefore cannot be uniformly ignored even at order $N^{-3}$ across the two endpoint conventions. Equation (2) is **not** a lower bound of this order for the specified strict window alone.

The entire Bernoulli primitive is not fixed by either $s$ or this endpoint parity. To give genuinely finite counterexamples for the original derivative itself, the same [rational replay](../../computations/verification/replay_pell_signed_boundary.py) proves, in units $Z_N=N^3L_N/(2f(1))$,
\[
 217.2930819<Z_{u_{19}}<217.3850762,\qquad
 -138.1223844<Z_{u_{103}}<-138.1223843,
\]
even though both prime periods are $3\bmod4$ and both $s=1$. At primes $29$ and $149$, both $1\bmod4$ with $s=1$, the signs are respectively negative and positive ($881.1960922<Z_{u_{149}}<881.1960923$). There is no general strict-boundary sign rule from the quartic class alone. All-odd control beyond (1) would require cancellation in the signed native inverse-phase sequence $-b[2(a^2-2b^2)]^{-1}\pmod{N/u_d}$ against the sawtooth, rather than a stronger unsigned short-return count.

The [Lean 4.33.1 certificate](../../formalization/Bgs/PellBoundaryGauss.lean) checks the general adjugate sign, the integer in (2), all 22 native lower residues, and every modular trace-superoperator phase at all three times modulo the actual $N=7$ period for every original mode (including aliases). It does not formalize the trigonometric enclosures, the Gevrey remainder, or the physical full-window signs.
