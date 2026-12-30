# Exact unmarked additive-coproduct trace quotient at every positive physical clock

**Native scope.** Use the exact weighted positive coproduct `coherent-global/level-coproduct/native_exact_additive_level_center_relative_coproduct.md` (source SHA256 3122b2ab14028a321057f96cb474f981b6a34f1674418e3483b4c20d6c38ccff) and full deck-return decomposition `native_additive_coproduct_deck_twist_sector_trace.md` (SHA256 fba414f65a017c480ffb2917ea9b110e703b393eb80a9a23417bedaa5bf0567f). We keep precisely their fully interacting auxiliary propagators, ordinary Weyl/parity conventions at even levels, and physical odd-source scalar. The result below removes the need for marked deck-character projection in an exact scalar quotient: adding one source level under an arithmetic return condition yields the physical one-source trace as a quotient of two **unmarked full auxiliary traces** with nonzero denominator. It is an exact constructive all-clock identity, not an estimate of those interacting traces or a claim of J2.

## 1. Extension of the deck-return group

Let the old tuple be positive odd levels (n_1,...,n_r), r>=2, total S=sum_i n_i. Append another positive odd n, and use the exact same nested weighted orthogonal A of the positive coproduct proof. Its first center column is ones. Its last relative column for the extension has entries n/g on the old r positions, −S/g on the new position, with g=gcd(S,n). All earlier relative columns are unchanged, with zero new entry. Write

\[
 \Delta_*=(S+n)/g.
\]

For one twist component (either theta_q or theta_p), the new character lattice Z_new consists exactly of the points modulo Z^(r+1) satisfying A_new^T theta∈Z^(r+1). The center equation is Σ_old theta_i+theta_new=0 modulo1. The last-column equation is n/g Σ_old theta_i−S/g theta_new=0 modulo1; combining gives

\[
 \Delta_*\theta_{\rm new}=0\pmod1.
\]

The kernel of the new-coordinate projection of Z_new is precisely the old Z_old with an appended zero: the preceding relative conditions are exactly the old ones, and the center equation is the old sum-zero equation. Conversely each old admissible twist with appended zero satisfies the last-column condition too. Apply this to both q and p components. If

\[
 \gcd(\Delta_*,\det(L^m-I))=1,\tag{A}
\]

then L^m−I is invertible modulo Delta_* by its adjugate. Thus every returned new-tuple sector necessarily has theta_new=(0,0), and its old components form exactly an old returned sector. No assumption of independent phases or sole return of the old sectors is made.

For a returned source twist theta at clock m write p_{n,theta}(m)=zeta_n^m Tr V_n^(m)(theta), with the exact source scalar and twisted return operator of the deck companion. In particular p_{n,0}=p_n=Tr U_n^m. Denote the **unmarked** full interacting auxiliary traces of the old and new positive tuples by T_old(m), T_new(m). The source deck trace theorem sums the products of p_{n_i,theta_i}(m) over returned tuples. Our exact equality of returned-sector sets gives the promised nonlinear extension identity

\[
 \boxed{\ T_{\rm new}(m)= T_{\rm old}(m)\,p_n(m)\quad\text{whenever (A) holds}.\ }\tag{1}
\]

Both traces on the left/right are full auxiliary traces, not Fourier coefficients against a deck mark. The identity follows even when the denominator happens to vanish; a quotient needs a separate nonzero proof.

## 2. Concrete all-clock recovery from an odd-prime choice

For arbitrary original odd N and positive clock m choose an odd prime q not dividing the nonzero integer det(L^m−I), and the old source pair and new source triple

\[
 \mathbf n_{2,q}=(N,(q-2)N),\qquad
 \mathbf n_{3,q}=(N,(q-2)N,N).
\]

The old total S=(q−1)N and gcd(S,N)=N, so Delta_*=q. Thus (1) gives T_{3,q}(m)=T_{2,q}(m)p_N(m). We further choose q congruent to3 modulo4 for even m, and congruent to1 modulo4 for odd m. There are infinitely many primes of each kind, so removal of the finitely many prime divisors of det(L^m−I) leaves a choice. The elementary infinitude proofs suffice: for the 3-class, a number 4 times the product of a proposed finite list minus1 must have a new prime factor 3 modulo4; for the 1-class, a prime factor of (2 times the proposed product)^2+1 is odd, has −1 a square modulo it, and is thus1 modulo4 and absent from the list. Hyperbolicity of L implies det(L^m−I)≠0 for all m≥1.

We now prove T_{2,q}(m)≠0 at the literal pin. The target levels of the old positive pair are, by the source level formula,

\[
 d_0=(q-1)N,\qquad d_1=(q-2)(q-1)N.
\]

Both are even, have the same 2-adic valuation v_2(q−1), and are auxiliary ordinary comb levels. The following bare gauge/nonzero calculation uses the genuine even comb quotient B_d, not an attempted odd modular-inverse formula at an even modulus.

For ordinary finite W_d(k,l), the precise identification of lift classes is

\[
 W_d(k+d u,l+d v)=(-1)^{u l+k v+d u v}W_d(k,l).\tag{2}
\]

This follows immediately from the real-half phase in the source definition (3): integer position shifts do not change periodic f, and the displayed scalar is the residual half-phase. The ordinary Weyls on one set of d² representatives form an orthogonal Hilbert--Schmidt basis (shift support and finite Fourier orthogonality), also at even d. The exact bare covariance on these lifts is

\[
 B_d W_d(k,l)B_d^*=W_d(S_0(k,l)),\qquad
 S_0=\begin{pmatrix}3&2\\4&3\end{pmatrix}.
\]

This is the source ordinary label convention (not the physical L on coordinates). In particular S_0²≡I mod4 and (S_0−I)/2≡[[1,1],[0,1]] mod2, invertible. If S_0^m w=w+d z (w=(k,l), z=(u,v)) for a fixed residue, its adjoint trace contribution is exactly the sign in (2). All other residues contribute zero. The full adjoint trace equals |Tr B_d^m|² by the elementary unitary tensor trace formula.

* For m even our chosen q≡3 mod4 gives d=2 times an odd integer. Then S_0^m−I is divisible by 4, and d z=(S_0^m−I)w forces z even. Every fixed residue sign in (2) is +1.
* For m odd our chosen q≡1 mod4 gives 4|d. Then (S_0^m−I)/2≡(S_0−I)/2 mod2 is invertible, since S_0²≡I mod4. The equality (S_0^m−I)w/2=(d/2)z forces w even. Again (2) gives sign +1, regardless of z.

In both cases d even, the d u v term has no effect; the zero residue is fixed. It follows that Tr B_{d_0}^m and Tr B_{d_1}^m are both nonzero, and hence at zero kick the exact full T_{2,q}(m) equals the nonzero product of their traces times the fixed scalar product power.

For the requisite algebraic transfer, the even bare matrices B_d have algebraic entries. Here is an explicit direct check of the gauge. The comb calculation of odd_trace_and_algebraic_rigidity.md §4, equations (4.1) through the eight-term sum before the odd square completion, uses splitting the column lift ell=a+8z. That part of the calculation works for every positive integer d: the same distribution factor 1/(2d) results, and the a→a+4 shift multiplies the sampled j/(2d) sum by (−1)^j irrespective of d. The odd j samples vanish; retaining the full eight-term sum instead of completing the square at an odd modulus yields for any d

\[
 (B_d)_{xy}=\frac{e_8(1)}{4\sqrt d}
 e\big(-(3x^2-2xy+3y^2)/(8d)\big)
 \sum_{a=0}^7 e_8\big(-3d a^2+2(x-3y)a\big).
\]

The plane prefactor e_8(1)sqrt(d)/2 times 1/(2d) fixes the normalization; no modular inverse at even d is used. This is the bare unitary comb quotient already constructed in the positive coproduct source. Its entries are algebraic for even and odd auxiliary levels alike. Ordinary finite Weyl entries and true physical Fourier coefficients g_d are algebraic too, so the complete interacting auxiliary generator H of that source is Hermitian algebraic-entry. Each entry of e^{i t H} is a finite linear combination of exponentials e^{i t lambda} with algebraic real lambda and algebraic coefficients, using elementary spectral projectors. For fixed m, the full trace T_{2,q}(m;t) is therefore a finite exponential polynomial in t with algebraic coefficients and real algebraic frequencies. At t=0 it is nonzero as just established. Group identical frequencies and apply Lindemann--Weierstrass at the literal nonzero algebraic t=tau=10^-80: the nonidentically-zero polynomial cannot vanish there. This is a genuine algebraic nonzero assertion, not a numerical denominator bound.

Consequently for every positive clock m and every original odd N we have the exact constructive nonlinear scalar identity

\[
 \boxed{\ p_N(m)=\frac{T_{3,q}(m)}{T_{2,q}(m)},\qquad T_{2,q}(m)\ne0,\ }\tag{3}
\]

for each q chosen above. It needs no marked deck Fourier projection, although the proof explains which deck sectors survive and cancel. Since p_N is a complex trace, the actual pair intensity is exactly the modulus squared of this quotient. The auxiliary targets include the larger odd center qN for the triple; all other relative sectors and the full correlated kick remain intact.

For useful fixed choices, L modulo3 has square −I and order4 with L^m−I invertible unless 4|m; q=3 therefore gives the equal pair/triple quotient for every m≡2 mod4 (and the product identity for all 4∤m, without asserting nonzero denominator at the odd clocks). L modulo5 has order6 with primitive-sixth-root eigenvalues (its characteristic polynomial x²−x+1); for all odd m, q=5 meets the return condition and supplies the quotient with source tuples (N,3N) and (N,3N,N). These fixed choices cover concrete nontrivial clock bands. General q may depend on m; no bounded q or time-uniform denominator lower bound is claimed.

**Scientific boundary.** Equation (3) is a new exact unmarked scalar interlevel recovery formula, not just a compression by deck markers. The denominator is verified nonzero at the actual pin, but not bounded away from zero. The two traces are still of the *fully interacting* auxiliary models; replacing either by a bare or center-only trace is unjustified. No statistical independence in twist sectors, no operator-norm decoupling, and no spectral magnitude estimate is used. Thus this exact nonlinear relation opens an unmarked global route but does not yet evaluate the native canonical J2 or the positive-ratio hierarchy.
