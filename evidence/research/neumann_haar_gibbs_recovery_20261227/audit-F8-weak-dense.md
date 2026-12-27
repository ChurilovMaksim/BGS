# Independent audit of the sharper F8 finite complete Haar-2 interval, literal levels 34–41

**Reviewed object.** Revised `F8_haar2_finite34_41.md`, SHA256 `aa57ffc9983c868f0c855b594765dfabc1e09f7943922207ddea591db9041ca1`, after replacing the p-adic logarithm by a finite character identity and correcting the coercivity constant. Same proof inputs F6/F7 and native repo conventions as my independent finite-level n34–36 audit.

**Verdict: PASS** for the strengthened finite theorem, including n37–41, with the explicit quantitative F7 full-cover hypotheses already checked. I find no failure of the new weighted completion layer, exact imprimitive stationary count, restricted additive sum-energy bound, complete crossed-pairing scope, or all-eight error margins. In a preliminary draft the weaker rounded \(\eta=.001\) only gave a lower .311836, not .312; this is corrected in the reviewed revision, using the proved \(\eta=.000943\) and yielding >.312. The new claim is not a consequence of extrapolating the previous worst-complete-sum or the asymptotic weak theorem outside their permitted ranges.

## 1. Exact finite lifted twist and discriminants

The fixed physical seed's two split coordinates are units; the exponent group has exact order \(P_s=5p^{s-1}\). The primitive subgroup \(\mu^5\) generates the entire principal unit group. For \(s\ge2,\ t=\lfloor s/2\rfloor,\ k=\lceil s/2\rceil\), let
\[
 \alpha=\big((\mu^5)^{p^{k-1}}-1\big)/p^k\bmod p^t .
\]
This is a unit by exact valuation-one lifting of \(\mu^5\). No p-adic logarithm assumption is needed: raising \((\mu^5)^{p^{k-1}}\) to b gives \(1+p^k\alpha b\pmod{p^s}\) because \(2k\ge s\). Hence for the exact exponent character \(\chi_h((\mu^5)^a)=e_{p^{s-1}}(ha)\) its restriction to \(1+p^k x\) equals \(e_{p^t}(h\alpha^{-1}x)\). This holds for all h, imprimitive or zero included; changing a representative preserves the finite character.

On each of the five disjoint principal cosets, split \(u=u_0+p^kx\), factor the original multiplicative twist as the fixed base value times \(\chi_h(u/u_0)\), and use the exact linear inverse expansion (quadratic term vanishes mod \(p^s\)). The inner phase is
\(e_{p^t}(x(A-B/u_0^2+c_h/u_0))\) with \(c_h=h\alpha^{-1}\pmod{p^t}\).
Thus stationarity is the actual quadratic \(Au_0^2+c_hu_0-B=0\bmod p^t\) and inner modulus at most \(p^t\); each root at precision t lifts at most \(p^{k-t}\) ways at precision k, giving \(|C(h)|/P_s\le(p/5)p^{-t}R_t(h)\). No multiplicative-coset multiplicity has been omitted: the five residue classes are disjoint, and the bound even permits all unit roots rather than restricting to those five residues.

If A is nonunit, B is unit, so any solution requires \(c_h\) unit and lifts as a unique simple root (otherwise none). For unit A complete the square. For discriminant valuation \(d<t\), odd d gives zero; even \(d=2v\) gives at most \(2p^v\) roots (unit square-root signs lift uniquely, p odd); valuation \(\ge t\) gives \(p^{\lfloor t/2\rfloor}\) roots. Thus \(R_t(h)\le2p^{d_h/2}\) with \(d_h=\min(t,\operatorname{val}_p(c_h^2+4AB))\) (use d=0 in nonunit-A case). This includes degenerate stationary points and yields (2) with factor 17. Counting the discriminant level \(d_h\ge j\) is a square congruence in h with right side \(-4AB\alpha^2\). If its right side is zero mod \(p^j\), one class mod \(p^{\lceil j/2\rceil}\) results; if nonzero with valuation \(2v<j\), at most two classes modulo \(p^{j-v}\), which is at least \(p^{\lceil j/2\rceil}\); otherwise empty. This is a deterministic constraint on every frequency interval, not equidistribution of completion characters.

## 2. Completion weights and genuine high-conductor estimate

For the **entire** length-L arc (also when \(L>P_s\) at low conductors) the exact Fourier expansion on the cyclic j-group has geometric weight
\(W(0)=1,\ W(h)\le\min(1,P/(2L|h|))\)
for nonzero centered h. One arithmetic class mod d has at most one chosen representative closest to zero; its weight is \(\le1\). All others on each side can be ordered with distances at least \((u-\tfrac12)d\). The sum of their reciprocal bounds on one side is \(\le d^{-1}(2+\log(2P))\), since the first term costs 2 and \(\sum_{u=2}^{K}(u-\tfrac12)^{-1}\le\int_1^K (x-\tfrac12)^{-1}dx\le\log(2P)\). The two sides and factor 1/2 give the stated \(1+[P/(Ld)](2+\log(2P))\), independent of any alignment between the class and zero.

The dominating expansion \(p^{d_h/2}\le\sum_{j=0}^t p^{j/2}1_{d_h\ge j}\) introduces no subtraction. For each j≥1 the two-class bound contributes at most \(2p^{j/2}+2(P/L)H_0\) because its actual modulus is at least \(p^{\lceil j/2\rceil}\), so the second weighted factor is at most one. For j=0 the cost is \(1+(P/L)H_0\). Summing the geometric series and using \(17(1+2/(1-p^{-1/2}))<58\) gives (3) exactly. This is a weighted-frequency argument and does **not** substitute a maximum complete-twist estimate into the whole harmonic sum; doing the latter would be too weak.

For the specified \(L=10^{42},12\le s\le41\), \(6\le t\le20\), \(P/p^t=5p^{s-1-t}\le5p^{20}\), and \(2+\log(2P)<160\). The exact common rational high cap is
\(58/p^3+17\cdot41\cdot5p^{20}\cdot160/10^{42}=.0009420047719225225\ldots<.000943\).
For \(s=2,\ldots,11\), the untwisted complete mean has at most two simple roots (both A,B units) or no roots otherwise, so \(\le17/41<.415\) suffices. For s=1 the preceding independent rational 1,680-case check applies to real means only. The contribution from the final incomplete period is \(\le2P_s/L\), tiny even for \(s=11\). Hence the uniform low real cap .84 is valid.

## 3. Restricted split sum-energy refinement and paired charts

F8 replaces the earlier difference-count energy proof by an equally valid sum count. Any \(u_1,u_2\) lie modulo p in the odd-order five-element subgroup, so \(d=u_1+u_2\) is a unit. Matching sum and inverse-sum determines product, forcing \((u_3-u_1)(u_3-u_2)=0\bmod p^n\). With \(v=\operatorname{val}_p(u_1-u_2)\) truncated at n, if \(2v<n\) one factor must have depth exceeding v, the other then has exactly v, and the first must have depth at least \(n-v\). When \(2v\ge n\), the root must lie in the common class mod \(p^{\lceil n/2\rceil}\): depth smaller than this is also smaller than v and gives both factors that same low valuation. Therefore at most two residue classes at depth \(n-\min(v,\lfloor n/2\rfloor)\), including the repeated-root case and identical first pairs. The finite exponent period at that depth gives at most \(1+L/P_{\rm depth}\) labels in each class. Counting exponent pairs divisible by \(P_j\) gives \(L+2L^2/P_j\), including equality. Expanding \(p^{\min(v,t_n)}\) by nonnegative layers and using \(\sqrt N<L\) in the given eight dimensions, the claimed sum is \(\le9nL^2\): indeed \(p/(p-1)=41/40\), \(p^j/P_j=p/5\), and \(1+41/40+2(p/5)\lfloor n/2\rfloor\le9n\). This establishes \(E^+\le2L^2+148 n L^3/N\). The same-side estimate then lives on N-dimensional relative-position Weyl blocks as in my prior exact n34–36 audit (central parameter 2 a unit because N is odd). Thus \(\mu=(2N/L^2+148n/L)^{1/4}<.000041\) for the entire claimed finite interval. Normalized whole tensor trace is not mistakenly used in place of the ordinary N-block trace.

The cross MUB is exactly unchanged from the prior audit: \(\mathrm{Swap}=N^{-1}\sum_w T_w\otimes T_w^*\) gives overlap modulus \(1/N\) between matched and crossed bases on each fixed total sector. This holds for every label including composite conductor, with no independent bases or averaging. For the enlarged low-conductor projector rank \(\le2p^{22}\), the off-diagonal recoupling norm is \(\le2p^{22}/N\) by the HS bound. Both invariant vectors must be excluded in the neutral sector because the simultaneous-zero coordinate contributes 2; the revised proof removes it in both charts explicitly. The crossed right action preserves the same total label and orthogonality between differing total labels after commuting with a single \(J_v\). No sectorwise bare stationary assumption is made. Consequently the corrected lower
\[
 4-8(.000943)-2(1+.84)(1+2p^{22}/N)-4(.000041)>.312
\]
is valid on the complete Haar complement.

## 4. All-eight finite near-kernel and decay checks

Use exact F7 constants \(I(g)\le2.00002c\), \(\delta\le4.2\beta^2\sqrt c\), and \(\varepsilon=10^{-6}c\beta^2\); the proof is explicitly allowed for arbitrarily small positive c and does not divide by an unknown tiny score. At literal \(N=p^n,\beta=N10^{-80}\), all \(34\le n\le41\) satisfy its weak-strength range \(|\beta|\le10^{-12}\), and the chosen \(c=.046\) for n34, \(c=2000/(\beta^2(5N/4))\) for later n are within \(0<c\le.046\). The true dominant ±7 coefficients transport on the full g, so the exact upper \((\sqrt{2.00002c/.405}+16.8L\beta^2\sqrt c)^2\) is <.228 in every row, contradicting >.312. Independent rational square-root guards yield the following approximate display (not used as rounded input):
\[
\begin{array}{c|c}
 n&\text{directed upper for the long Lie score}\\\hline
34&.2271627814715325\\
35&3.592906272470345\cdot10^{-6}\\
36&6.304327543412067\cdot10^{-11}\\
37&2.152312758148432\cdot10^{-11}\\
38&8.720234876556699\cdot10^{-10}\\
39&3.575270948769834\cdot10^{-8}\\
40&1.465861082812565\cdot10^{-6}\\
41&.000060100304395165
\end{array}
\]
Every complete resolvent outside the F7 radius is therefore bounded by \(1/\varepsilon\), and the full-cover Cauchy/partial-trace argument yields the true **operator trace norm** result at every h and m (my prior audit already checked the proof of that operator-valued identity). For n34 I independently sharpened even the audited draft's −515 arithmetic comparison: the prefactor is <\(4\cdot10^{280}\), \(\log_{10}4<.61\), \(\ln10<2.30259\), and the decay exponent at \(m_0-1\) is greater than \((516+280.61)\cdot2.30259\), giving <\(10^{-516}\). The rational lower log bound \(2.30258<\ln10\) and corresponding upper bound were both checked by elementary Taylor remainders. For n≥35 the prefactor simplifies identically to \(2.125\cdot10^6N^5<10^{337}\) uniformly through n41, and the decay exponent is \(2000-c\beta^2>868\cdot2.30259\); hence true error <\(10^{-531}\). In every row this proves the proposed <\(10^{-500}\) at all compatible decks and all \(m\ge5N/4\). It does not infer a rate for a conditional distribution at a distinguished x or zero characteristic.

## 5. Independent reproducibility and boundaries

The new standard-Python exact replay `audit-F8-weak-dense-replay.py` passed separately from the authors' programs: 1,200 exact phase-split edges at moduli \(41^s,\ 2\le s\le13\), of which 603 wrap; 45 discriminant fixtures with 660 total actual roots in the rare arithmetic classes; 9,644 arithmetic harmonic-weight class fixtures; 116,455 restricted sum-energy ordered pairs across 12 cases; the strict .312292 lower and every directed all-eight radial and decimal guard. The earlier finite MUB/relative-block, high-coalescent and F7 checks remain valid, with the identical physically defined unitary and same full-cover channel. These are arithmetic and finite-matrix *fixtures*, not direct diagonalization or numerical execution of the astronomical \(41^{41}\)-dimensional physical channel.

**Only this finite range through n=41 is audited here.** No use of the weak log theorem beyond scope, higher moment comparison, asymptotic fixed-coupling extrapolation, or claimed pin follows. The revised F8 proof is a rigorous new reconstruction based on the stated original physical inputs, not evidence that an earlier unavailable implementation used those exact arguments.
