# Sparse observation Gramian: all singular losses, signed parity thresholds, and native adjacent class budgets

**Authenticated publication:** BGS-publications snapshot `2ea30e24d7c2795061d1abf4c785f4fce9c734a5`, `papers/34b-collective-observation-gaps/paper.pdf` (22b), Git blob `0626c773ea56a4d6acf1d4476e05916fd7b53992`, PDF SHA256 `106062c05e537d1426868d55a7333fe9d5834dac4dec509993fe1130ad4f9775`. Theorem 12.1 pp.31–32; Theorems 19.1–19.2 and Corollary 19.3 pp.46–50. The following strengthens the stated norm inequality of Thm 12.1 to a Loewner comparison for every vector and every singular index. Native class budget uses authenticated article 22a Theorem 22.1, independently extracted in companion file. No unmarked deterministic trace-law inference.

## 1. Exact deterministic interaction picture

Let W_j be unitary chronological gates on a finite-dimensional Hilbert space, and the factor M_j a commuting-polar-factor observation operator. In particular M_j may be the exact full-character Fourier average of a finite abelian mark representation. Write M_j=L_j K_j with L_j unitary (any unitary phase on the zero-coefficient subspaces), 0<=K_j<=I, and set B_j=L_j W_j, V_j=B_j...B_1. Assume all factors reduce a chosen invariant complement E. The chronological product S=M_L W_L...M_1 W_1 restricts on E to V_L S_0, where

    S_0=(I-eps_L Q_L)...(I-eps_1 Q_1),
    eps_j Q_j=V_{j-1}* W_j* (I-K_j)W_j V_{j-1},
    0<=Q_j<=I, 0<=eps_j<=1.

All these identities are exact for the true gates, including their scalar phases. Put Gamma=sum eps_j Q_j, A=sum eps_j. For any independent minorized mark law (1-eps_j) delta_{a0}+eps_j Unif(A_j), the Fourier polar phase L_j is the background character-unitary and K_j=I-eps_j(I-P_j), where P_j is the exact full-character projector. This remains true at eps_j=1 (choose zero-space phases accordingly). No independent phase approximation is made.

## 2. New all-vector comparison

**Theorem.** On E,

    (1+A)^(-2) Gamma <= I-S*S <= 4 Gamma                     (1)

in Loewner order. Consequently, if gamma_i are the ordered increasing eigenvalues of Gamma and ell_i=1-s_i(S)^2 (singulars ordered decreasing), then

    gamma_i/(1+A)^2 <= ell_i <= 4 gamma_i,
    # {gamma_i <= d/4} <= # {s_i(S)^2>=1-d} <= # {gamma_i <= (1+A)^2 d}.   (2)

These inequalities hold at all finite dimensions, all indices and all d>=0, not just for the largest singular value. In particular they hold for exp-thin thresholds d=e^{-cN} and polynomial length L, with only polynomial enlargement. The zero-loss space is exactly ker Gamma. If the observations and gates commute with a unitary involution J, all statements hold separately on its two eigenspaces, with the same A. There is no direct signed-count inequality obtained by subtracting the two upper bounds; the safe signed trace/difference interval uses opposite upper/lower bounds.

**Proof.** By normalization take ||x||=1, put z_0=x and z_j=(I-eps_j Q_j)z_{j-1}. Let C_x=1-||z_L||² and E_x=<x,Gamma x>. Positivity and Q_j²<=Q_j imply

    C_x=sum (2 eps_j ||sqrt(Q_j)z_{j-1}||² - eps_j²||Q_j z_{j-1}||²)
       >=sum eps_j ||sqrt(Q_j)z_{j-1}||².

Telescoping increments and weighted Cauchy-Schwarz give ||z_{j-1}-x||<=sqrt(A C_x). The weighted direct-sum triangle inequality gives sqrt(E_x)<=sqrt(C_x)+sqrt(A)*sqrt(A C_x)=(1+A)sqrt(C_x). For the converse, telescoping the real scalar product (not minimizing first) yields

    Re<x,z_L>=1-sum eps_j Re<sqrt(Q_j)x,sqrt(Q_j)z_{j-1}>
              >=1-sqrt(E_x C_x).

Hence C_x/2 <= 1-sqrt(1-C_x) <= sqrt(E_x C_x). If C_x=0 the bound is trivial, otherwise C_x<=4 E_x. Multiplication by ||x||² proves the arbitrary-vector claim. Courant–Fischer yields (2). The source paper chooses x only after taking a minimum; this proof shows the stronger full Loewner conclusion with exactly its constants. No commutation of transported defects is required. Involutory parity reduction follows by spectral decomposition; the bounds descend to both invariant summands. QED.

For fixed Q_j and fixed baseline, scaling eps_j=t w_j, A_w=sum w_j, tA_w<=1 gives ||S_0-(I-t Gamma_w)||<=.5 (tA_w)^2 e^{tA_w}. Since I-t Gamma_w is positive semidefinite, Weyl singular perturbation implies, for every i,

    |s_i(S)-(1-t gamma_i(Gamma_w))| <= .5(tA_w)^2 e^{tA_w}.    (3)

Thus first-order weak monitor loss is the entire Gramian spectrum, strengthening publication eq (12.2). This scaling claim does not apply when the polar baselines change with t, except when the explicit physical deterministic-background minorization keeps them fixed.

## 3. Exact rank-count and signed-clock use

For J parity let R_±(a)=#{gamma_i(Gamma|E_±)<=a} and C_±(d)=#{s_i(S|E_±)^2>=1-d}. Then

    R_+(d/4)-R_-((1+A)^2d) <= C_+(d)-C_-(d)
      <= R_+((1+A)^2d)-R_-(d/4).

If S itself is nonnormal, (1) controls singular losses, not its eigenvalue phases. At exponential thin thresholds this is a rank comparison, not a theorem that the native Gramian has sparse low spectrum. For a broad actual anti-root product that can be represented as products of positive attenuations in the exact interaction picture, (1) replaces full chronological small-loss analysis by static transported observation energy, with no accumulated additive error. But the high principal-angle theorem TRACE-2640–2657 uses tiny-band projections and positive winding averages not given as single character projectors; its actual reduction must be verified before applying (1). Neither this theorem nor the article establishes the elusive native o(N) signed rank. A coarse chiral Wilson-energy rank lower bound from the companion Dolbeault theorem cannot be directly substituted into (2).

## 4. Native refined adjacent pairs, no scalar anchor

Use the exact BGS map and primitive Weyl Z, with finite integer column families b_{j,l} (first entry one), fixed p,q and h classes. At date j class l is marked by Z^(b_{j,l}·a_j), a_j in (Z/N)^s_j. Let P_{j,u} be the corresponding full-character projector. Partition the classes at a consecutive date pair j,j+1 by equality of ordered column signatures. Let I_j be the product pairing span for those combined classes (zero if some combined class unbalanced). Article 22a Thm22.1 gives a fixed theta_{p,q}<1 for each fixed collection of distinct ordered nonzero signed scalar weight pairs. To reduce the full-character situation, choose an integer vector v_j off each of finitely many hyperplanes perpendicular to a column or a nonzero column difference; a sufficiently large moment-curve point (1,t,...,t^{s_j-1}) suffices. Then scalar weights b_{j,l}·v_j are nonzero and distinguish precisely the distinct columns. The full-character projection is a subprojection of the scalar-character projection because every vector in its range has induced restricted character u·v_j under t->tv_j modulo N. No inverse modulo N is needed; even a trivial induced character is permitted. Choose independently at adjacent date. Each pairing in I_j is fixed by both full mark representations and the physical tensor gate W, so both reduce I_j. We get

    ||P_{j+1,u'} W P_{j,u}|I_j^perp|| <= theta_{p,q} <1.

All constants uniform in characters and all sufficiently large odd N, for fixed degrees and finite column family. At trivial full characters I_j is fixed; a nontrivial full character kills it. This is precisely 22b Thm19.1 (independently checked). If a pair separates all target classes, it directly controls J^perp, where J is the full product target pairing span.

Now zero-background independent minorization eps_j (baseline W), choose disjoint adjacent pairs B. Put A=sum eps_j and a_*=sum_B min(eps_j,eps_{j+1}); alpha=(1-theta²)a_*/4. Let I be the full permutation pairing span (zero if globally unbalanced), containing J. The converse in (1) applied to a hard pair and then conjugated by W powers gives Gamma>=alpha(I-Pi_I), since I_j<=I. Consequently every x_perp in I^perp has norm <=sqrt(E_x/alpha) when x=x_I+x_perp and E_x=<x,Gamma x>.

When p=q and I!=J, let beta=min_{pi not in J} sum_{j:C_{j,pi}!=0} eps_j, where C_{j,pi} has columns of the paired positive-minus-negative mark differences. For any fixed nonzero integer difference matrix C, at least one entry is nonzero and bounded independently of N. The character projection of the normalized pairing vector has squared norm O(1/N), uniformly in the affine residue (one linear scalar congruence costs gcd(Centry,N)/N). The permutation Gram is I+O_{p,q}(1/N); hence on x_I in I intersect J^perp after separating retained vs absent pairings, the norm squared of the defect is bounded below by (1-O(1/N)) sum of squared absent coefficients. Summing with weights gives <x_I,Gamma x_I>>=c_* beta||x_I||², with c_*=1/4 valid eventually (no additive eps-independent error). If every two distinct target classes differ on a total mark weight >=b_*, then beta>=b_* because each nonmatching permutation pairs slots from distinct classes. The direct-sum triangle inequality gives

    sqrt(c_* beta)||x_I|| <= sqrt(E_x)+sqrt(A)||x_perp||.

Combining orthogonal pieces,

    gamma_* = alpha                              if p!=q or I=J,
    gamma_* = (alpha^(-1)+(1+sqrt(A/alpha))²/(c_*beta))^(-1) otherwise.

Thus Gamma>=gamma_* I on J^perp and (1) gives ||S|J^perp||<=exp(-gamma_*/(2(1+A)^2)). This is the aggregate class loss of 22b Thm19.2, exactly verified. A complete adjacent pair also allows arbitrary background mark laws by the publication's hard-to-soft window estimate Thm11.1; the aggregated baseline argument above specifically requires zero background. If A<=C t, a_*>=c t, class separations >=c t, 0<t<=1, then gamma_*/(2(1+A)^2)>=c' t. Disjoint independent windows multiply inequalities. The exact character inverse Fourier identity gives conditional moment error <= exp(-c' sum t_v)/p_b for the actual attainable affine event of prior probability p_b, with selected invariant moment exactly p_b times Pi_J. Tracing against a fixed terminal cycle permutation costs at most N^{p+q}. Thus fixed degree Gaussian joint trace powers follow if sum t_v/log N -> infinity and log(1/p_b)=o(sum t_v), or more precisely c' sum t_v - log(1/p_b) -(p+q)log N -> infinity. This is 22b Cor19.3, a log rather than log^3 budget on marked experiment. In a single uniform scalar calendar, adjacent exact projectors can be duplicated (idempotence), hence every nontrivial folded coefficient is at most N^{2j-1} theta_{j,j}^{d-1}; removing exactly the trivial invariant Haar component and applying Parseval gives positive folded energy entropy Omega_j(d) at d~N, if its total nontrivial energy is normalized as in Thm16.1. No coherent cancellation at prescribed deterministic calendar follows.

## 5. Main comparison / obstruction

Main exact `fa83288b` TRACE1932/1939,1940/1949 already have independent word-class design, sparse minorization and selected hard log-square gap. Article's aggregated incomplete refined pairs and constant added adjacency budget are new relative to those; bound (1) for every singular loss is a new elementary extension of the paper itself. The actual all-signed-pairs input is the companion 22a extraction. Main TRACE2636/2646–2657 ask for the broad coherent horizontal rank / signed anti-root, not independently marked chronological products. A complete deterministic specified record has probability exponentially/superexponentially small in the mark experiment, possibly defeating the gap. None of the class mixing conclusions identify the unmarked matrix or weak Sine₂; only apply the Gramian when an exact native product/positive transport identity is supplied.
