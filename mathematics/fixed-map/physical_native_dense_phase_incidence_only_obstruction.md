# An incidence-only obstruction: coherent padded arc permutations

**BGS-TRACE-630**. Independently reviewed analytic source.

12 December 2026. Working proof for independent audit. This uses only the labelled **binary** array, without either root or any distances as inputs to the test. It complements D1–D11 and XIV2, not their replacement. The coherent mask is a very small part of absolute mass; no lower bound for the unmasked sum, form factor or eigenphase statistics follows.

## 1. Statement

Use the physical F, literal coupling, odd N, m comparable to N and the quotient eigenbasis sup metric of I. Let δ=R/√N with R>0 fixed. More generally the same arguments give the exponent conclusion at δ=m^{−1/2+o(1)}, using the adjustment below. Put
\[
 b=5,\quad B=5.829,\qquad \kappa=\frac{\log B}{\log b},
 \qquad \eta_*=\frac{1}{1+\kappa}>0.4772.
\]
Write E for the binary matrix \(E_{ij}=1_{\{d(x_i,y_j)\le\delta\}}\) of the physical roots. For each fixed \(0<\eta<\eta_*\), there is an **indicator** \(T_m(E)\) such that
\[
 \operatorname{Re}\sum_{x,y}\beta(x)\overline{\beta(y)}T_m(E)
   \ \ge\ \exp(c_\eta m^\eta\log m).
 \tag{O1}
\]
This holds also with the sum restricted to distinct primitive orbits. The mask implies a perfect matching. For δ=R/√N the lower bound may instead be taken as
\(\exp(c_R (m/\log^2 m)^{\eta_*})\).
One can replace \(b,B\) by \(\lambda-10^{-70},\lambda+10^{-70}\), respectively, with \(\lambda=3+2\sqrt2\), by the two dominant-cone inequalities of **physical_native_interleaved_winding_threshold.md** §2, giving \(\eta_*>1/2-10^{-68}\). Constants may depend on the fixed map and band. No inference of a linear-in-m exponent is made.

Use the prior cyclic shadow, real action ribbon and scalar inputs of **physical_native_four_switches_intrinsic_cell.md** (A) §§2,4,5,7 and the connected transposition convention of **physical_native_many_separated_transpositions.md** (M) §§1,2,4. The present mask is **not** their signed hard cell. No estimate for its signed integral or transfer of a signed estimate by set inclusion is used.

## 2. Observable mask and positivity for every selected pair

Take s even, \(s\asymp m^\eta\) in (O1); for the endpoint lower bound take the even integer just below \(c_0(m/\log^2m)^{\eta_*}\) with \(c_0>0\) small. Thus \(s\to\infty\) and \(s=O(\sqrt m)\). Use \(J=\lceil A\log m\rceil\) with A large, and \(L=\lceil C J\rceil\) with C a sufficiently large fixed constant. The allowed source cuts are \(0,L,\ldots,(\lfloor m/L\rfloor-1)L\); even the wrap gap is at least L. Choose any 2s different such cuts \(a_i\), labeled in increasing order. Index i modulo 2s and put \(l_i=a_{i+1}-a_i\) cyclically. Choose any fixed-point-free involution π on the cuts such that π composed with \(i\mapsto i+1\) is one cycle. In target order the arc i is followed by \(\pi(i+1)\); the target start \(b_0\) of arc 0 is any of m dates and \(b_{\pi(i+1)}=b_i+l_i\bmod m\).

Set
\[
 H=H_0+\left\lceil\frac{\log(s\max(1,N\delta^2))}{2\log b}\right\rceil,\qquad
 \gamma=\delta b^{-H}.
\]
Here \(H_0\) is a large fixed integer chosen before A,C. Define T to be 1 iff there exists at least one such description with
\[
 E_{a_i+t,\,b_i+t}=1
 \qquad(-H\le t\le l_i+H,\ \text{every }i).
 \tag{O2}
\]
This is a finite Boolean decision, independent of any goodness, phase, or geometry beyond the recorded bits. The unpadded half-open arcs partition each clock set, giving a perfect matching.

The broad cones on small difference lifts give, on each closed arc \(0\le t\le l_i\),
\[
 d(x_{a_i+t},y_{b_i+t})\le
 \gamma\max(b^{-t},b^{t-l_i}).
 \tag{O3}
\]
In particular the jump from \(x_{a_j}\) to \(x_{a_{\pi(j)}}\) has length at most \(2\gamma\). The action difference modulo one satisfies
\[
 \|A_m(x)-A_m(y)\|_{\mathbb R/\mathbb Z}\le C_1s\gamma^2 .
 \tag{O4}
\]
Here is a direct derivation with no fixed-order remainder. The generating function satisfies \(dF_t=P\,dQ-p\,dq\) on the graph of F. Use the connection integral of \(p\,dq\) along the short chord from each reference point to the aligned target point, including both endpoint predictions at each join. More explicitly, fix lifts at the vertices. A path c from u to v lifted from \(\widetilde u\) to \(\widetilde v+n\) has value
\([c]=\int_c p\,dq-n_p\widetilde v_q\bmod1\).
These path values add under concatenation modulo one. A map edge u to Fu has value \(F_t(Q,q)-n_p\widetilde{Fu}_q\) where \(Q\) is the q-coordinate of \(F\widetilde u=\widetilde{Fu}+n\). Under changes of the two vertex lifts by integer vectors a,d, both kinds of values change by \(d_p\widetilde v_q-a_p\widetilde u_q\bmod1\), by direct expansion for paths and (9.2) for map edges; the half term there is integral since the linear map is I mod 2. Thus closed sums are invariant. Taking unbroken lifts around a period gives the effective action of D6, since the winding halves of (9.3) and the comb sign (9.6) cancel. In compatible lifts the difference of the two edge primitives equals \([F c]-[c]\) for the initial chord c; the gauge law gives the same identity modulo one in any lifts. Replace the image by the next short chord: by Stokes the error is the signed ribbon area, bounded by a constant times the square of the initial distance since F is Lipschitz and the paths have that order of length. On adding over each string, the interior chords telescope. At each join the two endpoint chords reduce to the chord between the two source cuts and a triangle error \(O(\gamma^2)\); the direct chords cancel in opposite orientations because π is an involution. This is the holonomy convention of A §§2,5, with the displayed (9.x) references to **odd_trace_and_algebraic_rigidity.md**. Summing the squares in (O3) proves (O4).

Use D7 with k=1 and the same common scalar for both roots. Its subprincipal angle difference is \(o(1)\): the first and last \(\lceil 10\log m\rceil\) terms on each arc cost \(O(s\log m/N)\) by the sup estimate; the remaining terms cost \(O(m5^{-5\log m})\) by the uniform half-Hölder estimate and (O3). For the advertised sharpening of b one may still use the coarse base 5 in this tail. Likewise \(\log(|\beta(y)|/|\beta(x)|)=O(s\gamma+N^{-1})=o(1)\) by Lipschitz φ, (O3), and I (1). As \(Ns\gamma^2\le b^{-2H_0}\), choose \(H_0\) large so the total angle in radians has absolute representative \(<\pi/4\) for all large m. Therefore **every** accepted ordered pair satisfies
\[
 \operatorname{Re}(\beta(x)\overline{\beta(y)})\ge\tfrac12|\beta(x)|^2 .
 \tag{O5}
\]
The following counting uses goodness only for a lower subset; no other accepted pair can subtract from it.

## 3. A relative lower bound for good sources, uniform at growing order

Put \(r=\delta B^{-H}/10\), so \(r^2\ge c_R m^{-1}s^{-\kappa}\) at fixed R, and \(r^2=m^{-1+o(1)}s^{-\kappa}\) in general. In the indicated range \(r^2\ge m^{-2}\) eventually. If all s paired cut gaps are ≤r, the cyclic contraction of A §5, M §2 gives a true target shadow of the reordered word with errors ≤2r at arc starts and throughout half-open arcs. At each closed endpoint the other prediction also has error ≤3r. Extending by \(F^{\pm1}\) over H additional clocks costs at most \(B^H\), proving (O2).

Take the true area Gibbs code for \(-\phi\), and at each cut use a centered word of radius J whose physical diameter is \(O(5^{-J})=o(r)\) by the cone bound. Choose one representative per word. Impose on each pair of cut words the event that the representative positions differ by at most \(r/2\). This forces the actual gaps ≤r. Its stationary probability under two independent cut words is one common number \(p_r\ge c r^2\), by comparison to two independent area points at distance ≤r/4. The total source weight \(\sum|\beta(x)|^2\) of the simultaneous constraints is at least \((1-o(1))p_r^s\): use the relative cyclic estimate **physical_native_two_short_links_absolute_bound.md** §3 (6)–(9) on 2s blocks with gaps ≥L−2J−1, summing over all compatible atom tuples, and A §6 or I (1) for the actual pointwise relative modulus. The multiplicative transfer error is \(\exp O(\theta^{g/2}+2s q^{g/2})=1+o(1)\) with \(g\gtrsim J\), after choosing A,C large. The absolute boundary error \(O(e^{-cm})\) is negligible against \(p_r^s\ge e^{-O(s\log m)}\). Exclude all ambiguous codes once.

A good x has no two distinct offsets that stay within the fixed small cone tolerance for J consecutive dates. One needs a **relative** exclusion, not the unconditioned polynomial estimate. Each violation forces two distinct midpoint dates to be within \(C'5^{-J/2}\). Enclose this by a pair of centered radius-J words using the representatives and a doubled constant. If the two words have fewer than J free symbols between them in one direction, join them and the short gap into one word of length at most \(6J+3\). Its stationary probability is \(O(5^{-J})\) by **displacement_density_trace_bound.md** §1 (1), applied at the nonzero shorter lag, with the representative error absorbed. Otherwise the independent two-word probability is \(O(5^{-J})\) by area.

Delete any cut constraints whose radius-J blocks would be within fewer than J free symbols of those one or two new intervals, deleting their partners too. At most two pairs are deleted for C sufficiently large, by grid separation. Apply the same relative cyclic upper estimate to the remaining intervals and the new interval(s), now at minimum free gap J. The total bad source weight for this schedule is at most
\[
 O(m^2 5^{-J}p_r^{s-2})+O(m^2 e^{-cm})=o(p_r^s).
\]
Here \(m^2\) counts all offset pairs, \(p_r\gtrsim m^{-2}\), and A is sufficiently large. This proves relative goodness on the rare matching event without increasing the grid spacing to order \(s\log m\).

A good source is primitive. Its target cannot be a rotation, since adjacent offsets of the reordered strings differ, so at least one full long string would violate goodness. Imprimitive targets cost at most \(O(m\lambda^{m/2}5^{-m})\) per schedule as in A §7: the map from a source to the target is injective for that schedule by undoing the same permutation and using expansivity, and \(|\beta(x)|^2\lesssim5^{-m}\). This too is \(o(p_r^s)\). Thus every schedule contributes distinct primitive witnesses with source-square mass at least \(p_r^s/2\).

## 4. No duplicate charge and the lower bound

For two accepted descriptions of the same ordered pair with good source, compare their strings in the **target** clock. On any J-date common subinterval the two source offsets must be equal, since both predictions track the same target to δ. Every target join must have a join of the other description within J dates: otherwise the same offset of the second description must agree with both adjacent distinct offsets of the first. The converse holds and separation gives a bijection in cyclic order. The adjacent offsets on each side of corresponding joins must agree, by comparing the long common interiors. Thus the outgoing source cuts differ by exactly the corresponding target join slide modulo m. Both source cuts are in the same fixed grid with cyclic spacings ≥L>J. The slide is zero. Now every arc start, its source and target offsets, and the incoming and outgoing cuts agree. This identifies the sorted cut set, the pairing π and \(b_0\). No unknown multiplicity divides the count.

By M §4 the number of connected matchings at even s is \((2s)!/[2^s(s+1)!]\). Hence, writing \(Q=\lfloor m/L\rfloor\), (O5) gives the lower bound for distinct primitive pairs
\[
 \frac{m}{4}\binom Q{2s}\frac{(2s)!}{2^s(s+1)!}\,p_r^s
 \ \ge\ m\left[\frac{c_R m}{s^{1+\kappa}\log^2m}\right]^s .
 \tag{O6}
\]
Indeed \(2s=o(Q)\), and a fixed exponential constant absorbs the extra factor \(s+1\). In the general radius case replace \(c_R\) by \(m^{o(1)}\). For \(s\asymp m^\eta,\ \eta<\eta_*\), the bracket grows as \(m^{1-(1+\kappa)\eta+o(1)}\). At the stated fixed-R endpoint choose \(c_0\) small so that the bracket is at least 2. This proves (O1); keeping the additional pairs preserves it by (O5). The exact connected matching formula is prior work. This incidence-only obstruction concerns adversarial masks, not the complete unmasked sum. It is weaker in exponential scale than (XIV2), which also allows the exact other root.
