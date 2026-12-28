# Actual affine-symmetric half-orbit absolute trace deletion at the literal pin

**Registry:** BGS-TRACE-1951. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native unweighted scalar sector, not a phase-marked law.** The previous affine-normalizer theorem suppresses the full-inverse-stability (two-amplitude) overlap between distinct partner roots. We prove a genuinely different critical half-density result: the sum of absolute *single trace amplitudes* over all self-reversing affine roots, or over roots whose two half-orbits are related by a nontrivial commuting affine normalizer, is exponentially small even when each such set can contain order \(\lambda^{m/2}\) roots. Thus such sectors, including primitive geometric self-reversals, can be removed from the original unmarked scalar trace and its equal-clock squared modulus. The unweighted sum over general primitive roots is not evaluated.

## 1. Actual inputs and statement

Keep the literal native odd-dimensional U_N, τ=10^-80, the bare conjugacy L=S^-1=[[3,-4],[-2,3]], λ=3+√8, \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), and the actual full W6 rooted amplitudes \(\beta_{N,m}(x)\) with their common unit phase suppressed. These amplitudes are exactly cyclically invariant under L, and \(|\sum_{x\in G_m}\beta_{N,m}(x)|=|\operatorname{Tr}U_N^m|\). Write p_0 for the actual classical pressure-zero Hölder log squared ground modulus potential pulled back to the bare coordinates. Its equilibrium μ is the conjugacy preimage of physical area. By exact native W6 (Gaussian cocycle, TRACE625/1249/1221 and the all-period extension of the affine normalizer theorem), uniformly for all positive m and sufficiently large odd N,
\[
        |\beta_{N,m}(x)|\le C \exp\{\tfrac12 S_m p_0(x)+C m/N^2\}.             \tag{1}
\]
All Birkhoff sums S_m are for bare L. The actual fixed Hölder potential has pressure zero, a finite Markov coding with the unique mixing Gibbs lift, and uniform bounded-distortion Gibbs estimates (maintained weighted periodic theorem and TRACE1221). Let z_k=∫e(-k·x)dμ(x), e(u)=exp(2πiu).

The exact normalizer \(\mathcal N=\{B\in GL_2(\mathbb Z):BLB^{-1}=L^{\pm1}\}\) and affine-normalizer partner theorem (`physical_affine_normalizer_partner_suppression_20261202.md` §§1–3) give a fixed finite set of test frequencies K={e_1,2e_1,e_2} and a positive separation margin at the literal τ for each nonidentity coset B modulo L^Z: along any orbit of any affine shift v, a fixed positive fraction of dates is informative in the sense that at least one test has
\[
       |D_{B,k}(L^jv)|\ge c_0,\qquad
       D_{B,k}(u)=z_k-e(-k\cdot u)z_{B^Tk}.                     \tag{2}
\]
Precisely, the prior proof gives a gap at every date for representatives −I, ±C, −R, ±CR, and in at least one of every two consecutive dates for R, with R=diag(1,−1), C=[[1,−2],[-1,1]], C²=L. The same holds for reversed-time lists; adjacent pairs have the same unordered predecessor-successor relation. Left multiplication of B by L^s does not change z_{B^Tk} since μ invariant under L and B normalizes L. We use only this already verified signed Fourier separation of actual invariant area, not any assumption about oscillatory phases of the selected roots.

**Theorem A (affine self-reversal, arbitrary shift).** There are c,C>0, depending on the literal map but uniform in all reversing normalizer matrices B and affine shifts v∈T², such that
\[
 \boxed{\sum_{\substack{x\in G_m:\ Bx+v=x}}|\beta_{N,m}(x)|\le Ce^{-cm},
           \qquad BLB^{-1}=L^{-1}.}                           \tag{3}
\]
This is a full unnormalized scalar amplitude bound for each specified affine fixed-root set, not just its squared energy. Any such nonempty set automatically has v∈G_m. In particular the entire true primitive geometric self-reversal union (all affine shifts here set to zero) under every reversing normalizer has exponentially small absolute trace mass. Root-saturating a selected set costs at most m by exact cyclic invariance. Arbitrarily chosen subfamilies or unions of at most exp(cm/2) prescribed affine reversal constraints retain exponential smallness, even with no restriction on the orders of the affine shifts.

**Theorem B (commuting half-orbit screws).** Fix a finite family \(\mathcal B\subset\mathcal N\) of commuting matrices B outside \(\langle L\rangle\); it may include −I, ±C and bounded prescribed L-powers thereof. Put h=floor(m/2). Uniformly over B in this family and arbitrary v∈T²,
\[
 \boxed{\sum_{\substack{x\in G_m:\ L^h x=Bx+v}}|\beta_{N,m}(x)|\le Ce^{-cm}.}       \tag{4}
\]
In particular all geometric halfway parity partners L^{m/2} x=−x at even m have negligible trace amplitude. This also covers arbitrary nonzero affine shifts and odd m at the explicitly defined floor-half date. The genuine half-orbit relation is used only for that date; no claim for arbitrary lags or B=L^s varying without bound in the commuting case. The bound also extends to finitely many fixed offsets to the half date, by changing the constants and absorbing the finitely many missing/duplicate potential terms, as proved below.

## 2. A half-weight Gibbs packing and tail lemma

We supply the precise positive-weight step, because full periodic Hellinger bounds alone do not control the single-amplitude sums (3),(4) by cardinality. A set X of points in the bare torus is called (h,δ)-separated if for every distinct x,y in X some 0≤j<h has distance >δ between L^j x,L^j y. Fix any δ>0. For finite such X, choose one symbolic lift of each x in the fixed Markov coding of the bare conjugacy. The symbolic cylinder recording coordinates −R,...,h−1+R around each lift is disjoint from the others if fixed R is sufficiently large, by uniform continuity of the coding: a shared such cylinder would force all h physical iterates within δ. The Gibbs lower bound at pressure zero yields for some uniform c_δ>0
\[
       \widetilde\mu(\text{padded cylinder of }x)
                    \ge c_δ e^{S_h p_0(x)}.                  \tag{5}
\]
The extra 2R potential terms are bounded and bounded distortion is uniform. This argument does not require the chosen lift to be periodic or unique. Summing disjoint cylinders gives total e^{S_h p0} mass ≤C_δ.

We need the same packing for separated-time deviations. For every fixed finite allowable frequency family and bounded deterministic coefficients, the stationary Gibbs law satisfies an exponential tail for sums of real Fourier observables at q dates separated by a sufficiently large fixed M: for any fixed ζ>0,
\[
 \widetilde\mu\{|\sum_{j\in J}(f_j(L^j x)-\mu(f_j))|\ge\zeta q\}
                \le C_\zeta e^{-c_\zeta q},\qquad |J|=q.     \tag{6}
\]
This is the Gibbs-law estimate actually proved inside the cited affine-normalizer theorem §3 *before* its transfer to periodic orbit weights: approximate uniformly Hölder coded observables by a fixed centered coding window, use the normalized future transfer gap to get ψ-mixing of windows, and apply exponential Markov with fixed small parameter after increasing M. In our application f_j is the real part of a bounded coefficient times a fixed Fourier character. If reversed time is used, simply reverse and shift the list inside the forward segment; spacings are unchanged. Enlarging the fixed padding R in (5), using the uniform modulus of continuity of the finitely many characters and the common bound on coefficients, makes each sum vary by ≤ζq/2 throughout its padded cylinder. Thus a deviation at x by ζq transfers to deviations by at least ζq/2 on its entire cylinder. Applying (6) and disjointness yields for any (h,δ)-separated X, J⊂{0,...,h−1} with q selected dates,
\[
  \sum_{\substack{x\in X:\ |\sum_{j\in J}(f_j(L^j x)-\mu(f_j))|\ge\zeta q}}
       e^{S_h p_0(x)}\le C_{\delta,\zeta}e^{-c_\zeta q}.     \tag{7}
\]
In this calculation x need not be periodic at all. The constants for Fourier families in a fixed bounded set of frequencies and uniformly bounded coefficients depend only on the indicated fixed parameters, not h or the deterministic shifts.

The key difference from applying Cauchy with total fixed-root cardinality is that both constrained half orbit families below are separated. Their **pressure-zero half orbit weights**, not their raw point counts, admit (5),(7).

## 3. Proof of the affine self-reversal bound

For each reversing B choose a representative B_0∈{±R,±CR} of its coset modulo L^Z. Thus B=L^s B_0 for an integer s. Reindexing a root by x'=L^k x sends the affine fixed equation to x'=L^{s+2k}B_0 x'+L^k v, since B_0 L^-k=L^k B_0. Taking k makes s+2k equal 0 or 1. Cyclic invariance of β preserves the sum, so it suffices to treat the finite set of reversing matrices ±R,±LR,±CR,±LCR, whose Lipschitz norms and inverse norms are uniformly bounded. All of them are outside the centralizer powers and have (2). Write X={x∈G_m:Bx+v=x} in these reduced coordinates.

For x∈X and j≥0, exact toral equality gives
\[
            L^{-j}x=B L^j x+L^{-j}v.                           \tag{8}
\]
Let h=floor(m/2); bounded m are harmless after enlarging C. Both X and X_-={L^{-(h-1)}x:x∈X} are (h,δ)-separated for a fixed sufficiently small δ depending only on the finite matrices. To see the forward assertion, if distinct x,y∈X stay within δ for j=0,...,h−1, (8) bounds their backward distances j=0,...,h−1 by Lip(B)δ. The remaining one or two cyclic dates are one L step or L^-1 step beyond those known endpoints, so also close with an additional fixed Lipschitz factor. Choose δ small enough that all these distances lie below an expansivity radius for L. By periodicity the closeness then holds for all integer dates, forcing x=y. The backward assertion follows by the same reasoning with B^-1: closeness on backward j=0,...,h−1 forces closeness on the forward half. Starting at L^{-(h−1)}x gives precisely these backward indices in increasing physical time, proving separation of X_-. This also justifies the parity endpoint loss for odd m.

Define
\[
       w_+(x)=\exp\{\sum_{j=0}^{h-1}p_0(L^j x)\},\qquad
       w_-(x)=\exp\{\sum_{j=0}^{h-1}p_0(L^{-j}x)\}.             \tag{9}
\]
Their combined exponent differs from S_m p_0(x) by at most 3||p_0||∞, since date zero is duplicated and one or two halfway dates are missing. Thus (1) gives |β|≤C exp(Cm/N²) sqrt(w_+ w_-), with constant independent of all v. Equation (5) on X and X_- gives ∑_X w_±≤C. We now show strictly separated weighted half-law means uniformly in v.

Apply (2) to the h dates of L^{-j}v, j=0,...,h−1. At least a positive fraction of dates has a fixed-in-advance test mode k∈K with a gap ≥c0 (after finite pigeonhole). Greedily thin these to a set J separated by the fixed M required for (6). Then q=|J|≥c h, all in this same half interval. Put D_j=D_{B,k}(L^{-j}v), and define the real statistic on X
\[
        S(x)=\operatorname{Re}\sum_{j\in J}\overline{D_j}e(-k\cdot L^{-j}x).      \tag{10}
\]
Under the backward half Gibbs comparison w_-, the reference center is \(A_-=\Re\sum_j\overline{D_j}z_k\). Under forward half comparison w_+, (8) writes the same statistic as the real part of \(\sum_j\overline{D_j}e(-k\cdot L^{-j}v)e(-B^Tk\cdot L^jx)\), so its reference center is \(A_+=\Re\sum_j\overline{D_j}e(-k\cdot L^{-j}v)z_{B^Tk}\). These are Gibbs expectation centers of the respective Fourier tests evaluated at the indicated forward sequence of each half, not asserted to be exact means of its constrained-root measure. All frequencies used are in a fixed finite set as B ranges over its finite representatives. The gap is
\[
           A_--A_+=\sum_{j\in J}|D_j|^2\ge c_0^2 q.            \tag{11}
\]
Let E={x∈X:S(x)≥(A_-+A_+)/2}. Use (7) for the forward set X and its forward representation of (10) to obtain ∑_{E}w_+≤C e^{-cq}. Use (7) for X_- with reverse and shifted dates and the backward representation to obtain \(\sum_{X\setminus E}w_-\le C e^{-cq}\). Since ∑_X w_±≤C, Cauchy on E and complement yields
\[
          \sum_X\sqrt{w_+ w_-}\le C e^{-c'h}.                 \tag{12}
\]
Absorb exp(Cm/N²) into the exponential as h∼m/2 for fixed τ and large enough N, proving (3) for all positive m. The entire argument is positive half-weight affinity; it does not rely on dephasing or cancellation of the complex orbit phases.

For geometric self-reversing primitive orbits, Bγ=γ for some reversing B means for some root x and shift j one has Bx=L^j x, i.e. x fixed by L^-j B. Every rooted rotation also has this property with a reversing normalizer. Reducing L exponents by conjugating gives just the finite matrices above; alternatively for x itself L^m=I on G_m, so at most a fixed coset factor times m relevant shifts. The union of these constraints thus has exponential total single-amplitude mass by (3), absorbing the polynomial m. The same argument for prescribed affine constraints with arbitrary v permits adding witness shifts and root saturation at polynomial cost. Even for a bounded root-dependent selector **inside** one such specified set, the absolute estimate controls the selected scalar sum. It does not claim uniformity for unions of exponentially more than the indicated number of unrelated affine shifts.

## 4. Proof of commuting affine half-orbit deletion

Now B commutes with L and belongs to the stipulated fixed finite nonidentity-coset family. Let X={x∈G_m:L^h x=Bx+v}. Exactly
\[
              L^{h+j}x=B L^j x+L^jv,\qquad j=0,...,h-1.      \tag{13}
\]
Both X and L^h X are (h,δ)-separated: forward-half closeness implies closeness on the other half through Lip(B), reverse implication via B^-1. If m odd, the final cyclic date omitted by these two length-h intervals is controlled by one L step. Expansivity and periodicity again prove separation. In place of (9) use w_+(x)=e^{S_h p0(x)}, w_-(x)=e^{S_h p0(L^h x)}. Their exponent sum differs from S_m p0 by at most ||p0||∞, proving the same amplitude product bound. Choose informative forward dates from D_{B,k}(L^j v) and apply exactly the separation argument (10)–(12), replacing L^{-j}x by L^{h+j}x and L^{-j}v by L^jv. The two Gibbs centers and their gap are unchanged in form, and (7) applies to both separated half sets. This proves (4).

If the relation uses instead a date h+s with s in any fixed bounded integer range and B in the same fixed family, rewrite \(L^h x=L^{-s}B x+L^{-s}v\). The enlarged finite family \(L^{-s}B\) is still commuting and still outside \(\langle L\rangle\), so all preceding constants remain uniform at the fixed enlargement. More generally no unrestricted time shift into an exponentially large Lipschitz B is assumed. The finite clock-shift freedom described is exact for every integer parity.

## 5. Direct equal-clock unmarked consequence and limitations

Let A_m be the union of any of the prescribed exceptional root sectors above, with allowable number of affine constraints and optional polynomial rooting counts, with exponentially small total absolute single-amplitude mass. Put \(p_m=\sum_{G_m}\beta_{N,m}\) (up to the exact common unit phase the physical trace) and \(p_m^{\rm main}=\sum_{G_m\setminus A_m}\beta_{N,m}\). Then
\[
      |p_m-p_m^{\rm main}|\le C e^{-cm},\qquad
      ||p_m|^2-|p_m^{\rm main}|^2|\le(2N+Ce^{-cm})Ce^{-cm},  \tag{14}
\]
by exact unitary trace bound |p_m|≤N. This is a genuine unweighted deterministic scalar and equal-clock paired-trace **sector deletion**, with no average over dimensions, marks, phase parameters, or shifts. If deleting every primitive geometric self-reversal or every chosen half-orbit screw sector, it uses the single-amplitude half-density cancellation above; previous q2 affine partner overlap alone did not imply it, because a half-period fixed-root count of order λ^{m/2} costs exponentially in a naive Cauchy bound. The previous affine partner theorem remains stronger for its intended two-root sector with no symmetry restriction on individual x.

The resulting complement consists of unrestricted primitive/asymmetric roots without those prescribed symmetries; the actual relative phases between distinct generic primitive geometric orbits remain uncontrolled. Formula (14) neither proves a sub-N upper bound on the full physical trace nor evaluates the canonical sign-distinct raw coordinate-path subtotal term by term. The root expansion and raw offset expansion are different exact representations; no identification of their microscopic masks is inferred. The native sign-distinct raw reduction and (14) both preserve the canonical statistic at their separate stated precisions, but cannot be interchanged to evaluate the whole remainder. The original unmarked fixed-map BGS target remains open.

Dependencies: actual W6 uniform modulus and cyclic trace identity, actual pressure-zero Gibbs potential/Markov coding and weighted periodic normalization, the literal affine normalizer Fourier separation and stationary Gibbs separated-time bound, elementary expansivity and Gibbs packing. No new external theorem or altered map. Finite tests/Lean kernels verify constituent steps only.
