# Complete signed all-distinct primitive multi-shore sparse encounter reduction on proportional clocks

**Native candidate; independent review required.** Extend the actual pair sparse categorical matching theorem 8607762a8e00e848 (root_matching) to every fixed number \(q\ge2\) of shores, with arbitrary fixed signs \(\epsilon_i\in\{+1,-1\}\) and primitive clock lengths \(A N\le m_i\le B N\) (\(A>0,B<\infty\) fixed). In particular this covers the genuine all-distinct mixed primitive cubic at \(m_1=m,m_2=n,m_3=m+n\) on proportional clocks. The restriction to pairwise distinct **primitive geometric orbits** is exact and not inserted after a signed estimate. Use the same literal W6 rooted coefficient \(\beta_{N,m}(x)\), cyclically invariant, and the same analytic categorical marks \(\pi_0,\dots,\pi_M\), slow radius \(\delta_N=(\log^{(5)}N)^{-1}\), \(M\asymp\delta_N^{-2}\), and superexponential outer tails \(E_N\le C e^{-cN\log^2N}\) from 8607762a8e00e848. Put
\[
  \chi_q(x_1,\dots,x_q)=\sum_{j=1}^M\prod_{i=1}^q \pi_j(x_i)\in[0,1].
\]
For a sufficiently large fixed \(K=K(q,A,B)\), set \(k=\lceil(\log N)^K\rceil\), sample independent ordered lists of \(k\) distinct dates on every shore, and match their positions. Then, with the original literal signs \(\beta_i^+=\beta_{N,m_i}\), \(\beta_i^-=\overline{\beta_{N,m_i}}\),
\[
 \sum_{\substack{x_i\text{ primitive of period }m_i\\
             \operatorname{orb}(x_i)\text{ pairwise distinct}}}
  \prod_{i=1}^q\beta_i^{\epsilon_i}(x_i)\,
  \mathbb E_{\mathbf a}\prod_{\ell=1}^k
     [1-\chi_q(F^{a_{\ell,1}}x_1,\dots,F^{a_{\ell,q}}x_q)]
       =O_D(N^{-D})                                                         \tag{1}
\]
for every fixed \(D>0\), uniformly on that entire clock corridor. The error survives polynomially many clock sums and bounded common-origin phases. Consequently the whole **distinct primitive** signed multi-shore product on those clocks is an explicit sparse sum of genuine \(q\)-way encounters, all shores rerooted to a common encounter at date zero. This does not evaluate the resulting local join/split amplitudes, treat the small/large radial clock tails, prove an unscreened full radial cubic estimate, or close J2/Sine2.

The genuinely additional point beyond the pair theorem is that low categorical coefficients remain strongly suppressed after primitive restriction and inside the **geometric equality partition inversion**, where one cannot use an unsigned count of the full singleton orbit library.

## 1. Positive low histogram bound on a block of length \(N^{1/3}\)

Use \(b=\lfloor N^{1/3}\rfloor\) and a fixed nonbackground color \(j\). The inner plateau of \(\pi_j\) contains a true physical ball of radius comparable to \(\delta_N\), on which \(\pi_j\ge1-O(M E_N)\). Choose a smooth physical bump \(g_j\in[0,1]\) equal to one on a still smaller ball, supported inside this plateau; its fixed Hölder norm is \(O(\delta_N^{-C})\). Thus \(\pi_j\ge g_j/2\) for large \(N\). The actual positive moving-ball Gibbs prefix success argument of the independently admitted moving_positive_no_hit_core.md (from 3480e014) applies to \(g_j\) uniformly in all centers, including partition-boundary centers. For some fixed constants \(c,C>0\), a block length \(T=O(1+\log(1/\delta_N))\) has conditional success probability at least \(p\ge\delta_N^C\) after every admissible prefix. A success forces \(g_j=1\) at a date in that block.

For formal independent categorical labels at actual dates, write \(X_{j,I}\) for the number of labels \(j\) in a contiguous interval \(I\) of physical length \(b'\in[b,2b]\). Its conditional Laplace transform at a fixed rooted orbit is
\[
 \mathbb E_{\rm labels}e^{-X_{j,I}}
   =\prod_{t\in I}\bigl(1-(1-e^{-1})\pi_j(F^t x)\bigr)
   \le \exp\left(-c_0\sum_{t\in I} g_j(F^t x)\right),\quad c_0=(1-e^{-1})/2.
\]
The right-hand area mean is at most \(C\exp(-c b' p/T)\) by the same conditional block argument (replace \(e^{-1}\) by \(e^{-c_0}\) on success). Its fixed Hölder norm is at most \(C e^{C b'}\delta_N^{-C}\) after cyclically rerooting to \(I=[0,b'-1]\); this uses only physical Lipschitz growth and bounded derivative of \(e^{-u}\) for \(u\ge0\). The true stability-weighted positive periodic measure at any period \(d\asymp N\) has norm-uniform exponential equidistribution (weighted_periodic_equidistribution.md). Hence for that periodic measure the expected categorical Laplace transform is at most
\[
 C e^{-c b'\delta_N^C/(1+\log(1/\delta_N))}
          +C e^{-c'd+C b'}\delta_N^{-C}.                                  \tag{2}
\]
The estimate is uniform for all cyclic interval shifts, all colors and all such periods. It also holds with the actual positive squared literal W6 root weights for \(d\asymp N\), by their uniform positive stability comparison, or with a nonnegative measure pointwise bounded by a fixed constant times that stability measure.

Let \(Q_m=\lfloor c_* m/[M(\log N)^3]\rfloor\), the same low-count threshold as 8607762a8e00e848 (decrease the fixed \(c_*>0\) if required). For any physical clock \(m\asymp N\) consisting of these periodic labels, partition its chronology into intervals of lengths in \([b,2b]\), distributing the last remainder. If the total count for color \(j\) is at most \(Q_m\), at least one interval has count at most \(2b Q_m/m\), by the weighted-average argument. Markov's inequality with (2) bounds the positive mass of this exceptional low histogram by
\[
 C N \exp(2bQ_m/m)\left(
       e^{-c b\delta_N^C/(1+\log(1/\delta_N))}
       +e^{-c'd+2Cb}\delta_N^{-C}\right)
   \le e^{-N^{1/4}}                                                        \tag{3}
\]
for all sufficiently large \(N\), changing constants in the final exponent if necessary. Indeed \(1/[M(\log N)^3]=o(\delta_N^C/(1+\log(1/\delta_N)))\) for every fixed \(C\) at the admitted slow radius, and \(b'=o(d)\). This proof does not claim independence of physical visits. The formal categorical draws are independent, and the positive orbit measure uses the actual Gibbs prefix inequality. It is also valid if the physical clock is a **double repetition** \(m=2d\) at primitive or nonprimitive period \(d\asymp N\): each tested block is shorter than \(d\), can be cyclically rerooted on that period, and the probability argument for the repeated chronological array does not require independence of its two physical laps.

## 2. Primitive singleton signed histograms

For each full rooted orbit at clock \(m\), let
\[
 P_x(z)=\prod_{t=0}^{m-1}\left(\sum_{j=0}^M z_j\pi_j(F^t x)\right).
\]
Its coefficient \([z^\alpha]P_x\) is exactly the formal categorical histogram probability, and is invariant under cyclic rerooting. By 8607762a8e00e848 §2, the complete literal signed singleton coefficient at any histogram obeys \(B_N=C N\exp((\log N)^{C_1})\), and if some nonbackground count \(\alpha_j\le Q_m\) it obeys \(e^{-c\beta_N m}\), with \(\beta_N=(\log N)^{-o(1)}\). These estimates come from the actual complex no-hit contour there, not a modulus sum of all orbit amplitudes.

We now subtract the imprimitive roots **before** using those histogram estimates. On a repeated physical orbit of minimal proper period \(d\mid m\), the exact corrected coefficient satisfies
\[
 |\beta_m^{\rm corr}(x)|\le C|\det(I-DF^d(x))|^{-1}e^{-c(m-2d)}.
\]
This is the repeated hyperbolic multiplier estimate of d32eb959 §1; the literal W6 modulus differs by a uniformly bounded relative factor on these proportional clocks by the actual corrected/W6 comparison. For \(d\le m/3\), summing all such \(d\) by the positive fixed-fibre stability mass gives an exponentially small absolute total even without a histogram restriction. For \(d=m/2\), the total absolute mass is \(O(1)\), and a low histogram coefficient is bounded by the positive low-count probability (3) for its repeated chronological array. Thus the literal **primitive-restricted** singleton coefficient is at most \(B_N+O(1)\) for any histogram and at most \(e^{-cN^{1/4}}\) for any histogram low in some nonbackground color. Complex conjugation gives the negative sign version, because histogram coefficients themselves are real. No unsigned exponential whole-singleton sum has been used.

## 3. Exact equality-partition factorization with positive higher blocks

For a fixed finite set of shore labels, use Möbius inversion on their actual equality partition of primitive geometric orbits. A block \(I\) of equal geometric orbit is empty unless all its primitive clocks agree, say \(m\). Within such a block, using true cyclic invariance and histogram invariance, the coefficient of its array of histograms is
\[
 T_I((\alpha_i)_{i\in I})
   =\sum_{o\text{ primitive geometric period }m}
      m^{|I|}\prod_{i\in I}
       \left(\beta^{\epsilon_i}_{N,m}(o)[z^{\alpha_i}]P_o(z)\right).
                                                                            \tag{4}
\]
The multiplicity \(m^{|I|}\) is all separately chosen rooted labels; using one rooted sum instead gives \(m^{|I|-1}\). If \(|I|=1\) this is the signed primitive singleton of §2. If \(|I|\ge2\), the absolute measure in (4) is at most a polynomial in \(N\) times the actual positive squared stability-weighted measure, by the bounded (indeed exponentially small) maximum amplitude and its uniform positive stability comparison. Thus it is bounded by a polynomial even on arbitrary histograms; on a low histogram in any one shore, it is \(e^{-cN^{1/4}}\) after decreasing \(c\), by (3). The other histogram factors are probabilities at most one. These positive-block estimates do not require a separate charged-phase cancellation under the mask.

For a prescribed partition \(\rho\) of the \(q\) labeled shores, the sum where every block shares an orbit, with no restriction between blocks, exactly factors by (4) for fixed histograms. Actual **pairwise distinct primitive geometric orbits** have indicator
\[
 \sum_{\rho}\left(\prod_{I\in\rho}(-1)^{|I|-1}(|I|-1)!\right)
   {\bf1}_{\text{orbit equality within every block of }\rho},
                                                                            \tag{5}
\]
by the signed permutation-cycle argument of d32eb959. This is valid for unequal clocks as well, interpreting impossible equality blocks as zero. All these coefficients now obey the primitive low histogram suppression or bounded positive block estimate above.

## 4. Complete multi-shore random matching probability and signed deletion

For each shore, draw its categorical labels independently according to \(\pi_j(F^t x_i)\). Even when two shores share the same underlying physical orbit, their formal categorical draws are independent arrays. Since matched dates are distinct separately on every shore, conditional probability that no position in the matching has the same common **nonbackground** label on all \(q\) shores is exactly the product in (1). Given all complete categorical arrays, averaging over independent uniform ordered date lists depends only on the \(q\) histograms by invariance under independent permutations of date indices. Call this exact probability \(Q_k(\alpha_1,\dots,\alpha_q)\in[0,1]\). For each partition term in (5), regroup into histograms and use (4); the coefficient factor is the product over its blocks, multiplied by this same \(Q_k\). Thus all bad histogram terms (some \(\alpha_{i,j}\le Q_{m_i}\)) cost at most
\[
 (BN+1)^{q(M+1)}\,e^{-cN^{1/4}}\,(B_N+N^{C_q})^{q-1}=O_D(N^{-D}),
\]
including the fixed partition factors.

On good histograms, after fewer than \(k\) matched positions every nonbackground color has residual count at least \(Q_{m_i}-k\) on every shore. Conditional on the exact previously sampled dates, the next dates are uniform on the respective remaining dates independently. The conditional probability of a common nonbackground label is therefore at least
\[
 \sum_{j=1}^M\prod_{i=1}^q
       \frac{Q_{m_i}-k}{m_i}
 \ \ge \ \frac{c_q}{M^{q-1}(\log N)^{3q}},
\]
for large \(N\), since \(k\ll Q_{m_i}\) for all fixed \(K\). This holds for every possible previously sampled prefix, including under the no-contact condition after averaging such prefixes. Hence
\[
 Q_k\le\exp\left(-c_q k/[M^{q-1}(\log N)^{3q}]\right).
\]
Multiply this by the same histogram type count and coefficient bounds, and choose one fixed \(K\) exceeding all the finite powers \(C_1+3q+O(1)\). The resulting bound is superpolynomial because \(M=(\log N)^{o(1)}\). Summing the finitely many partition terms proves (1).

## 5. Literal contact-witness formula and its boundary

The identity \(1-\prod_{\ell=1}^k(1-\chi_\ell)=\sum_{r=1}^k\chi_r\prod_{\ell<r}(1-\chi_\ell)\) is exact. For each witness \(r\), independently cyclically reroot every shore at its witness date. The distinct geometric condition is invariant under all of these rerootings, and the actual unmarked literal \(\beta_i^{\epsilon_i}\) is cyclically invariant. The remaining earlier dates relative to the witness are now uniform independent ordered lists of \(r-1\) distinct **nonzero** dates on each shore, exactly as in the actual pair proof. Thus the entire unmarked signed product over distinct primitive orbits equals, up to \(O_D(N^{-D})\), the sum over \(r=1,\ldots,k\) of
\[
 \mathbb E_{\rm relative\ dates}\!
 \sum_{\substack{x_i\text{ primitive}\\\operatorname{orb}(x_i)\text{ pairwise distinct}}}
 \left(\prod_i\beta_i^{\epsilon_i}(x_i)\right)
 \chi_q(x_1,\ldots,x_q)
 \prod_{\ell<r}\bigl(1-\chi_q(F^{a_{\ell,1}}x_1,\ldots,F^{a_{\ell,q}}x_q)\bigr).
                                                                            \tag{6}
\]
Whenever any two witness points are separated by at least the fixed encounter radius \(\delta_N\), each common categorical term has at least one point outside that cell's enlarged ball, hence \(\chi_q\le M E_N\). Removing this far witness tail in (6) costs a superexponentially small error even against the full absolute \(q\)-root product: its exponential half-density bound costs only \(e^{C_q N}\), and there are only \(\log^K N\) terms with other factors in \([0,1]\). The analytical transfer in §§2–4 was done with the genuine analytic partition throughout, not this final hard witness patch.

This gives a complete signed primitive localization to a common actual contact at the exact original clocks. It is not a reduction to a fixed chosen close orbit tuple or to arbitrary independent phase signs. For \(q=3\), it retains the genuine split/join signed compensator after geometric coincidences, but does not show that the surviving long orbit can be cut into the other two actual primitive pieces nor evaluate the phase differences of those pieces. No assertion about radial clock tails, the common-event truncated higher loop moments, native density or Sine2 follows.
