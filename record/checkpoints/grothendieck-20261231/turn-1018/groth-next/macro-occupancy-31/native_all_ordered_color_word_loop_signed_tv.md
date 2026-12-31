# Full signed ordered-color loop-history TV at all clocks, before determinant-ratio profile projection

This companion goes beyond occupancy or directed transition profiles. Use the actual literal native U_N on the tower N=41^n, its tight Gabor frame and short trace prefix TRACE113. Let $0<\beta<1/2$, $d=41^{\lfloor\beta\log\log N/(2\log41)\rfloor}$, $q=d^2\asymp(\log N)^\beta$, $L=N/q$. The periodic hard residue colors have $B_c\ge0$, $\sum B_c=I$, $\|q B_c-I\|\le Ce^{-cL}$ by the periodic tower alias theorem. Write $\varepsilon=Ce^{-cL}$. Soft analytic colors and quantum-transported colors with equal near-tightness are also allowed (see §4).

A rooted color word $\mathbf c=(c_1,\ldots,c_m)$ of m visits to a closed trace corresponds to its **entire coherently grouped** signed trace coefficient
\[
 P_{m,\mathbf c}=\operatorname{Tr}(U B_{c_m}\cdots U B_{c_1}).
\]
All fine-label sequences with these colors have already been summed, with their actual cyclic amplitudes. Define a loop-history array for the ratio by expanding its logarithm as a sum over all rooted colored words, with scalar factor $(A^m-C^m)/m$, and exponentiating as a formal commutative multiset of such words (each loop has its own rooted chronological sequence; repeated identical words get their exponential multiplicity factorial). This is an exact refinement of the determinant-ratio Taylor germ, but unlike the raw complete edge-multiplicity graph it retains the closed-loop decomposition. The comparator assigns each rooted color word the uniform-color trace coefficient $q^{-m}\operatorname{Tr}U^m$ and uses the same loop factors. **Theorem:** the entire signed multiset loop-history arrays at physical boundary radius one have absolute summed difference at most $e^{-c' L}$ for large N. There is no restriction on number of loops, physical clock, sequence order, temporal alignment of color words, or bounded test on these grouped loop histories. Joint fixed products including conjugate shores and genuine macro edges obey the same conclusion. This is a true all-order signed total variation estimate after coherent grouping, not a transfer of an exponential approximation to an uncontrolled absolute fine-history sum. It does not evaluate the unknown uncolored native trace coefficients or identify any fine-label graph subfamily or primitive W6 orbit class with these soft/hard color words.

## 1. Uniform per-word trace comparison and cancellation of the word counting entropy

For each word the exact trace identity follows by summing the frame projections independently at every chronological position. Write $qB_c=I+D_c$, $\|D_c\|\le\varepsilon$. Then a deterministic telescoping product of m unitary factors and perturbations gives
\[
 |P_{m,\mathbf c}-q^{-m}p_m|\le q^{-m} N[(1+\varepsilon)^m-1], \qquad p_m=\operatorname{Tr}U^m .                 \tag{1}
\]
Indeed compare $\prod_j U(I+D_{c_j})$ to $U^m$ in operator norm by summing $\varepsilon(1+\varepsilon)^l$, then use $|\operatorname{Tr}X|\le N\|X\|$. All q^m words have the same normalized bound; summing their absolute differences cancels q^-m exactly. Thus every ordered color-word trace array, even before grouping by transition or occupation statistics, has signed total variation error $N[(1+\varepsilon)^m-1]$. This works for arbitrary large clocks, with the displayed rate, and does not rely on Cauchy counting the number of word profiles.

## 2. Absolute log-history comparator norm and the native short trace input

Fix $b>a>0$, $A=e^{-(b+a)/N},C=e^{-(b-a)/N}$ and $w_m=(C^m-A^m)/m\ge0$. The uncolored physical trace bound TRACE113 is $|p_m|\le C_0 b_0^m$ for fixed $b_0>1$. Let $J=\lfloor\log N/(3\log b_0)\rfloor$. For normalized eigenphase measure $\mu=N^{-1}\sum_j\delta_{\theta_j}$ its first J Fourier coefficients have total absolute mass O($N^{-2/3}$) by this bound. Testing the positive Fejér kernel of order J at every angular center gives $\mu(I)\le C(|I|+1/J)$ for every arc, by covering larger arcs with intervals of width $1/J$. Its reflected convolution $\nu=\mu*\check\mu$ has the same cap and Fourier coefficients $|p_m|^2/N^2\ge0$. For any block of N consecutive positive integer clocks (starting anywhere), shifted Fejér weights of order 2N centered on its midpoint dominate the indicator up to constant. Fourier inversion and the nonnegative coefficients then bound the block sum of those coefficients by a constant times $\int F_{2N}(\theta)d\nu(\theta)$: the shift introduces a unit-modulus phase inside the integral, so absolute value is bounded by the positive unshifted envelope. The bound $F_{2N}(\theta)\le C N/(1+N^2\operatorname{dist}(\theta,2\pi\mathbb Z)^2)$ and dyadic arc shell summation using the cap $C(|I|+1/J)$ give $\int F_{2N}d\nu\le C N/J$. Therefore
\[
 \sup_{m_0\ge1}\sum_{m=m_0}^{m_0+N-1}|p_m|^2\le C N^3/\log N .                            \tag{2}
\]
This is the actual prefix cap, not a microscopic pair limit. By Cauchy each block has $\sum |p_m|\le CN^2/\sqrt{\log N}$. Since $w_m\le (2a/N)e^{-(b-a)m/N}$, summing over these blocks gives
\[
 \sum_{m\ge1} w_m |p_m|\le C_{a,b}N/\sqrt{\log N}.                                         \tag{3}
\]
The scalar log-history norm is exactly this last sum because the uniform color-word probability is q^-m, and the number of words at m is q^m. This is the only dynamical input to the full exponential comparison, beyond the frame alias; the per-trace word bound (1) is independent of it.

## 3. Exponentiate in the actual loop-history Banach algebra

Let the countable set of generators consist of all rooted color words and their positive physical degree m. Let $\mathcal H$ be the free commutative monoid of finite multisets of these generators, including the empty history. Its complex $\ell^1$ space is a Banach algebra under convolution; $\|fg\|_1\le\|f\|_1\|g\|_1$ follows directly from absolute summation. The formal loop-history log elements are
\[
 \mathcal L=-\sum_{m,\mathbf c}w_m P_{m,\mathbf c}\,e_{m,\mathbf c},\qquad
 \mathcal L_0=-\sum_{m,\mathbf c}w_m q^{-m}p_m\,e_{m,\mathbf c} .
\]
By (1) their actual norm difference is at most
\[
 \sum_m w_m N[(1+\varepsilon)^m-1]
 \le C\varepsilon\sum_{m\ge1}m e^{-c_{a,b}m/N}\le C N^2\varepsilon,
\]
using $\log(1+\varepsilon)\le\varepsilon\ll1/N$. Both belong to $\ell^1$ by (3). Their exponential series converge in this algebra and compare by commutative factoring:
\[
 \|e^{\mathcal L}-e^{\mathcal L_0}\|_1\le e^{\|\mathcal L_0\|_1}\big(e^{\|\mathcal L-\mathcal L_0\|_1}-1\big)
 \le \exp[C N/\sqrt{\log N}]\,C N^2\varepsilon .                 \tag{4}
\]
Since $L\asymp N/(\log N)^\beta$ with $\beta<1/2$, the positive exponent in (4) is o(L), so the bound is at most $e^{-c' L}$. Evaluation $e_{m,\mathbf c}\mapsto z^m$ is a contractive algebra map on $|z|\le1$, and the evaluated log sums are exactly $\sum_m(A^m-C^m)p_m z^m/m$ because $\sum B_c=I$. Thus both exponentials evaluate to the genuine physical ratio. More generally any bounded function on history multisets, with magnitude at most one, can be integrated against their signed coefficient arrays with difference bounded by (4), including constraints depending on every ordered color word across every component. Grouping by degree, retaining any subset of histories, or taking any profile pushforward cannot increase this actual norm difference. This is stronger than the preceding Cauchy profile-count arguments in its ordered information and unrestricted clocks; it also uses the additional TRACE113 input and only polylogarithmically many color classes to pay for exponentiation.

## 4. Macro histories, joint shifts, and arbitrary chosen per-visit time transports

For the macro renewal polynomial of the preceding sources, each log loop has a macro edge count m, an ordered physical increment list $\mathbf j=(j_1,\ldots,j_m)$ with $r\le j_i\le2r-1$, true degree $p=\sum j_i$, and an ordered color word of length m. Its signed coefficient is $(A^p-C^p)/(m r^m)$ times $\operatorname{Tr}(U^{j_m}B_{c_m}\cdots U^{j_1}B_{c_1})$. The word comparison (1) is unchanged with $p_p$ in place of $p_m$ since the intervening powers are unitary and multiply to $U^p$. For the log-history difference, sum q^m words (which cancels q^-m), and r^m increment lists (which cancels r^-m). Use $(C^p-A^p)/m\le C r N^{-1}e^{-c r m/N}$ to obtain $O(N^2\varepsilon/r)$ by the same geometric sum. For the comparator log norm, the weights of increment lists at fixed p sum as the pth coefficient of $-\log(1-f_r(w))=-\log(1-w)-\log g_r(w)$ from the scalar renewal theorem. Its coefficients are nonnegative by the renewal log series, and $|[w^p]\log g_r(w)|\le2r e^{-c p/r}/p$ from the established scalar root gap. Thus the comparator log norm is at most
\[
 \sum_p w_p|p_p|+2r\sum_p w_p e^{-c p/r}|p_p|\le C N/\sqrt{\log N}+C r^2,
\]
using (3), $|p_p|\le N$, and the geometric sum. With $r=o(\log\log N)$ the second term is negligible. The same Banach exponential argument proves the complete macro ordered-history TV assertion, with physical increments recorded exactly and all clocks included.

Joint products of a fixed number of ratios are represented in the corresponding monoid with probe tags and shift factors of unit modulus. Conjugate shores use conjugated loop coefficients and the recorded opposite angular degree; the same absolute algebra norm bounds apply. Add the separate logs (or multiply the exponentials) and repeat (4) with a fixed factor in the positive exponent. Thus any bounded common-origin history test, including Laurent-degree selection across shores, has the same exponential signed TV comparison. It is not an independence statement for original spectral probes.

The proof needs only a partition $B_c\ge0$, $\sum B_c=I$, with uniform $\|q B_c-I\|\le e^{-cL}$ for each visit and the same number q of colors. Consequently one may prescribe **different such partitions at different chronological positions of each rooted word**, provided the prescribed choice is fixed for that loop-clock/increment list and position, not chosen separately after observing the fine-label history. In particular any partition may be transported by the exact quantum powers $U^{-t}B_cU^t$ for arbitrarily large positive or negative integer clocks t: its near-tight norm is unchanged exactly. These transport calendars can be specified differently in different probe factors or loops before expanding. They leave the unmarked log equal to the true trace by the exact sum-to-I at every visit. The word telescoping comparison remains uniform across every such prescribed calendar, since the norm bound is identical at every position; no Egorov at long times is invoked. One cannot infer from this an identification of arbitrarily long quantum-transported frame labels with a classical phase-space shadow. Fixed analytically warped soft partitions from the companion theorem also qualify, choosing their color count at most the polylogarithmic d² and common near-tight bound; their color is attached per visit via soft frame augmentation. These variants retain actual chronology information, but all their comparators still contain the original uncolored trace coefficients. In particular no native all-time signed W6 pairing evaluation or BGS closure follows from the color-word law alone.
