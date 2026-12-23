# Four sewing cycles: reduction to a single spectral insertion

**BGS-TRACE-1022.**
This note concerns the original zero-character fixed map \(U=U_N\) at \(\tau=10^{-80}\), \(N=41^n\). It uses the suffix-register coefficient, signed eligibility reduction and sewing convention of [the three-cycle theorem](native_foreign_three_cycle_cancellation.md). It reduces a selected coefficient to a precise native spectral sum; it does not assert that this sum, the four-cycle coefficient, or the complete form factor tends to zero.

Write \(U=\sum_v W_v\), \(W_v=\kappa_vF_v\), \(p_v=|\kappa_v|^2\), \(B=\sum_v p_vW_v\), \(A=BU^*\), and \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). Put \(q_d=\operatorname{tr}_N U^d\), \(w(t)=16(1-4|t-3/2|)_+^2\), and \(f(t)=t^2w(t)\). The original time and canonical normalization are unchanged. In addition to the inputs in the three-cycle theorem, use the fixed-strength moment bounds of [the signed Weyl operator certificate, §1](physical_native_signed_weyl_fold_operator_certificate.md):
\[
 \gamma=\sum_vp_v^2=O_\tau(N^{-1-\eta}),\quad
 \sum_vp_v^3=O_\tau(N^{-2-\eta}),\quad
 \|B\|_2=O_\tau(N^{-1-\eta/2})
 \tag{1}
\]
for some fixed \(\eta>0\). Indeed the published power purity and \(p_* = O_\tau(\log N/N)\) imply \(\sum_v p_v^3\le p_*\gamma\); orthogonality of the unitary Weyl translates gives \(\|B\|_2^2=\sum_vp_v^3\). We weaken the power exponent \(\eta\) if necessary to absorb the logarithm and make (1) simultaneous. All norm subscripts on matrices use normalized Hilbert–Schmidt norms unless indicated otherwise.

**Theorem.** At every elementary order \(2\le k\le14\), the canonically normalized genuine-foreign coefficient with four sewing cycles, after the common cutoff average of §1, equals its single-insertion spectral sum (9) below plus \(o(1)\). Under any of the sufficient native occupancy estimates in §5 this selected coefficient is \(o(1)\). The occupancy estimates are not established here. An analogous exactly specified joint correction includes a mirror, genuinely unflagged insertion; its bulk is (10). This is not a reduction of the entire unflagged coefficient.

## 1. One cutoff average for exact polynomial weights away from junctions

Let \(P_k=100-7k\), \(g_k=\gcd(k,100)\), \(Q_k=P_k/g_k\), \(c_k=100/P_k\). For each \(2\le k\le14\) take three independent uniform variables on \(\{0,\ldots,Q_k-1\}\) and three on \(\{-(Q_k-1),\ldots,0\}\); let \(Z\) be the sum of all these variables. Let \(\varphi=\mathbf1_{[-1/2,1/2]}^{*6}\). It is compact, nonnegative, and continuous; with \(\widehat\varphi(\xi)=(\sin(\pi\xi)/(\pi\xi))^6\), multiplication by \(x^j\) for \(0\le j\le4\) leaves its Fourier transform vanishing at all nonzero integers. Hence \(\sum_b (b+t)^j\varphi(b+t)\) is constant in \(t\), and the \(j=0\) constant is one. This can be seen by computing each Fourier coefficient of the continuous periodic sum, integrating the finitely overlapping translates; all nonconstant coefficients vanish.

At residue \(a=m\bmod100\), put \(t_a=\lceil7a/100\rceil-7a/100\) and choose \(B_a\) with probabilities \(\mathbb P(B_a=b)=\varphi(b+t_a)\), with the entire finite vector of choices \((B_0,\ldots,B_{99})\) sampled once, independently of \(Z\). Use
\[
 L(m)=\lceil7m/100\rceil+Z+B_{m\bmod100},\qquad M=m-kL(m),\qquad
 \widetilde W_{k,M}=\mathbb E\sum_{m:\,m-kL(m)=M} f(m/N).
 \tag{2}
\]
This is a finite average over deterministic cutoff functions; no matrix, time or eigenphase is randomized. It is the same average for every \(k\). The exact full observable, when decomposed at each cutoff, is unchanged by averaging.

Write \(m=100h+a\). The congruence for a unique integer lift \(h\) is
\[
 M+k(Z+B_a)\equiv a-k\lceil7a/100\rceil\pmod{P_k}.
\]
It requires \(a\equiv M\pmod{g_k}\); there are \(100/g_k\) such residues. Each admissible congruence has probability \(1/Q_k\). In expanding a moment of degree at most four in \(Z+B_a+t_a\), every term uses at most four of the six independent uniforms of modulus \(Q_k\). Conditioning leaves an unused uniform to randomize the congruence, so the moment times the indicator is its unconditional moment divided by \(Q_k\). From the periodic moment identity above this unconditional moment \(\mu_j\) is independent of \(a\). On the congruence, \(m=c_kM+c_k k(Z+B_a+t_a)\). Since \(f\) is compactly supported, Lipschitz and polynomial of degree at most four on finitely many intervals, outside boundedly many \(M\) near the rescaled junctions one obtains the exact formula
\[
 \widetilde W_{k,M}
   =c_k\sum_{j=0}^4\frac{\mu_j}{j!}(c_k k/N)^j f^{(j)}(c_k M/N).
 \tag{3}
\]
Thus every fixed \(d\)-th difference is \(O(N^{-d})\) off bounded junction neighborhoods. At the junctions Lipschitz continuity gives \(\widetilde W_{k,M}=c_k f(c_kM/N)+O(N^{-1})\) and every fixed positive-order difference there is \(O(N^{-1})\). In particular \(\sum|\widetilde W_{k,M}-\widetilde W_{k,M+1}|=O(1)\) and the total variation of this first difference is \(O(N^{-1})\). This polynomial smoothing is a strengthening of [TRACE-1019, §2](native_restart_fusion_and_clock_smoothing.md).

## 2. Effective suffix lengths in the maximal positive case

We import the exact elementary entries, fixed-overlap estimates, and rank-one contraction with prefactor \(N^{c-k}\) from [the three-cycle theorem, §§2–3](native_foreign_three_cycle_cancellation.md). They are uniform for the bounded cutoff shifts in (2). The number \(p\) of positive incoming gaps satisfies \(p\le k\), since a double-free predecessor cancels at the paired projector. For \(p=k\) there is one positive shore at each arrival, hence no natural closure, and the independent baseline suffix grades have iid law \(p_v\). In reverse chronological order the local sewn product at source label \(i\) contains
\[
 \cdots E_{\pi(i)}^*D_iE_i^*D_{\pi^{-1}(i)}\cdots,\qquad
 \pi=\beta^{-1}\alpha .
 \tag{4}
\]
Here \(D_i,E_i\) are the upper and lower middle connectors of the cited sewing proof, and \(\alpha,\beta\) their successor permutations.

Suppose the outgoing lower gap at \(i\) is nonpositive, and write \(v_1,v_2,\ldots\) for the ending suffix grades in reverse spatial order. At lower width \(h>0\), \(E_i^*\) inserts \(W_{v_1}\cdots W_{v_h}\). The predecessor substitution at the opposite upper positive gap, if selected, puts \(-W_{v_{h+1}}\) at the left edge of the adjacent \(D_{\pi^{-1}(i)}\). Thus a nonempty effective lower length \(t\) arises either from width \(t\) with the opposite guard unaltered or from width \(t-1\) with that guard substituted. In the latter case one fewer step remains in the pure opposite gap. At \(t=1\) the latter is exactly the negative touching foreign equality entry. Both alternatives give the same ordered \(t\)-letter weighted string in (4), with signs plus and minus, respectively, and both are genuinely foreign: if the target is the immediate next upper label, its upper gap is positive, while any other target is separated above by at least two increments \(L-R\), more than \(L\). The mirrored calculation in \(E_{\pi(i)}^*D_i\) gives the upper effective strings with adjoints. Nonempty upper effective strings alone are not genuine foreign entries. A repeated grade in the two opposite strings presents no commutation or independence issue: the complete order of the strings does not change.

An active block means one such nonempty effective string, and \(s\) is the number of blocks. Different active blocks have different opposing positive gaps. If a block uses option \(\epsilon=1\) (substitution), its pure opposing gap has minimum 0; for \(\epsilon=0\) it has minimum 1. Effective lengths at the fixed cutoff edge can be discarded by first taking the overlap-rank saving at cutoff \(R-1\), so both width alternatives are retained for every effective length under consideration. For \(J=M-\sum_b\epsilon_b\), the respective pure upper and lower totals are
\[
 J+\sum_{\mathrm{upper}\ b}t_b,\qquad
 J+\sum_{\mathrm{lower}\ b}t_b.
\]
At fixed \(J\), the effective pattern, the pure durations and suffix grading, neither traces nor placement counts depend on the \(\epsilon_b\)'s. If \(z\) marked durations are zero, their choices are forced to \(\epsilon_b=1\). With the forward shift \(\mathcal T\), the exact signed weight from all such choices is
\[
 (-1)^s(\mathcal T-1)^{s-z}\widetilde W_{k,J+z}.
 \tag{5}
\]
This is an elementary finite-difference identity in any sewing cycle count; a genuine-foreign selection at maximal rank means at least one lower effective block.

## 3. Removal of other four-cycle contributions

We record the details to separate the remaining single insertion from artificial boundary terms. At fixed cyclic orders, widths and positive support the bare four-cycle placement budget across clocks is \(O(N^{3+p-k})\). More precisely, with \(c_a\) active cycles and a mixed active cycle, imposing the \(c_a\) cycle exponents and the upper shore total removes \(c_a+1\) variables by a unimodular minor: take two opposite-side variables in the mixed cycle and one in every other cycle. Thus \(z\) fixed-duration variables at maximal rank leave canonical budget \(O(N^{4-c_a-z})\) per independent exponent vector, and one fewer factor of \(N\) when the clocks are restricted to a bounded set. If all active cycles are monochrome, fix the pure clock and the split exponents on the two shores; the two totals determine the clock up to bounded multiplicity, giving the same total dimension. For an untouched active cycle its exponent can be summed in one free coordinate unless it is the only active cycle; (4) of the three-cycle theorem then saves at least \(\sqrt{\log N}\). This counting concerns actual rooted schedules and fixed collars, and is not an independence statement on the traces.

Suppose first \(p=k\). If at least two distinct iid grades occur in the weighted strings, the product of normalized cycle traces is \(O(N^{-2})\) times the uncorrected trace factors. For two once-used grades in one cycle average both to \(B\) or \(B^*\), then use Hilbert–Schmidt Cauchy through the intervening contractions. A repeated grade can instead be bounded by \(\sum p_v|\kappa_v|^d\le\gamma\) for \(d\ge2\); two cycles factor after the baseline suffix average. If \(s>z\), one finite difference in (5) costs \(1/N\). If \(s=z\ge2\), two directions have been fixed. The resulting borderline estimate has an untouched active \(q\) to sum if there is just one or two affected cycles. If there are three or more affected cycles, their independently averaged charges already gain \(N^{-3}\) or better, and the finite difference or a fixed variable gives the further saving. These cases are \(o(1)\). This includes a single effective block of length at least two.

The only way one iid grade occurs twice is at the terminal of the same source, on its two opposite outgoing sides, once each. Indeed a given outgoing string uses its own distinct suffix positions. Thus \(s=2\), each block has length one, and their two occurrences \(W_v^*,W_v\) are adjacent in (4): each is either the overlap term or the substituted predecessor on the neighboring positive connector with its corresponding zero connector. They give the scalar \(p_vI\), of average \(\gamma\). With no fixed boundary (5) is a second difference. Away from the bounded junctions it costs \(N^{-2}\); at junctions it costs \(N^{-1}\) and fixing \(J\) loses a clock dimension. The affected cycle is mixed if both relevant durations are positive, so the rank count, including a free untouched trace, applies at the junctions. If one duration is zero, use one difference and one fixed direction; if both are zero, use two fixed directions. All these terms are \(o(1)\). Thus only a single block of length one remains at maximal rank.

For \(p\le k-2\) the total bare budget is at most \(O(N)\). In sewn collars, each ending suffix slot is a paired site. An initial prefix slot copied on one shore adds one physical occurrence to a suffix grade. Copied on both shores it joins two suffix sites to give at least four physical occurrences; literally identical attachments require the same preceding label and equal widths and are excluded by the lower overlap veto. Fixed/fixed predecessor equality also joins distinct paired sites unless it is an identical comparison. Expand unequal tests into the test-free branch and the corresponding equality branch. Any component of size at least four costs \(\sum p_v^2\); two distinct triples cost at most \((\sum p_v^{3/2})^2\le\sum p_v^2\). Additional constraints and weights do not worsen either bound after coherent free summation. The only other genuine case has exactly one triple, a one-shore overlap or a forced pinning at a free predecessor. It leaves exactly one weighted factor in the sewn product and averages to \(B\) or \(B^*\). Thus (1) beats the \(O(N)\) budget. In particular this estimate does not replace a single triple by an incorrect fourth-moment charge.

For \(p=k-1\) there is exactly one arrival \(j\) with both gaps nonpositive. Denote the two preceding labels by \(h=\alpha^{-1}j\), \(i=\beta^{-1}j\); \(\pi(h)=i\). At every other arrival the active-block alternative of §2 works conditional on all grades and tests at \(j\): the latter refer only to the same reserved suffix positions at distances determined by the two fixed widths at \(j\). Their geometry is unchanged by any active effective width toggle elsewhere. A suffix equality tying an active grade costs \(\gamma\), and if there is no nontrivial equality, a once-used grade is averaged to \(B\); a recurring one costs \(\gamma\). Thus any active block away from \(j\), retaining the inactive corner, gains the first difference (or fixes a direction at a disabled gap), and the \(O(N^2)\) bare budget is beaten by (1).

It remains to examine the inactive corner with no active block elsewhere. If both widths are zero and \(h\ne i\), the genuine equality contributes \(-\gamma\) times the bare traces. For \(h=i\) it is excluded and the natural closure cancels the true restart. If both widths equal \(r>0\), \(h=i\) is impossible by the veto. Distinct predecessors have \(r\) independent attached pairs and an independent veto on the next pair; the two prefix products agree, cancel in the normalized trace, and the weight is \(+\gamma^r(1-\gamma)\) at pure equal clock \(M+r\). For \(r=1\) pair with the disjoint \(-\gamma\) at common pure clock to leave \(\gamma\) times a first difference and an \(O(\gamma^2)\) term, both small at reduced rank. For \(r\ge2\) the charge is already small. If the two positive widths are unequal and \(h\ne i\), the common prefix pays \(\gamma^{\min}\), the excess suffix is independent and inserts \(B^{|r_u-r_l|}\) or its adjoint, and both tested predecessors are outside those used ranges. If \(h=i\), there is a nontrivial equality of different suffix sites in the common prefix; the singleton trace is the excess affine-metaplectic word of fixed nonzero length, uniformly \(O_R(N^{-1})\) by [the three-cycle theorem, §1](native_foreign_three_cycle_cancellation.md). In either case (1) wins.

For just one positive overlap width \(r>0\), the test-free branch has \(B^r\) or \(B^{*r}\); \(r\ge2\) is small by Hilbert–Schmidt Cauchy. The nonconstant predecessor veto/equality branch gains \(\gamma\) by comparing independent sites when \(h\ne i\), in addition to the insertion. At \(h=i\) the test compares different sites at distances \(1\) and \(r+1\), and the singleton affine trace gives the additional \(O_R(N^{-1})\). For lower-only width 1 the test-free branch gives \(+B\) and unequal pure clocks \((M,M+1)\); this is not negligible separately. It supplies exactly the missing endpoint of the maximal-rank touching/width-one pair in §4. For upper-only width 1 the unflagged test-free branch supplies the mirror endpoint if the corresponding unflagged correction is included. That branch must not be added to the genuine-foreign coefficient itself.


## 4. The remaining Laurent coefficient

Fix the upper cyclic order \(\alpha=(1\,2\,\ldots\,k)\), sum over cyclic lower successors \(\beta\) with \(c(\beta^{-1}\alpha)=4\), and sum over choices \(P\) of upper-positive arrivals (lower-positive at the complementary arrivals). Neither shore is empty. Assign each gap to its sewn cycle as in (4), and let \(a_C,b_C\) count the upper- and lower-positive arrivals belonging to cycle \(C\). In particular \(\sum_C(a_C+b_C)=k\). Give every selected positive gap an integer duration \(d_e\ge1\), let both shore totals equal \(J\), and write
\[
 \Delta_C=\sum_{\substack{e\in C\\e\ {\rm upper}}}d_e
           -\sum_{\substack{e\in C\\e\ {\rm lower}}}d_e .
\]
Thus \(\sum_C\Delta_C=0\). Set \(\delta \widetilde W_{k,J}=\widetilde W_{k,J-1}-\widetilde W_{k,J}\).

For a single lower effective length-one string, transfer one step to its opposite upper duration. Then both totals equal \(J\), and its cycle trace is exactly \(\operatorname{tr}_N(U^{\Delta_C}A)\), with \(A=BU^*\). In this reindexing an opposite duration \(a\) originally contributed
\[
 \widetilde W_{k,J-1}\mathbf1_{a\ge2}-\widetilde W_{k,J}
   =\delta\widetilde W_{k,J}-\widetilde W_{k,J-1}\mathbf1_{a=1}.
 \tag{6}
\]
The lower-only inactive width-one test-free branch excluded from the separate bounds in §3 has the same normalized trace at \(a=1\) and matching \(M=J-1\), with coefficient \(+\widetilde W_{k,J-1}\). In the maximal-rank touching version its original opposite upper gap was one and consumed entirely, giving pure totals identical to the inactive short version. The matrices in (4) coincide, and the same covered upper and lower positional roots give the same coefficient. Geometric eligibility is unchanged: if \(h=i\), the inactive short entry \(d=L-1\) still has \(j=i+L\ne i+L-1\); the touching version with upper gap one has \(j=i+L+1\ne i+L\). The veto correction is already bounded in §3. Hence the endpoint in (6) is supplied exactly, up to \(o(1)\). This holds also if \(C\) is a singleton with its only positive duration consumed. The upper-only mirror, when included, has the adjoint matching.

Consequently the remaining genuine-foreign coefficient, as a complex canonical contribution, equals
\[
 \mathcal S_{k,4}^{\rm foreign}
 =\frac{(-1)^k}{k}\,N^{4-k}
  \sum_{\beta:\,c(\beta^{-1}\alpha)=4}\ \sum_P\ \sum_J \delta\widetilde W_{k,J}
  \sum_{\substack{d_e\ge1\\\mathrm{both\ totals}=J}}
  \ \sum_C a_C\operatorname{tr}_N(U^{\Delta_C}A)
                      \prod_{D\ne C}q_{\Delta_D}
 \tag{9}
\]
plus \(o(1)\). For this labeling convention, fix label 1 at the first lower-ordered log factor and then label in upper cyclic order; do not fix an additional independently distinguished upper position. The trace-log factor \(1/k\) remains after both physical roots are restored. An upper effective block alone is not part of this coefficient. If one adds its separately specified unflagged mirror and mirror endpoint, set
\[
 H=(A+A^*)/2,\qquad T=(A-A^*)/2.
\]
The full jointly corrected expression replaces the charged factor in (9) by
\[
 |C|\operatorname{tr}_N(U^{\Delta_C}H)
 +(a_C-b_C)\operatorname{tr}_N(U^{\Delta_C}T).
 \tag{10}
\]
This follows by adding the corresponding \(b_C\operatorname{tr}_N(U^{\Delta_C}A^*)\); shore exchange makes the joint sum real. The skew part vanishes on a cycle-balanced support. The scalar component \(\gamma I\) of \(H\) gives \(k\gamma\) times the uncharged product with the first clock difference. It does not have the opposite sign of the mirrored contribution. Notice that (10) is a counts-weighted insertion, not the spectral derivative of the individual power \(U^{\Delta_C}\), whose weight would be \(\Delta_C\).

## 5. Spectral expression, localization, and sufficient native bounds

Choose an orthonormal eigenbasis of \(U\), \(z_j=e^{i\theta_j}\), and put \(g_j=\langle j|A|j\rangle\). Use unweighted and charged measures
\[
 d\mu=N^{-1}\sum_j\delta_{\theta_j},\qquad
 d\nu=N^{-1}\sum_j g_j\delta_{\theta_j},\qquad
 \|\nu\|_{\rm TV}\le\|A\|_2.
\]
For \(A^*,H,T\) use the corresponding diagonal charges. Repeated spectral labels can be discarded in (9): for fixed labels the normalized absolute kernel before charges is \(O(N^2)\), since the count at fixed \(J\) is \(O(N^{k-2})\), the prefactor is \(N^{4-k}\), and \(\sum_J|\delta\widetilde W_{k,J}|=O(1)\). An equality of two labels reduces the product measure by \(1/N\) including when one of the two is charged. With (1) the result is \(O_\tau(N^{-\eta/2})\). This estimate concerns equality of indices, not equality of eigenangles.

For a fixed support, write \(\mathbf z=(z_C)_{C=1}^4\), and define the Laurent kernel
\[
 Q_{\mathbf a,J}(\mathbf z)=[u^J]\prod_C \left(\frac{u z_C}{1-u z_C}\right)^{a_C},\qquad
 \mathcal K(\mathbf z)=N^{4-k}\sum_J\delta\widetilde W_{k,J}
                Q_{\mathbf a,J}(\mathbf z)\overline{Q_{\mathbf b,J}(\mathbf z)} .
 \tag{11}
\]
Formula (9) amounts to integrating this kernel with one charged cycle and three uncharged cycles, summed with coefficients \(a_C\). In particular no positive replacement of its signed clock weight is used in the equality. The weights and Laurent variables are in radians below.

For quantitative bounds use two contours of radius \(\rho=e^{-1/N}\) with angles \(s,t\). The difference-angle multiplier is
\[
 D(s-t)=\sum_J \rho^{-2J}\delta\widetilde W_{k,J}e^{-iJ(s-t)}.
\]
By (3),
\[
 |D(d)|\ll\min(1,(N\,d_{\mathbb T}(d,0))^{-1}),\qquad
 \|D\|_{L^1(\mathbb T)}\ll \log N/N .
 \tag{12}
\]
Indeed the sequence \(b_J=\rho^{-2J}\delta\widetilde W_{k,J}\) has \(\ell^1\) norm \(O(1)\) and total variation \(O(1/N)\), including the bounded junctions. Discrete summation by parts gives (12). A one-angle normalized factor obeys
\[
 \left|\frac{\rho z e^{is}}{N(1-\rho z e^{is})}\right|
       \ll (1+N d_{\mathbb T}(s+\arg z,0))^{-1}.
 \tag{12a}
\]
Its integral in the contour angle is \(O(\log N/N)\) uniformly in \(z\). After normalizing every factor this way, the prefactor is \(N^{4-k}N^k=N^4\).

These estimates also give a mesoscopic locality statement for the **complex signed** coefficient. Fix \(h=N^{-\delta}\), \(0<\delta<\eta/2\). On \(|s-t|_{\mathbb T}>h\), use \(O(1/(Nh))\) for the multiplier and the independent \(L^1\) gains from at least one upper and one lower one-angle factor, then the total charged variation. The result is \(O_\tau(N^{-\eta/2}(\log N)^2/h)=o(1)\). On the complementary contour set, if a label is farther than \(2h\) from \(-s\), use \(O(1/(Nh))\) on one of its factors, the \(L^1\) gain from another label and the \(L^1\) norm of \(D\) in the difference angle. This gives the same error. Thus only four distinct labels in a common \(O(h)\) angular cluster need be retained, after the common cutoff average. This is a mesoscopic restriction, not a count at the mean spacing.

For an elementary sufficient quantitative criterion, partition the cycle into \(N\) equal angular bins. Write \(n_j\) for their label counts and \(b_j=\sum_{\theta_a\text{ in bin }j}|g_a|\). For the jointly corrected expression one may use the sum of the analogous absolute charges, or a fixed multiple of \(b_j\). Write \(h_N(d)=(1+\operatorname{dist}_{\mathbb Z/N}(d,0))^{-1}\). On the double grid broadening by at most one bin changes constants only. Dropping all but one normalized factor per cycle bounds its phase integral by \(N^{-1}(h_N*n)_s\) or \(N^{-1}(h_N*b)_s\), with \(s\) replaced by \(t\) when the remaining factor is lower. The rectangle has measure \(O(N^{-2})\), whereas the product of normalized measures contributes \(N^{-4}\). Combined with \(N^4\), the factor is \(N^{-2}\). Discrete Hölder and Young on the two grid indices therefore give, for \(1\le p,q\le\infty\), \(1/p+3/q=1\),
\[
 |\mathcal S_{k,4}^{\rm foreign}|
 \ll_{\tau,k,p,q} N^{-2}(\log N)^5\|b\|_{\ell^p}\|n\|_{\ell^q}^{\,3}+o(1).
 \tag{13}
\]
The five logarithms are four one-angle convolutions and the difference-angle convolution. If a cycle is mixed, keeping one of its upper and one of its lower factors replaces that last kernel by \(O(h_N^2)\): the product of its two factors is at most \(C h_N(s-t)\) times their sum by the triangle inequality. If this cycle is charged the same inequality holds under its absolute charge measure.

For the unrestricted factorized spectral label sum (the repeated-label terms have already been shown to be negligible), one can remove all these logarithms for the interior exponents \(1<p,q<\infty\). Expand a single cycle's unnormalized factor at angles \(s,t\) using \(x=\rho z_Ce^{is}\), \(y=\rho z_C^{-1}e^{-it}\), \(\lambda=xy=\rho^2 e^{i(s-t)}\) and \(x/(1-x)=(1-x)^{-1}-1\). For positive exponents \(a,b\), the exact recursion
\[
 \frac1{(1-x)^a(1-y)^b}=
 \frac{(1-x)^{-a}(1-y)^{-(b-1)}
       +(1-x)^{-(a-1)}(1-y)^{-b}
       -(1-x)^{-(a-1)}(1-y)^{-(b-1)}}{1-\lambda}
\]
follows by multiplying \(1-\lambda=(1-x)+(1-y)-(1-x)(1-y)\). It ends at a one-angle factor of degree \(u\ge1\) times a difference denominator \((1-\lambda)^{-r}\), with \(r+u\le a_C+b_C\), or a constant with \(r\le a_C+b_C-1\). Normalize by \(N^{-(a_C+b_C-1)}\); the product of these four normalizations accounts for \(N^{4-k}\) exactly. Each difference factor \(N^{-r}(1-\rho^2e^{id})^{-r}\) has Fourier \(\ell^1\) norm \(O_r(1)\); multiplying it into \(D\) preserves the symbol total-variation bound \(O(1/N)\). A bounded-variation Fourier multiplier which tends to zero at infinity is bounded on \(L^r\), \(1<r<\infty\), with norm at most a constant times its sequence variation: write its symbol as a sum of shifted half-line projections with coefficients the successive differences, and use boundedness of the classical Riesz projection. For clarity no sharp constant is needed here, and the elementary boundedness argument suffices. For a real trigonometric polynomial \(f\), let \(g\) be its real conjugate polynomial with zero mean, so that \(f+ig\) has only nonnegative frequencies. At even exponent \(2m\) its \(2m\)-th power has mean \(\widehat f(0)^{2m}\). Taking real parts and isolating the last binomial term gives
\[
 \|g\|_{2m}^{2m}
 \le |\widehat f(0)|^{2m}+
 \sum_{j=0}^{m-1}\binom{2m}{2j}
 \|f\|_{2m}^{2m-2j}\|g\|_{2m}^{2j}.
\]
Thus \(\|g\|_{2m}\le C_m\|f\|_{2m}\); the same estimate up to a constant holds for complex \(f\) by real/imaginary splitting. Since \(P_+f=(f+ig+\widehat f(0))/2\), interpolation between even exponents and duality (the projection is self-adjoint in the Fourier pairing) give boundedness for \(1<r<\infty\), extending by density. This is the classical M. Riesz theorem; for the sharp constant see Hollenbeck and Verbitsky, [*Best Constants for the Riesz Projection*](https://doi.org/10.1006/jfan.2000.3616), J. Funct. Anal. **175** (2000), 370–392, Theorem 2.1 and duality.

A normalized one-angle factor \(N^{-(u-1)}(1-\rho e^{is})^{-u}\) is a bounded-variation multiplier, of uniform norm, after the Poisson kernel at \(\rho'=e^{-1/(2N)}\). Its remaining symbol is zero on the negative modes and equals
\[
 N^{-(u-1)}\binom{j+u-1}{u-1}e^{-j/(2N)}
\]
on \(j\ge0\), with uniformly bounded variation for fixed \(u\); conjugates are identical after reflection. The Poisson kernel is bounded on angular bins by \(CN(1+\operatorname{dist}(j,j'))^{-2}\), so convolution against the spectral measures has \(L^p\) bound \(O(N^{-1/p}\|b\|_{\ell^p})\) for the charged cycle and \(O(N^{-1/q}\|n\|_{\ell^q})\) for the others. A constant factor obeys the corresponding bound by Hölder. Combine the two groups of one-angle factors by Hölder, with conjugate exponents determined by the cycle factors on their respective sides, then apply the difference-angle multiplier. If one side is constant use only its zero Fourier multiplier coefficient. Thus
\[
 |\mathcal S_{k,4}^{\rm foreign}|
 \ll_{\tau,k,p,q} N^{-2}\|b\|_{\ell^p}\|n\|_{\ell^q}^{\,3}+o(1),
 \qquad 1<p,q<\infty,\quad 1/p+3/q=1 .
 \tag{14}
\]
This proof treats mixed cycles as well as monochrome cycles; replacing a mixed product by a one-angle factor without retaining its difference denominator would not justify (14).

In particular \(\|b\|_1\le N\|A\|_2=O(N^{-\eta/2})\). The endpoint \(p=1,q=\infty\) of (13) would close the selected native term if
\[
 \max_j n_j=o\!\left(N^{2/3+\eta/6}/(\log N)^{5/3}\right).
\]
The alternative \(p=\infty,q=3\) suffices under \(\sum n_j^3=o(N^{2+\eta/2}/(\log N)^5)\). These are weaker than uniform Planck-scale occupancy or cubic uniform integrability. Interior choices in (14) remove logarithmic loss at the cost of the corresponding interpolation of bin norms. For any measured diagonal charge let \(t_j=\sum_{\theta_a\text{ in bin }j}|g_a|^2\); Cauchy gives \(b_j^2\le n_j t_j\) and \(\sum_jt_j\le N\|A\|_2^2\), so the criteria can also be evaluated on weighted bin counts. A separately bounded sector with operator norm \(O(1/N)\) would satisfy \(b_j\le C n_j/N\) and would permit the bound \(O(N^{-3}(\log N)^5\sum n_j^4)\) by (13).

The currently available native logarithmic arc nonconcentration does not imply these polynomial occupancy thresholds. Thus (9)–(14) identify a smaller independent spectral question and give sufficient native criteria, but do not evaluate the four-cycle single-insertion sum. In particular neither the common cutoff average nor the above locality gives the missing quantitative count for the original spectrum.
