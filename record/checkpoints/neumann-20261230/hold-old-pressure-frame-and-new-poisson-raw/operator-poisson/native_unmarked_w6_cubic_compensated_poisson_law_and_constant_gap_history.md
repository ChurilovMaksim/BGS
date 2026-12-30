# The original W6 excitation law up to the square-root birthday scale, with a literal full-history bound at level 38

Keep exactly the closed native map, full winding group, bare reference chirp and dated raw-orbit dictionary of 6abe5f99. Write \(s=N\tau_N\), \(b=Ns^2\), \(N=41^n\), \(5N/4\le m\le7N/4\). The observed variable is sampled from the normalized Born powers of the **original** chirp-removed W6 root amplitudes on the entire dual group \(\widehat G\), not from a random-kick dynamics. Let \(P\) be the net charge induced by the SAME independent marked Poisson experiment as before: \(J\sim\operatorname{Poi}(\nu m s^2)\), independent uniform cyclic dates, and orbit-type probabilities \(c_O/\nu\), where \(c_O=|\sum_{d\in O}a_d|^2,\ \nu=6603188/4000^2\). The multiset readout is the preassigned shortest dated-type list for that charge, ties arbitrary, with a failure symbol off the generated subgroup.

**Theorem.** Uniformly in the tested clocks, both the entire Born net-charge distribution and its shortest-multiset readout have total variation distance \(o(1)\) from their respective above Poisson laws whenever \(m s^4=o(1)\), equivalently \(b=o(\sqrt N)\). With probability \(1-o(1)\) the shortest list is genuinely unique. This is the original quadratic intensity, with no freely fitted cubic drift; \(m|s|^3\) may tend to infinity. At the literal \(\tau=10^{-80}\), the TV bound for the full marked multiset is \(<2.4\cdot10^{-12}\) at \(n=37\), \(<6.1\cdot10^{-6}\) at \(n=38\), for every tested clock. At level 38 the Poisson mean exceeds \(3.7\cdot10^{23}\). No inverse-polynomial lower on the true trace, no necessity of the asymptotic threshold, no Poisson eigenphases and no unmarked fixed-nonzero-coupling infinite-tower BGS conclusion are claimed.

Here are explicit bounds. Set \(\epsilon=8000(.92)^{m-1},\ c_* =25/4000^2\), \(D=2.56\cdot10^8m|s|^4+1.6\cdot10^7\epsilon |s|^3\). For \(m>112,\ 40000\epsilon\le c_*,\ |s|\le1/400\),
\[
 \operatorname{TV}(B,P)\le \delta=
 {e^D-1+2\epsilon\over 2(1-\epsilon)}+\sqrt{.0131\,m s^4}.
 \tag{1}
\]
For the multiset law and for failure of unique shortest representation under the true Born distribution a valid upper bound is
\[
  \delta+36\nu s^2+(161/2)\nu^2 m s^4.                         \tag{2}
\]
The exponentially many true output channels are covered simultaneously. A shorter proof that only gives a larger absolute constant instead of .0131 works directly from the local two-letter bound in §3 without the small enumeration there.

## 1. A hyperbolic cost budget controls *each* true excursion

Use the raw coordinates \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(\Lambda=3+2\sqrt2\), \(r(x)=\max(|x_1+x_2/\sqrt2|,|x_1-x_2/\sqrt2|)\). By the actual Fourier charge identity (6abe5f99 §§1,3), equality of two dated sums is precisely existence of an integer cycle \(y_{j+1}=Ty_j+f_j\), with forcing the signed raw letters in chronological convention (common reversal/offset equivalent). Every raw dictionary representative is chosen in the original support, \(r(d)\le9\), and every nonzero integer state has \(r(y)\ge1/\sqrt2\). For \(k+h\) raw letters spread arbitrarily on the cycle, summing the stable past and unstable future convolutions, wrapping geometrically on the periodic calendar, gives
\[
 \sum_j r(y_j)\le\big[(1-\Lambda^{-1})^{-1}+(\Lambda-1)^{-1}\big]\sum_jr(f_j)
           \le9\sqrt2(k+h).
 \tag{3}
\]
Indeed the absolute contractions in the stable coordinate have coefficients \(\Lambda^{-t},t\ge0\), those in the unstable coordinate \(\Lambda^{-t},t\ge1\); summing over \(j\) commutes with these summable series. The same proof on the full integer line applies to an excursion between consecutive zero states extended by zeros, with only the letters on those transitions. Consequently in that excursion at most \(18(k+h)\) states are nonzero and its number of transitions is at most \(18(k+h)+1\). Zero-to-zero single transitions are retained, even for simultaneous cancelling letters.

If \(m>36k\) and a true \(k\)-list equals an \(h\)-list with \(h\le k\), at least one state of the complete cycle is zero. Suppose the true dates have pairwise circular distance \(>80\). An excursion containing \(t\ge2\) true letters spans at least \(81(t-1)\) date units, so if it contained at most \(t\) comparison letters, its length would be at most \(36t+1<81(t-1)\), a contradiction. An excursion with just one true letter needs at least one comparison since a nonzero single raw label cannot close between zeros. Summing counts, every active excursion must contain precisely one true and one comparison letter. The resulting integer identity is \(T^q d_O=d_{O'}\); distinct orbit representatives are inequivalent, and no nonzero lattice vector is periodic under the hyperbolic \(T\). Thus the dates and orbit types are identical. In particular with one true letter this proves all \(30m\) dated representative charges are distinct and nonzero for \(m>36\), without assuming index separation after projection to a smaller quotient. For the empty list the statement is immediate.

## 2. A positive cubic compensation, from the actual physical amplitudes

Put \(\gamma_X=\overline{\kappa(X)}\beta_X\) and \(C(s,v)=\sum_X\gamma_X\overline{\gamma_{X+v}}\) for real \(s\). In the averaged Fourier norm of the entire displacement group, 6abe5f99 §2 proves the holomorphic decomposition \(C=e^{L(s)}+r_0(s)\) for \(|s|\le1/200\), \(\|L(s)\|_{\cal A}<.08m,\ \|r_0(s)\|_{\cal A}\le\epsilon\); \(L(0)=L'(0)=0,\ L(s,0)=0\) identically. Complex continuation uses the prescribed inverse-sign right kick, not the adjoint at complex \(s\). Write \(L_j=[s^j]L\); exactly \(L_2=\sum_{j,O}c_O(\xi_{j,O}-1)\) using the symmetric catalog, where \(\xi_{j,O}\) denotes its unit character. Cauchy's bound on the disk yields
\[
 \|L-s^2L_2-s^3L_3\|_{\cal A}\le .16(200)^4m|s|^4,\qquad
 \|[s^h]r_0\|_{\cal A}\le200^h\epsilon .
\]
Choose the common Fourier sign in which the averaged Fourier coefficients of \(C\) are the unnormalized unitary-transform Born powers. At a nonzero \(\xi\), write \(\widehat\gamma_s(\xi)=s a_1(\xi)+s^2a_2(\xi)+\cdots\), since the bare chirp cancels exactly, giving only the zero mode at \(s=0\). By the exact affine-word Fourier identity c55e864c and 358497db §1, \(a_1\) vanishes outside the genuine single dated raw charges. In particular the real Fourier coefficients of \([s^3]C\) away from zero vanish off the catalog; on a dated type \(i=(j,O)\) denote them by \(d_i=2\operatorname{Re}(\overline{a_1(i)}a_2(i))\). There is no assumption of independence or stationarity in these amplitudes. Define \(J_3=\sum_i d_i(\xi_i-1)\). Since \([s^3]e^L=L_3\) and \(L_3(0)=0\), replacing \([s^3]C\) by this exactly zero-at-identity exponent changes only its trivial Fourier coefficient by at most \(200^3\epsilon\). Hence \(\|L_3-J_3\|_{\cal A}\le 2(200)^3\epsilon\). Likewise \([s^2]e^L=L_2\) gives \(\big||a_1(i)|^2-c_O\big|\le40000\epsilon\), in particular \(|a_1(i)|^2\le2 c_O\). These identities concern the unnormalized powers; normalization comes only once, below.

## 3. Finite first/second-amplitude geometry and the Hellinger gain

A second-order original word contributing to \(a_2(i)\) has two raw nonzero letters, including possibly the same date with Taylor factor \(1/2\). Each chronological raw word contributes a scalar of modulus no greater than the product of its raw coefficient moduli, times this factorial at a repeated date: a single displaced metaplectic word has winding vector a unit scalar times the bare chirp times one character divided by \(\sqrt{|G|}\) (c55e864c; 358497db §1). Equating its charge with the one target representative uses three signed letters. By (3) there is a zero state; in the resulting excursions all three letters must occur in the same one since a singleton cannot close. Its length is at most 55, so relative to the target both raw dates have a lift in \([-55,55]\), with an **integer**, not modular, equality \(T^u p+T^v q=d_O\). This last follows by summing the recurrence between its zero endpoints and dividing by the common invertible integer power of \(T\). The lifted ordered pair that contributes is included once for a fixed choice of chronology; both permutations in the following symmetric bound count it twice for distinct dates. At coincident dates the true factor is precisely \(1/2\). The group calendar is longer than 112, so the relative offsets are unambiguous. For \(w_p=4000(|\operatorname{Re}a_p|+|\operatorname{Im}a_p|)\) integer, set
\[
 W(x)=\sum_{|u|\le55,\, T^u p=x}w_p,\qquad
 M(d)={\sum_x W(x)W(d-x)\over 2\cdot4000^2}.
 \tag{4}
\]
Thus \(|a_2(j,O)|\le M(d_O)\) for *all* dates, without phase coherence, cyclic domination or a fitted cubic coefficient. Even \(111^2(\sum|a_p|)^2/2\) is a uniform finite bound without any enumeration.

For reproducibility here is the complete small integer calculation of the constants. Take \(R_0=4,\ R_{\pm1}=2,\ R_{\pm6}=R_{\pm8}=-1,\ R_{\pm7}=-2\), others zero. For \(p=(x,0)\), \(4000a_p=(2000{\bf1}_{|x|=7}+100R_x-400{\bf1}_{x=0})+i\,5(R_{x+1}-R_{x-1})\); for \(p=(x,y)\), \(|y|=1\), it is \(-3R_x-i4yR_x\); zeros omitted. For each of these 32 labels add \(w_p\) to \(W(T^up)\) for every \(u=-55,\ldots,55\), using \(T^{-1}(x,y)=(3x-2y,-4x+3y)\). The numerators of (4), grouped by equal value with multiplicity across the 32 raw targets, are
\[
 85184[4],\ 100136[2],\ 110364[2],\ 113540[8],\
 119280[4],\ 131600[2],\ 139160[4],\
 798752[2],\ 895552[2],\ 899320[2].
\]
The distinct integer orbits have 30 representatives; the two doublets and their coherent sums are the actual raw orbit table of 358497db §2. Direct summation gives \(c_*=\min c_O=25/4000^2\). We may sum over all 32 rather than choose representatives: \(\max_d M(d)<.028104,\ \sum_{d}M(d)^2<.004730\). Negating the common Fourier orientation does not change any bound.

Since \(|d_i|\le2\sqrt{2c_O}\,M(d_O)\), we have \(c_O+s d_i\ge c_O/2\) for the asserted \(|s|\le1/400\) (use \(\sqrt{c_*}=1/800\)). Thus \(\lambda_i'=s^2(c_O+s d_i)\) are genuine positive rates for \(s\ne0\), possibly asymmetric on opposite charges. Their independent Poisson sum has characteristic \(e^{s^2L_2+s^3J_3}\) and Wiener norm exactly one. The total exponent error has norm \(\le D\); consequently the unnormalized Fourier \(\ell^1\) error is at most \(e^D-1+\epsilon\). The actual total power is \(C(s,0)\in[1-\epsilon,1+\epsilon]\); after normalization the TV error relative to this compensated net-sum law is at most the first term in (1).

It remains to recover the *original* Poisson model, not to change the experiment. The product Poisson catalog laws of rates \(\lambda_i'\) and \(\lambda_i=s^2c_O\) have affinity \(\exp[-\tfrac12\sum_i(\sqrt{\lambda_i'}-\sqrt{\lambda_i})^2]\) by summing the scalar exponential series. Cauchy--Schwarz on the difference of the two square-root densities bounds TV by the square root of one minus affinity squared. In particular the squared TV is bounded by
\[
 \sum_i(\sqrt{\lambda_i'}-\sqrt{\lambda_i})^2
 \le {s^4\over(1+1/\sqrt2)^2}\sum_i{d_i^2\over c_O}
 \le {8(.004730)\over(1+1/\sqrt2)^2}\, m s^4 <.0131\,m s^4 .
\]
The case \(s=0\) is exact. Net summation is a pushforward, so this proves (1). Crucially, a signed cubic error of order \(m|s|^3\) was not estimated as an absolute mass loss; its first-order rate displacement costs the *square* in this comparison.

## 4. Multiset and literal levels

Conditionally on \(J=k\), bad close dates have probability at most \(\binom{k}{2}161/m\), including equal dates; the other bad event is \(36k\ge m\). Markov's inequality and the second factorial moment of a Poisson variable give a total \(\le36\mu/m+(161/2)\mu^2/m,\ \mu=\nu m s^2\). Outside those events §1 makes the original generating list the unique shortest one. Coupling to the Poisson net charge, and then applying data processing from (1), proves (2), including uniqueness for the quantum distribution. This improves the old \(k\log(2+k)\) separation and \(b^3\log(2+b)=o(N)\) corridor without asserting that all interference is observed at each date.

At \(n=37,38\) one has respectively \(m s^4<4.056\cdot10^{-22},4.699\cdot10^{-14}\), from \(m s^4\le7\,41^{5n}/(4\cdot10^{320})\); \(s<4.710\cdot10^{-21},1.932\cdot10^{-19}\). Already \(\epsilon<10^{-100}\). Substitute these bounds in (2), using \(e^D-1\le D/(1-D)\) for \(0\le D<1\). The mean at 38 is at least \((5/4)\nu 41^{114}/10^{160}>3.7\cdot10^{23}\). Those are finite bounds on literal levels of the unmodified map, not an infinite fixed-coupling assertion.

**Direct inputs:** 6abe5f99 actual full-character Wiener graph and exact amplitude observable, 88a31de5 weighted vacuum normalization, 358497db actual chronological raw orbit weights, c55e864c affine pure-word modulus/character and TRACE980 raw finite native Fourier support. No new external scientific contract.
