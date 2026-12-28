# Bell-insertion filtration and dimension-sharp shallow-permutation relative native moments

**Registry:** BGS-TRACE-1789. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate native analytic result, for independent review.** Retain the actual weak triangular strength, full compatible deck gauge and balanced tensor moments on N=41^n from the newly audited `heisenberg-harmonic-kinetic-degree-corridor.md` SHA 238256ecb6795880f7139dce8a17d03ecc4653a11245308e3fa342f5e635e211. The new input is an exact Bell-insertion filtration/Casimir projection estimate for *both* distinct-index entry basis vectors. This substantially improves the relative accuracy at high degree for shallow Haar permutations, and gives faster actual off-Haar decay for disjoint-index entries. No assertion for signed contractions of arbitrary entries, full all-permutation optimality, fixed physical tau, or a pinned BGS limit.

## 1. Statement

Let $N=41^n$, $r=r_N\ge1$, real nonzero $\beta=\beta_N$, $X=N\beta^2$. Assume the actual audited harmonic corridor
\[
        X\to\infty,\qquad Xr^4=o(\sqrt N),\qquad Xr^3(1+n)^2=o(\sqrt N).             \tag{1}
\]
Take every actual compatible deck h and clock $m\ge aN$ with $a>0$ fixed. The native matrix law is exactly that of the cited harmonic source, uniform over the actual compatible torus fibre, not a random substitute. Let $F=\prod_{i=1}^r U_{a_i b_i}\overline{U_{a'_i b'_i}}$ be a balanced entry monomial whose four tuples $a,a',b,b'$ each have distinct indices within that tuple. Let $M_a=|\{a_i\}\cap\{a'_i\}|$ and $M_b=|\{b_i\}\cap\{b'_i\}|$. For a binomial coefficient with lower index bigger than upper use zero. Write $w_F$ for its actual conditional expectation and $w_{F,H}$ for its Haar expectation. With absolute constants $C_a,c_a>0$, for all sufficiently large tower levels in (1),
\[
 \boxed{|w_F-w_{F,H}|\le C_a\sum_{d=1}^r
 \sqrt{\binom{M_a}{r-d}\binom{M_b}{r-d}}\,N^{-(r-d)}e^{-c_a Xd}.}             \tag{2}
\]
In particular when either pair of index sets is disjoint its Haar integral is zero and the actual absolute entry is at most $C_a e^{-c_a Xr}$, not merely $e^{-c_aX}$. This is a true same-return conditional matrix-entry estimate in the uncentralized native gauge.

For matched distinct-index entries ($M_a=M_b=r$), the Haar integral is the single $\mathrm{Wg}_N(\pi)$ prescribed by the two matching permutations. Equation (2) becomes
\[
 |w_F-\mathrm{Wg}_N(\pi)|\le C_a N^{-r}\{(1+N e^{-c_aX})^r-1\}.               \tag{3}
\]
If $\log N=o(X)$, since $r<N$, the right side is at most $2C_a rN^{-r+1}e^{-c_aX}$. This saves nearly the full $N^{-r}$ entry normalization relative to the old raw-operator estimate.

In the notation of the independently verified adjacent-genus theorem, $p_G(\pi)$ is the positive Haar path-count coefficient (r≥2), $x_N=C_W r^3/N^2$, $|\pi|=r-\#\text{cycles}(\pi)$, and define the individually normalized residual after subtracting known lower genera by
\[
 A_{G,\pi,h,m}=\frac{N^{2G}}{p_G(\pi)}\left[(-1)^{|\pi|}N^{r+|\pi|}w_F
                -\sum_{g<G}p_g(\pi)N^{-2g}\right].
\]
For every nonzero $p_G(\pi)$ the exact bound is
\[
 \boxed{|A_{G,\pi,h,m}-1|\le\frac{x_N}{1-x_N}
 +\frac{C_a N^{|\pi|+2G}}{p_G(\pi)}\{(1+N e^{-c_aX})^r-1\}.}                \tag{4}
\]
Consequently individual relative genus recovery is uniform among shallow permutations $|\pi|\le K_N$ and genus $G\le G_N$ whenever
\[
                   (K_N+G_N+1)\log N=o(X),                                  \tag{5}
\]
without requiring $r\log N=o(X)$ for those entries. For example $r=\lfloor N^\gamma\rfloor$, $X=N^u$, $K_N,G_N\le N^\delta$ satisfy the result for
\[
 0<\gamma<1/8,\qquad 0<u<1/2-4\gamma,\qquad 0\le\delta<u.
\]
Thus diagonal/short-permutation Haar entry relative degree can grow with any fixed exponent below 1/8, with separately growing genus. A concrete choice $\gamma=1/9,u=1/40,\delta=1/50$ has degree exponent exceeding the prior uniform all-permutation 1/10. If $|\pi|$ and G are both allowed as large as r, (5) again requires $(r+G)\log N=o(X)$ and no improvement of that uniform all-permutation/genus sufficient 1/10 is claimed. Ordinary superoperator trace norm remains the separate dimension-weighted conclusion of the harmonic source, not a consequence of this entry improvement.

## 2. Exact Bell insertion filtration and lower contractions

On the normalized vectorized balanced Hilbert space $\mathcal K_s=H^{\otimes s}\otimes\bar H^{\otimes s}$, $H=\mathbb C^N$, use $\Omega=N^{-1/2}\sum_a e_a\otimes\bar e_a$ as in the harmonic source. Let M be any size-(s−d) *partial matching*: a set of disjoint left/right pairs, each slot used at most once. The isometry $E_M:\mathcal K_d\to\mathcal K_s$ inserts one copy of Ω at each such pair and puts the remaining slots in natural left and right order. It exactly intertwines the whole unitary group representation, as every inserted Bell is invariant under U⊗bar U. For $0\le d\le s$ put
\[
 V_{s,d}=\sum_{|M|=s-d}\operatorname{ran}E_M,\quad
 V_{s,-1}=\{0\},\qquad W_{s,d}=V_{s,d}\ominus V_{s,d-1}.                     \tag{6}
\]
The chain is nested: inserting another disjoint Bell into free slots reduces the free degree by one and yields an already allowed image. At d=s it is the entire balanced fibre. All these subspaces are reducing for the unitary representation and group integrals (also for their adjoints). In particular $W_{s,s}=\mathcal H_s$ of the earlier harmonic theorem.

Fix a single pair (i,j) and its normalized insertion isometry $E_{ij}^{(s)}:\mathcal K_{s-1}\to\mathcal K_s$, abbreviate E. For $0\le d<s$ we claim the exact containments
\[
  E V_{s-1,d}\subset V_{s,d},\qquad E^* V_{s,d}\subset V_{s-1,d}.                \tag{7}
\]
The first adds one disjoint Bell. For the second apply $E^*$ to a single image $E_M x$ and examine the contracted two slots. These four possibilities exhaust the matching structure:

* If (i,j) itself is in M, contraction simply removes that Bell with multiplier 1. The other s−d−1 Bell pairs remain and the d free slots retain their input.
* If exactly one contracted slot is in M, its matched partner is now a free slot of the same left/right type as the deleted free slot. The contraction transfers the deleted free label to that partner with multiplier 1/N (identity after relabeling/spectator permutation); the other s−d−1 Bell pairs remain. This follows by the elementary two normalized Ω factors contracting the shared coordinate: $N^{-1}\sum_{a,b}\delta_{a,b}\bar e_a\langle \bar e_b,\bar z\rangle=\bar z/N$ on right free slots, and its conjugate on left slots. General entangled inputs follow by linearity.
* If both contracted slots are in M but in two different Bell pairs, their old partners are paired together in a new Bell. Explicitly contracting $(i,j')$ and $(i',j)$ along (i,j) gives $N^{-1}\Omega_{i',j'}$, because the shared index must be equal in both normalized sums. The pair count drops by exactly one, from s−d to s−d−1, and all free indices are untouched.
* If both are free, contraction acts on two free slots of $x\in\mathcal K_d$, giving an arbitrary vector in $\mathcal K_{d−1}$, with all s−d original disjoint Bell insertions retained. The result belongs to $V_{s-1,d-1}\subset V_{s-1,d}$. This case cannot occur at d=0.

This proves (7) for arbitrary, potentially entangled inputs, not merely basis tensors. Permutation of remaining slots in their natural order preserves the span defining V. With $P_{s,d}$ the orthogonal projection onto V, the two adjoint containments imply
\[
      P_{s,d}E_{ij}^{(s)}=E_{ij}^{(s)}P_{s-1,d}.                               \tag{8}
\]
Indeed on input V the first inclusion applies; on its complement the second implies orthogonality of its image to output V. In particular P_{s,d} commutes with the zero-Bell pair range projection $P^0_{ij}=E E^*$, although different pair projections need not commute with each other.

## 3. Exact group intertwiner and quantitative projection bound

First U-group reduction on $W_{s,d}$ does not assume pairwise orthogonal insertions. Let $P^W=P_{s,d}-P_{s,d-1}$, and stack the maps $P^W E_M$ from the direct sum of all copies of $\mathcal H_d=V_{d,d-1}^\perp$ to W. They are surjective in sum: all E_M images of $\mathcal K_d$ span V, and images from $V_{d,d-1}$ lie inside $V_{s,d-1}$, killed by $P^W$. In the d=0 case all source copies trivial and W invariant. In d>0 the row map E is a group intertwiner, E E* is positive definite on its target W and commutes with the restricted unitary representation, so $J=E^*(EE^*)^{-1/2}$ is an **isometric** group intertwiner into the direct sum of H_d. It follows exactly as in the previous harmonic proof that the moment difference on each W_{r,d}, d≥1, has operator norm ≤$C_a e^{-c_aXd}$ by that source's harmonic degree-d estimate (17). Its Haar average is zero at d≥1 and the actual-minus-Haar degree-zero block is zero. This uses the same underlying compatible matrix law at every degree. No multiplicity factor, no estimate on smallest singular value of E, no classification of irreps, and no product of conditioned averages enters.

For the projection estimate on V we can use an even simpler polar isometry: use the **unprojected** row of all E_M from copies of $\mathcal K_d$ onto V, and its isometric polar intertwiner. Differentiate the common unitary group actions and extend complex linearly; it intertwines the full finite Weyl Casimir $\mathcal C_{\mathrm{all},s}=N^{-2}\sum_v C_v^*C_v$ from the earlier TRACE1750 equation (6). On V its operator norm is at most the norm of the degree-d auxiliary Casimir (same representation measure/differential and Weyl factors). The exact all-Weyl identity, valid in every degree including zero, is
\[
     \mathcal C_{\mathrm{all},s}=2sI+\frac2N(\sum S^{LL}+\sum S^{RR})-2S_s,
        \qquad S_s=\sum_{i,j=1}^s P^0_{ij}.                                  \tag{9}
\]
Here same-side swaps are selfadjoint unitaries, total $s(s-1)$ swaps, and $S_s\ge0$. The Casimir is positive. Consequently $\|\mathcal C_{\mathrm{all},d}\|\le2d+2d(d-1)/N$, hence exact quadratic lower estimate on V_{s,d} from (9):
\[
 S_s|_{V_{s,d}}\ge\left[s-d-\frac{s(s-1)+d(d-1)}N\right] I_{V_{s,d}}.        \tag{10}
\]
This is the key strengthened divisor proportional to the number of inserted Bells, not just a uniform spectral floor. It does not assert all images orthogonal, or identify their multiplicity. For original degree r set $\varepsilon=2r^2/N$; under (1), r=o(N^1/8), eventually ε<1/2. For every $d<s\le r$, (8) and (10) imply the exact positive operator inequality
\[
 (s-d-\varepsilon)P_{s,d}\ \le\ P_{s,d}S_s P_{s,d}
           =\sum_{i,j=1}^s E_{ij}^{(s)}P_{s-1,d}(E_{ij}^{(s)})^*.           \tag{11}
\]
The equality is by (8), using P_{s-1,d} idempotent and $P^0_{ij}=EE^*$; it does not use a diagonalization of the Bell family.

For a normalized product entry basis vector $e(b,b')\in\mathcal K_s$ from the two tuples with distinct labels within each, let M=|set b ∩ set b'|. Recoupling/contracting a single pair gives **zero** unless the two labels coincide; in that case exactly coefficient $N^{-1/2}$ times the lower normalized entry basis vector with those labels removed. There are exactly M possible matching positions (distinct labels within each tuple), and every such removal decreases M by one. Apply (11) to this vector, recursively at the reduced degree, with base $P_{d,d}=I$. Writing k=s−d for the number of contractions, if M<k all branches eventually stop at zero, and otherwise
\[
 \begin{split}
 \|P_{s,d}e(b,b')\|^2
 &\le N^{-k}\frac{M(M-1)\cdots(M-k+1)}{(k-\varepsilon)(k-1-\varepsilon)\cdots(1-\varepsilon)}\\
 &=N^{-k}\binom{M}{k}\prod_{a=1}^k(1-\varepsilon/a)^{-1}\
 &\le2\,N^{-k}\binom{M}{k}\quad(0\le d\le s\le r).                    \tag{12}
 \end{split}
\]
Here the empty product k=0 is one. Last factor ≤exp(2ε(1+log r))≤2 eventually because ε log r→0. This cancels the factorial counting orders of Bell removals with the *Casimir degree divisor* at each step. No assumption of orthogonal matching images or generic Haar randomness is hidden. In particular the bound applies separately to either of the two matched-distinct-index entry basis vectors, not only to one side. If M=0, (12) proves its projection to every V_{s,d<s} zero exactly, so the vector is already in top harmonic degree.

## 4. Actual entry and relative coefficient transfer

The cited ordinary normalized-HS representation has normalized matrix units $N^{r/2}E_{b,b'}$, identified with the unit product basis e(b,b'); its group matrix coefficient between the two normalized basis units is precisely the balanced entry monomial F. This is the same cancellation of normalized trace scale as in the earlier verified entry/matching theorem. No extra N^{±r} should be inserted in the unnormalized scalar moment. Let A=actual compatible mean minus Haar. It preserves the orthogonal direct sum of W_{r,d}, with degree-zero difference zero and degree-d block norm ≤$C_a e^{-c_aXd}$ from §3 first paragraph. For any input and output basis vectors,
\[
 |\langle e(a,a'),A e(b,b')\rangle|
 \le\sum_{d=1}^r C_a e^{-c_aXd}
        \|P^W_{r,d}e(a,a')\|\,\|P^W_{r,d}e(b,b')\|.
\]
Projection to W_{r,d} is dominated by that to V_{r,d}. Using (12) on **both** vectors proves (2), after absorbing factor 2. If pair index sets unmatched Haar integral is zero by its exact permutation indicator formula; disjoint one side gives only top degree as claimed. If both pairs matched, $M_a=M_b=r$ and binomial theorem gives (3) exactly. If X/log N→∞ and r≤N then $rN e^{-c_aX}\to0$, and $(1+x)^r-1\le rx e^{rx}$ supplies the sharper simple bound.

For matched tuples Haar's unique permutation pair gives the same scalar Wg(π) as the prior Weingarten graph representation. Under (1), r=o(N^1/8) and hence $x_N=C_Wr³/N²\to0$. Apply the audited adjacent-genus positive path ratio directly: omitted normalized Haar series tail ≤$p_G N^{-2G}x_N/(1-x_N)$; multiply the actual absolute entry error (3) by $N^{r+|\pi|+2G}/p_G$ and obtain (4). For r≥2, $p_G\ge1$ by prepending G two-step solid backtracks; for r=1 only nonzero G=0 needed. Condition (5) ensures X/log N→∞ and then $C_a r N^{|\pi|+1+2G}e^{-c_aX}/p_G\to0$ uniformly these shallow choices (log r≤log N, $p_G\ge1$). The power examples follow strict inequalities. This does not resolve an unknown genus coefficient without exact lower-term subtraction, or all signed diagram contractions. No modification of Nissim/Haar path theorem is made; only the native entry bound is sharpened.

## Scope and reproducibility

This result combines the new harmonic kinetic decay with a genuinely sharper shallow-entry projection; not a new mixing assumption and not a group-average estimate used as pointwise pin. All r-dependent factors explicitly arise from exact normalized contraction counts, Casimir and finite block norms. Finite tests should verify all four contraction cases including spectator placement, the exact range-projection intertwining (8), full Weyl Casimir identity and lower divisor (10) on V, and both matched/unmatched normalized basis projections against the falling-factorial bound; compare predicted entry error with arbitrary exact unitary mixtures at small d where harmonic restriction bound is directly computed. Narrow Lean only certifies small arithmetic/recursion; no full analytic transfer or tensor classification formalization claimed.
