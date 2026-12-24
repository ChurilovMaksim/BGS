# Global exact auxiliary cap rigidity up to a common scalar action, by a three-point homometry argument

**Stable claim:** BGS-TRACE-1241

**Complete theorem for rational common-action comparisons.** In the literal BGS orbit model, assign to each primitive orbit \(\gamma\) an action shift in \(\mathbb Z[1/41]/\mathbb Z\), with multiplier \(\eta_\gamma\in\mu_{41^\infty}\) and genuine multiplicative repeat law. Assume the rephased auxiliary K=1 return on **every invariant twist and every positive integer clock** satisfies the exact original cap \(|v_d^\eta(y)|\le1\). Then there exists a single \(\eta_0\in\mu_{41^\infty}\), the multiplier of the zero fixed orbit, such that
\[
                        \eta_\gamma=\eta_0^{\ell(\gamma)}
                   \quad\text{for every primitive orbit }\gamma.
\]
Thus every physical return trace at integer dimension M and clock d is multiplied by the same scalar \(\eta_0^{Md}\), and its squared modulus is exactly unchanged, at **all dimensions and clocks**. In particular the complete canonical variance is unchanged exactly. No conductor, dimension, band, parity, pressure-prefix protection or density qualification is needed; if the zero fixed orbit's physical phase is unchanged, all primitive physical phases are unchanged individually. This is a rigidity theorem for comparisons with the specified exact global auxiliary cap and rational 41-primary common-action shifts, not a determination of the original native trace or its asymptotic canonical limit.

## 1. The isolated three-point action class

Use the independently audited K=1 scalar comb formula and §§7–8 of the exact auxiliary one-dimensional rigidity note. The complete period-three action class is precisely the cyclic L-orbit
\[
 y_0=(5/14,12/14),\quad y_1=(9/14,12/14),\quad y_2=(7/14,4/14).
\]
Its exact completeness, uniform across **every** return clock d divisible3, was established by cyclotomic averaging and a full integer denominator784 grid certificate. The associated K=1 bare phases are equal by cyclic covariance. Let \(d\) be any multiple of3 and \(G_d=\operatorname{Fix}(L^d)\). Identify invariant twists with the exact full character group of \(G_d\) via the integer winding pairing. Denote the three class characters by \(\chi_0,\chi_0a,\chi_0b\). The differences of the rational twists are \(y_1-y_0=(2/7,0)\) and \(y_2-y_0=(1/7,-4/7)\). Their coefficient determinant is \(-8\ne0\bmod7\). Therefore a,b are independent of order7, generating a copy of \((\mathbb Z/7)^2\) in the character group. In particular the six nonzero differences in the triangle \(\{1,a,b\}\) are pairwise distinct, and the map \(X\mapsto(a(X),b(X))\) from \(G_d\) onto \(\mu_7^2\) is surjective by perfect finite-abelian-group duality.

Use unnormalized inverse Fourier character sums, choosing the sign consistently. The inverse original class vector is
\[
                   u(X)=c\,\chi_0(X)(1+a(X)+b(X)),
                   \qquad |c|=1.
\]
The scalar c is the common bare metaplectic phase of this class at d. The sign of the character convention only replaces all three by their conjugates and does not affect the proof. The function \(g=1+a+b\) is nowhere zero: three unit scalars summing to zero must form a rotated equilateral triangle, whereas ratios here are seventh roots, not nontrivial cube roots. This argument also holds at X=0, where g=3.

## 2. Exact autocorrelation determines the output triangle

Let \(\eta(X)=\eta_\gamma^{d/\ell(\gamma)}\) be the total return multiplier at each root X of G_d. The rephased inverse class vector is \(h(X)=\eta(X)u(X)\). By exact Parseval across **all** invariant twists, the cap≤1 forces equality1 at each twist. The previously audited Lindemann–Weierstrass argument at the actual nonzero algebraic coupling implies that after rephasing this particular class vector has exactly three Fourier coefficients, all of modulus one, with support S of cardinality three. No assertion of distinct scalar frequencies in other action classes is needed.

Because \(|h(X)|^2=|u(X)|^2\) pointwise, their Fourier autocorrelations agree. With the unnormalized inverse convention, each nonzero coefficient of \(|u|^2\) at a character difference in
\[
 D=\{a,a^{-1},b,b^{-1},ab^{-1},ba^{-1}\}
\]
is exactly 1, and the constant coefficient is3. There are precisely six ordered distinct pairs among the three output support labels S. Since each of the original six distinct nonzero difference coefficients must be reproduced, every such difference has exactly one ordered pair from S, and no other difference occurs. The corresponding product of the two coefficient phases is 1, so all three output coefficients are equal, to a common \(c'\) of modulus one.

It remains to classify the output support S. Translate one support label to identity. Its other two points then belong to D and their quotient belongs to D. In additive basis a=(1,0), b=(0,1) of the embedded F7², D has the six vertices
\[
       a,\ b,\ b-a,\ -a,\ -b,\ a-b
\]
in cyclic order. Two distinct vertices have difference in D if and only if they are adjacent in this cycle; this follows directly by comparing the integer coordinates (all differences in [-2,2]², so no wrapping ambiguity modulo7). The six adjacent pairs with 0 form respectively
\[
 \{0,a,b\},\quad b-\{0,a,b\},\quad \{0,a,b\}-a,\quad
 -\{0,a,b\},\quad \{0,a,b\}-b,\quad a-\{0,a,b\}.
\]
Hence any such output triangle is a translate of the original triangle or of its reflection. This classification holds in the full character group, not just its 7-primary subgroup: once one point has been translated to identity, both others are in D by the equality of ordered differences.

Thus for some full group character \(\xi\) the quotient \(\eta=h/u\) is one of the two exact forms
\[
            \eta(X)=c'/c\,\xi(X)
       \quad\text{or}\quad
            \eta(X)=c'/c\,\xi(X)\frac{\overline{g(X)}}{g(X)}.
\]
At X=0 the ratio g is real and nonzero; hence \(c'/c=\eta(0)\) in either case.

## 3. Exclude reflected triangle by rational phase and conclude constant multiplier

If the reflected alternative held, then \(\overline{g(X)}/g(X)\) would be a root of unity at every X: \(\eta(X)\), \(\eta(0)\) are 41-primary roots and \(\xi(X)\) is a finite-group character root of unity. By the surjectivity of \((a,b)\) choose X with \(a(X)=1,\ b(X)=z=\zeta_7\). The ratio is then \((2+z^{-1})/(2+z)\), an element of \(\mathbb Q(z)\). The roots of unity in this field are exactly \(\mu_{14}\). Indeed if a primitive m-th root lies in it then \(\mathbb Q(\zeta_{\mathrm{lcm}(m,7)})=\mathbb Q(\zeta_7)\); the degree is6 and a multiple of7 with Euler totient6 is 7 or14.

But the ratio is not \(\varepsilon z^k\) for any \(\varepsilon=\pm1\) and \(0\le k\le6\). Equality would say
\[
                     2+z^6-\varepsilon(2z^k+z^{k+1\bmod7})=0.
\]
The corresponding polynomial of degree≤6 has at most four occupied monomials, so it could only vanish at z by being the zero polynomial (otherwise it must be a nonzero scalar multiple of \(\Phi_7=1+z+\cdots+z^6\)). It is not zero: for epsilon negative all contributions are positive, while for epsilon positive equality of the two coefficient-2 monomials forces k=0, then exponents6 and1 differ. Contradiction. Thus only the translated alternative is possible, \(\eta=\eta(0)\xi\).

Since \(\eta(X)/\eta(0)\) is 41-primary, so is the character \(\xi\). Moreover \(\eta(LX)=\eta(X)\) for all X by the primitive common-action repeat law: LX belongs to the same primitive orbit with the same least period. Hence \(\xi\) is L-invariant. The map \(L-I\) is invertible on the 41-primary part of G_d because its determinant is \(-4\), prime to41. The character \(\xi\) vanishes on \((L-I)G_d\) by invariance and is already trivial on the prime-to-41 primary components by its order. It is therefore the trivial character on all G_d. Thus for every d multiple3, all root multipliers equal \(\eta(0)=\eta_0^d\), where \(\eta_0\) is the primitive multiplier of the zero fixed orbit.

## 4. Repeat transfer and physical consequence

For an arbitrary primitive orbit \(\gamma\) of least period e, use return clock d=3e. Any of its rooted points lies in \(G_d\). The equality just proved says \(\eta_\gamma^3=\eta_0^{3e}\); cubing is injective on the group of 41-primary roots of unity (gcd(3,41)=1). Hence \(\eta_\gamma=\eta_0^e\) for every primitive orbit, as claimed.

At any physical integer dimension M and any return clock d, the primitive action multipliers appear as \(\eta_\gamma^{Md/e}\) for each orbit of least period e|d. These are all exactly \(\eta_0^{Md}\). All original coefficients, including repetitions, are thus multiplied by the common scalar \(\eta_0^{Md}\); the full trace and all its signed interference terms respect this factor, and its squared magnitude is unchanged. If a rephased finite physical trace sequence really comes from a unitary matrix, its eigenangle multiset is exactly the common rotation of the original one, by the finite Newton determinant identity (all its integer trace powers agree up to this factor). This extra spectral conclusion is conditional on genuine physical unitary realization, not needed for exact variance equality.

The theorem uses the **exact all-twist auxiliary scalar cap at every clock**, common rational 41-primary primitive shifts, and the special complete three-point action class. It is not a conclusion from a finite numerical W17 bound, approximate cap, or arbitrary nonalgebraic phase modifications. It does not establish that the actual native BGS variance tends to the CUE value or otherwise; it eliminates an entire class of proposed phase-reassignment comparisons under their full exact auxiliary constraint.



# Classification of arbitrary algebraic unit multipliers

# Complete classification of arbitrary rational common-action rephases preserving the exact global auxiliary scalar cap

**Theorem.** For the literal BGS common-action orbit representation, let each primitive geometric orbit \(\gamma\) of least period e receive any rational action shift \(\Delta S_\gamma\in\mathbb Q/\mathbb Z\) (no restriction to 41-primary), with root-of-unity multiplier \(\eta_\gamma=e(\Delta S_\gamma)\). Use genuine multiplicative repeat law. Assume its rephased dimension-one auxiliary return satisfies the exact original scalar cap at every invariant twist and every positive integer clock d. Then, and conversely, there exist a global scalar root of unity \(\eta_0\) and a sequence \(y_j\), j=0,1,..., of the four fixed twists in \(G_1\cong(\mathbb Z/2)^2\), such that for every primitive orbit of period e and any rooted point \(X\) in it,
\[
 \boxed{\quad \eta_\gamma=\eta_0^e\ \chi_{e,y_{v_2(e)}}(X),\qquad
 \chi_{d,y}(X)=e\big(\omega((L^d-I)X,y)\big).\quad}                 \tag{1}
\]
Here \(e(t)=\exp(2\pi i t)\), L is the literal bare matrix and \(\omega\) is the integer symplectic pairing; conjugating all character conventions changes none of the classification, since the residual characters have order two. In particular the only non-common-scalar rational freedoms are fixed-twist signs indexed by the dyadic valuation of the primitive period. For 41-primary action shifts, all these signs are forced trivial, recovering global exact squared-trace rigidity at every dimension and every clock. For arbitrary rational shifts, the signs can change the physical trace to a half-boundary-twist trace (at odd dimensions); thus this *does not* imply invariance of the unmarked canonical statistic in that broader class. It classifies the remaining exact freedoms but does not estimate the actual original BGS statistic.

## 1. Use two complete action classes and the global scalar cap

The proof uses the independently audited literal K=1 scalar comb formula, exact Parseval cap saturation and Lindemann–Weierstrass action-class support theorem. Those arguments require algebraic multipliers, hence apply unchanged to arbitrary roots of unity, not only 41-primary roots. In detail, the cap forces modulus one by Parseval because the geometric coefficient moduli have not changed. On any complete action class C of cardinality s, the original bare coefficient vector is transformed to a vector with exactly s nonzero entries, all modulus one; different classes have disjoint transformed support. The inverse transformed class sum equals \(\eta_d(X) u_C(X)\) where \(\eta_d(X)=\eta_\gamma^{d/e}\), so its pointwise squared modulus agrees exactly with that of the original inverse class.

We use two complete finite action classes, whose exact arithmetic isolation is already independently audited:
* For every d divisible3, the isolated period-three action class consists of the three cyclic points \((5/14,12/14),(9/14,12/14),(7/14,4/14)\). The exact completeness was proved via the cyclotomic bound and full denominator784 replay. Its inverse character sum, after removing a common bare unit phase and one character, is \(1+a+b\) with a,b independent order-seven characters (differences rational \( (2/7,0),(1/7,-4/7)\)). It is nowhere zero.
* For every d divisible4 but not3, the isolated period-four action class of rational mean \(-1709/4000\) consists of \((1/3,1/6),(1/3,5/6),(2/3,5/6),(2/3,1/6)\). The exact completeness was proved by the small-prime order exclusion, Galois bound and full denominator144 integer replay. Inverse character sum, after removing common bare unit phase and one character, is \((1+a)(1+b)\) with a,b independent order-three characters. It is nowhere zero since no third root is −1. The two actual orbit classes consist of cyclic shifts of a single orbit, so their bare K=1 phases are common at every allowed return clock.

The denominator144 audit additionally reproduced all 20,736 grid points and histogram \(\{1:4,2:14,4:280,8:144,12:768,24:384\}\), finding precisely the target orbit of four points amongst all orbits not divisible by3. These two classes are not conjectured generic distinctness of action means; each is separately fully exhausted in its stated clock set.

## 2. Three-point class: return multiplier is an invariant character at 3-divisible clocks

Apply the global triangle homometry proof in the companion note. It uses only rationality of the multipliers for the reflection exclusion, not the 41-primary assumption. Briefly the inverse original class \(u=c\chi_0(1+a+b)\) has squared-modulus Fourier coefficients 1 on the six distinct nonzero character differences and constant 3. The output class has three unit coefficients, hence exactly six ordered distinct pairs. It must realize all six differences exactly once, with all coefficient products equal1. Therefore its three coefficients are equal. The only three-point sets with this difference set are translations of the original triangle or its reflection: after translating one point to0, compare the six adjacent pairs among the difference hexagon \(a,b,b-a,-a,-b,a-b\) in the embedded F7².

The reflected quotient would require \((2+\zeta_7^{-1})/(2+\zeta_7)\) to be a root of unity in \(\mathbb Q(\zeta_7)\), by choosing evaluation a=1,b=\(\zeta_7\) using their independent character duality. This is impossible: the only roots of unity there are \(\pm\zeta_7^k\); the equation gives the degree≤6 polynomial \(2+z^6-\varepsilon(2z^k+z^{k+1\bmod7})\) with at most four monomials, neither zero nor a multiple of \(\Phi_7\). Thus only translation is possible.

Consequently for every d divisible3, \(\eta_d(X)=\eta_0^d \chi_d(X)\), where \(\chi_d\) is a character of \(G_d\), and \(\eta_0\) is the primitive shift multiplier of the zero fixed orbit (evaluate at X=0). By true orbit-wise rephasing, \(\eta_d(LX)=\eta_d(X)\). Therefore \(\chi_d\) is invariant under L. Under the perfect duality \(G_d\leftrightarrow\widehat G_d\) using the winding character pairing, this invariance corresponds to its twist parameter being fixed by L, i.e. lying in \(G_1\). Indeed \((L^d-I)L=L(L^d-I)\) and symplecticity give \(\chi_{d,y}(LX)=\chi_{d,L^{-1}y}(X)\); uniqueness of labels proves the claim. The integer matrix \(L-I=\left(\begin{smallmatrix}2&-4\\-2&2\end{smallmatrix}\right)\) has Smith factors 2,2 (gcd entries2, determinant −4), so every invariant character has exponent at most2. Thus \(\chi_d\) takes values ±1 at these clocks.

For an arbitrary primitive orbit of period e, take d=3e. Its normalized primitive ratio \(r_\gamma=\eta_\gamma/\eta_0^e\) satisfies \(r_\gamma^3\in\{\pm1\}\), hence \(r_\gamma\in\mu_6\). If e itself is divisible3, directly use d=e to conclude \(r_\gamma\in\mu_2\).

## 3. Four-point rectangle removes the residual 3-primary freedom

Fix d divisible4 but not3. Use the isolated period-four rectangle. Its original inverse function, up to common nonzero unit and character, is \(g=(1+a)(1+b)\), a,b independent of order 3. In additive coordinates of the embedded F3² the four-character support is \(C=\{0,a,b,a+b\}\), with all four coefficients equal. The differences are all eight nonzero elements of F3²: ±a and ±b each have autocorrelation coefficient2 (two ordered pairs); ±(a+b) and ±(a-b) each have coefficient1 (one ordered pair). The sum of these eight positive integer coefficients is12.

The output support S has four distinct labels and unit coefficients, so exactly12 ordered distinct pairs. For each of the eight original nonzero differences, triangle inequality requires at least as many ordered output pairs at that difference as the positive required autocorrelation coefficient. Summing already accounts for all12 output pairs. Thus their exact difference multiplicities agree with C, there are no additional nonzero differences, and each complex coefficient summand in each of the eight autocorrelations is exactly1 (equality of real positive sum with number of unit summands). Every ordered distinct pair is involved, so all four output Fourier coefficients are equal.

Translate one point of S to0. Every other point is then an actual difference in the embedded F3²; this remains true in the whole character group. The total number of ordered horizontal pairs (difference ±a) is4. If the three row occupancies are \(r_0,r_1,r_2\in\{0,1,2,3\}\), with sum4, this says \(\sum r_j(r_j-1)=4\). The only occupancy pattern is a permutation of (2,2,0): (3,1,0) gives6, (2,1,1) gives2. Likewise the three column occupancies must be a permutation of (2,2,0) from the vertical pair count4. Hence S occupies exactly two rows and two columns, with two points in each occupied row and column, and is necessarily the full 2×2 rectangle. Every two-element subset of F3 is a translate of \(\{0,1\}\), so S is a translate of C. A reflection is already included among translations; no new rational phase argument needed.

The inverse transformed class thus differs from original by a unit scalar and a character. Since g is nowhere zero on all roots, the normalized return multiplier equals that character. At X=0 its constant is again \(\eta_0^d\). By primitive orbit invariance the character is L-invariant, therefore takes only values ±1 just as in §2.

Now for any primitive period e not divisible3 apply the rectangle conclusion at d=4e. This gives \(r_\gamma^4\in\mu_2\), hence \(r_\gamma\in\mu_8\). Combined with \(r_\gamma\in\mu_6\) from §2, this proves \(r_\gamma\in\mu_2\) for all primitive periods. For 3-divisible e this was already proved directly. No conductor or 41-adic assumption appears.

## 4. Character representation at every clock and exact dyadic compatibility

Each normalized root return multiplier \(r_d(X)=\eta_d(X)/\eta_0^d\) is now a sign, since it is a repeat power of \(r_\gamma\in\mu_2\). For any positive d not necessarily divisible3, \(r_{3d}(X)=r_d(X)^3=r_d(X)\) on the embedded \(G_d\). The 3-divisible conclusion therefore restricts to show \(r_d\) itself is a character of \(G_d\), L-invariant. Let \(y_d\in G_1\) denote its unique fixed twist label in the perfect duality.

Whenever \(e\mid d\), \(X\in G_e\), and y∈G_1, direct factorization \(L^d-I=(I+L^e+\cdots+L^{d-e})(L^e-I)\) and symplecticity imply
\[
                       \chi_{d,y}(X)
                    =  \chi_{e,y}(X)^{d/e}.
\]
Here \(L^{-e}y=y\) modulo the integer lattice, and the winding vector \((L^e-I)X\) is integral, so every summand has the same character evaluation. Compare the true repeat law \(r_d|_{G_e}=r_e^{d/e}\) with these character formulas. If d/e is odd, exponentiation by d/e is identity on signs, so \(\chi_{e,y_d}=\chi_{e,y_e}\). The exact duality on \(G_e\), which contains all \(G_1\), makes \(y_d=y_e\). For even d/e both powers are automatically trivial and impose no relation.

If two arbitrary positive clocks have the same 2-adic valuation, their least common multiple is an odd multiple of each. Therefore \(y_d\) is constant on each dyadic valuation, say \(y_d=y_{v_2(d)}\). Evaluating at the least primitive period e proves (1).

## 5. Exact converse and physical meaning

Conversely choose any root of unity \(\eta_0\) and any sequence of fixed twists \(y_j\in G_1\). Define (1) on each primitive orbit. It is well-defined independently of its rooted point because \(\chi_{e,y_j}\) is L-invariant. For a return d with primitive e|d, if d/e is odd the two dyadic valuations agree; if d/e is even the character's repeat power is1 regardless of y_j. The exact restriction formula in §4 shows in both cases
\[
        \eta_d(X)=\eta_0^d \chi_{d,y_{v_2(d)}}(X)
                   \quad\text{for all }X\in G_d.
\]
Multiplication by this character in the winding-index sum is exactly a shift by that twist in its Fourier transform, up to the common scalar \(\eta_0^d\). Thus the rephased K=1 auxiliary returns have modulus1 at all twists and all d, as the actual original ones do. This proves sufficiency as well as necessity.

At physical dimension M the multiplier is the M-th power of this return multiplier, namely \(\eta_0^{Md}\chi_{d,y_{v_2(d)}}^M\). For even M the sign disappears, so every physical trace differs only by the common scalar. For odd M the sign corresponds to the exact twisted return at \(y_{v_2(d)}\) under the all-character comb identity. No claim that this equals the original zero-twist statistic is implied. For 41-primary shifts all normalized primitive signs must be one, because their order divides both2 and a power of41, so the global exact all-clock squared-trace rigidity follows without invoking any equality of distinct twisted traces.

This exact characterization requires the actual global K=1 cap at all clocks and rational primitive action rephasings with genuine repeat law. It does not cover arbitrary complex nonalgebraic rephasings, approximate caps, or merely selected physical auxiliary dimensions. It does not solve the target native canonical statistic.



## 6. Stronger classification for every algebraic unit-modulus primitive multiplier (no initial rationality)

The entire classification extends from roots of unity to **arbitrary algebraic numbers of modulus one** as primitive phase multipliers. In the statement (1), \(\eta_0\) may now be any algebraic number of modulus one, whereas the residual dyadic twists remain exactly the same four possible signs. In particular the global exact cap itself forces all relative primitive shifts to be rational signs after removing this common scalar. The previous rational reflection argument is replaced by an exact repeat comparison; every other proof step is unchanged.

The Lindemann–Weierstrass class support argument applies to algebraic unit-modulus multipliers, giving the same three-point homometry classification at every d divisible3. After normalizing by the zero fixed orbit's common scalar, its root multiplier at d is either a character \(\xi_d(X)\) or
\[
    r_d(X)=\xi_d(X)\,R(a_d(X),b_d(X)),\qquad
    R(a,b)=\frac{1+\bar a+\bar b}{1+a+b}.
\]
The denominator is nowhere zero as before. Here a_d,b_d are the exact two fixed difference twists of the complete length-three class, evaluated using the d-winding pairing. Assume the reflected form holds at some d divisible3. The genuine repeat law implies \(r_{2d}|_{G_d}=r_d^2\). The same complete class is available at 2d, and on \(G_d\) its two difference characters restrict to \(a_{2d}=a_d^2,\ b_{2d}=b_d^2\), by the winding factorization (valid for y fixed by \(L^d\), not necessarily by L: the sum \(I+L^d\) preserves its twist evaluations). Choose X∈G_d with \(a_d(X)=1,\ b_d(X)=z=\zeta_7\) by their independent order-seven duality. Put \(R(z)=(2+z^{-1})/(2+z)\). Since all finite-group character values are roots of unity, comparison with the translated or reflected alternatives at 2d forces respectively \(R(z)^2\) or \(R(z)^2/R(z^2)\) to be a root of unity.

The first is impossible because R(z) is not a root of unity by §2's elementary cyclotomic test (if its square were a root of unity, it itself would be). For the second, expand
\[
 \frac{R(z)^2}{R(z^2)}
  =\frac{(2+z^{-1})^2(2+z^2)}
          {(2+z)^2(2+z^{-2})}
  =\frac{A(z)}{B(z)}
\]
with ascending lists of seven integer coefficients
\[
 A=(9,4,4,0,0,2,8),\qquad B=(9,8,2,0,0,4,4).
\]
This lies in \(\mathbb Q(\zeta_7)\), whose only roots of unity are \(\pm z^k\). Equality to \(\varepsilon z^k\) would say all seven coefficients of \(A-\varepsilon\,\mathrm{shift}_k B\), modulo \(z^7-1\), are identical by divisibility by \(\Phi_7\). If \(\varepsilon=+1\), the coefficient sum is0, so those coefficients must all be zero. But A and B each have unique largest coefficient9 at exponent0, forcing k=0, while A≠B. If \(\varepsilon=-1\), the coefficient sum54 is not divisible by7, so identical integer coefficients are impossible. This excludes reflected return at every d divisible3, without any rationality assumption on the phase multipliers.

Now the translated alternative and orbit-wise L-invariance imply \(r_d(X)\in\mu_2\) at every 3-divisible d. Repeat at 3e gives every normalized primitive ratio \(r_\gamma\in\mu_6\), without prior rationality. The period-four rectangle proof, µ6∩µ8 argument, dyadic compatibility and converse give precisely the algebraic scalar version of (1). This is stronger than the stated rational version. The same proof would apply to arbitrary complex unit phases if the action-class support property were separately assumed or the auxiliary cap held for all real coupling parameters, but a single actual algebraic coupling uses Lindemann–Weierstrass and thus we claim only algebraic multipliers here.



# Auxiliary period-four action-class isolation used in the classification

# Complete K1 rational phase rigidity on the remaining clocks divisible by four

**Independently audited scoped theorem.** Use the audited literal K=1 algebraic action-class/Galois high-digit theorem, including the small ≤4-frequency lemma, rational 41-primary common-action rephasing, exact K=1 all-character cap (hence modulus one), physical pointwise protection of the fixed roots at N=41^n, and \(2e_d\le n\) conductor condition in its notation. Here a new *isolated length-four* scalar auxiliary action class has a nowhere-zero inverse Fourier vector for every \(4\mid d,\ 3\nmid d\). This is proved via a particularly small **144-denominator bound and complete exact integer enumeration**, not an assumed distinctness of action means. It forces all physical root multipliers to be 1 at every such clock, including arbitrary high 2-power valuations. Together with the audited all-odd and all-3-multiple result this covers density \(5/6\) of every macroscopic physical clock band, up to O(N^-1/2) relative high-conductor exceptions. Only the even clocks \(d\equiv2\bmod4,\ 3\nmid d\) remain. No stronger exact scalar-repeat closure hypothesis is needed; only the K=1 cap. This restricts comparisons, not the actual BGS sign.

## 1. A small denominator bound under the arithmetic clock condition

For \(3\nmid d\), the orders of the linear map L modulo the odd primes 5,7,11 are 6,3,12 respectively, all divisible by 3 and its eigenvalues are distinct with reciprocal same order. Here are immediate checks: modulo5 the characteristic polynomial is \(x^2-x+1\) with primitive sixth-root eigenvalues (3≠0); modulo7 it is \(x^2+x+1\) with primitive third roots; modulo11 the discriminant32 is nonzero and \(L^3\equiv\begin{pmatrix}0&3\\7&0\end{pmatrix}\), so \(L^6=-I\bmod11\) while \(L^4\ne I\bmod11\) (e.g. its first entry 577≡5). Thus eigenvalues have order12, not 4. Hence \(L^d-I\) is invertible mod each of 5,7,11 for \(3\nmid d\). Every periodic twist x∈G_d has exact rational denominator D dividing the group order \(|\det(L^d-I)|\), by the adjugate formula; in particular its primary primes other than 2 and3 are ≥13.

The period-four orbit of interest in physical twist coordinates is
\[
 (1/3,1/6)\to(1/3,5/6)\to(2/3,5/6)
                     \to(2/3,1/6)\to(1/3,1/6).                \tag{1}
\]
Check with \(L(q,p)=(3q-4p,-2q+3p)\) mod1. On these four points \(\cos14\pi q=-1/2\), \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)=3/4\); the sin2πq terms average to zero, and the momentum cos phase averages to \((-3/5)(1/2)=-3/10\) because sin terms cancel. Thus the exact mean of literal f is
\[
       a_*=-\tfrac12+\tfrac34(.1-.003)
                        =-1709/4000<-7/18.                    \tag{2}
\]
It is rational. Suppose any periodic twist of period dividing d with 3∤d has that exact mean f. Average its orbit over the Galois automorphisms of \(\mathbb Q(\zeta_{\mathrm{lcm}(D,4)})\) fixing \(\mathbb Q(i)\). They fix f's coefficients, as well as the rational target mean. The literal f≥c(q)=cos14πq at every actual real torus point, as in the preceding K1 denominator proof, so the averaged mean is at least the mean of the Galois-averaged c. Say a q-coordinate is good if its denominator divides 6. For a bad q we claim
\[
                   \overline{c(q)}_{\rm Gal}\ \ge -1/12.       \tag{3}
\]
If its denominator has a prime p≥13, the p-primary order in e(7q) is unchanged from e(q), because p≠7. The uniform unit average there is 0 if order≥p² and has magnitude 1/(p−1)≤1/12 at exact order p. CRT gives the same absolute bound after multiplying the other primary averages. If the denominator has no such prime, it is \(2^\alpha3^\beta\). Being bad means α≥2 or β≥2. If β≥2, the complete unit average of the nontrivial higher 3-primary exponential e(7q) is zero. If α≥3, averaging the higher 2-digits while fixing exponent 1 mod 4 gives zero by the finite geometric sum. In the remaining α=2 case the 2-primary factor of e(7q) is ±i fixed by the Galois action and the independently averaged odd-primary factors are real (Ramanujan sums), so the averaged cosine (real part) is zero. This proves (3). For good q only use the lower bound −1.

If no two good dates on the periodic orbit have a positive cyclic gap ≤2, the proportion of good dates is at most 1/3 (also if a single good date, its cyclic return gap is d). The averaged orbit mean of c is then at least
\[
        -(1/3)-(2/3)(1/12)=-7/18.
\]
This contradicts (2) and f≥c. Thus two q-coordinates are good at a cyclic gap r=1 or2 (a repeated date at the next full period is permitted). They are the first coordinates of x'=L^j x and \(L^r x'\). The off-diagonal entry \((L^r)_{12}\) is −4 for r=1 and −24 for r=2. Solving its first-row equation modulo1 shows \(6|(L^r)_{12}|\ p'\) is integral, while \(6q'\) is integral. Therefore both coordinates of x' have denominator dividing24 or144 respectively, and since \(L^{-j}\) is integral, the original twist denominator divides **144**. This sharp argument uses the restriction 3∤d and its exclusion of small odd primes, rather than a huge uniform generic conductor cutoff.

## 2. Complete exact cyclotomic check of the bounded class

On the denominator144 torus, \(L^{24}=I\bmod144\): modulo16, \(L\equiv I\bmod2\) implies order dividing8 by repeated squaring, and \(L^4=I\bmod3\) gives \(L^{12}=I\bmod9\) by binomial lifting, with lcm(8,12)=24. The primitive 144th root z has minimal polynomial \(z^{48}-z^{24}+1=\Phi_{18}(z^8)\), verified since z^8 is primitive18 and the degree is \(\phi(144)=48\). For q=a/144,p=b/144 use the same literal integer Fourier formula as the audited period-three isolation, now \(c_2=z^{7a}+z^{-7a}\), \(r_4=(2-c_2)(2+z^a+z^{-a})\), \(\sin_2=z^{a-36}-z^{-a-36}\), \(\mathrm{mix}_{10}=(-3-4z^{36})z^b+(-3+4z^{36})z^{-b}\). Then \(4000 f=2000 c_2+100r_4+5r_4\sin_2+r_4\mathrm{mix}_{10}\). For each orbit use common mean normalization \(4000\cdot24\); the target rational coefficient vector is \((-1709\cdot24,0,\ldots,0)\). The following exact integer Python enumerates all 20,736 points via complete cycles, no floating equality or assertions:

    D=144; Z=144; DEG=48; PERIOD=24
    def mul(A,B):
        C={}
        for i,x in A:
            for j,y in B:
                k=(i+j)%Z
                C[k]=C.get(k,0)+x*y
        return list(C.items())
    def fp(a,b):
        c2=[(7*a,1),(-7*a,1)]
        r4=mul([(0,2),(7*a,-1),(-7*a,-1)],
               [(0,2),(a,1),(-a,1)])
        sin2=[(a-36,1),(-a-36,-1)]
        mix10=[(b,-3),(-b,-3),(b+36,-4),(-b+36,4)]
        P=[0]*Z
        for i,x in ([(i,2000*x) for i,x in c2]
                    +[(i,100*x) for i,x in r4]
                    +[(i,5*x) for i,x in mul(r4,sin2)]
                    +mul(r4,mix10)):
            P[i%Z]+=x
        return P
    def red(P):
        P=P[:]
        for i in range(Z-1,DEG-1,-1):
            q=P[i]
            P[i]=0
            P[i-DEG]-=q
            P[i-DEG+24]+=q
        return tuple(P[:DEG])
    seen=set(); matches=[]; hist={}
    target=(-1709*PERIOD,)+(0,)*(DEG-1)
    for a in range(D):
        for b in range(D):
            if (a,b) in seen: continue
            orb=[]; x,y=a,b; P=[0]*Z
            while (x,y) not in seen:
                seen.add((x,y)); orb.append((x,y))
                P=[u+v for u,v in zip(P,fp(x,y))]
                x,y=(3*x-4*y)%D,(-2*x+3*y)%D
            h=len(orb)
            if (x,y)!=(a,b) or PERIOD%h: raise ValueError("orbit")
            hist[h]=hist.get(h,0)+1
            if h%3 and red([(PERIOD//h)*v for v in P])==target:
                matches.append(orb)
    expected={1:4,2:14,4:280,8:144,12:768,24:384}
    if len(seen)!=D*D or hist!=expected or matches!=[
          [(48,24),(48,120),(96,120),(96,24)]]:
        raise ValueError("exact mean-class certificate")
    print(len(seen),hist,matches)

Only orbit lengths not divisible by3 are tested as possible class members, precisely because 3∤d. The actual replay returned 20736 points with histogram {1:4,2:14,4:280,8:144,12:768,24:384} and the unique expected match. Together with the denominator proof this certifies the entire actual period-d action class \(C_*\) is exactly the four twists (1) for every 4|d,3∤d. There is no unproven assumption about high-denominator equal means.

## 3. Nowhere-zero inverse class support and complete physical rigidity

At each of these four twists the d-return bare scalar phase is the same: they are cyclic shifts of one length-four orbit, and their cyclic products of the one-step one-dimensional bare metaplectic scalars commute; the high return repeats that product d/4 times. Therefore \(u_*=\mathcal F^{-1}v_{C_*}\) is a common nonzero constant times the sum of their four unit characters. Differences of their twist coordinates have denominators dividing3, by (1). Hence pointwise on every G_d, the four character values are a common unit factor times four elements of \(\mu_3\). A sum of four third roots of unity cannot be zero: writing it as \(n_0+n_1\zeta_3+n_2\zeta_3^2\) with nonnegative integer multiplicities, vanishing implies \(n_0=n_1=n_2\), contradicting their total4. Thus \(\operatorname{supp}u_*=G_d\) for every such d.

Apply the independently audited Galois high-digit support proof (K1 theorem §6.1), valid at the physical dimension N when \(2e_d\le n\). The action class has s=4, so the small ≤4-frequency constant-modulus lemma makes the supports of the groups of physical phase values \(v=\eta_X^N\) disjoint on the four transformed rows. If at least b=2 different values occur, the Fourier uncertainty count (5) there gives
\[
          g=|\operatorname{supp}u_*|
                 \ge g\sum_v |S_v|^{-1}\ge g b^2/4.
\]
For b≥3 this contradicts full size g. For b=2 it only allows equality, necessarily \(|S_v|=2\) for both, each \(w_v\) support exactly g/2, saturating the Fourier uncertainty inequality. This equality case must also be ruled out (proved next), rather than claiming a strict contradiction from the count alone.

Each \(w_v=\eta_X u_*(X)\mathbf1_{\{\eta_X^N=v\}}\) with Fourier support two and spatial support g/2 saturates the elementary uncertainty proof. Equality in its Cauchy–Schwarz and ℓ∞ bound forces its nonzero absolute values to be constant on its spatial support: fix one nonzero Fourier entry at which the upper bound is attained (all nonzero transformed moduli are 1), and the triangle/Cauchy equality means all nonzero \(|w_v(X)|\) equal. Thus the full |u_*| would take at most two distinct positive magnitudes if b=2.

In fact it takes at least three. The four twists form a translated rectangle of the two independent order-three directions \((1/3,0),(0,2/3)\) in physical coordinates, as seen in (1). Their character sum is a common unit times \((1+\xi(X))(1+\psi(X))\), where \(\xi,\psi\) are independent order-three characters. Every joint pair in \(\mu_3^2\) is attained as X ranges over G_d: the corresponding two twists generate the full subgroup \((\frac13\mathbb Z/\mathbb Z)^2\) of the twist group, so the dual evaluation map onto its two independent characters is surjective by finite group duality. Therefore the magnitudes of the product are 4,2,1, all attained (when respectively two, one or zero of the factors' characters equal 1). These are three different positive values up to the common nonzero scalar \(|\rho|/g\). This contradicts b=2 as well. Hence only one physical phase value occurs on the whole group; protection at X=0 makes it 1.

As a result every rooted native geometric coefficient at physical clock d retains its phase at N, including all imprimitive roots directly. Combined with the audited all-odd and all-multiple-of-three rigidity, every odd clock or clock divisible by3 or4 is fixed, except the same O(N^-1/2) relative conductor condition (and eventual protected low root phases). The complementary class is \(d\equiv2\bmod4,\ 3\nmid d\) of density1/6, so coverage is exactly density5/6 in any fixed macroscopic positive physical band. No inference on the native trace energy or the full BGS limit is made.


**Primary external theorem.** For the algebraic coefficient separation, use the already admitted EXT-POPESCU-2023, Theorem 3.2 (arXiv:2306.14352v2): exponentials of distinct algebraic numbers are linearly independent over algebraic coefficients. The application uses exact nonzero algebraic literal coupling and does not supply a numerical stability estimate.
