# Companion: exact variance of the native full-band bare susceptibility

This is a **separate** statement about the derivative at \(s=0\) and its ensemble of arithmetic conjugates, not an estimate of the physical \(s=10^{-80}N\) canonical statistic. For \(C_g(s)\) and the raw data as in galois-all-twists.md, \(N=41^n\), the mean of \(C'_g(0)\) is zero by \(g\leftrightarrow-g\), and
\[
 N\,\mathbb E_{g\in G}|C'_g(0)|^2
  = \frac{59900589744625236937009602388}{74080521865069450785470703125}
       + O(N^{-1/4}).
\]
The limiting constant is approximately \(0.8085875779024397\). The derivative with respect to the unscaled coupling \(\tau\) is \(N\) times this \(s\)-derivative. No form of Taylor extrapolation in dimension is used.

**Exact Fourier identity.** Extend the function of §6 to the whole unit circle by
\[
 h(x)=\sum_{q\in\mathbb Z} (5/41)(q+x)\,w((5/41)(q+x)),\quad
 \eta(x)=h(x)-h(-x),\quad b(x)=\eta(x)-41^{-1}\sum_{a=0}^{40}\eta(x+a/41).
\]
It is continuous, piecewise cubic, and its derivative is piecewise smooth with finite variation; \(\hat b(0)=0\), \(\hat b(k)=O((1+|k|)^{-2})\) by two distributional integrations by parts. Let \(\Pi\) average coefficient vectors on the last-digit fibers mod \(N/41\). Subtracting the Fourier contribution of indices divisible by 41 from that of the full cyclic group gives
\[
 \mathbb E_{g\in G}|\mathrm{ev}(P_g w_0)|^2
     = {N\over\varphi(N)}\|(I-\Pi)w_0\|_{\ell^2(G,{\rm counting})}^2 .
\]
All \(P_j\) commute with \(\Pi\). The odd vector \(v\) from §6 satisfies \(v_\perp=(I-\Pi)v=N b(a/T)\) at \(k=\kappa_a\) (\(5\nmid a\)), and zero elsewhere. Consequently the requested scaled variance is
\[
 {N\over\varphi(N)}N^{-3}\left\|\sum_{j\in E}d_j P_j v_\perp\right\|_2^2 .
 \tag{A}
\]
The diagonal normalized norm satisfies \(N^{-3}\|v_\perp\|_2^2=(4/41)\int_0^1 b^2+O(N^{-1})\) by residue-class Riemann sums and Lipschitz regularity. It remains to justify the off-diagonal cancellation; equalities of residues dictate which pairs are even possible, but are not enough by themselves.

**Cross terms.** Fix distinct \(j,i\in E\) and \(t=j/i\). These fixed rational numbers are units at \(p=41\) and \(t\ne\pm1\). A nonzero cross term pairs \((a,a')\) with \(\kappa_{a'}=t\kappa_a\). Split by residues \(a=a_0+5k,\ a'=a'_0+5k'\) with \(1\le a_0,a'_0\le4\) and \(k,k'\bmod P=p^{n-1}\). If the two corresponding \(\kappa\) classes fail to match mod 41 the sector is empty. Otherwise \(k\mapsto k'\) is a permutation of this range: \(\kappa\) bijects each residue sector mod 5 with the corresponding complete unit class mod 41 by the known order of \(\lambda\). Write \(X=\lambda^a\). Algebraically the pairing is equivalent to
\[
 \lambda^{a'}=R_t(X)=\frac{(t+1)X+(t-1)}{(t-1)X+(t+1)},\qquad
 D_t(X)=\frac{XR_t'(X)}{R_t(X)}
   =\frac{4tX}{((t-1)X+t+1)((t+1)X+t-1)} .
\]
All displayed denominators and \(R_t(X)\) are units on a matching sector. No algorithm to recover an unknown exponent is required or implied.

For integer Fourier modes \(\alpha\ne0,\beta\ne0\), average \(\exp(2\pi i(\alpha k+\beta k')/P)\) over \(k\bmod P\). Set \(h_*=\lfloor n/2\rfloor,\ d=p^{n-1-h_*}\). Partition the inputs into \(k+ud\), \(u\bmod p^{h_*}\). Since \(v_p(\lambda^{5d}-1)=n-h_*\), write \(\lambda^{5d}=1+\xi p^{n-h_*}\) with \(\xi\) a unit. The input \(X\) therefore gains the factor \(1+\xi u p^{n-h_*}\bmod p^n\). The binomial terms and the Taylor error of the rational function past first order vanish since \(2(n-h_*)\ge n\). Its image gains \(1+\xi D_t(X)u p^{n-h_*}\). The output index on this fiber changes from \(k'\) to \(k'+D_t(X)ud\bmod P\), as seen by applying the same known power of \(\lambda^5\) and using its order. Summing over \(u\) annihilates the fiber unless
\[
 \alpha((t-1)X+t+1)((t+1)X+t-1)+4\beta tX\equiv0\pmod{p^{h_*}}.       \tag{B}
\]
The initial \(X\bmod p^{h_*}\) is uniform on the fixed unit residue class because \(n-1-h_*\ge h_*-1\) and the order of \(\lambda^5\) mod \(p^{h_*}\) is \(p^{h_*-1}\). The polynomial in (B) has degree two and leading coefficient \(\alpha(t^2-1)\ne0\). Put \(v=v_p(\alpha(t^2-1))\). In a splitting extension, its factorization implies that any solution lies at valuation distance at least \((h_*-v)/2\) from one of its two roots. A ball of that radius contains integers in at most one class mod \(p^{\lceil(h_*-v)/2\rceil}\) when \(h_*>v\), by the ultrametric inequality; otherwise use the trivial bound. Thus the original normalized exponential sum is bounded by
\[
 C_t\,|\alpha|^{1/2} N^{-1/4},
\]
independent of \(\beta\): \(p^{v_p(\alpha)}\le|\alpha|\), and passage to the initial residue class costs at most \(p\). This estimate uses no equidistribution assumption or exchange of growing moment orders. Since \(\sum|\hat b(k)|\sqrt{|k|}<\infty\) and \(\sum|\hat b(k)|<\infty\), it follows that the cross average of \(b(a/T)b(a'/T)\) on each matching sector is \(O_t(N^{-1/4})\); the fixed additive offsets \(a_0/T,a'_0/T\) only affect unit Fourier phases. There are finitely many sectors and harmonic pairs.

Substitute these bounds in (A). The limiting value is \(B\,\sum_{j\in E}d_j^2/10\), \(B=\int_0^1 b(x)^2\,dx\), using \((N/\varphi(N))(4/41)=1/10\). The seven coefficients give \(\sum d_j^2=825054/10^6\). The exact integral is
\[
 B=\frac{27879176953188628845883648}{2844692039618666910162075}.
\]
It is positive also without computation by the nonconstant cubic in §6. To reproduce the rational value, all knots of \(b\) are on the grid \((1/820)\mathbb Z\): the raw folds have knots at translates and reflections of \(1/4,3/10,7/20\), and the shifts add multiples of \(1/41\). Its square is a polynomial of degree at most six on each interval. Integrate exactly at the seven equidistant Newton–Cotes nodes using weights \((41,216,27,272,27,216,41)/840\); the accompanying script checks exactness on each monomial up to degree seven using integer/Fraction arithmetic. The independent exact finite Fourier sums at \(n=2,3\) give the scaled variances \(0.8087488958640\) and \(0.8085886138553\); these checks are not substituted for the proof.
