# Closed positive mixtures cannot hide the four sparse revival defects

Use the notation of the native bare-revival scalar intensity proof, in particular \(N=41^n\), \(T=5N/41\), \(m=qT\), the actual vertical raw Weyl marks and \(t_0=N10^{-80}\). These statements concern the clock intensities themselves, not eigenvectors or averaged unitary channels.

**Positive mixtures, arbitrary vertical labels.** Give any nonempty finite set of revival clocks positive rational weights. At each clock use a probability law on actual paths with rational probabilities, fixed as \(t\) varies. If at every clock \(q\ge2\) and its support calendar obeys \(2(q-d_*)>3\eta' q\), then the weighted mean of the marked intensities at the literal \(t_0\) equals the native weighted mean **if and only if** every path of positive mass is trivial. The calendar can vary among sampled words provided each satisfies the bound. In particular this covers every rational conditional distribution on closed paths with at least one unoccupied date in each residue class at each of the four physical canonical bare revivals \(q=11,12,13,14\). If at every other clock the native law is used unchanged, this gives exact nonidentity even at the full canonical scalar. If nonrevival clocks are also altered, their differences may cancel these effects.

Indeed algebraic continuation of the weighted intensity difference, as before, yields the weighted bare equality. All bare intensities are bounded by the native maximum \(N^2\), forcing closure for every path of positive mass. Equal second derivatives at zero would then give equality of the weighted Galois-averaged energies of (3). The weights are rational, so they are fixed by every cyclotomic automorphism. Define the signed budget difference
\[
 {\cal D}=\sum_\ell |4000c_\ell|^2 L_\ell-112J.
\]
It is \(4000^2\) times the Galois-averaged difference \(\|H_0\|_{2,N}^2-\|H_b\|_{2,N}^2\). The estimates in (8)–(10) of the companion proof are valid as inequalities *without* assuming equal energy: \(J\le(41/40)(qS+2X)\), the two large singleton losses give \(\sum |4000c_\ell|^2L_\ell\ge 6480000X\), and \(3X\ge D_b\ge2(q-d_*)S\). Hence
\[
 {\cal D}\ge[6480000-224(41/40)]X-112(41/40)qS>0
\]
whenever \(S>0\) and \(2(q-d_*)>3\eta' q\) (substitute \(\eta'=112(41/40)/(6480000-224(41/40))\)). Trivial paths have \({\cal D}=0\). Thus the weighted second-derivative equality is impossible. No ordering of the actual intensities at \(t_0\) follows from this Galois projection alone. At \(q=1\) the strict sign is instead reversed for closed nontrivial one-axis words, because all \(L_\ell=0\) and \(J>0\); a positive mixture at that one clock alone is again detected, but one should not combine both signs in the same argument.

**No averaging and a literal finite-tower lower bound for pure high marks.** If the calendar has an omitted date in each residue, \(2\le q\le14\), the bare endpoint is closed, and all marks lie in the high subgroup \(\beta_j\in (N/41)\mathbb Z/N\), then the *ordinary*, unaveraged first-jet energy satisfies
\[
 \|H_0\|_{2,N}^2-\|H_b\|_{2,N}^2\ \ge\ S/2000.                  \tag{1}
\]
Every component of every gauge position belongs to the same subgroup. Whenever two first coordinates disagree, the loss \(1-\cos(2\pi 7(x_j-x_{j'})/N)\) is at least \(8/41^2\) by \(1-\cos(2\pi x)\ge8\|x\|^2\). Thus the self terms in the native scaled energy difference are at least \(6480000(8/41^2)X\). To bound its exceptional cross term in either direction, use \(|k^2|=100\), \(|1-e^{i\theta}|\le2\), and the unchanged *count* of at most \(qS+2X\) unequal phase pairs from (8)–(10). The scaled energy difference is at least
\[
 [6480000(8/1681)-1600]X-800qS
 \;\ge\; (41819200/5043)S>8000S,
\]
because \(X\ge2S/3\), \(q\le14\). Dividing by \(4000^2\) gives (1), with the trivial \(S=0\) case immediate.

In particular for \(1\le n\le11\), uniformly over these clocks and all such nontrivial closed paths at the **actual** coupling,
\[
 \frac{|\operatorname{Tr}Y_b(t_0)|^2-|\operatorname{Tr}U(t_0)^m|^2}{N^2}
                      \ \ge\ S\,t_0^2/4000>0.                    \tag{2}
\]
The two normalized intensity curves have the same value \(1\) and zero first derivative at zero; their second derivative difference equals twice the energy difference in (1). For a real coupling their individual third derivatives have absolute value at most \((2m\|A_N\|)^3\): expand the product rule over the \(2m\) unitary kick factors in the normalized trace representation on the doubled space. Since \(\|A_N\|<2\), the cubic Taylor remainder of their difference has modulus at most \(22m^3|t_0|^3\). For \(n\le11\), \(m\le2N\) and \(704000\, (41^{11})^4<10^{80}\), so \(22m^3t_0<1/4000\). This yields (2) for integer \(S\ge1\). Summing (2) preserves the sign for any positive mixture of such closed pure-high words (other clocks must be left unchanged for a full canonical conclusion). No literal metric gap uniform as \(N\to\infty\), or for paths with extra low bits, is proved here.
