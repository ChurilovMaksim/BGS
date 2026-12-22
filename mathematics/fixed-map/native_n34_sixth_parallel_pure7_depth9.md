# Alternating pure inverse-rail words at exact depth nine

**Claim:** BGS-TRACE-1014.

The alternating calculation and integrated bounds below use the separate [nonalternating proof](native_n34_sixth_parallel_pure7_depth9_nonalternating.md) for depth 9 and the unchanged [TRACE-1011 proof](native_n34_sixth_parallel_pure7_all_words.md) for depths 10–13.

## Scope and normalization

Use the raw modular conventions of FM-001, §1 of [Fixed-model symmetry theorem](fixed_model_symmetry_theorem.md), and the sixth-coefficient normalization of TRACE-1008, Statement in [Native sixth date sectors](native_n34_sixth_date_sectors.md). Put \(p=41\), \(N=p^{34}\), \(\beta=N10^{-80}\), \(k=\lfloor(42000\beta^2)^{-1}\rfloor\), and \(m=5k\). For the \(m\) successive dates let \(A_j=M^jAM^{-j}\) and put
\[
 K(t)=\prod_{j\ {\rm increasing}}\exp(i t_j A_j),\qquad
 K_0(t)=\exp\!\left(i\sum_jt_jA_j\right),\qquad
 \operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\]
The real formal datum of degree six is \([{\rm degree}\ 6](2-2\operatorname{Re}\operatorname{tr}_N(K_0^*K))\), since the comparison is the normalized squared Hilbert–Schmidt norm of \(K-K_0\). For six distinct dates a \(K_0^*\) prefix of length \(r\) has prefactor \((-i)^r/r!\); the remaining increasing \(K\) suffix has prefactor \(i^{6-r}\). The original outer real factor is therefore \(+2\) at degree six. Each raw modulation rail \((0,\pm7)\) has coefficient \(9/20\). Three occurrences of each rail give the raw product \((9/20)^6\). The trace of \(T_N(v)\) is 1 at \(v=0\) and vanishes otherwise; its product multiplier is \(e_N((ad-bc)/2)\) for phase-space labels \((a,b),(c,d)\). This fixes the prefix, Weyl and trace conventions.

Retain only six distinct physical dates on these raw rails, exact common split-slope depth nine, and alternating cyclic Weyl words. Both chronological sign orientations are included. Set the retained formal times to \(\beta\). The alternating integer-winding-zero subtotal lies in \((-3.4434,-3.4432)\cdot10^{-13}\). The absolute value of the combined alternating nonzero-winding subtotal is less than \(3.424\cdot10^{-12}\); it includes the unit and both nonunit winding classes. Therefore the alternating depth-nine subtotal lies in \((-3.76834,3.07968)\cdot10^{-12}\). These statements do not assign a sign to the whole depth-nine subtotal.

For the reference root \(\sqrt2\equiv17\pmod p\), let \(\epsilon=\log((3+2\sqrt2)^5)/p\). The split multiplier modulo \(p\) has order five. Thus all selected physical date residues agree, and all high clocks agree modulo \(p^8\). Fix the common physical residue (five choices) and common high-clock class modulo \(L=p^8\). The rescaled chronology is \(0\le z_0<\cdots<z_5<H_a\), where \(H_a=1+\lfloor(k-1-a)/L\rfloor\) for the actual class \(a\in[0,L)\). Write \(P=p^{16}\), \(e=7\), \(S_j=\sum_i x_i z_i^j\) in physical chronology, and \(S_1=p^{18}u\) as an actual integer. The original closure is
\[
 S_1=p^{18}u,\qquad S_2\equiv0\pmod P,\qquad
 S_3\equiv C=-6\epsilon^{-2}u\pmod {p^e}.
\tag{1}
\]
Exact depth excludes tuples all equal modulo \(p\). In an alternating cyclic word the linear Weyl phase is constant on a fixed winding \(u\). Its remaining phase is \(e_{p^e}(\gamma\Phi)\), where \(\gamma=49\epsilon^3/(6\sqrt2)\) is a unit and
\[
 \Phi=\sum_{i<j}x_ix_j(z_i-z_j)^3
\]
is evaluated in cyclic word order. Only when evaluating a complete low residue sum may signs be relabelled to the canonical cyclic order \(+,-,+,-,+,-\). Nothing in this relabelling permutes the actual chronological inequalities.

## 1. The integer-winding-zero slice

At \(u=0\), the two ordered triples of opposite signs have equal elementary symmetric coefficients modulo \(p^e\), by Newton identities applied to their first three power sums. Separate their common reduction by root multiplicity. The all-equal case is excluded by exact depth.

For three distinct reduced roots, the opposite-sign triple is a permutation of the first modulo \(p^e\). For five of its six placements the cubic phase is zero. For the sixth it is a nonzero signed multiple of the Vandermonde of the three roots, with coefficient of absolute value 6. This is a unit, and Euler's homogeneous derivative identity in degree three implies that at least one derivative is a unit. The sum over that root's final digit vanishes. The number of ordered distinct seed triples including lifts is
\[
 E_e=p(p-1)(p-2)p^{3(e-1)} .
\]

For a double reduced root write the plus roots as \(m+x,m-x,m+z\), with \(x\in p\mathbb Z\) and \(z\) a unit. The minus roots have the same simple root and mean, and the half-difference \(y\) satisfies \(y^2=x^2\pmod{p^e}\). Of the nine placements of the two simple roots, six have zero cubic phase and three are affine of unit slope as functions of \(y\). The same polynomial reduction used below for the double-root case checks these identities at \(w=0\). If \(j=v_p(x)<e/2\), the two solution classes \(y=\pm x\bmod p^{e-j}\) each carry \(p^j\) lifts, giving cancellation in the last class digit. If \(j\ge\lceil e/2\rceil\), both \(x\) and \(y\) range over \(p^{\lceil e/2\rceil}\mathbb Z/p^e\), and the same affine character sum vanishes. Counting the means, simple-root offsets, and these two cases yields
\[
 D_e=p^e(p^e-p^{e-1})
 \left[2\lfloor(e-1)/2\rfloor(p^e-p^{e-1})+p^{2\lfloor e/2\rfloor}\right].
\]
The complete signed mean is \(5E_e+6D_e\); an absolute count is \(6E_e+9D_e\). Primitive low solutions lift to the full modulus for the two lower moments with multiplicity \(p^{4(16-e)}=p^{36}\), because their linear and quadratic rows are independent modulo \(p\).

Here the chronology can be counted as an exact integer slice. In positive chronological gaps \(d_j=z_j-z_{j-1}\), \(S_1=\sum_{j=1}^5 X_jd_j\), with \(X_j\) the signed chronological suffix sum. Only ten sign strings permit strict integer zero. For four strings, elimination of the sign-singleton gap leaves four positive gap weights \((1,2,2,3)\), earliest-coordinate weight 1, and volume coefficient \(1/1440\). The sum of their alternating cyclic numerators is \(-720\) per string, and the absolute numerator is 720. For the other six strings the weights are \((1,1,2,2)\), earliest weight 1, and volume coefficient \(1/480\). Four of those strings give signed/absolute numerators \((-1200,1320)\), and two give \((240,1440)\). Multiplying by the volume coefficients and dividing by 720 gives signed factor \(-11/720\) and absolute factor \(19/720\). Both raw-sign orientations are already in these ten strings. The companion verifies this directly from the actual suffixes and cyclic coefficient \(C_w\) (the cyclic sum of the signed subset/permutation weights).

For every residue vector modulo \(P\) of these five free integer coordinates, choose least representatives with earliest coordinate in \([0,P-1]\) and the four strict gaps in \([1,P]\). The scaled weighted offset is at most 9, all weights being positive, and each free lattice part is nonnegative. Put \(T_0=\lfloor(H_a-1)/P\rfloor=10014652\), the same for all actual \(a\). The integer weighted threshold for the lattice part lies between \(T_0-9\) and \(T_0\). Unit-cube comparison bounds its count between the weighted simplex volumes at \(T_0-9\) and \(T_0+9\). The resulting signed main term uses \((5E_e+6D_e)T_0^5\) with the signed factor above; the error uses \((6E_e+9D_e)[(T_0+9)^5-(T_0-9)^5]\) with its absolute factor. Include \(p^{36}\) lifts, \(L\) high classes, five physical residues, \(2(9/20)^6\beta^6\), but no additional count of sign assignments. Exact rational comparison gives the stated interval \((-3.4434,-3.4432)\cdot10^{-13}\).

## 2. Unit nonzero winding: exact vanishing of the completed residue mean

Suppose \(u\) is a unit. A residue tuple satisfying the three moment conditions modulo \(p\) has at least three distinct coordinates: with at most two, the zero zeroth and first signed moments would force each net multiplicity to vanish. Consequently its three moment gradients are independent. Using \(S_0=S_1=S_2=0\bmod p\), differentiation gives
\[
 \partial_i\Phi/x_i=-6\sum_{j<i}x_j(z_i-z_j)^2 .
\tag{2}
\]
The phase is constrained critical precisely when the six prefix values on the right, with the factor \(-6\) suppressed, are the values of one polynomial of degree at most two at the six coordinates.

The finite field computation of this test is as follows. In alternating order choose the first four values \(a,b,c',d\). Put \(A=a-b+c'-d\) and \(B=a^2-b^2+c'^2-d^2\). If \(A\ne0\), the last pair has difference \(-A\) and sum \(B/A\) by the first two moment laws. If \(A=0\), either \(B\ne0\) and there is no solution, or the two earlier opposite-sign multisets agree and the final values also agree, which forces \(C=0\). For \(A\ne0\) the companion tests (2) by degree-two interpolation at three distinct values. For each of the 40 nonzero \(C\bmod p\) there are 62361 tuples, none critical. On each final-digit lift modulo \(p^7\) the three equations define an affine fiber and the phase is a nontrivial linear character on its tangent. Thus the complete weighted residue mean is exactly zero. The absolute count modulo \(p^7\) is \(62361p^{18}\), and after lifting the lower two moments to \(P\) it is \(62361p^{54}\). The latter lift does not change the low phase.

## 3. Winding valuations one and two

The physical horizon gives \(|u|\le17872<p^3\), so these are the only remaining nonzero winding valuations. The cubic target \(C\) has the same valuation \(j=v_p(u)\). We show that the full low signed residue mean also vanishes in both classes.

### Three distinct reduced roots

Normalize the plus roots by translation and scaling as \(0,1,\tau\), with scale \(\ell\), where \(\ell,\tau,\tau-1\) are units. Put \(P_\tau(z)=z(z-1)(z-\tau)\) and \(\xi=C/\ell^3\). The minus polynomial is \(P_\tau(z)+\xi/3\). Its three analytic roots near \(a=0,1,\tau\) are
\[
 a-\frac{\xi}{3P_\tau'(a)}
   -\frac{P_\tau''(a)}{18P_\tau'(a)^3}\xi^2+O(\xi^3).
\]
Use the index order \(0,1,2\) for these three roots, and permute their indices into the minus slots of the canonical alternating word. If \(\phi\) is the corresponding cubic before multiplying by \(\ell^3\), the relevant coefficients are:

| Placement | Constant term | First coefficient in \(\xi\) | Second coefficient where needed |
|---|---|---|---|
| 201 | unit Vandermonde | not used | not used |
| 021 | zero | \(-2+2/\tau\) modulo \(p\) | not used |
| 102 | zero | \(2/(\tau-1)\) modulo \(p\) | not used |
| 210 | zero | \(-2\tau\) modulo \(p\) | not used |
| 012 | zero | exactly \(0\) | \(-2/[3\tau(\tau-1)]\) modulo \(p\) |
| 120 | zero | exactly \(-2\) | \(-2/[3\tau(\tau-1)]\) modulo \(p\) |

These entries follow by the displayed jets in the six cubic wedges. For the two exact first coefficients, the rational denominator divides \(\tau(\tau-1)\) and the cleared numerator has degree at most four, so the five exact rational evaluations at \(2,3,4,5,6\) suffice. The companion also verifies the stated modular entries throughout the unit domain.

For placement 201 the derivative of the zeroth physical term in \(\ell\) is a unit, since \(\ell\) multiplies the normalized Vandermonde by \(\ell^3\). Its last digit cancels. In the next three rows divide the physical phase by \(C\); the \(\tau\)-derivative is a unit. A shift in the last relevant digit at exponent \(7-j-1\) gives cancellation. In rows 012 and 120 remove the exact fixed \(0\) or \(-2C\) term and divide the phase by \(C^2\). The leading term is the displayed unit coefficient times \(\ell^{-3}\); its \(\ell\)-derivative is a unit. The corresponding shift has exponent \(7-2j-1\ge2\). These shifts preserve all primitive domains. The absolute count in this case is at most \(6p^{21}\) modulo \(p^7\).

### Double reduced root

Translate the plus triple to \(x,-x,z\), with \(x=pX\) and \(z\) a unit. The minus simple root is \(z+w\), where \(w[(z+w)^2-x^2]=-C/3\) and \(v_p(w)=j\). The minus double mean is \(-w/2\); its half-difference \(y\) satisfies \(y^2=x^2-wz-3w^2/4\). For \(j=1\) the right side has valuation one, which is impossible for a square. For \(j=2\) write \(w=p^2W\), \(y=pY\), and use the unit gaps \(D=Y-X\), \(E=Y+X\). Then \(DE=-Wz-3p^2W^2/4\bmod p^5\), with \(Wz\equiv-(C/p^2)/3\bmod p\) fixed and nonzero. The analytic function \(W\) depends on \(X\) only through \(p^2X^2\). Either gap is a free unit; the other is a unique analytic lift modulo \(p^5\), with an independent last digit modulo \(p^6\).

Index the simple roots by their plus and minus slots, using indices \(0,1,2\). Direct expansion of the cubic and elimination of \(y^2\) gives these normalized leading terms:
\[
\begin{array}{c|c|c}
\text{slots}&\text{normalization}&\text{leading term}\\ \hline
(0,1),(1,2),(2,0)&\Phi/(6p z^2)&D,-D,-E\\
(0,0),(0,2),(1,0),(1,1),(2,1),(2,2)
 &(\Phi-\mathrm{constant})/(6p^3Wz)&-D,-D,-E,D,E,-D .
\end{array}
\]
The constants are \(-2C\) at \((0,2),(1,0),(2,1)\), and zero at the other three slots of the second row. The companion checks these coefficient identities by polynomial reduction, not by sampling. In the first row choose the indicated free gap and shift its \(p^5\) digit; in the second row shift its \(p^3\) digit. The character is nontrivial on the resulting full digit fibers, with the partner free slack retained. Hence these completed sums vanish exactly. The absolute count in the double case is at most \(9p^{21}\): nine placements, an arbitrary translation, a unit simple offset, and the two gap degrees of freedom just described.

After the \(p^{36}\) higher lifts of the two lower moments, the absolute counts for winding valuations one and two are respectively at most \(6p^{57}\) and \(15p^{57}\). These are bounds on complete low residues; they are not yet statements about boundary-truncated physical sums.

## 4. True-window boundary estimate for every nonzero winding

Fix the common class, the chronological signs, the word, and the integer \(u\). Eliminate the first gap, whose coefficient in the integer linear equation is \(\pm1\), keeping its strict positivity as an inequality. The free variables are the earliest scaled coordinate and the other four gaps. In these coordinates the transformation to the lower-moment linear hyperplane modulo \(P\) has unit determinant (the prescribed integer right side is \(0\bmod P\)). For a fixed residue vector modulo \(P\), the actual valid lattice points are those of a shifted unit lattice in the same real five-dimensional polytope. Its inequalities are nonnegativity of the earliest coordinate, positivity of the four independent gaps, positivity of the eliminated gap, and the true terminal horizon. The corresponding total normal \(\ell^1\) lengths are at most \(5\), \(8\), and \(13\).

Set \(H_{\max}=\lfloor k/p^8\rfloor+1\). The symmetric difference between the union of unit cubes at valid lattice points and the actual polytope lies in the enlarged box \([-1,H_{\max}/P+1]^5\), within a slab of half-thickness equal to the normal \(\ell^1\) length at some true inequality. Taking a coordinate of nonzero integer coefficient bounds each slab by twice that length times \((H_{\max}/P+2)^4\). The total error between the lattice count and common volume is therefore at most \(52(H_{\max}/P+2)^4\), uniformly in the shifted residue, word, and winding. The positivity constraints have not been relaxed: changing their strict endpoints only affects the same boundary comparison. Since the full residue phase sum at each \(u\ne0\) is zero, the common volume cancels separately in every fixed true chronological slice.

The absolute alternating cyclic coefficient over all twenty chronological sign strings is \(181/6\); this factor already counts both raw-sign orientations. Set \(U=\lfloor3H_{\max}/p^{18}\rfloor=17872\), \(T=\lceil H_{\max}/P\rceil+2=10014655\). The resulting absolute bound for ALL nonzero windings is
\[
2\cdot5p^8\beta^6(9/20)^6\cdot52 T^4\cdot(181/6)
\left[(2U)62361p^{54}
+\bigl(12\lfloor U/p\rfloor+30\lfloor U/p^2\rfloor\bigr)p^{57}\right].
\]
The three counts are safe absolute counts within disjoint valuation classes. The exact rational value is less than \(3.424\cdot10^{-12}\). It already includes the unit calculation and is never added to a second unit-only bound. It also does not include integer winding zero, treated in Section 1.

## 5. Synthesis of the pure-pair bounds

Add the zero-winding signed interval and the absolute all-nonzero bound to obtain alternating depth nine in \((-3.76834,3.07968)\cdot10^{-12}\). Adding the disjoint, independently bounded original nonalternating words of exact depth nine, of magnitude less than \(3.0931\cdot10^{-13}\), gives the all-word depth-nine pure subtotal in
\[
 (-4.07765,\ 3.38899)\cdot10^{-12}.
\]
This does not determine its sign.

For exact depths 10–13 use the separate alternating interval \([-7.99144203,-7.989222]\cdot10^{-11}\) and the disjoint nonalternating magnitudes \(2.066\cdot10^{-13}+5.246\cdot10^{-23}+4.79\cdot10^{-28}\). Combining first the alternating intervals over depths 9–13 gives the outward interval \([-8.368277,-7.681253]\cdot10^{-11}\). Add the disjoint nonalternating errors at depths 9 and 10–13 once. In units \(10^{-24}\) the resulting outward endpoints may be taken to be \(-84198680000054\) and \(-76296619999946\). Thus the original pure inverse pair at exact depths 9–13, with all cyclic words and both signs, has strictly negative subtotal in
\[
 (-8.420,\ -7.629)\cdot10^{-11}.
\]
Neither the argument nor this final synthesis includes other rails, other depths, repeated dates, the whole sixth coefficient, an all-order loss, or the BGS limit.
