# No internal native Weyl mark can be erased from the actual physical product at any clock

**Exact fixed-pin theorem.** Use the original zero-characteristic \(U_N(t)=e^{it A_N}M_N\), actual \(t=N10^{-80}\), and raw modular Weyls \(W_{a,b}=T_N(a,b)\) in shift, modulation order. For **every odd multiple of 41**, every clock \(m\ge1\) (no word length cutoff), and arbitrary two-coordinate labels \(b_j,\alpha,\beta\in(\mathbb Z/N)^2\), suppose
\[
   (W_{b_{m-1}}U_N(t))\cdots(W_{b_0}U_N(t))
                       =\xi W_\alpha U_N(t)^m W_\beta .               \tag{1}
\]
Then \(\beta=0,\ b_0=\cdots=b_{m-2}=0,\ b_{m-1}=\alpha\), and \(\xi=1\) in the indicated raw convention. These conditions are sufficient. In particular with closed endpoints every mark is zero. Even arbitrary path-dependent Weyl entrance and exit frames and projective phases cannot erase an interior mark from this *actual* passive power. This includes all nonlinear choices of the marks from physical or winding data and every \(N=41^n\). If (1) is only a same-spectrum or single scalar trace assertion, the hypothesis is not met.

Previous TRACE782 excludes a common Weyl *conjugating stabilizer* of an ordinary power; TRACE1967 identifies the zero gauge path and bounds probabilities of small *intermediate* gauge positions but does not assert that a product of large translated kicks cannot nevertheless return exactly to the unshifted product. Here cancellation of arbitrary vector marks at arbitrarily many internal positions is ruled out, exactly at the physical algebraic time. The proof also gives a quantitative first-variation signature; no transcendence-based lower bound on the literal nonzero norm is asserted.

## 1. Analytic continuation and end frames

Finite raw Weyls have algebraic entries and determinant a root of unity. Both sides of (1) have the same number of \(U_N(t)\) determinants; hence \(\xi^N\) and \(\xi\) are algebraic. The entries of \(A_N,M_N\) are algebraic in the fixed metaplectic convention (a common scalar on \(M_N\) cancels in (1)). The spectral projections for the distinct real algebraic eigenvalues of \(A_N\) are algebraic polynomials in \(A_N\), by interpolation even with multiplicities. Replacing \(t\) by a complex variable \(z\), each entry of the difference in (1) is a finite sum \(\sum_s u_s e^{izs}\) with algebraic frequencies \(s\) and coefficients \(u_s\). Group equal frequencies. Since \(t\ne0\) is algebraic, linear independence over algebraic numbers of the exponentials of distinct algebraic numbers implies that every \(u_s=0\). This is the classical Lindemann--Weierstrass input used in TRACE782 §1 and FM010 (e.g. the [primary formal proof in the Archive of Formal Proofs](https://isa-afp.org/entries/Hermite_Lindemann.html)). Thus the *same* identity with *the same* scalar holds for every complex \(z\). It is valid separately for each finite \(m,N\); no uniform lower bound on a nonzero exponential polynomial is used.

The exact raw covariance is \(M_N W_v M_N^*=W_{Cv}\) with \(C=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) in (shift,modulation) order. For example comparing \(M W_{a,b}\) to \(W_{A,B}M\) with the actual quadratic kernel gives \(A/4=b+3a/4\) and \(B-3A/4=-a/4\), hence the displayed \(C\); the raw midpoint phases agree. Set \(a_0=-\beta,\ a_{j+1}=C a_j+b_j\). At \(z=0\), multiply (1) on the right by \(W_{a_0}\). The left side is a scalar times \(W_{a_m}M_N^m\) by the exact Weyl product law, the right side a scalar times \(W_\alpha M_N^m\). Distinct raw Weyls are projectively distinct (orthonormal in normalized HS), so \(a_m=\alpha\).

Now telescope the genuine \(W_{a_{j+1}}^*(W_{b_j}U_N(z))W_{a_j}\). The individual step equals a scalar, independent of \(z\), times \((W_{-Ca_j}e^{iz A_N}W_{Ca_j})M_N\), by covariance and the exact recurrence. Hence (1) becomes an identity between a product of \(m\) translated kicks followed at each date by the same \(M_N\), and the native unshifted product \(U_N(z)^m\), up to a constant scalar. At \(z=0\) both translated/unshifted sides equal \(M_N^m\), so this scalar is one.

## 2. Two disjoint exposed Weyl-label orbits on the actual 41 family

Expand \(A_N=\sum_u c_u W_u\) in the *raw* basis. The defining polynomial of FM001 gives support with \(u=(a,b)\), \(a=0,\ |b|\le9\), or \(a=\pm1,\ b\in\{0,\pm1,\pm6,\pm7,\pm8\}\). Any zero coefficients only shrink this bound. There are no aliases between these small labels modulo \(N\ge41\). The coefficients at \(e_1=(1,0)\), \(e_2=(0,1)\) have moduli \(1/200\) and \(|1/20-i/200|\) respectively, in particular both at least \(1/200\).

Let \(O_i=\{C^k e_i:k\in\mathbb Z\}\) modulo \(N\). Each \(O_i\) contains exactly **one** label of the support of \(A_N\), namely \(e_i\). It is enough to check exclusion modulo 41. The integer invariant \(Q(a,b)=a^2-2b^2\) is fixed by \(C\). Among the listed support modulo 41, the only labels with \(Q=1\) are \(\pm e_1\) and the only ones with \(Q=-2\) are \(\pm e_2\). Explicitly the other momentum-row values for \(|b|=1,6,7,8\) are \(40,11,26,37\), and for \(a=0,\ |b|=0,1,\ldots,9\) the possible values are \(0,39,33,23,9,32,10,25,36,2\). The two axis orbits are disjoint. Since \(C^5=I\bmod41\) (eigenvalues \(10,37\), both fifth roots), no power sends a nonzero vector to its **negative** in the field of odd characteristic: its fifth power would still send the vector to its negative, yet \(C^{5k}=I\). This proves the claimed isolation even when \(N\) has other prime factors. Isolating one label, not a whole signed real pair of coefficients, is important for the argument below.

## 3. First variation and sharp distinction between dummy and genuine marks

Differentiate the exposed translated-product identity at \(z=0\), right-multiply by \(M_N^{-m}\), and divide by \(i\). The resulting matrix is
\[
 D_a=\sum_{j=0}^{m-1}\operatorname{Ad}_{M_N^{m-1-j}}
                 (W_{-Ca_j}A_N W_{Ca_j}-A_N)=0.                    \tag{2}
\]
For \(i=1,2\) sum its raw Weyl coefficients over \(O_i\). Conjugation by each bare \(M_N^k\) just permutes the same orbit with **no** raw phase. The preceding isolation leaves exactly
\[
       c_{e_i}\sum_{j=0}^{m-1}\big(e_N(\pm\omega(Ca_j,e_i))-1\big)=0 ,
\]
where the displayed harmless common sign is fixed by the convention and \(e_N(s)=e^{2\pi i s/N}\). As the nonzero \(c_{e_i}\) divides out, the sum of \(m\) unit complex numbers equals the extremal real number \(m\). Each individual one therefore equals one. Orthogonality to both coordinate axes for the unimodular symplectic pairing gives \(Ca_j=0\bmod N\) for each \(j<m\). Hence \(a_0=\cdots=a_{m-1}=0,\ \beta=0,\ b_j=0\) for \(j<m-1\); the remaining recurrence gives \(b_{m-1}=a_m=\alpha\). Substitution into (1) finishes the scalar conclusion.

**First-jet quantitative version.** Formula (2), now viewed as the first-variation *difference* for any translated path regardless of endpoint equality, also satisfies
\[
 \|D_a\|_{\rm HS}/\sqrt N\ \ge\
 \max_{i=1,2}\frac{8|c_{e_i}|}{\sqrt{|O_i|}}
       \sum_{j=0}^{m-1}\big\|\omega(Ca_j,e_i)/N\big\|_{\mathbb R/\mathbb Z}^2 .
\]
Use Cauchy on the orbit coefficient functional in the normalized orthonormal Weyl basis, real parts of the sum after division by \(c_{e_i}\), and \(1-\cos(2\pi x)\ge8\|x\|^2\). On \(N=41^n\), \(|O_i|\le5\cdot41^{n-1}\) follows by raising \(C^5=I+41B\) successively to the 41st power using the binomial theorem. This is a true quantitative signature at zero coupling of any pattern of translated literal generators; it is **not** a quantitative lower bound on the difference at the singled-out nonzero \(t=N10^{-80}\).

Finally, if a positive probability distribution on gauge-adjusted marked words has its complete average unitary conjugation channel equal to \(\operatorname{Ad}_{U_N(t)^m}\), then almost every adjusted word equals that unitary projectively. Indeed the normalized Choi matrix of the target is pure, and a positive mixture of unit-trace positive matrices can equal a pure state only when each component is that state almost surely (test the complement of the rank-one range). The mark-deletion theorem applies even with data-dependent endpoint Weyls. In contrast, inserting arbitrary *two-sided* dummy factors \(B_{j+1}^{-1}U_N B_j\) always telescopes but changes each step; it cannot be identified, modulo endpoint Weyls, with the physical one-sided \(W_{b_j}U_N\) steps carrying an interior nonzero label. A positive distribution preserving only one scalar signed W6 sum need not preserve this channel. No assertion here excludes a new scalar phase-sensitive cancellation.

**Sources and scope.** Fixed model FM001; raw gauge identity TRACE1967 §§1–3; algebraic continuation input and axis checks TRACE782 §§1,4. The new steps are the two exposed raw signature orbits modulo 41, the summed first derivative of arbitrary chronological translated kicks, and the resulting exact rigidity allowing every clock and both free boundary Weyls. Finite tests verify the modular orbit separation, first-jet formula, proper repeats, and scalar convex extremality; the transcendence input is external, not machine-verified here.
