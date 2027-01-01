# Full triangular same-radius value and mixed energy of the canonical all-upper W6 integer-area aperture

**Candidate extension of the physically audited canonical phase-cap lift d070f8fb.** The same actual selected weighted common-flight excess family, with arbitrary upper and lower permutations, all relative cycle lengths and all counts \(k\le BN/d\), has signed coefficient absolute mass \(o(1)\) on EVERY fixed output Heisenberg band \(1\le m\le BN\), both for the actual same-radius bounded positive-ratio SP observable and the normalized differentiated canonical energy. This is not just the unreflected \(m<N/2\) range. Preserve the exact finite triangular numerator reflection and equality shell, all matched primitive completions, actual feedback and local physical defects. The new mechanism is a sharp total numerator-degree shell bound from homogeneous first-excess markers and one linear duration constraint: it pays the exceptional \(O(N)\) response without requiring any new oscillatory estimate. The full matched reference and unmarked/unmatched primitive residual remain distinct; no estimate for a generic pair without the common-flight phase-cap hypotheses or claim of BGS/J₂ closure.

## 1. Exact full triangular kernel at common radius

Write \(R(x,T,S)=(1-xT)(1-xS)/[(1-x)(1-xTS)]\), as TRACE1210. Act on monomial \(x^pT^AS^B\), nonnegative integer degrees \(A,B\le p\), by the true finite map \(H_N\): direct if \(A+B\le N\), reflected if \(A+B<N\) to \(x^{p+N-A-B}T^{N-B}S^{N-A}\). Act on each term of its genuine R completion. This is linear and only increases x-clock. Fix \(y=e^{a/N}\), \(a>0\) fixed, \(g=N-A-B\), \(L=A+B\). The exact same-radius coefficient is

\[
 K^{(y)}_{N,m}(p,A,B)=[x^m]\{H_N(x^pT^AS^BR)\}\big|_{T=S=y}.
\]
It is zero if \(g<0\), and for \(g=0\) equals \(y^N{\bf1}_{m\ge p}\). For \(g\ge1\) it is
\[
  K^{(y)}_{N,m}(p,A,B)
 = y^L{\bf1}_{m=p}+(1-y)^2
    \sum_{n=0}^{\min(m-p-1,g-1)} y^{L+2n}.                       \tag{1}
\]
The sum is empty if its upper bound negative. In particular all these complete scalar kernels are nonnegative on the positive common radius; the selected profile coefficients subsequently multiplying them are signed.

Proof of (1). Expand
\[
 R=1+\sum_{s\ge1}x^s\sum_{n=0}^{s-1}(TS)^n(1-T)(1-S).
\]
In each n row choose \(\alpha,\beta\in\{0,1\}\), \(\delta=\alpha+\beta\), coefficient \((-1)^\delta\), degrees \(A+n+\alpha,B+n+\beta\). The direct part survives precisely \(2n+\delta\le g\), with output \(m\ge p+n+1\), value \(y^{L+2n+\delta}\). For the reflected part \(2n+\delta<g\), put \(n'=g-n-\delta\); condition becomes \(2n'+\delta>g\), \(n'\le g-\delta\). Reflection swaps the old marker indices and changes the total numerator degree to \(2N-L-2n-\delta=L+2n'+\delta\). Output lower bound is \(p+n'+1\), since \(p+s+g-2n-\delta\ge p+(n+1)+g-2n-\delta\). Thus direct plus reflected enumerate exactly one term per nonnegative \(n'\le g-\delta\) with \(m\ge p+n'+1\). This is the same exact reindexing as TRACE1210(D), but prior to any Euler derivatives. For \(n'\le g-2\) sum four terms to \(y^{L+2n'}(1-y)^2\); for \(n'=g-1\) sum three terms to \(y^{L+2g-2}(1-y)^2-y^{L+2g}\); \(n'=g\) has sole term \(y^{L+2g}\). At the output \(m=p+g\) only the three-term last row occurs; its missing term is supplied exactly by the reflected **constant** monomial \(y^{2N-L}=y^{L+2g}\) on that output clock. At \(m\ge p+g+1\) the last sole row already supplies it. The direct constant is \(y^L{\bf1}_{m=p}\). This includes \(g=1\) with no earlier complete rows. For \(g=0\) only direct constant and direct \(n=0,\alpha=\beta=0\) survive; \(g<0\) none. Proof complete.

For comparison the exactly established mixed Euler response TRACE1210(D) on the same monomial and matched R is
\[
 K^{(2)}_{N,m}(p,A,B)=
 \begin{cases}
 AB{\bf1}_{m=p}+\min((m-p)_+,g),&g>0,\\
 AB{\bf1}_{m\ge p},&g=0,\\
 0,&g<0.
 \end{cases}                                                     \tag{2}
\]
No derivative of (1) with respect to the common variable y is used: that would include wrong same-shore terms; (2) is the independent exact mixed-marker Euler identity.

For a fixed \(B_0>0\), sum \(1\le m\le M=\lfloor B_0N\rfloor\), and define the weighted output seminorms
\[
  {\cal V}_N(F)=N^{-2}\sum_{m=1}^M \left|[x^m]
             D_TD_S H_N F\big|_{T=S=1}\right|,
 \qquad
 {\cal S}_{N,a}(F)=\sum_{m=0}^M e^{-a-2am/N}
                    \left|[x^m]H_N F\big|_{T=S=y}\right|.
\]
Any further uniformly bounded deterministic clock weight preserves their bounds. For both, the monomial-R kernel has the universal joint upper bound
\[
 \big({\cal V}_N+{\cal S}_{N,a}\big)(x^pT^AS^BR)
 \ \le C_{a,B_0}\,[{\bf1}_{A+B<N}+N{\bf1}_{A+B=N}].                \tag{3}
\]
Indeed \(A+B<N\) implies \(A,B\le N\), isolated (2) normalized by \(N^2\) at most1, plateau at most \(N/N^2\) per output. In (1), \(y^{L+2n}\le e^{2a}\), \((1-y)^2\le C_a/N^2\), sum at most N terms, isolated bounded, and output weight at most fixed C. Equality kernel has at most O(N) total. This is an absolute **sum over output clocks** after exact reflection and R, not an absolute sum over the individual triangular raw terms.

## 2. Actual finite matched factor and exceptional spectator-only shell

The exact actual universal matched factor is \(R A_N\) with \(A_N=L_N^{light}\exp E_N^{heavy}\) from TRACE1210(C), retaining all primitive names before own-name corrections of excess records. Truncate in original x-degree \(\le M\) since all marker supports satisfy \(p\ge\max(A,B)\) and H_N never decreases clock. Here \(\|A_N\|_1\le C_{B_0}\) on all retained source degrees, and the sum of absolute coefficients of exact positive marker shell \(A+B=N\) is \(O_{B_0}(N^{-2})\). For completeness \(L_N^{light}\) has fixed-radius exponential \(\ell^1\) tail; \(E_N^{heavy}\) has total norm O(N^-1) and every positive marker shell O(N^-2), since a period d contributes only to positive shells d and 2d. In the exponent products choose one positive shell factor and sum all others absolutely, giving positive-shell bound \(O(N^{-2})\) for exp minus1, as TRACE1210 §4. Convolution with light retains the N-shell bound (split the final positive shell between light and heavy; light N-shell exp-small). We use the exact true \(A_N\), not an approximate matched factor treated as harmless before the triangle. This controls the case where the entire equality shell is supplied by matched spectators alone.

Excess target own-name matched factors and multiple-lap corrections are treated by original H/G division before multiplying universal R A_N, exactly as d070f8fb §4 / 6b1efb12. The local corrections are nonnegative-clock coefficient series relative to the product of first marker factors, including actual exact numerator degree as formal coefficients. The fixed-polynomial-norm inverse bound uses \((1-T^{m_\gamma})\) divisibility of \(P_{\gamma,j}(T^{m_\gamma})\) for j>0; retain the **polynomial coefficients**, not an evaluation at real y before the triangle. For each target primitive with \(r\) distinct reference flights, period \(m_\gamma\ge rd\), its quotient relative correction (after extracting the first marker, scalar ground etc.) has coefficient \(\ell^1\) norm \(\le N^C e^{-crd}\) on \(|T|,|S|\le e^{a/N}\) and x-degree \(\le M\). In fact from the long primitive lap/Cauchy norm and analytic \(G_\gamma^{-1}\) these estimates hold with unweighted coefficient \(\ell^1\) as well (all radii at least1, additional polynomial derivative cost already in the permitted N^C). Every coefficient shift in x/marker degrees is nonnegative. They may change this term's degree equation below, but only on the already superpolynomial local-error subfamily; no shell-count assumption for them.

## 3. Uniform integrated phase-cap suppression and true marker degree support

Use same actual normalized charts, global soft atlas, phase-cap raw geometry, exact endpoint product transfer, and full local packets as d070f8fb §§1–4 (physical independent audit signed_cycle). All those physical/local estimates require only total clock \(\le B_0N\), not \(p<N/2\): pressure finite word correction \(e^{Cp/N^2}\), chart geometry and Green locality, good-track offsets, exact scalar/corrected coefficients, conditional endpoint atom caps, denominator bounds, and raw duration-buffer are unchanged for each fixed B_0. The earlier restriction \(\eta<1/2\) was only to avoid needing this separate projected R response. Source-good \(J_g=\log^3 N\), atom \(J_a=\log^2N\), reference length \(d=\log^4N\) fixed as before.

For each duration vector \(\mathbf d=(d_1,\ldots,d_k)\), \(p=\sum d_i\le M\), and all upper/lower permutations \(\sigma,\tau\) with no common successor, after actual signed continuous endpoint integration including atlas sum, the defect-free ideal ground coefficient is bounded by

    C^k N^(-k-c0 k),

with uniform fixed \(c_0>0\). This is the product of full free-base anchor-swap transposition gains and all other integer-area phase-cap row gains with their exact local real/mark corrections. In particular q2 uses signed total across all chart colors before modulus, not independent per-chart estimates. The actual all-primitive corrections are obtained by local word/packet, hard-core good-word and replacement expansions. For any fixed \(D>0\), the sum of absolute integrated contributions over **nonempty defect selections** at this fixed schedule is bounded by

    N^(-D) C^k N^(-k-c0 k),                                      (4)

when measured with the additional own-name coefficient-series \(\ell^1\) weights. Reason: proof of d070f8fb §4 / 6b1efb12 §5 gives relative loss at most a fixed power N per affected flight/group, while the actual source-good vertex/edge and endpoint error, exact localized packets and own-target series sizes are \(e^{-c(\log N)^2}\), \(e^{-c(\log N)^3}\), or \(e^{-c r(\log N)^4}\) after those polynomial losses. There are at most \(O(k)\le O(N)\) originating factors. Connected tree sum and independent local increment geometric majorant thus \(1+O_D(N^{-D})\); subtract its empty product contribution for (4). Overlapping support charges only enlarge positive estimates. This includes mixed factors touching either of the two relative charts of a flight's endpoints. The untouched transposition/small-cycle gains and uniform remaining large-row gains are as established. Every finite marker polynomial factor (below) can be kept outside the signed area integrations, depending only on the true target cycle durations. There is no estimate of the absolute raw individual orbit coefficients. This distinction is essential in using (4).

At a defect-free leading target primitive \(\gamma\) on the upper shore with cycle label set C in permutation \(\sigma\), its first-excess marker factor is exactly \(1-T^{m_\gamma}\), where \(m_\gamma=\sum_{i\in C}d_i\); on lower shore the factor is \(1-S^{m_{\gamma'}}\). All leading excess target names distinct/primitive by the shared-track goodness/overlap construction, so each contributes once, as in 1403c484. Their product expansion has at most \(2^{\#\sigma+\#\tau}\le 4^k\) signed monomials. Each such monomial degrees are

    A_core = sum_i epsilon_i d_i,       B_core = sum_i epsilon'_i d_i,
    A_core+B_core = sum_i c_i d_i,      c_i=epsilon_i+epsilon'_i in {0,1,2}.

Here \(\epsilon_i,\epsilon'_i\in\{0,1\}\) constant on the respective shore cycles. This is exact homogeneous support in the **untruncated** first-marker polynomial; no cancellation or sign claim about its coefficient sum (which is zero under one marker set to1). Markers of defects can include other powers or coefficient shifts; those terms already paid (4). Do not use the leading support assertion on the full own-name corrected series.

For a fixed choice of the two cycle subsets, a fixed spectator monomial \(x^\ell T^uS^v\) from \(A_N\), and fixed topology, its unshifted total clock is \(p+\ell\), total marker degree \(A+B=\sum c_i d_i+u+v\). Equality shell N is precisely one linear equation

    sum_i c_i d_i = N-u-v.                                      (5)

If all c_i=0 the raw core monomial is the constant in its marker variables, and shell occurs only for spectator-only shell \(u+v=N\). Section 2 yields its own \(O(N^{-2})\) mass. Otherwise some c_j≥1; choose e.g. first such label j. With all other durations fixed, (5) determines at most one integer d_j, even if it is not legal or min-length fails. Thus for \(\sum d_i\le M\) the number of shell-admissible positive integer duration lists is bounded by \(\binom{M}{k-1}\) (sum of remaining k−1 positive ints ≤M). The unconstrained count is \(\binom{M}{k}\). Buffer/readied profile restrictions and spectator clock \(\ell\) only lower these counts. There is no divisibility assumption on N or parity needed; all topology-dependent c_i known before the duration sum. This is the missing dimension factor of N in the exceptional shell.

The topological permutation count \(\le(k!)^2\), exact label quotient \(k!\), hence count \(\le k!\). One may take absolute sum after signed integration/chart summation at each fixed schedule/marker subset, before applying (3). The defect-free source coefficient remains bounded \(C^kN^{-k-c_0k}\) independent of actual fixed marker subset, since these monomial coefficients are ±1 and depend only on topology and duration. No need for exact central Frobenius character transform when every cycle already has a negative power per label.

## 4. Full finite triangular absolute-band bounds

For both output norms of §1, all defect-free off-equality monomials use the O(1) response in (3) and \(\|A_N\|_1=O(1)\). Summing at fixed k over all durations, permutations, and marker subsets costs at most

    C^k N^(-k-c0 k) k! binom(M,k) * 4^k * O(1)
      <= C'^(k) B0^k N^(-c0 k).                                 (6)

For the equality shell with some c_j>0, use its O(N) response and (5) instead of all durations. Total at most

    C^k N^(-k-c0 k) k! binom(M,k-1) * 4^k * O(N)
      <= C'^(k) k B0^(k-1) N^(-c0 k).                           (7)

This uses a uniform count for each fixed spectator power and fixed cycle subsets, despite actual coefficient dependence on durations. Sum spectator absolute coefficients only once. If all c_j=0, shell spectator \(\ell^1\) is O(N^-2), and after O(N) response this has extra O(1/N) versus (6), with no duration constraint needed. Equivalently heavy exact matched correction is not dropped and its exceptional shell is controlled. Equations (6)–(7) include any fixed output band B0>0, without a small-radius pressure restriction on the scale. Summing over k≥2 gives \(O(N^{-2c_0})=o(1)\) after constants, upper extending beyond physical k harmless.

For all terms with ≥1 local defect selection use (4) and \(\|A_N\|_1=O(1)\), sum all duration lists freely and pay worst shell factor O(N) from (3). Marker subset count as above (the series corrections already bounded in \(\ell^1\)). Their total bounded by \(O_D(N^{1-D})\sum_{k\ge2}(C B_0 N^{-c_0})^k=o(1)\) for any sufficiently large D. Since H_N never decreases original x-clock, no input p>M arises. Exact nonnegative coefficient shifts in own-name correction and in all spectator completions ensure no missing lower-clock aliases. All formal manipulations take place in the finite x-degree truncation before H_N, where exact H/G polynomial division and matched factor are valid. Absolute output seminorms are taken only after the finite triangular completion of R, NOT after expanding its canceled individual terms. This is essential: a naive separate absolute sum over R rows and reflected monomials would lose polynomial N factors even away from the seam.

We conclude for the actual canonical phase-cap selected W6 excess germ completed by all its matched spectators,
\[
 {\cal V}_N(\text{selected full germ})+
 {\cal S}_{N,a}(\text{selected full germ})=o(1).
\]
The original full canonical w-weighted differentiated statistic, scaled by \(N^{-2}\), and every fixed bounded same-radius SP clock-weight test through any finite scaled clock B0 are therefore unchanged by deleting this actual geometric weighted family. In particular canonical window \(5N/4\le m\le7N/4\) includes all reflected output terms, the equality shell, all upper and lower primitive target cycle counts, and all matched completions. No assumption \(p<N/2\) or any parity restriction survives this extension. The selected geometric mask still has exact weight1 on the buffered, stronger good arbitrary-skew Planck-close common-flight class of d070f8fb, and its weighted complement compensates that class where previous raw positive divergence applies. The equality-shell argument does **not** make an arbitrary scaled same-radius ratio signed sum small just from full-germ positivity or low-clock moment tests; it specifically requires the per-label oscillatory phase-cap suppression established on this actual library. Remaining unmatched profiles without such common tracks/canonical apertures still require an independent analysis. No native full spectral universality assertion.
