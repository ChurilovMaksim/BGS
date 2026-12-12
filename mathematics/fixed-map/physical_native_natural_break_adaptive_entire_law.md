# Entire minimum-break resummation and a growing fugacity disk

12 December 2026. **Working proof for independent audit.** Combine the two independent all-rank arguments **bgs_20261212_dense_phase_analytic_run_law.md** (H) and **bgs_20261212_dense_phase_all_run_fugacity.md** (F), using the notation and genuine area/sector inputs there and in N and R. Neither H nor F alone assumes the result below. This argument uses two opposite exponential moments of the *same* chosen minimal alignment. The observable itself is unchanged.

## W1. Result

Keep \(E,b(E),U_k,T_k,H_{r,N}\) as in H at any fixed \(R>0\), with physical incidence radius \(R/\sqrt N\). Let \(\mathcal H_r(t)\) be the entire right side of H10, with \(h\in\{0,1,2,3\}\) congruent to \(-r\bmod4\). Then for every fixed \(0\le a<1/4\),
\[
 \boxed{
 \sup_{|t|\le(\log m)^a}
 \left|N^{h/2} H_{r,N}(t)-\mathcal H_r(t)\right|
                      \le m^{-1/2+o(1)} .
 } \tag{W1}
\]
This holds for the signed and the absolute series with their respective constants, and for distinct primitive orbits with their respective constant-term conventions. In particular there is **locally uniform convergence on the entire complex plane**, including all derivatives on fixed compact sets. In the unprojected H2 the corresponding error is \(m^{-1/2+o(1)}\) on the same disks. The fugacity of a break is still \(t\sqrt N/m\), of order at most \(m^{-1/2}(\log m)^a\) here; there is no passage to unit fugacity.

We prove the quantitative bound with the coefficient estimates below. The weaker conclusion of entire convergence alone needs only the opposite moment estimates in W2–W4, H5 and the fixed-k coefficient limits.

## W2. A positive slack moment from the bridge method

For every contributing pair at rank k choose one minimal alignment, with no dependence on t. Write \(\Phi_i\) for the true unstable expansion along its ith source string, and set
\[
 G_0=\log m,\quad R_0=\log(\sqrt N/R)=G_0/2+O(1),\qquad
 \Delta=\sum_i(R_0-\Phi_i)_+ .
\]
For \(k\ge m^{1/3}\), the proof of F §§F3–F6 gives
\[
     \sum_{b(E)=k} |\beta(x)\beta(y)|\, e^{\lambda\Delta}
                         \le C_\lambda^k\,m^{k/2} \tag{W2}
\]
for any fixed \(0<\lambda<2/3\); for \(k\ge\sqrt m\) it holds for every fixed \(0<\lambda<1\). Here is precise bookkeeping of the additional weight. The same F proof applies with \(R_0\) as just defined: \(m\asymp e^{2R_0}\) and the alignment error per string is \(O(e^{-R_0})\). Use letters of F only within this section (in particular h there counts long strings).

If there are no long strings, the total expansion of y is at most \(kR_0-\Delta+C k\) by F3. Split into the integer parts of \(\Delta\), and use F3.4 for the number of possible actual target roots. Multiplying by \(e^{\lambda\Delta}\) leaves a summable geometric series. If there are long strings, \(\Delta\le \sum b_i\) with the F5 slack integers, since on a nonempty source gap \(b_i=\lfloor s_i+\Delta_i\rfloor\ge\Delta_i\). Choose \(\lambda<\lambda'<2/3\), or \(\lambda<\lambda'<1\) for \(k\ge\sqrt m\). In F6 retain \(e^{-\lambda' b'_i}\) instead of \(e^{-b'_i/2}\):
* Kept small edges already have \(e^{-b'_i}\) up to \(C^{s'_i+1}\). Empty edges have zero slack.
* On a large edge \(s'_i\ge2\). For \(H_i\ge2R_0\) the normalized exponent is \(-R_0+s'_i-b'_i\). For \(R_0+1<H_i<2R_0\) it is \(-(s'_i-1)R_0\), and \(b'_i\le(s'_i-1)(R_0+1)\). Either way the factor \(C(1+H_i)\) of F8 is absorbed by \(C_{\lambda'}^{s'_i+1}\), with the claimed slack left.
* For each dropped nonempty small edge use
\[
         (1-s'_i)R_0+\lambda'b'_i
             \le \lambda'R_0+\lambda's'_i
\]
by \(b'_i\le s'_i(R_0+1)\), \(s'_i\ge1\). The resulting \(e^{\lambda'R_0}\) per such cycle changes the first exponential in F10 to \(\exp(C m^{\lambda'/2})\), still \(\le C^k\) in the stated ranges. Empty cycles retain the same F10 bounds.
Finally \(\sum b_i\le\sum b'_i+Ck\) by F5, so multiplying by \(e^{\lambda\Delta}\) leaves \(C^k e^{-c\sum(b_i+b'_i)}\) for some \(c>0\). Both slack lists still sum at constant cost per gap. All upper counts are valid for the one chosen alignment per pair: in particular a target counted by a coarse bridge code is weighted by the same upper bound on the chosen slack for that profile. This proves W2.

## W3. Chronological moment with adaptive inter-cut lengths

The opposite estimate, for any fixed \(\gamma>1\), is
\[
 \sum_{b(E)=k} |\beta(x)\beta(y)|\,e^{-\gamma\Delta}
 \le C_\gamma^k m^{k/2}
        \left[\max\!\left(k^{-1/2},\sqrt{k/m}\right)\right]^k
                    \qquad(k\ge m^{1/3}). \tag{W3}
\]
We explain carefully why the chronological H4 bound can sum over unknown short durations **without a logarithmic factor**.

Use \(T=G_0\) in H4. Call a gap saturated if its expansion \(\Phi_i\ge T\). For each saturated gap prescribe its ordinary positive length. For each other gap prescribe only the bin \(j_i=\lfloor\Phi_i\rfloor<T\), not its ordinary length. In chronological order fix which gap has which prescription, the first cut, the permutation and the orientation convention. Denote by L the number of saturated gaps, \(s=k-L\), and by p the number of permutation cycles. For this data the H4 upper bound \(m^C C^k e^{Tp}\) still holds for the **sum over all compatible length lists** subject to their prescribed bins and lengths, including H3 tests and the tilt of H4.

Indeed work with the same stationary prefix calculation and the same notation \(a',a,e',b(a),e(a),V\) as in H §H2. Require for a variable next cut a that
\[
                 |V(a',a)-j_i|\le C_0
\]
with a fixed enlargement to include transferred orbit segments. This is known at the new prefix. Since \(V(a',a)\) increases by at least \(\log5\) per date, a first occurrence of a permutation cycle costs at most \(C e^T\) after summing a, even if the length is variable. For a constrained occurrence the previous comparison center and the earlier prefix are fixed. The H4 tilted conditional estimate for **one** a used a factor \(\le C e^T\) times the stationary measure of eligible centered words, each implying membership in a fixed ball of radius \(Cd e^{-T/2}\) at a. For \(a\le e'\), the previous prefix allows only \(O(1)\) such a by the bin condition. For \(a>e'\), use additionally the necessary condition
\[
              S_{e',a}\phi=j_i-T/2+O(1) . \tag{W4}
\]
This follows from the preceding prefix expansion \(S_{a',e'}\phi=T/2+O(1)\) and the bin. For every candidate \([b(a),e(a))\)-word retained in the H4 estimate, W4 still holds (with a fixed further enlargement) on **its stationary cylinder alone**. If \(b(a)\le e'\), this is bounded distortion on a subinterval of that word. Otherwise \(b(a)-e'=O(1)\), since \(S_{b(a),a}\phi=T/2+O(1)\) and \(j_i\le T\); the missing bounded number of initial terms is harmless.

Shift each stationary measure to put the current center a at zero. For any fixed shifted sequence, W4 now reads
\[
            S_{-(a-e'),0}\phi=j_i-T/2+O(1).
\]
By strict growth backwards, at most a constant number of candidate a satisfy it. At each such a the centered stopping words are disjoint, and the ball test has the same fixed enlarged center and radius for all a. Therefore the sum of their stationary probabilities is at most \(C d^2 e^{-T}\), just as for one prescribed a. This cancels \(C e^T\) and proves the required one-step bound.

To iterate, sum conditional expectations over all allowed next prefixes and apply the remaining-step bound separately to each continuation. Even if two admissible choices of a in different summands define overlapping future cylinders, we are taking a **positive sum** over paths; prefix conditioning is done afresh on each path. Drop any future consistency tests until their dates are reached. The last closing gap to the first cut has at most one possible length after the other cuts are exposed, and its tilt \(e^T\) was allowed for the first root. The H4 dyadic nearest-cycle estimate and the extension or padding comparison to actual periodic sources are unchanged. Thus the adaptive summed H4 estimate follows.

For fixed prescriptions the tilted exponent is at least \(TL+\sum_{\rm unsat} j_i\), while \(\Delta\ge\sum_{\rm unsat}(R_0-j_i-1)_+\). Summing the bin list at the opposite tilt uses
\[
 \sum_{0\le j<T}\exp[-j-\gamma(R_0-j-1)_+]
                      \le C_\gamma e^{-R_0}. \tag{W5}
\]
This is the sum of two geometric tails about \(R_0\); here \(\gamma>1\) is important. The saturated ordinary lengths with total at most m have at most \(m^L/L!\) choices. Use \(2^k k!/p!\) permutations, at most \(2^k\) saturation patterns, polynomially many source and target origins, and H3. Thus the bound before normalization is
\[
 m^C C_\gamma^k (m e^{-T})^L
                (k e^{-R_0})^s \frac{e^{Tp}}{p!}.
\]
Since \(m e^{-T}=1\), \(e^{Tp}/p!\le e^k(m/k)^p\), and \(p\le k/2\), dividing by \(m^{k/2}\) gives at most
\[
 C_\gamma^k\,m^{-L/2}(k/m)^s(m/k)^{k/2}
 =C_\gamma^k\, (k^{-1/2})^L(\sqrt{k/m})^s ,
\]
absorbing the fixed polynomial for \(k\ge m^{1/3}\). This proves W3.

## W4. Supergeometric tails

Apply Hölder to W2 and W3 with the same chosen minimal witnesses. For \(k\ge\sqrt m\) we obtain, for every fixed \(\theta<1/2,\ \theta>0\),
\[
 \frac{U_k}{m^{k/2}}\le
 C_\theta^k\left[\max\!\left(k^{-1/2},\sqrt{k/m}\right)\right]^{\theta k}.
 \tag{W6}
\]
Indeed the exponent supplied by W3 is \(\lambda/(\lambda+\gamma)\), arbitrarily close to \(1/2\) from below. For \(m^{1/3}\le k<\sqrt m\) this holds, for example, with \(\theta=1/4\) by taking \(\lambda=1/2,\gamma=3/2\). The arbitrary fixed powers of the band ratio incurred by \((\sqrt N/m)^k m^{k/2}\) are absorbed in the base constant.

Choose \(2a<\theta<1/2\) in the upper range. Then for \(|t|\le(\log m)^a\) the absolute normalized contribution of ranks \(m^{1/3}\le k\le C_*m/G_0\) is smaller than \(m^{-A}\) for every fixed A, even after any of the residue scalings \(N^{h/2}\). This follows by W6 since the maximum there is at most \(C_*/\sqrt{\log m}\) in the upper range (enlarge \(C_*\) if necessary), and at most \(m^{-1/6}\) in the lower range. For \(k>C_*m/G_0\) use the total absolute bound \(e^{C m}\) of H §H5, choosing \(C_*\) sufficiently large to make \((C(\log m)^a/\sqrt m)^k e^{Cm}\) exponentially small. For \(m^{1/20}\le k<m^{1/3}\) use the factorial tail of H5, which likewise dominates \((C(\log m)^a)^k\) and every fixed power of m.

For \(3\le k<m^{1/20}\), put \(h\equiv-k\pmod4,\ 0\le h\le3,\ d=(k-h)/2\). The positive counting argument of H5 gives the sharper uniform bound
\[
 \frac{N^{h/2}}m\left(\frac{\sqrt N}m\right)^k U_k
                              \le \frac{C^k}{d!}. \tag{W7}
\]
Indeed use the exact \(a'-u\) in place of the coarser rank bound in H5, with \(a'\) the number of cluster components. If p denotes the number of permutation cycles, put \(D=(d-p)+(p-a'+u)\). The power of m after scaling is \(-D\). The number t of short gaps in that calculation vanishes at \(D=0\) and is \(\le7D\) otherwise by N7. Since \(1/p!\le k^D/d!\),
\[
             k^D(k C\log m)^t m^{-D}\le1
\]
throughout the range for large m. The polynomial number of index choices is absorbed in \(C^k\); the exponentially small coding tails are harmless. Thus W7 holds, and also on the primitive restriction. The coefficients of the entire limits have the same \(C^k/d!\) bound by their explicit finite profile sums.

## W5. Quantitative passage to the limit

Use \(K=\lceil C_0\log m/\log\log m\rceil\) where \(C_0\) is sufficiently large after a is fixed. By Stirling's elementary factorial bounds, W7 makes the tails \(K<k<m^{1/20}\) and the corresponding entire-series tails \(O(m^{-2})\) on the stated disks: the leading logarithm of a term is at most
\[
       -\tfrac12 k\log k+a k\log\log m+O(k+\log k).
\]
It remains to bound the additive coefficient error through K.

For these k the additive N and R proof gives
\[
 \left|
  \frac{N^{h/2}}m\left(\frac{\sqrt N}m\right)^k T_k
       -[t^k]\mathcal H_r(t)
 \right|
 \le \frac{C^k}{d!}\left(\frac{(k+1)^C}{\sqrt m}
                         +m^{-1+o(1)}\right),\qquad k\equiv r\pmod4.
 \tag{W8}
\]
Here the little-oh is uniform through K. To see the estimate without any assumption about nonzero signs, count exceptional layouts exactly as in W7: for \(D\ge1\), \(k^D(kC\log m)^t m^{-D}\le m^{-D+o(D)}\) in this range. On the leading separated profiles all cycles have bounded length \(\le5\) and each profile has at most three nondimers. The class count divided by \(k!\) is at most \(C^k/d!\). The per-layout positive-scale errors of N9 and N13, with lengths up to 5 as in R §2, give the first term on the right, choosing N's fixed collar constant large so the bad-source factor \(m^{10}5^{-J}\) is smaller. The missing layout fraction \(O(k^2\log m/m)\) and the factor \((m)_k/m^k=1+O(k^2/m)\) are covered as well. For a fixed radius the affine domains are just rescaled by fixed constants. The absolute and primitive variants have the same errors. At \(k=0\) the rotation coefficient is \(1+O(m^{-1})\) by G (5) and exponential area periodic normalization (or zero on the distinct primitive restriction); 1 and 2 are absent.

Multiplication by \(|t|^k\) and summation of W8 over \(k\le K\) costs at most \(C(1+|t|)^C e^{C|t|^2}=m^{o(1)}\) on \(|t|\le(\log m)^a\). Together with W4 this proves W1. Summing the four residues after undoing their scalings gives the unprojected assertion. All constants may depend on the fixed a and radius; no uniformity at \(a=1/4\), and no CUE or full signed trace conclusion, is inferred.
