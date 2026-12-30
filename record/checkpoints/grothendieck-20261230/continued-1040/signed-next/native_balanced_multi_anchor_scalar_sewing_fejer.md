# Actual physical balanced multi-anchor scalar sewing and extensive offshift interference

Use the literal fixed \(U=U_N\), with \(p_d=\operatorname{Tr}U^d\), \(p_0=N\). Use the actual complete coherent partition and geometric adjacency of the independently audited `native_old_corrected_geometric_adjacency_scalar_pair_survival.md`, Sections 1–2. No replacement of the physical matrix by a stochastic model is made.

Let \(A_i\) be the positive coherent effects, \(\sum A_i=I\), and define the physical two-copy monitored block
\[
 H_r=\left[\left(\sum_{a\sim b} A_a\otimes\bar A_b\right)
             (U\otimes\bar U)\right]^r .
\]
For \(r=\lceil C_D(\log N)^5\rceil\), the cited theorem gives
\[
 \|H_r-\Pi\|=O_D(N^{-D}),\qquad
 \Pi=|\Omega\rangle\langle\Omega|,\quad
 \Omega=N^{-1/2}\sum_i e_i\otimes\bar e_i,
 \tag{1}
\]
in operator norm, for each fixed desired exponent \(D\) with sufficiently large fixed \(C_D\). Here \(\Omega\) is basis-independent under the corresponding conjugate basis change.

**Theorem.** For fixed \(k\ge1\), let \(\sigma,\tau\in S_k\) be the chronological cyclic successor permutations on the first and second orbit respectively, and \(g_i,h_i\ge0\) the unmarked gap lengths after the \(i\)-th matched block. The actual physical two-orbit trace with these \(k\) separate matched blocks (no shared dates within either orbit) obeys
\[
 C_{\sigma,\tau}(g,h)
 =N^{-k}\prod_{c\in\mathrm{cyc}(\sigma^{-1}\tau)}
                  p_{\sum_{i\in c}(g_i-h_i)}
    +O_{D,k}(N^{-D}).
 \tag{2}
\]
The error is uniform over all gap lengths, with no restriction to proportional clocks. This is a physical matrix identity plus a norm estimate, not the analogous original uncorrected lifted trace statement. In particular at equal clocks \(m\ge 2r\), put \(L=m-2r+1\). Anchor the first matched blocks at time zero on both orbits and put the second matched blocks at times \(s,t\in[r,m-r]\). Write their actual complete physical marked pair trace as \(C_m(s,t)\). Then
\[
 \sum_{s,t=r}^{m-r} C_m(s,t)
 =F_L+O_D(m^2N^{-D}),\quad
 F_L=\frac1{N^2}\sum_{|d|<L}(L-|d|)|p_d|^2.
 \tag{3}
\]
The offshift subtotal is
\[
 \sum_{\substack{r\le s,t\le m-r\\s\ne t}} C_m(s,t)
  =F_L-L+O_D(m^2N^{-D})
  \ge L^2/N-L-O_D(m^2N^{-D}) .
 \tag{4}
\]
Here an inequality on a potentially complex subtotal means its real part. In the equal-clock symmetric sum, exchanging the two shores also shows it is real.

For any compact \(a\)-interval in \(0<a<\infty\), set \(x=e^{-a/N}\), \(\mu_N(a)=N^{-2}\sum_{d\ge1}x^d|p_d|^2\). The complete Abel sum is
\[
 \frac1{N^2}\sum_{m\ge2r}x^m
     \sum_{\substack{r\le s,t\le m-r\\s\ne t}}C_m(s,t)
 =\frac{2x^{2r}}{N^2(1-x)^2}\mu_N(a)+O_D(N^{1-D}).
 \tag{5}
\]
Thus a positive weighted macroscopic two-anchor offshift subtotal already captures the entire actual Abel energy (up to its explicit scale factor). There is no assumption concerning the value or boundedness of that energy.

## Proof of sewing

Label the matched block factors \(1,\ldots,k\) on the paired tensor space. Expand every \(H_r\) into the complete sum of local paired labels. Joining first-shore output \(i\) to input \(\sigma(i)\) with \(U^{g_i}\), and second-shore output \(i\) to input \(\tau(i)\) with \(\bar U^{h_i}\), exactly reproduces the specified trace product. Equivalently, on the \(2k\)-copy tensor space the sewing is a trace of \(H_r^{\otimes k}\) multiplied by the tensor gap unitaries and independent shore permutations. Those factors have norm one. The dimension is \(N^{2k}\), and \(\|H_r\|,\|\Pi\|\le1\). A telescope replacing each block by \(\Pi\) therefore costs at most \(kN^{2k}\|H_r-\Pi\|\), which is arbitrarily inverse-power by (1).

Now choose an orthonormal eigenbasis \(e_j\) with \(Ue_j=z_j e_j\). Write
\[
 \Pi=N^{-1}\sum_{a,b}|e_b\otimes\bar e_b\rangle
                         \langle e_a\otimes\bar e_a| .
\]
At block \(i\) denote input and output labels by \(a_i,b_i\). The first gap imposes \(b_i=a_{\sigma(i)}\), with weight \(z_{b_i}^{g_i}\); the second imposes \(b_i=a_{\tau(i)}\), with weight \(\bar z_{b_i}^{h_i}\). Eliminating the input labels gives \(b_i=b_{\sigma^{-1}\tau(i)}\). Thus each cycle independently contributes its trace of the summed signed gap lengths and a block factor \(N^{-1}\); this is exactly (2).

For \(k=2\), the only cyclic successor on either shore is \((12)\), so the cycle decomposition consists of two singletons. The gaps are \(s-r,m-s-r\) and \(t-r,m-t-r\), hence the product is \(p_{s-t}p_{t-s}=|p_{s-t}|^2\). Counting differences of two length-\(L\) integer intervals proves (3). The \(s=t\) terms have value \(1+O_D(N^{-D})\); this proves the equality in (4).

The nonnegative circular Fejer kernel identity in the actual eigenvalues gives
\[
 N^2 F_L=\sum_{j,l=1}^N\left|\sum_{v=0}^{L-1}(z_j\bar z_l)^v\right|^2
 \ge NL^2 .
\]
The diagonal \(j=l\) alone suffices, without simplicity or any presumed local spacing law. For \(m/N\to t_0>1\), this proves a lower bound \((t_0^2-t_0-o(1))N\) on the offshift subtotal.

Finally, absolute convergence follows from \(|p_d|\le N\) and the dimensional bounds for the physical sewn trace. For \(d\ne0\),
\[
 \sum_{L\ge1}x^{L}(L-|d|)_+
   =\frac{x^{|d|+1}}{(1-x)^2}.
\]
Since \(m=L+2r-1\), exchanging the nonnegative scalar sums proves (5). The summed uniform error is bounded by \(CN^{-D-2}\sum_{m\ge1}x^m m^2=O(N^{1-D})\). Constants are uniform for the indicated compact \(a\)-interval.

## All fixed orders: exactly summed cyclic anchor calendars

Fix \(\sigma=(1\,2\,\cdots\,k)\), and let \(\mathscr C_k\) be the class of \(k\)-cycles (for \(k=1\), just the identity). This specifies an anchored first matched block and labels the remaining first blocks in forward order. The second anchor is the matched block 1, and its remaining ordering is free; all such orderings are precisely the successors in \(\mathscr C_k\). For fugacities \(|x|,|y|<1\), define the absolutely convergent sum of physical intersections
\[
 \mathcal I_k(x,y)=\sum_{\tau\in\mathscr C_k}
       \sum_{g,h\in\mathbb Z_{\ge0}^k}
 x^{kr+\sum_i g_i} y^{kr+\sum_i h_i} C_{\sigma,\tau}(g,h).
\]
There are no coincident or overlapping starts on either shore. For \(|x|,|y|\le e^{-a/(2N)}\) with \(a\) in a fixed positive compact interval, the arbitrary-power error in (2) is still arbitrary-power after summing these calendars: each geometric factor costs at most \(O(N)\), there are \(2k\) factors, and \(k\) is fixed. Increasing the exponent used in (1), we obtain
\[
 \boxed{
 \mathcal I_k(x,y)=
 \frac{(xy)^{kr}(k-1)!}{N^k}
 \sum_{\ell=0}^{k-1}
 \frac{s_{(k-\ell,1^\ell)}(q_1,\ldots,q_N)}
                    {\binom{k-1}{\ell}}+O_{D,k}(N^{-D}),
 \qquad
 q_j=\frac1{(1-xz_j)(1-y\bar z_j)} .
 }\tag{6}
\]
To prove this, each cycle \(c\) in (2) gives, after summing its independent gap coordinates, precisely
\[
 \sum_{g_i,h_i\ge0,\ i\in c}
   x^{\sum_{i\in c}g_i} y^{\sum_{i\in c}h_i}
   p_{\sum_{i\in c}(g_i-h_i)}
 =\sum_{j=1}^N q_j^{|c|}.
\]
Thus the remaining symmetric function is
\(\sum_{\tau\in\mathscr C_k} p_{\mathrm{type}(\sigma^{-1}\tau)}(q)\),
where here \(p_\lambda(q)\) denotes the ordinary power-sum symmetric function indexed by a partition, not a quantum trace. The classical Frobenius character formula is
\(p_{\mathrm{type}(\pi)}=\sum_{\lambda\vdash k}\chi^\lambda(\pi)s_\lambda\).
The central class sum \(Z=\sum_{\tau\in\mathscr C_k}\tau\) acts in the irreducible representation of shape \(\lambda\) by the scalar
\((k-1)!\chi^\lambda((k))/f^\lambda\); this follows immediately by Schur's lemma and its trace. Taking the trace after multiplying by \(\sigma^{-1}\), whose character equals \(\chi^\lambda((k))\), proves that its contribution is
\((k-1)!\chi^\lambda((k))^2s_\lambda/f^\lambda\).
The classical Murnaghan--Nakayama rule for a single full cycle says this character is zero unless \(\lambda=(k-\ell,1^\ell)\), in which case it is \((-1)^\ell\) (the whole diagram must be one rim hook of height \(\ell+1\)); the hook-length formula gives \(f^\lambda=\binom{k-1}{\ell}\). This proves (6).

In particular, the same-clock Abel sum is obtained without any spectral or parameter averaging of the physical map. Set \(u=e^{-a/N}\), \(x=\sqrt u e^{i\theta}\), \(y=\sqrt u e^{-i\theta}\), and integrate (6) over the auxiliary generating variable \(\theta\), normalized by \(2\pi\). Coefficient orthogonality selects precisely the equal-clock terms. Now
\(q_j=|1-\sqrt u e^{i\theta}z_j|^{-2}>0\) on this integration contour, and therefore every Schur polynomial in (6) is nonnegative. The exact leading scalar same-clock intersection family is a positive linear combination of these hook-resolvent averages, with explicitly known constants and arbitrary-power errors for each fixed order. The \(k=2\) Fejer calculation above is the more explicit specialization.

This formula also exhibits a precise algebraic barrier to an immediate finite-rank alternating-calendar truncation. For \(k>N\), only hooks with \(\ell\ge N\) vanish by the number of variables. In particular \(s_{(k)}=h_k(q)>0\) at the equal-clock contour for **every** \(k\), and all surviving terms have the same positive sign. The permutation sum over cyclic successor orders is not the signed full permutation sum defining an exterior power. Inserting a sign by order of intersection would alternate entire positive hook combinations, but it does not turn the individual cyclic sum into an exterior power. Moreover (6) is only a fixed-order estimate; there is no control uniform for \(k\) as large as the admissible number of disjoint calendar blocks, and the complete intersection expansion also contains overlaps. These observations prevent deducing a finite-rank saturation or an inclusion-exclusion closure merely from (6).

## Scope

All matches are between the actual physical marked matrix words with independently summed labels at each of these **disjoint** dates. This computes a complete *ordered balanced intersection subtotal*, not a union of arbitrary overlapping matches. Translating the first two anchors independently over all \(m\) rooted dates on each shore multiplies the equal-clock ordered subtotal by \(m^2\), by exact cyclic trace symmetry (if unordered event pairs are desired one must divide by two). In particular multiplying by a number of starts cannot be justified for an unsigned probability; the identity concerns the actual signed trace.

The offshift condition \(s\ne t\) is a difference of **relative alignment shifts**; it is not itself a condition of distinct geometric primitive orbits. This result rules out blanket deletion of all balanced two-anchor intersections in the physical signed partition. It does not evaluate higher overlapping terms or establish a signed inclusion-exclusion truncation. In fact (5) shows that the balanced two-anchor kernel already carries the unknown full positive Abel statistic, so positivity of this kernel alone cannot determine it. The original uncorrected graph lifted monitor has an \(O(r/N)\) scalar projection/return comparison, not the arbitrary-power comparison (1); summing that crude error over polynomially many anchors would swamp (4) or (5). No such lifted aggregate, canonical deficit, \(O(1)\) bound on \(\mu_N\), or BGS conclusion is asserted.

