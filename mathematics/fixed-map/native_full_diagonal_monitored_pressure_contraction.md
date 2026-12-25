# Full near-diagonal tensor monitor contracts at logarithmic times: exact torus hyperbolic dispersion and entropy counting

**Registry:** BGS-TRACE-1266.

**Theorem.** Let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) be the actual four-copy unitary at \(\tau=10^{-80}\), odd N. There is a fixed sufficiently small neighborhood \(\mathcal U\) of the **full physical four-copy diagonal** \(z_1=z_2=z_3=z_4\), and a fixed real smooth \(0\le a\le1\) supported in \(\mathcal U\), equal to one in a smaller diagonal neighborhood, with exact positive contractive finite monitor
\[
       A_N=\frac{\operatorname{Op}_N(a)^2}{(1+C/N)^2}
\]
for a sufficiently large fixed C. In fact any such a with support sufficiently small as below works. There is a fixed \(T>0\) such that for \(n_N=\lceil T\log N\rceil\),
\[
                         \|(A_N Q_N)^{n_N}\|
                                     =O(\log N/N)\ \longrightarrow0 .        \tag{1}
\]
Thus the **entire** selected soft-monitored near-all-four-endpoints family contracts uniformly at logarithmic clocks. This is complementary to the effective-scale both-near shell escape and the low-total Green aperture's much larger trapped conjugated-parallelogram manifold. It is not a hard projector comparison or a proof that arbitrary tensor trajectories visit or stay in this small diagonal tube. The monitor is the actual finite torus smooth positive operator, not a plane propagator with discarded winding images.

The load-bearing HDE is the explicit *torus* result of S. Nonnenmacher, *Entropy of chaotic eigenstates*, arXiv:1004.4964v1 (28 April 2010), §5.2 equations (5.4)–(5.5), §5.4 Proposition 5.4 and its proof pp. 38–40, with the preceding graph iteration §4.3 Proposition 4.5. Primary PDF checked at https://www.imo.universite-paris-saclay.fr/~stephane.nonnenmacher/publis/Nonnen2010%28CRM%29.pdf , and version identifier https://arxiv.org/abs/1004.4964 . The proposition is a norm estimate for the finite torus quantization of a perturbed hyperbolic integral symplectic automorphism, for every sequence of its small microlocal quantum partition operators of length \(n\le C_1\log N\) with any fixed sufficiently large \(C_1\). In configuration dimension d its bound is \(C N^{d/2}\) times the inverse square root of the product of the coarse-grained unstable Jacobians. The proof explicitly reduces localized torus Lagrangian states to finite plane representatives and controls their periodization (Lemmas 5.5, 5.6, final proof), so we do not substitute a plane-only estimate. We use a genuine finite smooth quantum partition and check all assumptions below. The entropy counting and grouping of fixed forbidden subwords are supplied here for this actual near-diagonal gate. It is not an invocation of a spectral-radius bound with unspecified logarithmic-time applicability.

## 1. The actual finite tensor map fits the exact quantized-torus setting

Identify the normalized-HS tensor space unitarily with \((\mathbb C^N)^{\otimes4}\) by vectorization, so \(Q_N\) is exactly \(U_N\otimes\overline U_N\otimes U_N\otimes\overline U_N\), up to only coordinate order. Use positive standard symplectic coordinates on all four tori; complex conjugation of the finite Weyl quantization corresponds to the fixed antisymplectic reflection \(R(q,p)=(q,-p)\). Hence the classical graph is
\[
            \kappa=F\times(RFR)\times F\times(RFR).
\]
Statements in physical endpoint coordinates are obtained by undoing R in the second and fourth factors; this is a fixed isometry of the coordinate tori. Here F is the actual kick-after-linear-cat map in the consistent physical state orientation (the inverse convention gives the same conclusions with time reversed), with underlying hyperbolic integral \(L=S^{-1}\), \(\lambda=3+2\sqrt2\). The product bare part is the block diagonal integral symplectic matrix with appropriate L,RLR factors. Each block is the identity mod 2, hence obeys the checkerboard condition and preserves the actual zero-characteristic odd comb. The exact plane-comb Weyl realization already used in the native physical return proves that the literal \(M_N\) and its conjugates are those metaplectic restrictions, up to common scalar phases. The kick \(\exp(iN\tau\operatorname{Op}_N(g))\) is precisely \(\exp[-i2\pi N\operatorname{Op}_N(p)]\) with \(p=-\tau g/(2\pi)\). The conjugate copies have the opposite reflected Hamiltonian. Their product is the quantization of the time-one flow of the sum of the four independent small Hamiltonians, followed on the right by the product metaplectic, exactly as source equation (5.5). The conventional torus quantization in that source uses \(h=(2\pi N)^{-1}\), the same normalized periodic comb; the actual midpoint Weyl phases and any common metaplectic scalar are not replaced. Thus this is the source's smooth perturbation of an integral hyperbolic torus map in d=4, rather than a discontinuous toy map.

The actual derivative/slope bounds for F in the fixed adapted eigenbasis give uniform unstable expansion ≥\(\lambda-\varepsilon_*\) with e.g. \(\varepsilon_*<10^{-2}\), in the ordinary constant product adapted metric. This follows immediately from the admitted near-linear cone bounds and invariant slopes uniformly within a tiny fixed margin of the constant ones (physical_homoclinic_weights.md W5 and four_branch_parametrix). The reflected factors have the same expansion; the orthogonal direct product has unstable Jacobian at least
\[
                           J_{\min}\ge(\lambda-\varepsilon_*)^4 .
\]
Identity of the full fourfold classical entropy is not needed for the counting below: its FIRST factor F has \(h_{\rm top}(F)=\log\lambda\) by the actual structural conjugacy.

Choose all coordinate boxes in the following construction sufficiently small for the fixed-chart/unstable cone condition of Proposition 5.4 (and, if needed, for the almost-parallel linear Lagrangian choice in its Lemma 5.5). This is possible as the compact map is fixed and uniformly hyperbolic. The source proof of that proposition works for small smooth supports, not just the underlying unsmoothed measurable partition atoms: the Lagrangian transport estimates use truncation in their supports and principal amplitudes of modulus at most one. We may equivalently take the coarse Jacobian minimum on their enlarged supports; the displayed global lower bound is uniform on the entire torus, so this makes no difference to our estimate. In particular the finite list of small overlapping supports in §2 meets precisely the per-word hypotheses. The square partition identity needed to have uniformly norm-bounded factors is constructed there. The source's only use of the measurable entropy partition is to define weights and later EUP; no condition on our semiclassical boundary measures is required for its per-word dispersion proof.

## 2. A genuine finite quantum partition with at most four first-coordinate choices per date

Work in physical coordinates for this count. Partition the FIRST endpoint torus into square cells of side \(s=1/J_0\), for a sufficiently large fixed integer \(J_0\). Construct an ordinary smooth nonnegative periodic partition \(1=\sum_i\chi_i\) by tensoring one-dimensional smooth interval partitions, with each \(\chi_i\) supported in the corresponding square enlarged in each coordinate by at most \(s/10\) on both sides. This is obtained by positive smooth bump weights on these enlarged arcs divided by their sum. The centers of the intervals are spaced by s. In the flat sup metric, a ball of radius \(s/20\) intersects supports of at most two one-dimensional indices per coordinate: the permissible interval centers have total length at most \(2(s/2+s/10+s/20)=1.3s<2s\). Thus it intersects at most FOUR square supports, including across the torus seam.

Choose \(\mathcal U\) to impose in physical coordinates \(\operatorname{dist}(z_i,z_1)<\rho\) for i=2,3,4, with fixed \(\rho>0\) sufficiently smaller than s. Let a be any fixed real smooth \(0\le a\le1\), supported in this open tube, equal to one on a smaller tube. Define active symbols
\[
                     p_i(Z)=a(Z)^2\chi_i(z_1).
\]
Each is supported in one small full fourfold phase-space chart: the first endpoint lies in a cell enlarged by \(s/10\), the remaining three endpoints lie within \(\rho\) of it. Thus the support diameter in standard reflected coordinates is \(O(s+\rho)\), which was chosen small for the HDE. Also \(0\le p_i\le1\), \(\sum_i p_i=a²\).

Here are precise quantum partition details, to avoid assuming a norm estimate for arbitrary nonsmooth hole operators. Fix a small constant \(\delta_c>0\), e.g. \(\delta_c=1/20\), and put \(b_i=p_i/(1+\delta_c)\) for the active set. Then \(\sum_i b_i²\le(1+\delta_c)^{-2}<1\). The residual function \(r=(1-\sum_i b_i²)^{1/2}\) is smooth positive. Choose any smooth finite real quadratic partition \(\sum_j q_j²=1\) on the entire fourfold torus with all supports comparably small (obtain it by normalizing a finite smooth bump cover). Add the residual symbols \(r q_j\). This produces a finite family of small-support real symbols \(b_\ell\) with \(\sum_\ell b_\ell²=1\). Quantize them with the usual all-order finite torus symbol correction to get real selfadjoint \(\Pi_\ell\) with principal symbols \(b_\ell\), microlocal support inside the corresponding fixed supports, and
\[
                   \sum_\ell\Pi_\ell^2=I+O(N^{-\infty}).      \tag{2}
\]
For completeness the correction can be built order by order: if the residual coefficient of order \(h^j\) of this square sum is the real symbol \(e_j\), add to each current symbol the coefficient \(-b_\ell e_j/2\) at order \(h^j\). Its induced order-j correction of the sum is \(-e_j\sum_\ell b_\ell^2=-e_j\). All added coefficients are smooth real with support in the original supports. Standard asymptotic summation in the fixed torus symbol class gives (2) by the periodic Weyl calculus (source §5.1 and Prop5.2), with uniform operator remainder to arbitrary inverse powers; the same construction of real quantum partition is described in source (5.7). The exact norm bound \(\|\Pi_\ell\|\le1+O(N^{-\infty})\) follows from (2) and positivity of the other squares. The HDE applies to this small finite family (including only its active members in the words below).

Define \(M_N=(1+\delta_c)\sum_{i\ \mathrm{active}}\Pi_i\). By its principal symbol,
\[
             M_N=\operatorname{Op}_N(a²)+O(N^{-1}),\qquad
                         \|M_N\|\le1+O(N^{-1}).
\]
The same torus pseudodifferential calculus gives \(\operatorname{Op}_N(a)^2=\operatorname{Op}_N(a²)+O(N^{-1})\) and \(\|\operatorname{Op}_N(a)\|\le1+C/N\) (source Prop5.2 carries the usual plane fixed-symbol norm upper bound to finite torus). The actual positive contraction \(A_N=\operatorname{Op}_N(a)^2/(1+C/N)^2\) therefore differs from \(M_N\) by \(O(N^{-1})\). For \(n=O(\log N)\) the exact unitary telescope gives
\[
            \|(A_NQ_N)^n-(M_NQ_N)^n\|=O(\log N/N).           \tag{3}
\]
This is an operator approximation **before** expanding into exponentially many words, so its error is never multiplied by their number.

## 3. Fixed-subword admissibility and entropy count, avoiding any long-time empty-word Egorov

Let q be a sufficiently large **fixed integer**, chosen below, independent of N. Call an active q-word admissible if there is a physical fourfold orbit segment of length q whose jth location is in the corresponding closed active symbol support. (One may enlarge each square support by an extra arbitrarily small fixed amount without changing the four-overlap bound, and use that enlargement for the admissibility test; this harmless convention ensures the same conclusion for microlocal supports.) If a q-word is not admissible, its exact product of q localized quantum factors is \(O(N^{-A})\) in op norm for every fixed A. Indeed q is FIXED, so ordinary full-symbol Egorov/product calculus for the global FIO map gives microlocal support in the intersection of the finitely many pulled-back supports, which is empty with a positive compact separation margin for this word. Every coefficient of the product vanishes and its operator norm has arbitrary-power remainder. We have checked the local symbols to all orders in §2; no merely small O(h) off-support tails enter. There are finitely many q-words independent of N, making the arbitrary-power bound uniform among forbidden ones. This argument does not require claiming that a long inadmissible word is nonstationary with uniform constants.

Count admissible q-words using only the FIRST endpoint path. In the Bowen sup metric over q consecutive F iterates, use an \((s/20)\)-spanning set of first-endpoint trajectories of minimum cardinality. For every small positive \(\varepsilon_{\rm ent}\), its cardinality is at most \(e^{q(\log\lambda+\varepsilon_{\rm ent})}\) for all sufficiently large q, by the spanning-set definition of topological entropy and \(h_{\rm top}(F)=\log\lambda\). Choosing a slightly smaller spanning radius if required by strict open-ball convention does not change this entropy upper bound, and only helps the overlap estimate. Every actual orbit segment realizing a q-word has its first endpoint trajectory within \(s/20\) of one such representative at every date. The exact four-overlap bound of §2 gives at most FOUR active indices per date, regardless of the other three endpoints. Hence if \(B_q\) is the number of admissible q-words,
\[
                         B_q\le
              (4\lambda e^{\varepsilon_{\rm ent}})^q .      \tag{4}
\]
There is no use of a Markov partition whose overlap count might secretly grow entropy by a larger factor. The explicit elementary grid estimate of four, and \(4<\lambda\), leave a real margin.

Consider a full active word of length n and split it into consecutive q-subwords plus a remainder of length <q. If one of the q-subwords is forbidden, the full quantum product has norm \(O(N^{-A})(1+O(N^{-\infty}))^n\) by the fixed-block arbitrary-power estimate and (2). Since there are at most \(J_0^{2n}\) active words, and n is only a fixed multiple of log N, choose A sufficiently large after that multiple is fixed; their entire norm-sum (even including \((1+\delta_c)^n\) in the monitor expansion) is \(O(N^{-10})\). For all other words, each of their q-subwords is admissible, independently of whether the whole word is globally realizable. Their number is at most \(B_q^{\lfloor n/q\rfloor}J_0^{2q}\). By (4) this is at most a fixed constant times \((4\lambda e^{\varepsilon_{\rm ent}})^n\). This over-count is intentional and valid without any growing-time classical shadowing of symbolic words.

## 4. Uniform contraction of the true monitored finite tensor product

The exact algebraic expansion of \((M_NQ_N)^n\) is \((1+\delta_c)^n\) times the sum of all active products
\[
             \Pi_{i_{n-1}}Q_N\cdots\Pi_{i_0}Q_N.
\]
Norm-wise these are precisely the reﬁned quantum products of the checked torus HDE, up to exterior unitary factors (which change no norm). At dimension d=4 and the uniform unstable bound of §1, Proposition 5.4 gives for every such word of length \(n\le C_1\log N\)
\[
      \|\Pi_{i_{n-1}}Q_N\cdots\Pi_{i_0}Q_N\|
                     \le C_{C_1} N^2(\lambda-\varepsilon_*)^{-2n}.
\]
An extra endpoint factor from differing word-length conventions is fixed and absorbed in C. This is the actual finite torus estimate, including coherent comb returns within each local word; it is not the absolute sum of exponentially many unrestricted plane images. The source proof permits this arbitrarily fixed \(C_1\) by choosing sufficient symbol expansion order and fixed compact charts. Our actual finite partition is norm-controlled by (2), matching its iteration hypothesis.

Sum over the admissible fixed-block over-count (4) and discard forbidden-block words at the already checked cost. We obtain
\[
 \|(M_NQ_N)^n\|
   \le C_q C_{C_1} N^2
         \left[\frac{(1+\delta_c)4\lambda e^{\varepsilon_{\rm ent}}}
                       {(\lambda-\varepsilon_*)^2}\right]^n
            +O(N^{-10}).                                   \tag{5}
\]
Choose \(\varepsilon_{\rm ent}=.02\), \(\delta_c=.05\), and the broad \(\varepsilon_*<.01\) of §1. The bracket is strictly below one since \(\lambda=3+2\sqrt2>4\) (these values give a bracket <.75). Fix the large q required in §3 for this \(\varepsilon_{\rm ent}\). Then take \(n=\lceil T\log N\rceil\) with a fixed \(T>0\) large enough to make \(N^2\) times the bracket to the nth power \(O(N^{-2})\), and set \(C_1\ge T+1\) in the HDE. Every previous finite partition, q and symbol order can be chosen accordingly; all constants are independent of N. Combining (3) and (5) proves (1).

This is an actual uniform logarithmic-time full operator contraction for **soft monitored near-all diagonal histories**, despite the lack of uniform fixed-time contraction for states localized at classical trapped points. It relies on the entropy of one common endpoint instead of four and on the full four-copy unstable expansion. The diagonal is in fact the exact two-sided trapped set in a sufficiently small fixed physical tube (by ordinary Anosov expansivity for each endpoint pair), entropy \(\log\lambda\), consistent with negative half-unstable pressure. The proof above counts finite words directly, so it does not need regularity of the hyperbolic trapped set or a general negative-pressure resonance theorem. It gives no analogous contraction in the broad low-total Green aperture (whose conjugated-parallelogram trapped set has entropy \(3\log\lambda\) and positive half-pressure). Nor may one replace the genuine smooth monitor here by arbitrary hard noncommuting projectors at every date via operator monotonicity—such a replacement is not justified. A global higher-moment use requires a separate mechanism that surviving histories have enough of these actual near-diagonal monitored blocks, or a controlled signed decomposition incorporating the same smooth masks. None is inferred here.



## 5. Sparse interruptions and exponential signed deletion of high-density near-diagonal histories

The foregoing negative-pressure mechanism also gives an actual full-clock signed deletion, not merely a norm bound at one logarithmic block. Namely there are fixed \(\delta>0,c>0\) such that, writing the exact finite operator polynomial
\[
             \mathscr P_{N,m}(z)
                 =[(z A_N+(I-A_N))Q_N]^m
                 =\sum_{k=0}^m z^k C_{N,m,k},
\]
one has uniformly for \(m\asymp N\)
\[
       \boxed{\quad \left\|\sum_{k\ge(1-\delta)m}
                     C_{N,m,k}\right\|\le C e^{-c m}. \quad} \tag{6}
\]
Here each coefficient includes the signed coherent sum of **all** chronological products with exactly k near-full-diagonal monitor factors and m−k complementary factors; neither absolute values of individual physical paths nor a commuting product assumption is involved. The same norm bound holds with any subset of the indicated coefficient counts. Taking the full matrix trace or a polynomial-norm external insertion costs at most a polynomial in N, so these sectors are exponentially removable from the actual fourth-moment tensor trace at Heisenberg clocks. The theorem does not assert removal of histories with arbitrary sparse near-diagonal visits, or the positivity of the remaining complete trace contribution.

To prove this use a single enlarged small-support real quantum partition of the same type as in §2. The active symbols are unchanged, \(p_i=a²\chi_i(z_1)\). Let \(\{\chi_j'\}\) be a finite smooth nonnegative partition of unity on the *whole fourfold torus*, every support lying in a sufficiently small chart for the HDE; take the complementary symbols \(p_j'=(1-a²)\chi_j'\). All active and complementary symbols together have sum1 and are nonnegative, so their sum of squares is at most1. Divide each by the same \(1+\delta_c\) and add the smooth localized residual symbols as in §2, constructing the all-order norm-controlled square partition (2). Thus
\[
        M_N=(1+\delta_c)\sum_{i\ {\rm active}}\Pi_i,\qquad
        M_N'=(1+\delta_c)\sum_{j\ {\rm complementary}}\Pi_j
\]
approximate respectively \(A_N\) and \(I-A_N\) with op norm error \(O(N^{-1})\); both exact operators being approximated are positive contractions. Let \(K\ge2\) be a fixed total cardinality bound for the partition including active and complementary labels. The active support overlap and admissible all-active q-word bound (4) are unchanged. Every factor in the enlarged family is norm bounded by \(1+O(N^{-\infty})\), and the HDE of §4 applies to every word in this family, with the same global lower unstable Jacobian.

Write \(h=\lceil T\log N\rceil\), now choosing the fixed T sufficiently large that \(N²\rho_0^h=O(N^{-3})\), where
\[
                 \rho_0=\frac{(1+\delta_c)4\lambda
                          e^{\varepsilon_{\rm ent}}}{(\lambda-\varepsilon_*)²}
                         <.75.
\]
Fix a pattern \(\omega\) of h dates, each a prescribed \(A_N\) or \(I-A_N\), with precisely d complementary dates. Let \(W_\omega\) be the corresponding product of these factors alternating with \(Q_N\). Replace the monitor factors by \(M_N,M_N'\) respectively, **before** any word expansion. Since their norms are \(\le1+O(N^{-1})\), telescoping costs \(O(h/N)\) uniformly in the pattern. Expand the replaced product, split its symbolic word into consecutive q-blocks plus remainder. At most d complete q-blocks contain a complementary date, regardless of the pattern. In all other blocks every letter is active; a forbidden all-active q-block makes the full word \(O(N^{-A})\) for arbitrary A, just as in §3. The total cost of all such words stays \(O(N^{-10})\) uniformly over patterns by choosing A after fixed T and K. For retained words count a mixed (contains a complementary date) block by the crude bound \(K^q\), and every all-active block by \(B_q\le (4\lambda e^{\varepsilon_{\rm ent}})^q\). Even the remainder costs at most \(K^q\). Hence the number is bounded by
\[
               K^{q(d+1)}(4\lambda e^{\varepsilon_{\rm ent}})^h.
\]
Nothing about the classical support of a mixed block is needed, and there is no dependence on how the d exceptional dates are distributed. The uniform word HDE then implies
\[
       \|W_\omega\|\le C N² \rho_0^h K^{q d}
                                 +O(h/N)+O(N^{-10}).      \tag{7}
\]
Choose a sufficiently small fixed \(\epsilon\in(0,1/2)\) so that both
\[
       T\epsilon q\log K <1,\qquad
       H(\epsilon)<1/(4T),\qquad
       H(x)=-x\log x-(1-x)\log(1-x).
\]
It is possible since \(H(\epsilon)\to0\). If \(d\le\epsilon h\), the first term of (7) is \(O(N^{-2})\), and the entire norm is \(O(h/N)\). Thus (7) controls a logarithmic free block with an arbitrary small fixed fraction of complementary factors, not just a contiguous uninterrupted visit.

Fix a sufficiently large constant \(\mathcal R>1\) such that \(\epsilon\log\mathcal R>\log 2+1\). For every complex z on \(|z|=\mathcal R\), put
\[
                 T_z=\mathcal R^{-1}(z A_N+(I-A_N))Q_N .
\]
Since \(A_N\) is a positive contraction, the spectral calculus of \(A_N\) gives \(\|\mathcal R^{-1}(z A_N+(I-A_N))\|\le1\) for this circle, so \(\|T_z\|\le1\) exactly. Expand \(T_z^h\) into chronological patterns. The scalar weight of a pattern with d complementary dates has modulus \(\mathcal R^{-d}\). For \(d\le\epsilon h\), use (7) and \(\sum_{d\le\epsilon h}\binom{h}{d}\le e^{H(\epsilon)h}\). This elementary binomial entropy estimate follows by multiplying each summand by \(\epsilon^d(1-\epsilon)^{h-d}\), whose minimum for d in this range is at the endpoint and at least \(e^{-H(\epsilon)h}\), and using the binomial theorem. For \(d>\epsilon h\), use the exact norm bound \(\|W_\omega\|\le1\) and number of patterns at most \(2^h\). Therefore
\[
                \|T_z^h\|\le C(h/N)e^{H(\epsilon)h}
                     +2^h\mathcal R^{-\epsilon h}
                          \le e^{-c_1h}
\]
eventually, with some fixed \(c_1>0\); for example any sufficiently small \(c_1<\min(1/(2T),1/2)\) works. The estimate is uniform over the entire complex circle, including all interference phases. For every m, break the exact power into h-blocks and final remainder, obtaining
\[
          \sup_{|z|=\mathcal R}\|\mathscr P_{N,m}(z)\|
                 \le \mathcal R^m e^{-c_1(m-h)} .
\]
Cauchy's coefficient identity on the circle and the triangle inequality over the indicated k now give
\[
 \left\|\sum_{k\ge\lceil(1-\delta)m\rceil} C_{N,m,k}\right\|
    \le \frac{\mathcal R^{\delta m}}{1-\mathcal R^{-1}}\,
                           e^{-c_1(m-h)} .
\]
The same bound holds for any subset of those k. Choose \(\delta\log\mathcal R<c_1/4\). For \(m\asymp N\) one has \(h=o(m)\) and this proves (6) with c any fixed sufficiently small positive constant, for example \(c=c_1/2\). A trace bound follows from dimension \(N^4\); any insertion \(D_N\) of norm \(O(N^a)\) contributes at most \(O(N^{a+4})\) times (6). No mixed-history squared positivity is used. This is a high-occurrence **signed coherent smooth-monitor sector**, with a fixed nonzero allowed interruption proportion. The expansion is exact because the two monitor factors sum to I, and the unmarked fourth-moment tensor power is \(\mathscr P_{N,m}(1)=Q_N^m\). The absent estimate is a global control on histories spending less than the required proportion near the full diagonal.
