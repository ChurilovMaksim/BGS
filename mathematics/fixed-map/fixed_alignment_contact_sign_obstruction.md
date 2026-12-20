# Fixed-alignment contacts do not determine the strict rotationally far sign

**BGS-TRACE-984. Comparison theorem; not a result about the native far sum.** Put \(N=41^n\) and \(w(t)=16(1-4|t-3/2|)_+^2\). For any unitary \(U\) in its displayed coordinate basis, use the rooted-path signed weight \(A_m(x)\overline{A_m(y)}\), where \(A_m(x)=\prod_t U_{x_{t+1},x_t}\). The full canonical score is \(V_N(U)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2\). Define its near and far parts by
\[
  \min_{r\in\mathbb Z/m}\#\{t:x_t\ne y_{t+r}\}\le\left\lfloor199m/400\right\rfloor
  \quad\text{and its strict complement,}
\]
counting each ordered pair once and using the same clock weights. There are two explicit comparison families with identical position-transition matrices \(|U^j|^2\) for every \(j\ge1\) (entrywise squares), and identical exact signed masses of **every nonempty contact set at any single alignment**, whose strict far scores tend respectively to
\[
                  -4,\qquad \frac{5995636156}{4750104241}>0.
\]
Both full scores are bounded. The compared contact determinant is a **normalized ratio**, not its unmarked denominator; joint tests across distinct alignments are not implied by the contact identity.

## Proof

Write \(e_N(q)=\exp(2\pi iq/N)\), \(F_{qa}=N^{-1/2}e_N(qa)\), \(D|q\rangle=e_N(q^2)|q\rangle\), \(S_s|q\rangle=|q+s\rangle\), with labels modulo \(N\). Take \(U_s=F^*S_sDF\) for \(s=1\) and \(s=1681\). These are unitary. If \(Q_m=\sum_{j=0}^{m-1}j^2\), the \(m\)-step shift sends \(|q\rangle\) to \(e_N(mq^2+sm(m-1)q+s^2Q_m)|q+ms\rangle\). Thus
\[
 (U_s^m)_{ab}=\frac{e_N(s^2Q_m-ams)}N
       \sum_q e_N\!\left(mq^2+[sm(m-1)+b-a]q\right).
\]
For \(d=\gcd(m,N)\), the modulus square of the sum with linear coefficient \(B\) is \(Nd\,\mathbf1_{d\mid B}\). Expanding the square with \(q=q'+h\), the inner sum over \(q'\) forces \(N\mid2mh\). Since \(N\) is odd, this means \(h=kN/d\); on those terms \(mh^2=0\bmod N\), and summing \(e_N(Bh)\) proves the assertion. Consequently \(|(U_s^m)_{ab}|^2=(d/N)\mathbf1_{a\equiv b\bmod d}\), independently of \(s\).

For contact at one prescribed alignment, put \(W_s=U_s\otimes\bar U_s\), and let \(P\) project onto the span of \(|a,a\rangle\). For any nonempty prescribed subset of contact clocks with cyclic gaps \(j_1,\ldots,j_k\), allowing extra contacts, its signed mass is
\(\operatorname{Tr}_{P}(M_{j_k}\cdots M_{j_1})\), where \(M_j=PW_s^jP|_{\operatorname{ran}P}=|U_s^j|^2\). By inclusion–exclusion over extra contacts, the exact nonempty patterns have the same masses as well. This works at any one cyclic displacement by relabeling \(y\). Equivalently, factoring \(I-zW_s\) and compressing the rank-\(N\) perturbation gives the identical formal ratios
\[
 \frac{\det(I-z[I+(u-1)P]W_s)}{\det(I-zW_s)}
 =\det_{\operatorname{ran}P}\!\left(I-(u-1)\sum_{j\ge1}z^j M_j\right).
\]
The right side comes from \(zPW_s(I-zW_s)^{-1}P\). Neither the empty contact pattern nor joint constraints on different displacements follow from this factorization.

For the once-counted near sector we **separately apply the proof** of [TRACE-983](native_position_direct_majority_union.md). Its aligned Ward step needs only exact unitarity, \(\||U|^2-J_N\|\le10^{-63}\), and the entry ceiling at one step for absolute overlap counting. Its bounded-coset step uses exact coordinate equality projectors, cyclic folding and the first-unsafe-equality Gram contraction, requiring only exact unitarity and \(\max_{a,b}|(U^j)_{ab}|\le C_0^j/\sqrt N\) for \(1\le j\le400\); those bounds apply to every selected intersection, with the seam a unitary permutation, hence to finite inclusion–exclusion inside each coset. The cross-coset count is absolute and uses only the one-step ceiling; the argument does not infer a joint sign from \(M_j\). Here \(|U_s|^2=J_N\) gives the zero gap norm and ceiling \(1/\sqrt N\), and \(|(U_s^j)_{ab}|\le\sqrt{j/N}\le2^j/\sqrt N\) gives the remaining bounds. Thus near minus the exact cyclic contribution is \(O(e^{-cN})\) per clock uniformly on \([5N/4,7N/4]\). In the cyclic contribution a generic word has \(m\) distinct rotations, and all words have squared amplitude \(N^{-m}\). At most \(mN^{m/2}\) words are nonprimitive; the cyclic contribution is therefore \(m+O(m^2N^{-m/2})\). Normalized and summed, near tends to \(\int t w(t)\,dt=4\).

Finally the trace in the shift coordinates is zero unless \(N\mid ms\); on that set its square is \(N\gcd(m,N)\), by the same quadratic sum with \(B=sm(m-1)=0\bmod N\). For \(s=1\), no multiple of \(N\) belongs to the weight support, so \(V_N=0\). For \(s=K=1681\), \(n\ge2\), write \(m=jN/K\) and use \(\gcd(m,N)=(N/K)\gcd(j,K)\). Then
\[
 V_N=\frac{16}{K^3}\sum_{j\ge1}\gcd(j,K)(K-2|2j-3K|)_+^2
     =\frac{24996053120}{4750104241}.
\]
The sum has 840 nonzero terms. Subtracting the near limit proves the far signs.

## Joint-shift check on the same pair

At \(N=41,m=2\), compare the exact-one-contact events at shifts zero and one. Their intersection consists of the four placements of the exceptional letter in a quadruple \((x_0,x_1,y_0,y_1)\) with exactly three equal letters. Completing the square at one step, \(U_s[a,b]=\gamma e_N(-\overline4(b-a)^2-as)\), \(|\gamma|^2=1/N\), where \(\overline k\) denotes the inverse of \(k\bmod N\). The intersection's signed mass is therefore \(4N^{-1}\operatorname{Re}\sum_{d\ne0} e_N(\overline2d^2+sd)\). Here \(s=1681\equiv0\bmod41\), whereas \(s=1\) gives the nontrivial completion-of-square multiplier \(e_N(-\overline2)\). The full sum for \(s=0\) is real since \(-1\) is a square modulo \(41\), and nonzero since its squared modulus is \(41\). The two real parts differ. In contrast each fixed-shift exact-one mass is zero: for either prescribed contact time the single-contact trace is \(\operatorname{Tr} M_2=1\) and the all-contact trace is \(\operatorname{Tr} M_1^2=1\). This exhibits the precise extra information in joint shifts, without claiming their leading contribution is responsible for both limiting signs.

## Scope and reproducibility

Compared with the earlier [fixed arc determinant](aligned_logarithmic_arc_cancellation.md) and [sign-blind spectral comparison](physical_native_plateau_unsigned_barrier.md), the obstruction here preserves all exact compressed returns and signed nonempty single-alignment patterns, with bounded full scores and the same hard near cutoff. The families are not the literal kicked cat-map family. Neither sign for that map nor a limit, lower or upper bound for its strict far sector is proved. The exact Node replay checks finite phase identities, the joint shift distinction and the bounded comparison score; the near limit is proved above, not inferred from that replay.

[Exact Node replay](../../computations/verification/replay_fixed_alignment_contact_sign_obstruction.cjs) and [execution receipt](../../evidence/research/fixed_alignment_contact_sign_obstruction/README.md).
