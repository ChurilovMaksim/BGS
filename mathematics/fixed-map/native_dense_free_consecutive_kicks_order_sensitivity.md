# Exact dense free consecutive native kicks and order-sensitive spectral statistics

**Stable claim:** BGS-TRACE-1162.

**Scope.** The unchanged physical generator \(A_N\), raw zero-character metaplectic \(M_N\), \(N=41^n,\ n\ge2\), and fixed literal real parameter \(t_N=N10^{-80}\). In fact the topological group conclusion holds for every nonzero real algebraic \(t\) at each such fixed N. The two kicks are \(K_0(t)=e^{itA_N}\) and \(K_j(t)=M_N^j e^{itA_N}M_N^{-j}\), at the specific lower-rung Pell shift \(j=T/41=5\cdot41^{n-2}\) with \(T=5N/41\). This is an exact Lie and topological closure theorem for two *literal* factors, not varied-control genericity, no quantitative synthesis or mixing bound, and no spectral law for their one prescribed product. The earlier half-root free-subgroup result concerns a different pair; no density claim for that particular half-root pair is needed.

## A1. Arithmetic shift produces a unique corner for the literal Hamiltonian

Use raw modular labels \((q,p)\), \(D_{q,p}f(x)=e_N(q(x+p/2))f(x+p)\), and exact label covariance
\[
 M_N D_v M_N^{-1}=D_{Cv},\qquad C=\begin{pmatrix}3&2\\4&3\end{pmatrix}.
\]
Any harmless fixed Weyl/metaplectic phase is a unit and does not affect the valuation argument. Compute
\[
 C^5-I=41\begin{pmatrix}82&58\\116&82\end{pmatrix}.
\]
The matrix quotient modulo 41 has nonzero offdiagonals; its diagonal is zero. The elementary odd-prime binomial lift \((I+41^rB)^{41}=I+41^{r+1}B'\) with \(B'\equiv B\bmod41\), \(r\ge1\), follows by the binomial expansion (all other terms are divisible by \(41^{r+2}\)). Inductively for \(j=5\cdot41^{n-2}\),
\[
 C^j=\begin{pmatrix}a&b\\c&a\end{pmatrix},\quad c=2b,\quad v_{41}(b)=v_{41}(c)=n-1.
\]
Here equality of diagonals and \(c=2b\) follow from the same form of C and closure under multiplication. Also \(a\equiv1\bmod41\) and \(a^2-2b^2=1\); hence \(v_{41}(a-1)=2(n-1)\), since \(a+1\) and 2 are units. For \(n\ge2\),
\[
                 C^j\equiv\begin{pmatrix}1&b\\c&1\end{pmatrix}\pmod N,\qquad
                 v_{41}(c)=n-1.                                \tag{1}
\]
No solution outside the physical model or varying coupling is used.

Set \(A_j=M_N^j A_N M_N^{-j}\). The actual raw generator support is \(|q|\le9,\ |p|\le1\) with fixed coefficients and no aliases for \(N\ge41\). In particular the actual coefficient at \((q,p)=(0,1)\), multiplied by 1000, equals \(-3-4i\) (TRACE-782 coefficient table scaled there by 4000 gives \(-12-16i\)). Under (1) a label has new shift \(p'=c q+p\pmod N\). To have shift \(p'=1\), reduction modulo 41 first forces \(p=1\); then \(c q\equiv0\bmod41^n\) forces \(41\mid q\), so \(q=0\) by the fixed support bound. Thus **exactly one** raw label contributes to the shift-one part of \(A_j\), with coefficient a unit at the 5-adic valuation described below.

Work in a finite algebraic number field (enlarged as needed for scaling) containing the actual entries and choose the valuation above \(\varpi=1+2i\) normalized by \(v_5(5)=1\), as in FM-008. In this field \(-3-4i\) is a unit while \(-3+4i=(1+2i)^2\) has valuation 2. Every coefficient of \(1000 A_N\) in the fixed Weyl Laurent support has valuation \(\ge0\), because the explicit integer-scaled coefficients by 4000 have Gaussian integer numerators and \(1000/4000=1/4\) is a valuation unit. Roots of unity (including the raw Weyl phases) are valuation units. Hence every entry of \(1000 A_j\), a sum of these transformed Weyl entries, also has valuation \(\ge0\). The shift-one entries just identified have valuation exactly zero, since a single nonzero coefficient times one unit supplies each.

Now take the ordered Jacobi path basis of FM-008, ordered by increasing cyclic position \(x_{r+1}=x_r+1\bmod N\), with its unique missing link between last and first. This is the same path in which the upper off-diagonal coefficient of \(1000 A_N\) is \((-3-4i)r_r\), the lower \((-3+4i)r_r\). For \(N=41^n\), \(r_r\) is a valuation unit for every nonzero path link: its expression \(-(z^7-1)^2(z+1)^2/(4z^8)\) for a nontrivial root of unity of order dividing \(41^n\) has both factors units at 5 (the order is prime to 5, 7 does not divide it, and it is odd). FM-008 works even when some such valuations are positive; here all are zero. Its diagonal scaling construction chooses \(D=\operatorname{diag}(D_0,\ldots,D_{N-1})\) with \(v_5(D_0)=0\), strictly increasing valuations \(v_5(D_{r+1})-v_5(D_r)=3/4\) and scalar \(\sigma\) of valuation \(-3/4\), so that
\[
 X=\sigma D^{-1}(1000A_N)D
\]
is integral and has reduction \(J_0=\sum_{r=0}^{N-2}E_{r,r+1}\), the upper nilpotent Jordan shift with ones on its first superdiagonal. This is exactly the scaled Jacobi calculation in FM-008 §1: upper entries rescale to one, diagonal/lower entries have strictly positive valuation, and the missing link is not introduced.

For the conjugate matrix \(D^{-1}(1000A_j)D\), every entry has valuation at least \(v_5(D_k)-v_5(D_r)\) in row r, column k. The unique minimum among these lower bounds is row \(N-1\), column 0 by strict monotonicity. In the ordered Jacobi basis this is precisely a shift-one entry of \(A_j\), because \(x_0-x_{N-1}\equiv1\bmod N\), and the single-label calculation above proves that its valuation attains the lower bound. Thus this corner is the **unique least-valuation entry** of that transformed matrix. Divide by its actual nonzero complex algebraic corner entry and denote the resulting matrix by Y. It is integral, and the reduction is exactly
\[
                             \overline Y=E_{N-1,0}=:F_0.       \tag{2}
\]
All scalings are by nonzero algebraic numbers and the same change of basis D. In particular they do not alter the dimension of the complex Lie algebra generated by the two original Hamiltonians. This is a corner reduction of \(A_j\) itself from its raw label support, not an invalid product of leading reductions of conjugating metaplectic matrices.

## A2. Exact sparse-root Vandermonde mechanism in characteristic five

Let \(\zeta\) be a primitive \(N\)-th root in an algebraic closure of \(\mathbb F_5\), which exists since \(5\nmid N\). The ordered nonzero differences
\[
                           \zeta^u-\zeta^v,\quad u\ne v\bmod N
                                                                    \tag{3}
\]
are all distinct. Here is a direct all-tower arithmetic proof, not an extrapolation of a finite replay.

Exact modular powers give \(5^4\equiv10,\ 5^{10}\equiv-1,\ 5^{20}\equiv1\bmod41\), so the order modulo 41 is 20 (these eliminate all proper divisors of 20). Also \(5^{20}\equiv288=1+7\cdot41\bmod41^2\), by modular binary powering. The same odd-prime binomial lifting used above for scalars gives order \(20\cdot41^{n-1}\) modulo \(41^n\). Indeed the valuation of \(5^{20\cdot41^r}-1\) is \(r+1\) by that lifting; multiplying the exponent by an integer prime to 41 preserves the valuation. Therefore the subgroup generated by 5 in \((\mathbb Z/41^n)^\times\) equals the entire inverse image of its order-20 subgroup modulo 41, since the two have the same finite size.

The four integers \(r_i=1+15i\), \(0\le i\le3\), are \(1,16,31,46\). Their residues modulo 41 are \(1,16,31,5\), respectively \(5^0,5^{12},5^{14},5^1\) modulo 41. Thus all four \(r_i\) lie in the subgroup generated by 5 modulo \(N\), for every n. If
\[
 P(\zeta)=\sum_{k=1}^s c_k\zeta^{a_k}=0,\quad
 c_k\in\mathbb F_5\setminus\{0\},\quad s\le4,\quad
 a_k\ \text{distinct modulo }N,
\]
the Frobenius automorphisms give \(P(\zeta^{r_i})=0\) for \(i=0,1,2,3\). The first s equations form a Vandermonde matrix in the s distinct numbers \(\zeta^{15a_k}\) (since \(15\) is a unit modulo \(N\)), times the invertible diagonal with entries \(\zeta^{a_k}\). Its determinant is nonzero, forcing each \(c_k=0\), a contradiction. Thus there is **no nonzero sparse relation with at most four distinct terms over \(\mathbb F_5\)**. If two ordered nonzero differences in (3) agreed, collecting any coincident exponents in their four terms would give such a relation unless all coefficients cancel formally. Because \(u\ne v,\ u'\ne v'\) and characteristic is 5 (so 1,2 are nonzero), formal cancellation of \(\zeta^u-\zeta^v-\zeta^{u'}+\zeta^{v'}\) is possible only for \(u=u', v=v'\). This proves (3).

As an independent base arithmetic check, a local exact computation of the two degree-20 irreducible factors of \(\Phi_{41}\bmod5\) found all 1640 ordered nonzero differences distinct in both factors. It was superseded as a proof by the four-row Vandermonde argument, which works directly for all n. The exact modular constants used above were also checked by integer modular powering: \(5^{10}\equiv40\bmod41\), \(5^{20}\equiv288\bmod1681\), \(5^{12}\equiv16,\ 5^{14}\equiv31\bmod41\).

## A3. Full residue Lie algebra and lifting to the actual compact real algebra

Over an algebraic closure of the 5-adic residue field, the two reduced matrices \(J_0,F_0\) from (2) have generated Lie algebra equal to \(\mathfrak{sl}_N\). To see this, their sum \(C_0=J_0+F_0\) is the cyclic shift with eigenvalues \(\zeta^u,\ 0\le u<N\), distinct since \(5\nmid N\). Its Fourier eigenvectors can be taken \(v_u=(1,\zeta^u,\ldots,\zeta^{(N-1)u})^{\mathsf T}\), because \(C_0v_u=\zeta^u v_u\). The Fourier matrix is invertible (Vandermonde). In this basis \(F_0\) has every matrix entry nonzero: \(F_0 v_v=e_{N-1}\), whose coefficient on \(v_u\) is \(N^{-1}\zeta^{-u(N-1)}\), nonzero. The normalized inverse factor \(N^{-1}\) exists in characteristic five. Thus both the diagonal generator \(C_0\) with entries \(\zeta^u\) and a matrix whose every off-diagonal entry is nonzero lie in the generated Lie algebra.

The adjoint operator \(\operatorname{ad}(C_0)\) has one-dimensional off-diagonal eigenspaces spanned by \(E_{uv}\), eigenvalues \(\zeta^u-\zeta^v\), which by (3) are distinct and nonzero. The diagonal has eigenvalue zero. Polynomial interpolation over the algebraically closed residue field, applied to \(F_0\) by repeated Lie brackets with \(C_0\), isolates each nonzero off-diagonal matrix unit. All diagonal differences \([E_{uv},E_{vu}]=E_{uu}-E_{vv}\) also lie in the algebra. Together they linearly span the trace-zero algebra \(\mathfrak{sl}_N\). Both initial reductions are traceless, so no larger algebra is generated.

The integral matrices \(X,Y\) constructed above therefore have reductions whose Lie words span an \(N^2-1\)-dimensional space over the algebraic closure of the residue field. There are \(N^2-1\) particular Lie words in the two matrices with independent reductions: the span is finite dimensional, and one selects a basis from the generating words. Independence means some \((N^2-1)\)-row minor of their vectorized coordinate matrix is nonzero over the residue field (or equivalently its algebraic closure). The same minor of the integral lifted Lie words has nonzero reduction, hence is nonzero in the algebraic number field and in its complex embedding. Thus the complex Lie algebra of \(X,Y\), and equivalently of the actual \(A_N,A_j\) under undoing the invertible common D conjugation and two nonzero scalar scalings, has dimension at least \(N^2-1\). All these original matrices are traceless; the raw constant coefficient vanishes by the actual defining symbol and absence of aliases. Their complex Lie algebra is exactly \(\mathfrak{sl}_N(\mathbb C)\).

Finally the real Lie algebra of \(iA_N,iA_j\) is contained in \(\mathfrak{su}(N)\), because the Hamiltonians are Hermitian and traceless. Its complexification contains both \(A_N,A_j\) after multiplication by i, so is all \(\mathfrak{sl}_N(\mathbb C)\); its real dimension is therefore \(N^2-1\). We have proved the strong literal controllability algebra statement
\[
                  \boxed{\operatorname{Lie}_{\mathbb R}(iA_N,iA_j)=
                                           \mathfrak{su}(N).}          \tag{4}
\]
This is an exact result at the unaltered mixed generator; it is not the generic perturbed-polarization Lie determinant of RES-017.

## A4. The closure of powers of the *fixed literal* kicks includes the full flows

Let \(B\) be either of the two actual Hermitian traceless matrices \(A_N,A_j\), with real eigenvalues \(b_1,\ldots,b_N\), each algebraic. Fix any nonzero real algebraic \(t\) (in particular \(t=N10^{-80}\)). Diagonalize B unitarily and view both the discrete cyclic powers and the real one-parameter flow in the same standard diagonal torus. A character of this torus is indexed by an integer vector \(\mathbf m\). It annihilates the closure of \(\{e^{iktB}:k\in\mathbb Z\}\) exactly if
\[
                         t\sum_i m_i b_i\in2\pi\mathbb Z.
\]
The left side is algebraic, while any nonzero integer multiple of \(2\pi\) is transcendental. Since t is nonzero, this is equivalent to \(\sum_i m_i b_i=0\). But those are exactly the characters annihilating the closure of the full real flow \(\{e^{isB}:s\in\mathbb R\}\). Two closed subgroups of a finite torus with identical annihilators are equal: their normalized Haar probabilities have the same Fourier coefficients (one for an annihilating character, zero otherwise by translation invariance); density of trigonometric polynomials yields equality of the Haar probabilities and hence of their supports. Consequently
\[
 \overline{\{e^{iktB}:k\in\mathbb Z\}}
 =\overline{\{e^{isB}:s\in\mathbb R\}}.                       \tag{5}
\]
In particular the closure of the cyclic powers of the single fixed kick contains its entire real one-parameter flow. No quantitative recurrence or approximation time is asserted.

The closure \(G_N\) of the subgroup generated by \(e^{itA_N}\) and \(e^{itA_j}\) in \(SU(N)\) is a closed Lie subgroup. By (5) it contains both full real flows, so its Lie algebra contains \(iA_N,iA_j\) and, by (4), all \(\mathfrak{su}(N)\). Its identity component has full dimension and is an open subgroup of connected \(SU(N)\); therefore
\[
                \boxed{\overline{\langle K_0(t),K_{T/41}(t)\rangle}
                                 =SU(41^n)\quad(n\ge2).}          \tag{6}
\]
This is genuine topological density of two fixed literal kicks (the parameter is not varied in the generators), as requested. The group is the closure of arbitrary words in the two specified factors, not a spectral distribution statement for a sequence of prescribed words.

**Boundary.** The near-identity modular lower-rung shift \(j=T/41\) used for density is not the half-Pell shift \(J=(T+1)/2\) used in the separate exact free-subgroup theorem; no density of that particular free pair, and no exact freeness of the dense pair, is inferred merely from (6). The theorem supplies no rate of approximation, random-walk mixing law, synthesis time, upper bound on short actual traces, critical gap mass, canonical form-factor bound, or proof of \(V_N\to8/3\).

## B. Two consecutive literal kicks: a dense free pair

**Scope.** Unchanged \(N=41^n,\ n\ge1\), \(K_0(t)=e^{itA_N}\), \(K_1(t)=M_N e^{itA_N}M_N^{-1}=e^{itA_1}\), any nonzero real algebraic t, in particular \(t=N10^{-80}\). This strengthens the separate direct two-kick density theorem for \(j=T/41\): here the two indices 0,1 are distinct modulo five, so the already proved exact free-word theorem applies to the **same** dense pair. We use the already frozen complete density theorem's sparse-root Vandermonde Lie mechanism and fixed algebraic-time torus closure. The genuinely additional input is the consecutive-step 5-adic corner production below. No mixing rate, synthesis claim, eigenphase statistic, or prescribed-product convergence.

### B1. The exact consecutive-step reduction

Use raw labels \(D_{q,p}f(x)=e_N(q(x+p/2))f(x+p)\), \(C=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\) under the exact zero-character \(M_N\) covariance. The literal raw Fourier support of \(A_N\) has \(|q|\le9,\ p=0,\pm1\). After multiplying \(A_N\) by 1000 all coefficients have nonnegative valuation at \(\varpi=1+2i\) over 5. For labels \(p=1\) the coefficients are \((-3-4i)\) times the rational Fourier coefficients of r (possibly the harmless raw convention signs), so every nonzero such coefficient has valuation 0; those at \(p=-1\) have valuation 2 via \(-3+4i=(1+2i)^2\). All these rational coefficients are 5-adic units when nonzero, because the nonzero coefficients of \(4r\) are \(4,2,-2,-1\) at the respective known frequencies. The two-axis value at \((0,1)\) in particular has valuation 0 after multiplication by 1000. These facts follow directly from the actual Jacobi expression in FM-005 and the coefficient table in TRACE-782.

In \(1000A_1=1000 M_N A_N M_N^{-1}\) the new shift of a raw label is \(p'=4q+3p\bmod N\). All integer shifts before modular reduction have magnitude at most 39; for \(n\ge2\) their small representatives do not approach a full turn. The first level \(N=41\) is treated explicitly below. In the actual increasing ordered Jacobi path \(x_r=x_0+r\bmod N\), \(0\le r<N\), apply the FM-008 diagonal \(D\) with valuation increments \(3/4\); for the residue Lie argument the corresponding \(X\) scaled from \(A_N\) reduces to \(J_0=\sum_{r=0}^{N-2}E_{r,r+1}\), as in the direct density theorem.

An integer positive shift \(p'>0\) can give its least row/column valuation at the wrap entries \((N-p'+r,r)\), \(0\le r<p'\), where the valuation shift is \(-(3/4)(N-p')\). On such entries the minimum possible valuation is \(-3N/4+3p'/4+v_5(\text{coefficient})\). Compare:
- For input \(p=1\) with coefficient valuation 0, the smallest positive shift \(4q+3\) is 3, at \(q=0\); its cost excluding the common \(-3N/4\) is \(9/4\).
- For input \(p=-1\) with valuation 2, the smallest positive shift \(4q-3\) is 1, at \(q=1\); its cost is \(3/4+2=11/4\).
- For input \(p=0\) every coefficient has nonnegative valuation and the minimum possible positive shift is 4, with cost at least 3.
For \(N\ge1681\), negative shifts modulo N can only reach a small positive row-minus-column gap of size at most 39 rather than \(N-3\), so with nonnegative coefficient valuations they cannot attain the minimum. At \(N=41\) the modular positive residue 1 cannot come from −40, residue 2 can only come from −39 via input \((q,p)=(-9,-1)\) of valuation at least 2, and residue 3 cannot come from −38 for \(p=0,\pm1\); hence the only minimal residue 3 remains \((0,1)\), with cost 9/4. All residues at least 4 cost at least 3. Nonwrapped positive-shift entries and diagonal entries likewise cannot attain the minimum. Hence the unique label producing the least valuation is the original \((0,1)\) sent by C to \((2,3)\), and all three of its wrap entries attain this minimum (their single Weyl coefficient and phase are units). No other label has the same transformed shift 3, since among \(q,p\) in the support equation \(4q+3p=3\) forces \((q,p)=(0,1)\). Thus there is no phase cancellation at these entries.

Rescaling \(D^{-1}(1000A_1)D\) by any one of those nonzero entries gives an integral matrix with reduction
\[
 F=\sum_{r=0}^2 f_r E_{N-3+r,r},\qquad f_0,f_1,f_2\ne0.        \tag{1}
\]

We next compute its coefficient ratios **exactly in the residue field**, not just their valuations. The cut of the actual Jacobi cycle is at \(x+h=0\bmod N\), \(h=2^{-1}\bmod N=(N+1)/2\), so the ordered path starts at \(x_0=h\). Thus its upper bond \(b_r=(-3-4i)r((r+1)/N)\), \(0\le r\le N-2\), has exact mirror symmetry
\[
                             b_{N-2-r}=b_r .
\]
This follows from evenness and periodicity of r, since \(2h=1\bmod N\). The FM-008 scaling recursion is \(D_{r+1}=D_r/(\sigma b_r)\) for its scalar \(\sigma\). For the unique transformed label \((2,3)\), the matrix entry at \((N-3+r,r)\) is a common nonzero original Weyl coefficient times \(e_N(2(x_{N-3+r}+3/2))\), multiplied after scaling by \(D_r/D_{N-3+r}\). Taking ratios with \(r=0\) cancels all common factors including the normalization in (1). For r=2, the ratio of D factors is
\[
 \frac{D_2D_{N-3}}{D_0D_{N-1}}
 =\frac{b_{N-3}b_{N-2}}{b_0b_1}=1.
\]
For r=1, the D factor ratio is \(D_1D_{N-3}/(D_0D_{N-2})=b_{N-3}/b_0=b_1/b_0\). The row physical residues move by r, so the exact phase ratio is \(e_N(2r)\). Let \(z\) denote the residue of \(e_N(1)\), a primitive 41-primary root of order N in characteristic five, and use r as the previously defined trigonometric function only inside the following ratio. We obtain
\[
 \boxed{\frac{f_2}{f_0}=z^4,\qquad
        \frac{f_1}{f_0}=z^2 R,\qquad
 R=\frac{\overline{r(2/N)}}{\overline{r(1/N)}}
      =z^{-8}\frac{(z^7+1)^2(z^2+1)^2}{(z+1)^2}.}            \tag{2}
\]
The final identity follows by substituting \(z\) and \(z^2\) in \(r=-(z^7-1)^2(z+1)^2/(4z^8)\) and canceling \(z^{14}-1=(z^7-1)(z^7+1)\). Denominators are units because z has odd order prime to 5 and 7, and \(z\ne1\). The physical raw midpoint sign has already been accounted for in the actual bond formula; no ordinary half phase is inserted into this ratio.

### B2. Two explicit Lie brackets make the missing bottom-left matrix unit

All computations in this paragraph are exact over the algebraic closure of the characteristic-five residue field. Write \(J=J_0\), \(F\) as in (1), and \(k=N-4\). Then \(k\) is odd and \(k\equiv2\bmod5\), since \(N=41^n\equiv1\bmod5\). The elementary repeated bracket identity for zero-based indices is
\[
 (\operatorname{ad}J)^k E_{u,v}
 =\sum_{a=0}^k(-1)^a\binom{k}{a}E_{u-k+a,v+a},
\]
where out-of-range matrix units are zero. This follows from \((\operatorname{ad}J)^k=\sum_a(-1)^a\binom ka L_J^{k-a}R_J^a\) (left and right multiplications commute). In particular \(\operatorname{ad}J\) reduces the row-minus-column diagonal grade by one. The matrix \(H=(\operatorname{ad}J)^k F\) has grade 1. Its only entries needed for the following product, obtained from the displayed identity, are
\[
 H_{1,0}=f_0,\quad H_{2,1}=f_1-kf_0,\quad
 H_{N-2,N-3}=-f_1+kf_2,\quad H_{N-1,N-2}=-f_2 .
\]
These follow by the endpoint terms \(a=0,1,k-1,k\) and the oddness of k; all other terms have wrong index or are out of range.

The matrix \(G=[F,H]\) has grade \(N-2\), hence only two possible entries:
\[
 G=u E_{N-2,0}+v E_{N-1,1},\qquad
 u=2f_0f_1-kf_0f_2,\qquad v=2f_1f_2-kf_0f_2 .
\]
Indeed \((FH)_{N-2,0}=f_1 f_0\), \((HF)_{N-2,0}=(-f_1+kf_2)f_0\); the second entry similarly is \(f_2(f_1-kf_0)-(-f_2)f_1\). Now \(H'=(\operatorname{ad}J)^k G\) has grade \(2\). The bracket \([F,H']\) has grade \(N-1\) and therefore is a single matrix unit. Its coefficient is
\[
 [F,H']=(f_2u+f_0v)E_{N-1,0}
       =f_0f_2\,[4f_1-k(f_0+f_2)] E_{N-1,0}.                 \tag{3}
\]
For the first product the needed entry is \(H'_{2,0}=u\); for the second it is \(H'_{N-1,N-3}=-v\), again by k odd and the endpoint terms.

Because \(f_0,f_2\ne0\) and \(k\equiv2\bmod5\), the coefficient in (3) could vanish only if \(2f_1=f_0+f_2\). Substituting (2), this is \(2z^2 R=1+z^4\). After multiplication by \(z^6(z+1)^2\) it implies
\[
       2(z^7+1)^2(z^2+1)^2-z^6(1+z^4)(z+1)^2=0.
\]
The indicated polynomial over \(\mathbb F_5\) has degree exactly 18 and nonzero leading coefficient 2 (second term has degree only 12). But the minimal polynomial degree of the primitive \(z\) over \(\mathbb F_5\) is \(\operatorname{ord}_{41^n}(5)=20\cdot41^{n-1}\ge20\), proved in the direct two-kick density note. Contradiction. Thus the coefficient in (3) is nonzero and
\[
                   E_{N-1,0}\in\operatorname{Lie}(J,F) .
\]
No high-degree binomial coefficient is divided by; k in the displayed formulas is simply its reduction modulo 5, and the endpoint binomial coefficients are always 1. The conclusion holds on the entire \(n\ge1\) tower.

### B3. Consecutive literal pair is both exactly free and topologically dense

By the same sparse-root Vandermonde proof in the frozen direct density theorem, \(J\) together with \(E_{N-1,0}\) generates all \(\mathfrak{sl}_N\) over the characteristic-five algebraic closure: the sum is the cyclic shift, its nonzero root differences are distinct, and the bottom-left unit has all nonzero entries in its Fourier eigenbasis. Since the reductions of the two algebraic scaled actual generators \(A_N,A_1\) are precisely \(J,F\), lifting independent Lie-word minors as already proved gives
\[
                 \operatorname{Lie}_{\mathbb R}(iA_N,iA_1)=\mathfrak{su}(N).
\]
For a fixed nonzero real algebraic t, the torus-character argument in that same theorem shows the closure of the cyclic powers of \(e^{itA_N}\), and separately \(e^{itA_1}\), contains its full real flow. The closed subgroup generated by these two fixed kicks therefore has full connected Lie algebra and equals \(SU(N)\).

By the independent exact-free-word theorem for native conjugated kicks with pairwise distinct indices modulo five, the same pair \(K_0(t),K_1(t)\) is projectively free: every nontrivial reduced group word fails even to be scalar at the literal algebraic t. In particular the abstract subgroup generated by them is isomorphic to the rank-two free group, and no nontrivial word lies in the center. Combining the two exact results,
\[
 \boxed{\ \langle e^{itA_N},\,M_Ne^{itA_N}M_N^{-1}\rangle
          \ \text{is a projectively faithful free group of rank two, dense in }SU(N),
            \qquad N=41^n,\ n\ge1.\ }
\]
This assertion is at the unaltered fixed literal coupling, for each fixed admissible N, with the two generators fixed and consecutive. Its proof is not an almost-every-parameter claim or a changed-coupling construction. It does not yield a uniform approximation time, expansion rate or spectral-statistics conclusion for the prescribed native propagator or its actual Pell product.

## C. Equal-multiplicity positive words can realize radically different spectra

**Scope.** Corollary of the independently audited exact density theorem for the two consecutive literal fixed kick factors \(A=K_0(t_N)\), \(B=K_1(t_N)=M_NK_0(t_N)M_N^{-1}\) in \(SU(N)\), \(N=41^n,n\ge1\), \(t_N=N10^{-80}\). The same corollary holds for the previously audited lower-rung pair \(K_0,K_{T/41}\), or any dense pair. Here A and B denote the two unitary kicks, not the Hermitian generator. Only arbitrary finite words in this actual two-element library are considered. This is a rigorous order-blind-method obstruction, not the prescribed physical chronological word, not a random ensemble or any change of coupling, and no word-length bound is asserted.

### C1. Arbitrary finite target list with exact identical positive multiplicities

Let \(Q_1,\ldots,Q_d\in SU(N)\) and \(\varepsilon>0\), with dimension fixed. There exist positive words \(W_1,\ldots,W_d\) using only the two literal kicks A and B such that every word contains exactly the same number of A letters and the same number of B letters (indeed those two common numbers may be taken equal), and
\[
                         \|W_\ell-Q_\ell\|_{\rm op}<\varepsilon.
\]

First approximate the targets by *balanced signed words*, namely words in \(A^{\pm1},B^{\pm1}\) with zero total signed exponent of each letter. Every \(Q\in SU(N)\) is a commutator of two matrices in \(SU(N)\): diagonalize \(Q\) to \(\Lambda=\operatorname{diag}(\lambda_0,\ldots,\lambda_{N-1})\), \(\prod_j\lambda_j=1\); if P is the cyclic permutation, solve diagonal phase ratios \(d_j/d_{j-1}=\lambda_j\) modulo the cycle to obtain \(D P D^{-1}P^{-1}=\Lambda\). A common scalar adjusts \(D\) to determinant one without changing its commutator, and the odd-N cyclic P already has determinant one. Conjugate the commutator back to Q. The density theorem for the subgroup generated by A,B then approximates the two commutator entries by signed words. Their word-level commutator has zero signed counts of both A and B, and continuity (or a four-factor unitary telescope) approximates Q to error \(<\varepsilon/2\).

For the resulting finite list of balanced signed words, let \(n_{\ell,A}\) be the number of negative A letters, equal to the number of positive A letters, and similarly \(n_{\ell,B}\). Take an integer \(C\ge1\) bounding all these counts. Simultaneous compact recurrence of the pair \((A,B)\in SU(N)\times SU(N)\) gives a positive integer \(q\ge2\) with
\[
 \|A^q-I\|_{\rm op}<\delta,\qquad \|B^q-I\|_{\rm op}<\delta,\qquad
 \delta<\varepsilon/(4C).
\]
For completeness, an infinite subsequence of the nonnegative powers of the pair converges in the compact product group; taking two sufficiently separated terms and multiplying by the earlier inverse gives such a simultaneous return, with arbitrarily large q available. The operator norm differences are preserved by unitary multiplication. No recurrence rate is used.

Replace each \(A^{-1}\) by \(A^{q-1}\) and \(B^{-1}\) by \(B^{q-1}\). The unitary telescope costs at most \((n_{\ell,A}+n_{\ell,B})\delta\) in operator norm because each replaced inverse differs from its positive substitute by less than \(\delta\), independent of q. The new positive word has exactly \(q n_{\ell,A}\) A letters and \(q n_{\ell,B}\) B letters. Pad on the right with \(A^{q(C-n_{\ell,A})}B^{q(C-n_{\ell,B})}\). Each block of q letters is within \(\delta\) of identity, so the padding costs at most \((2C-n_{\ell,A}-n_{\ell,B})\delta\). The combined replacement plus padding error is at most \(2C\delta<\varepsilon/2\); together with the original approximation this proves the claim. Every resulting word has precisely \(qC\) letters of each kind. There is no approximation in the equality of multiplicities.

### C2. Exact consequence for the complete canonical weighted statistic

For each odd native N, take two targets \(Q_1=I,\ Q_2=\operatorname{diag}(e^{2\pi i j/N})_{0\le j<N}\in SU(N)\). The regular clock target has determinant \((-1)^{N-1}=1\) and normalized trace zero for every integer m not divisible by N. Define for any unitary W the full positive canonical statistic
\[
 V_N(W)=N^{-2}\sum_{m\ge1} w(m/N)|\operatorname{Tr} W^m|^2,\qquad
 w(t)=16(1-4|t-3/2|)_+^2 .
\]
Then \(V_N(Q_1)=\sum_m w(m/N)=(8/3)N+O(1)\) by the ordinary Riemann sum of this compact Lipschitz weight, whereas \(V_N(Q_2)=0\) exactly because the support \([5/4,7/4]\) contains no integer. If \(\|W-Q\|_{\rm op}<\varepsilon_N\), unitary telescoping gives for normalized traces
\[
 |N^{-1}\operatorname{Tr}W^m-N^{-1}\operatorname{Tr}Q^m|\le m\varepsilon_N .
\]
Their moduli are at most one, so the difference of their squares is at most \(2m\varepsilon_N\). On the canonical support \(m\le7N/4\), there are at most \(N/2+2\) integers, and \(w\le16\). Therefore \(|V_N(W)-V_N(Q)|\le112N^2\varepsilon_N\) for \(N\ge4\). Apply §1 with \(\varepsilon_N=N^{-3}\) separately at each fixed native dimension. The two resulting positive words have the exact same multiset of literal A/B kicks, but their full canonical statistics satisfy
\[
               V_N(W_1)=\frac83 N+O(1),\qquad V_N(W_2)=O(N^{-1}).
\]
This directly rules out order-blind control of the complete weighted trace observable from just the inventory (and coupling) of the two kick types, even with exact equality of positive multiplicities and with no varied physical coupling. The arbitrary words may be extraordinarily long; the real native chronological product has a prescribed sequence and length, and no statement about its statistic follows. The exact projective freeness is not needed in this corollary, but the same consecutive pair has been independently proved both free and dense.

## D. Haar equidistribution of fixed-count positive quantum-word orderings

**Scope.** Fixed compact group and fixed dimension; word order is sampled uniformly at prescribed multiplicities, not a surrogate for the literal chronological map.

### D1. General theorem

Let G be a compact metrizable group with no nontrivial continuous unitary characters (e.g. PU(N), N>=2). Let g_1,...,g_r generate a dense subgroup, r>=2. Fix η>0. For each length L choose nonnegative integer counts n_i with sum L and proportions p_i=n_i/L>=η for all i. Let W_{n} be the product in uniformly random order of exactly n_i letters g_i (positive powers, no inverse symbols unless separately in the given alphabet). Then as L→∞, law W_n converges weakly to Haar measure on G, uniformly over all these count vectors.

More quantitatively, for every nontrivial irreducible unitary representation π of G of dimension d_π, there is a constant κ_{π,η}<1 (explicitly defined by finite-dimensional compact maximum below) such that
|| E π(W_n) || <= C_{r,η} L^{(r−1)/2} κ_{π,η}^{floor(L/d_π)}.
Hence any fixed finite linear combination of matrix coefficients converges at exponential-times-polynomial rate in L, with constants depending on its irreducible representations and the generators. No rate across π or across Hilbert dimension is asserted. If the projective generators are free, every distinct positive word yielding W_n is a distinct group element, so this is uniform averaging over precisely L!/(prod_i n_i!) distinct projective propagators, not merely words carrying different multiplicities of the same element.

### D2. Fixed-count Fourier identity and uniform block contraction

Represent torus variables z_i with |z_i|=1, normalized Haar dz on T^r. For a nontrivial irreducible π let
P_π(p,z)=sum_{i=1}^r p_i z_i π(g_i).
This is a contraction by convexity of unitary norm. The key finite-dimensional bound is
κ_{π,η}:=max_{p_i>=η, sum p_i=1, z_i∈T} ||P_π(p,z)^{d_π}|| <1.
Proof. If equality held for some p,z, choose unit vector v with ||P^d v||=1, d=d_π (norm attained in finite dimension). Since P contraction, ||P^j v||=1 for every j=0,...,d. For v_j=P^j v, j<d, equality in the norm of positive weighted sum of unit vectors z_i π(g_i)v_j forces those vectors to coincide exactly. For clarity, the Hilbert identity ||sum p_i u_i||²=1−(1/2)sum_{i,k}p_i p_k||u_i−u_k||² for unit vectors proves this assertion; all p_i>0. Put A_i=z_iπ(g_i). Then v_j=A_1^j v and A_i v_j=A_1 v_j for j<d. The nonzero cyclic space E=span{v_0,...,v_{d−1}} is invariant under A_1 by Cayley–Hamilton, and A_i on E equals A_1 on E for every i. Choose a complex eigenvector of A_1|_E, a common eigenline for all A_i and thus π(g_i). Invariance extends to inverses (unital operators on line) and dense subgroup by continuity, so E_line is G-invariant. Irreducibility forces d=1, but G has no nontrivial characters. Contradiction. Strict inequality holds by compactness of p_i>=η and phase variables. Powers split into blocks giving ||P^L||≤κ^{floor(L/d)}.

Expanding the noncommutative power in its actual ordered factors,
P_π(p,z)^L = sum_{i_1,...,i_L} prod_j (p_{i_j} z_{i_j}) π(g_{i_1}...g_{i_L}).
Extract multidegree n by torus integration:
∫_{T^r} z_1^{−n_1}...z_r^{−n_r} P_π(p,z)^L dz
= (prod_i p_i^{n_i}) sum_{word with counts n} π(word)
= Pr(multinomial(L,p)=n) E π(W_n).
Every ordered sequence with those counts has identical scalar weight; conditioning independent letters on the counts is exactly uniform order sampling, with no approximation. Uniform Stirling (p_i>=η fixed away from boundary) gives
Pr(multinomial(L,p)=n)=[(2pi L)^{−(r−1)/2} prod_i p_i^−1/2](1+O_{r,η}(L^−1)) >= c_{r,η} L^{−(r−1)/2}
for large L (adjust constant for remaining finite L).
Bounding integral by sup norm yields the stated inequality. For trivial π expectation 1. Peter–Weyl theorem: finite linear combinations of matrix coefficients uniformly dense in C(G). Haar integrals of nontrivial irreducible coefficients vanish; given any continuous observable, first approximate uniformly by a finite such combination, use uniform count bound and let approximation error tend to zero. This proves weak Haar convergence, uniformly in allowed count vectors. No total variation convergence: at each finite L law is finitely supported, so for infinite G with nonatomic Haar total variation distance is maximal.

PU(N) has no nontrivial characters: identify with SU(N) modulo finite center; SU(N) is connected with semisimple (perfect) Lie algebra, so differential of any continuous homomorphism to S¹ vanishes on brackets and hence is zero. Continuous homomorphism of Lie groups is smooth; connectedness then implies constant. Equivalent elementary use of SU(N) commutator generation. Thus theorem applies to any pair of fixed N×N unitaries whose projective classes generate a dense group. Density is essential; a coset obstruction can survive fixed counts in groups with nontrivial abelianization, so no unrestricted U(N) conclusion on absolute global phases.

### D3. Spectral observables and exact Haar target

Let U_i∈U(N), projective images g_i as above, and W_n be the actual ordered matrix products (choice of scalar lift irrelevant for functions below). Every continuous spectral observable invariant under overall common phase is a function on PU(N); the theorem gives convergence in law of rotation-invariant spectral configurations (quotient of unordered N-point multiset). In particular all finite joint laws of |Tr W^m|² and any bounded continuous functions thereof converge to projective Haar. Haar PU(N) is pushforward of Haar U(N), so phase-invariant observable integrals agree exactly. No use of independently Haar-distributed generators.

For any fixed positive integers m_1,...,m_k, polynomial moments of |Tr W^{m_i}|², as well as products of traces with total positive and negative powers balanced (e.g. p_a p_b conj p_{a+b}), are finite linear combinations of matrix coefficients of tensor representations U^{⊗a}⊗bar U^{⊗a}, which descend to PU(N). Indeed expansion of Tr(U^m) is homogeneous degree m in entries of U, and the conjugates give the matched degree. Thus quantitative representation bound gives exponentially decaying error in L for any such fixed observable, constants depending on finite representation decomposition and N,m_i,η. This is full phase-sensitive moment convergence for random order, not only a special selected trace.

Exact CUE second moment (standard, no new claim):
E_Haar |Tr U^m|²=min(m,N), m>=1.
Proof via Weyl eigenvalue density/determinantal kernel on unit circle: K_N(x,y)=sum_{j=0}^{N−1}e^{2pi i j(x−y)}, ordered distinct-label pair intensity N²−|K_N(x,y)|². The eigenvalue density follows from squared Vandermonde determinant and integration; standard orthonormal-kernel expansion gives stated pair intensity. Including identical labels,
E |Tr U^m|² = N+∫ e^{2pi i m(x−y)}(N²−|K_N|²) dxdy
= N−(N−m)_+ = min(m,N),
since m>0 constant part integrates zero and Fourier coefficient of squared K is the number of j,k in 0,...,N−1 with j−k=−m.

For canonical f(t)=16(1−4|t−3/2|)_+², define full V_N(W)=N^−2 sum_{m>=1} f(m/N)|Tr W^m|². At any fixed N the sum is finite (m/N∈[5/4,7/4]) and every participating positive-weight clock is >N. Therefore
lim_{L→∞, allowed counts} E V_N(W_n)= (1/N) sum_m f(m/N)
exactly the Haar value at that fixed N, with error C_{N,f,η} L^{(r−1)/2} ρ_{N,f,η}^{L} for some ρ<1 (finite tensor decomposition and choose worst rate). At N→∞ this Riemann sum tends to ∫ f=8/3. This is an ITERATED or chosen diagonal limit: first enough shuffled-word length for fixed N, then N→∞; no Heisenberg rate L=O(N) or any explicit N-uniform mixing length follows from theorem.

### D4. Strong order sensitivity with exactly the same counts

For two fixed projectively dense unitaries A,B in U(N), choose a sequence integers n_j→∞ with A^{n_j},B^{n_j} approaching I projectively simultaneously, by recurrence on compact product PU(N)×PU(N). Elementary proof: for any ε-cover by finitely many sufficiently small metric balls, look at sufficiently many powers of pair (A,B); two powers in same ball give positive difference index with pair powers within ε of I (use bi-invariant metric). As ε→0, if such indices cannot be chosen unbounded, some finite positive index repeats infinitely often and pair powers at that index equal I exactly; multiples give unbounded sequence anyway. With projective freeness, exact nonzero common recurrence is impossible, but no exact period is needed. In metric terms A^{n_j}B^{n_j}→I projectively by continuity.

The packed balanced word A^{n_j} B^{n_j}, and all uniform random shuffles of exactly n_j A letters and n_j B letters, use identical counts. Yet
|Tr (A^{n_j} B^{n_j})^m|² → N²
for every fixed m,
whereas E_shuffle |Tr W_{n_j}^m|² → min(m,N).
For canonical full statistic at fixed N, packed limit = sum_m f(m/N), uniform shuffle expectation limit = (1/N)sum_m f(m/N), ratio exactly N (for N>=2 the sum positive). Since shuffle law converges to Haar, this is not just an isolated ordering formula: full rotation-invariant spectral law differs from packed sequence. At fixed N this is convergence in distribution of shuffle, not asserting each individual shuffle converges to its Haar mean.

If one has a sequence of actual generator pairs A_N,B_N with projectively dense groups at every N, choose n_N from simultaneous-recurrence subsequence sufficiently far out for both packed V_N to be within 1/N of identity value and shuffle expectation within 1/N of Haar value (possible since for fixed N convergence holds on whole n→∞). Then as N→∞,
V_N(packed)/N→8/3,
E_shuffle V_N→8/3.
In addition, since V_N≥0, Markov gives for any c>0 P_shuffle(V_N>=c N)≤(C+o(1))/(c N)→0. Thus almost all those same-count orderings avoid O(N) packed trace statistic; truly strong order dependence. No concentration around 8/3 in this first-moment diagonal claim, only expectation and exclusion of extensive packed value (the later section proves concentration also). Similarly for a clock m_N comparable to N, E_shuffle |tr_N W^{m_N}|² can be made arbitrarily close to min(m_N,N)/N²=O(1/N) by choosing n_N large enough, while packed value near1; Markov yields vanishing probability of a fixed positive normalized trace modulus threshold. Finite families of observables can be controlled in the same selected diagonal n_N. This selection has no demonstrated useful growth bound in N, and is not the literal deterministic repeated U.

### D5. Primary literature and framing

- Kawada and Itô, On the Probability Distribution on a Compact Group. I (1940), primary historical journal record https://www.jstage.jst.go.jp/article/ppmsj1919/22/12/22_12_977/_article. Classical compact-group random walk convolution convergence and aperiodicity are not novel.
- Bence Borda, Equidistribution of random walks on compact groups, arXiv:1906.09432, https://arxiv.org/abs/1906.09432 (primary abstract), concerns iid walk trajectories and almost sure Borel equidistribution with absolute-continuity conditions; our measures finite-support at each L and weak marginal convergence only, not path frequency for all Borel sets.
- Hariharan Narayanan, On the distribution of random words in a compact Lie group, arXiv:1804.07146, https://arxiv.org/abs/1804.07146 (primary abstract), concerns random words with randomly chosen generators and quantitative coverage. This is related but not the exact fixed-count conditioning on fixed generators used here.
- Diaconis–Shahshahani, On the eigenvalues of random matrices, J. Appl. Probab., https://www.cambridge.org/core/journals/journal-of-applied-probability/article/on-the-eigenvalues-of-random-matrices/EC5E11265679F60B726244B1DF9B35A4; Diaconis–Evans, Linear functionals of eigenvalues of random matrices, Trans. AMS 353 (2001) 2615–2633, DOI 10.1090/S0002-9947-01-02800-8, https://statistics.berkeley.edu/tech-reports/577. Classical Haar trace-moment results, not claimed new.
- Targeted search for compact-group Haar equidistribution of uniform fixed-count multiset orderings / conditioning exact letters did not identify identical primary result reviewed. This does not certify publication priority. Conditioning by Fourier coefficient and compact irreducible representation contraction are standard techniques. Standalone contribution is exact-count, arbitrary-interior-count-ratio quantitative representation theorem and packed-vs-shuffled same-count spectral comparison, as a rigorous demonstration of ordering itself changing the full statistics. It is not a claimed random surrogate for deterministic native BGS sequence, and projectively free/dense actual generators alone cannot give the native Heisenberg-scale rate.

### D6. Stronger two-letter theorem with no ratio restriction (independent native spectral lane insight)

For exactly two generators A,B dense projectively (or in a compact G as above), the count ratio need not stay away from endpoints: for arbitrary positive integers a,b with min(a,b)→∞, the uniform positive words with exactly a A's and b B's converge Haar, with coefficient bound C sqrt(min(a,b)) exp(−c_π min(a,b)). Here c_π>0 depends on fixed irreducible representation and fixed generators, not counts. This sharpening follows from the norm-loss identity below.

Proof. Let d=dim π, U=π(A), V=π(B), T=p U+(1−p)z V, z∈S¹, p∈[0,1] including endpoints. A common phase of both terms can always be factored out, so need one phase variable. For any vector x the exact norm loss is
||x||²−||T x||²=p(1−p)|| (U−zV)x ||².
Telescoping over d steps for unit vector v gives
1−||T^d v||²=p(1−p) sum_{j=0}^{d−1}||(U−zV)T^j v||².
The sum on right (without p(1−p)) is strictly positive uniformly in p∈[0,1], |z|=1, ||v||=1: if zero, then U T^j v=zV T^j v for all j<d, so T^{j+1}v=U T^j v independent of p even at endpoints. The span of first d U^j v is cyclic invariant by Cayley-Hamilton and U=zV on it, giving a common invariant eigenline, impossible. Compactness yields δ_π>0. Hence ||T^d||²≤1−δ_π p(1−p). Splitting powers into d-blocks and using 1−x≤exp(−x) gives
||T^L||≤ exp(−δ_π p(1−p) floor(L/d)/2).
Set L=a+b, p=a/L; then L p(1−p)=ab/L between min(a,b)/2 and min(a,b), so the preceding bound is ≤C_π exp(−c_π min(a,b)), with fixed constants. Stirling inequalities uniformly for all a,b>=1 give binomial probability at exact counts >= c /sqrt(L p(1−p)) >= c /sqrt(min(a,b)), because exponential factors cancel when p=a/L and each factorial Stirling constant can be chosen absolute. Fourier coefficient division as in section 2 gives the claimed bound. Peter–Weyl now proves weak convergence for every count sequence with both counts diverging, even highly unbalanced. For a single bounded count convergence cannot generally be claimed; e.g. b=0 all words equal A^a. For r>=3, interior theorem remains as stated; this two-letter proof does not alone overcome multinomial coefficient penalty for arbitrary multiple wildly different growing counts.

### D7. Stronger diagonal typicality of the full canonical statistic (not just mean)

For Haar U∈U(N), the canonical weighted full V_N(f) above obeys Var_Haar V_N=O_f(1/N). This follows by a direct rank-N determinantal cumulant bound, valid for all Fourier frequencies, so requires no short-time restriction.

Proof of cumulant bound: Haar eigenangle density is normalized square of Vandermonde determinant (orthonormal basis phi_j(x)=e^{2pi ijx}, 0<=j<N). For bounded complex test functions f_1,...,f_r of modulus<=1, let X_{f_i}=sum_a f_i(theta_a). By integrating product determinant expansion (Andreief identity, directly obtained by summing the two permutations and factoring one-dimensional integrals),
E exp(sum_i t_i X_{f_i}) = det_{E_N}(P_N M_{exp(sum_i t_i f_i)} P_N),
where E_N=span(phi_j), P_N is its orthogonal projection, M is multiplication. Put A(t)=P_N(M_{exp(sum t_i f_i)}−I)P_N on E_N, analytic A(0)=0. Near zero log determinant is sum_{k>=1}(-1)^{k+1} Tr(A(t)^k)/k. Differentiate once in each t_i at zero (the definition of joint cumulant). Terms k>r vanish. For k<=r product rule sums over ordered partitions of {1,...,r} into k nonempty sets J_1,...,J_k; each trace term is
Tr_{E_N} prod_{ell=1}^k (P_N M_{prod_{j∈J_ell} f_j} P_N).
Every operator in product has norm<=1, so absolute trace <=N. Consequently |κ_r(X_{f_1},...,X_{f_r})| ≤ N sum_{k=1}^r (k! S(r,k))/k, where S(r,k) are Stirling numbers of second kind. For r=4 constant is exactly 1+7+12+6=26. In particular any four (possibly repeated) nonzero circle Fourier modes have joint cumulant absolute <=26N, uniformly in frequency. This is a standard determinantal cumulant mechanism, proved explicitly here.

For p_m=Tr U^m and p_-m=conj p_m, rotational invariance gives means zero for all nonzero m; E p_m p_n=0 for m,n>0, E p_m p_-n=0 when m≠n and min(m,N) when m=n from exact Haar trace-square identity. The fourth moment-cumulant expansion (three pairings plus fourth cumulant for centered variables) yields
Cov(|p_m|²,|p_n|²)=1_{m=n} min(m,N)^2 + κ_4(p_m,p_-m,p_n,p_-n).
Thus for fixed compactly supported bounded f, summing O(N) positive clocks and using above absolute bound yields
Var V_N(f) ≤ N^−4 [ N² sum_m |f(m/N)|² +26N (sum_m |f(m/N)|)^2 ]=O_f(1/N).
For canonical f, mean →8/3, so Haar V_N converges to 8/3 in L² and probability.

Consequently, strengthen the packed-vs-shuffled chosen diagonal: for each N choose balanced length 2n_N along simultaneous-recurrence subsequence so packed V_N differs from identity by <=1/N, and first and second moments of shuffled V_N both differ from corresponding Haar moments by <=1/N. This is possible because V_N and V_N² are finite polynomial spectral observables at each fixed N, and fixed-N convergence holds for all n→∞. Then Var_shuffle V_N=O(1/N), E_shuffle V_N→8/3, so by Chebyshev
V_N(shuffle)→8/3 in probability,
whereas V_N(packed)/N→8/3 along the exact same counts. This is a genuine typical-word spectral comparison, not merely an expectation. Still no N-uniform length choice or estimate L=O(N), hence not a statement about native fixed ordering or its Heisenberg clock. In particular, if N=41^j then ∑N^{-1}<∞ and the same diagonal bounds imply almost-sure convergence of chosen shuffled canonical V_N via Borel-Cantelli under any coupling, but not a claim of this result at prescribed word lengths.

Literature caveat for §7: A. Soshnikov and C. Wu, A Note on Cumulant Technique in Random Matrix Theory, Entropy 25 (2023) 725, DOI 10.3390/e25050725, https://www.mdpi.com/1099-4300/25/5/725, explicitly treats joint cumulants of high CUE traces and Gaussian fluctuations of pair-counting statistics. The above fourth-cumulant/O(1/N) concentration is a short self-contained standard consequence, not a priority claim about random-matrix fluctuation theory. The new candidate application is deterministic-generator fixed-count shuffle versus packed-order separation under projective density.

### D8. General compact-group abelianization

For a general compact metrizable group G, let H be the closure of its commutator subgroup. The proof of the representation contraction applies to every irreducible representation of dimension greater than one (the common-line contradiction uses irreducibility, independently of whether G has characters). Every one-dimensional character of a fixed-count word is exactly the product of the character values of the generators to the prescribed powers. For the packed word g_1^{n_1}⋯g_r^{n_r}, Haar measure on its coset of H has the same one-dimensional coefficients. For a higher-dimensional irreducible representation, the Haar projection onto H-invariant vectors is zero, because H is normal and irreducibility makes that space either zero or the whole representation; in the latter case the representation would factor through the abelian quotient, impossible in dimension greater than one. Peter–Weyl approximation now proves convergence in the test-function difference between the fixed-count law and Haar on this moving coset. The same quantitative bounds hold for higher-dimensional matrix coefficients, including the arbitrary-count two-letter version. For U(N) this is determinant-conditioned Haar, rather than a statement of free overall phase. The preceding projective and special-unitary cases have trivial abelianization.

## Word-length barriers for full matrix Haar approximation

**Scope.** Native \(N=41^n\), exact full alphabet \(K_0,\ldots,K_{T-1}\) at the literal coupling, \(T=5N/41\). One physical chronological period or any exhaustive shuffle of its r repetitions has length \(L=rT\) and exactly r occurrences of each of T labels. The result applies to all orderings with these counts, regardless of freeness, and even to arbitrary distributions on that finite support. It is an unconditional obstruction to uniform *full-matrix* Haar approximation at native word length; it is not a lower/upper bound on the unmarked canonical spectral statistic.

### L1. Projective Hilbert-Schmidt metric: no Haar mixing at length \(O(N)\)

For unitaries define
\[
 d_{\rm pr}(Q,W)=\inf_{|c|=1}\|Q-cW\|_{2,N}
   =\sqrt{2-2|\operatorname{tr}_N(Q^*W)|}
   \quad(0\le d_{\rm pr}\le\sqrt2).
\]
This is the quotient metric on PU(N). Haar on the quotient is the pushforward of Haar U(N); use U(N) for the following trace estimate.

For Haar \(Q\in U(N)\) and every positive integer k, the exact Schur--Weyl decomposition of the tensor power \((\mathbb C^N)^{\otimes k}\) gives
\[
 \mathbb E|\operatorname{Tr}Q|^{2k}
 =\sum_{\lambda\vdash k,\ \ell(\lambda)\le N}(f^\lambda)^2\le k!.
\]
Indeed the tensor character is \((\operatorname{Tr}Q)^k\), with the U(N) irreducible character of shape \(\lambda\) occurring with multiplicity \(f^\lambda\), the dimension of the symmetric-group irreducible. Haar character orthogonality yields the equality and the unrestricted regular-representation dimension of \(S_k\) is \(\sum_{\lambda\vdash k}(f^\lambda)^2=k!\). This applies to all k, including growing k far above N. For a fixed unitary W the distribution of \(Q^*W\) is Haar too. If \(a=\epsilon^2N^2\ge4\), take \(k=\lfloor a/2\rfloor\ge a/4\). By Markov and \(k!\le k^k\),
\[
 \Pr\{|\operatorname{tr}_N(Q^*W)|\ge\epsilon\}
 \le \frac{k!}{a^k}\le (1/2)^k\le e^{-c_0\epsilon^2N^2},
 \qquad c_0=\tfrac14\log2.                                           \tag{1}
\]

Let \(\mathcal S_{N,r}\) be the set of all projective products of the fixed alphabet with the specified counts. Its cardinality is at most the number of words, bounded by
\[
 |\mathcal S_{N,r}|\le (rT)!/(r!)^T\le T^{rT}.
\]
No distinctness assumption on word images is needed. For \(0<\epsilon<1\), \(\epsilon^2 N^2\ge4\), the union bound with (1) gives
\[
 \Pr\{d_{\rm pr}(Q,\mathcal S_{N,r})\le\sqrt{2-2\epsilon}\}
 \le \exp(rT\log T-c_0\epsilon^2N^2).                                \tag{2}
\]
In particular for any integer \(r=r_N\ge1\) with \(rT\log T=o(N^2)\), equivalently \(r=o(N/\log N)\), set \(\epsilon_N=(rT\log T/N^2)^{1/4}\). Then \(\epsilon_N\to0\), \(\epsilon_N^2N^2\ge4\) eventually and dominates \(rT\log T\). Equation (2) implies \(d_{\rm pr}(Q,\mathcal S_{N,r})\to\sqrt2\) in probability and hence in expectation, being bounded by \(\sqrt2\).

For any probability \(\mu_{N,r}\) supported on this set, every coupling with projective Haar H has mean distance at least the expectation of that distance from H to the support. Thus its 1-Wasserstein distance for \(d_{\rm pr}\) tends to the maximal possible value \(\sqrt2\). This includes r=1 (the physical single-period length \(T\asymp N\)); arbitrary r=o(N/log N) repetitions remain too short for full-matrix mixing in this metric, even for a controller choosing the most favorable ordering. More quantitatively, if for fixed \(d<\sqrt2\) one demands \(W_1(H,\mu_{N,r})\le d\), choose a constant \(\delta\in(d,\sqrt2)\), put \(\epsilon=1-\delta^2/2>0\), and use
\[
 d\ge \mathbb E d_{\rm pr}(Q,\mathcal S_{N,r})
 \ge \delta\Pr\{d_{\rm pr}(Q,\mathcal S_{N,r})>\delta\}.
\]
Then (2) forces \(L\log T=rT\log T\ge c_0\epsilon^2N^2+\log(1-d/\delta)\) for all sufficiently large N. Hence length \(\Omega_d(N^2/\log N)\) is necessary for any fixed accuracy strictly better than \(\sqrt2\). This is a lower bound on uniform approximation of full operators, not on an individual trace statistic.

### L2. No full Heisenberg-degree polynomial-moment approximation in trace norm

There is also a direct obstruction at the specific polynomial degrees used by the canonical form-factor test. Fix an integer \(m\) with \(5/4\le m/N\le7/4\). In the decomposition of \(m\)-fold tensor power, let \(d_\lambda\) denote the U(N) irreducible dimension and \(p(m)\) the number of partitions of m. Then
\[
 N^m=\sum_{\lambda\vdash m,\ \ell(\lambda)\le N}d_\lambda f^\lambda,
 \quad \sum_{\lambda\vdash m}(f^\lambda)^2=m!,
 \quad p(m)\le2^{m-1}.
\]
The last inequality holds because partitions are particular ordered compositions when written in nonincreasing order. By Cauchy--Schwarz, at least one such representation \(\pi\) has dimension
\[
 d_\pi^2\ge\frac{N^{2m}}{p(m)m!},\qquad
 \log d_\pi^2\ge m\log N-O(N),                                      \tag{3}
\]
uniformly in m/N in the stated interval, using \(m!\le m^m\). It is irreducible also on SU(N): U(N) is the product of global scalars and SU(N), and the global scalars act by the scalar \(c^m\). In an orthonormal representation basis put \(v(Q)=\operatorname{vec}(\pi(Q))/\sqrt{d_\pi}\) (unit norm). Since \(\pi\) is a subrepresentation of the tensor power, the entries of \(v\) are homogeneous degree-m polynomials in the entries of Q; \(v v^*\) is projectively invariant and all its entries have mixed degree \((m,m)\). Schur orthogonality gives its Haar Gram matrix
\[
 \mathbb E_H v(Q)v(Q)^*=I_{d_\pi^2}/d_\pi^2.
\]
For any word distribution \(\mu\) on \(\mathcal S_{N,r}\), its Gram \(G_\mu=\mathbb E_\mu v v^*\) is a positive matrix of trace 1 and rank at most \(|\mathcal S_{N,r}|\). If P projects onto its range, then
\[
 \operatorname{Tr}\big(P(G_\mu-I/d_\pi^2)\big)
       =1-\operatorname{rank}(G_\mu)/d_\pi^2.
\]
Both matrices have trace 1, so testing their difference against \(2P-I\) of operator norm one gives
\[
 \|G_\mu-I/d_\pi^2\|_1
 \ge 2(1-|\mathcal S_{N,r}|/d_\pi^2).                              \tag{4}
\]
In particular for every fixed \(r\le10\), uniformly in the canonical m above,
\[
 \log(|\mathcal S_{N,r}|/d_\pi^2)
 \le (5r/41-5/4)N\log N+O(N)\longrightarrow-\infty .
\]
The gap for r=10 is still strictly negative, since \(50/41<5/4\). Thus (4) tends to 2, its maximum, even for r=1. Equivalently one bounded rotation-invariant polynomial test of degree \((m,m)\), namely \(\langle v(Q),P v(Q)\rangle\in[0,1]\), has mean exactly 1 under this word distribution and Haar mean \(\operatorname{rank}(G_\mu)/d_\pi^2\to0\). The witness depends on N and support, as appropriate for uniform moment approximation.

This is an unconditional finite-support obstruction at the canonical polynomial degree itself. It does **not** imply that any prescribed single polynomial of the same degree, such as \(|\operatorname{Tr}Q^m|^2\), differs from its Haar limit; nor does it prove nonconvergence of rotation-invariant spectral point processes. It demonstrates precisely that a full-matrix m-design/Haar moment argument cannot justify substituting a single-period reordered product for the literal chronological one. Specialized spectral estimates could bypass both obstructions.
