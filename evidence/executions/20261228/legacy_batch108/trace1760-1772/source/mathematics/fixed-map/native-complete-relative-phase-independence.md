# Complete relative algebraic nonrelation of the original projective phases to every individual combined Galois/boundary alternative

**Registry:** BGS-TRACE-1745. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Candidate extension of native symmetric monodromy and permutahedron rigidity.** This removes the same-charge-profile restriction. It obtains an exact independent *late* law, not a simultaneous limit at the literal Heisenberg clock.

For \(N=41^n,n\ge1\) in the native toric certificate range, let \(\lambda_i(s)\) be the actual original Floquet eigenvalues of \(U(s)=e^{isA_N}M_N\). Let \(\mu_i(s)\) be those of any one different combined choice of cyclotomic substitution \(g\in(\mathbb Z/N)^\times\) and actual compatible half-boundary translation \(a\in(\tfrac12\mathbb Z/\mathbb Z)^2\); the original choice is \((g,a)=(1,0)\).

**Theorem.** For every nonzero real algebraic \(s_0\) (in particular the literal \(N10^{-80}\)), every nonconstant integer vector \(u\in\mathbb Z^N\), and every integer vector \(v\in\mathbb Z^N\),
\[
 \frac{\prod_i\mu_i(s_0)^{v_i}}{\prod_i\lambda_i(s_0)^{u_i}}
                         \notin\overline{\mathbb Q}.
\tag{1}
\]
There are no restrictions on the support, sizes, sums or multiplicity patterns of the charge vectors. The statement distinguishes the original from each single other choice, not arbitrary combinations of three or more different matrices.

Consequently, using the normalized projective eigenphase coordinates of each matrix, at each fixed \(N,s_0\) the joint late clock orbit closure is the direct product of the original full projective torus and the other matrix's own projective orbit closure. Cesàro Haar measure factors exactly. For unshifted Galois alternatives, own internal projective independence transports from the literal theorem, so both projective factors are full Haar tori. For half-shifts we do not need or assert their own internal projective independence. Thus every pair of bounded continuous projective observables has zero joint late covariance, not just trace intensities. No uniform clock threshold or pin value follows.

## 1. Arbitrary alternate: a single mixed charge relation forces equality of secular splitting fields

Take arbitrary algebraic Hermitian \(A'\), algebraic bare unitary \(M'\), with \(V(s)=e^{isA'}M'\) of the same size, and a joint algebraic phase torus as in TRACE-1097. Use true kick frequencies, rational basis and denominator clearing, including the mean kick denominator \(N\) when needed. Write \(K=\overline{\mathbb Q}(X_1,\ldots,X_r)\), \(L/K\) and \(L'/K\) for the respective secular splitting fields in a common algebraic closure. The literal \(L/K\) has group \(S_N\), by native-full-symmetric-wall.md; no assumption on the alternate group's size beyond its action on at most \(N\) roots is made.

At the nonzero algebraic pin \(s_0\), suppose (1) is algebraic, say equal to \(\omega\ne0\). Evaluation \(X_j=e^{is_0 b_j}\) gives a field isomorphism by algebraic independence (Lindemann–Weierstrass), and it extends to the algebraic closures. Thus in the common abstract splitting fields
\[
             \alpha=\lambda^u=\omega^{-1}\mu^v\in L\cap L'.
\tag{2}
\]
This is a simultaneous field identification, not an automorphism applied directly to numerical exponential values.

For nonconstant \(u\), the native \(S_N\) charge-pattern result gives
\[
 [K(\alpha):K]=\frac{N!}{\prod_c m_c(u)!}\ \ge N>2.
\tag{3}
\]
The lower bound follows by choosing any charge class of multiplicity \(1\le k<N\): the orbit has at least \(\binom Nk\ge N\) ways to place it. Let \(E=L\cap L'\). As the intersection of two finite Galois extensions, \(E/K\) is Galois, and its group is a quotient of the native \(S_N\) by a normal subgroup. For \(N\ge5\), the only normal subgroups of \(S_N\) are \(1,A_N,S_N\): use simplicity of \(A_N\), and if a normal subgroup intersects \(A_N\) trivially it has order at most two and is trivial since the center of \(S_N\) is trivial. Thus the only possible degrees \([E:K]\) are \(N!,2,1\). By (2)–(3) it is \(N!\); hence \(L\subset L'\). But \([L':K]\le N!\), since its Galois group faithfully permutes the at most \(N\) distinct roots. Consequently
\[
                     L=L',\qquad \operatorname{Gal}(L'/K)=S_N.
\tag{4}
\]
In particular the alternate secular polynomial now has \(N\) distinct roots generically. This is a new implication of even *one* mixed nonconstant original charge relation; no alternate monodromy theorem is presupposed.

The alternative root-pattern products are also distinct for different permuted vectors. Indeed an algebraic ratio of two different alternate eigenvalues would be fixed by all automorphisms, whereas its ordered pair can be sent by \(S_N\) to another ordered pair sharing its first root and a different second root. Equality of those ratios is impossible. If an alternate integer multiplicative relation with nonconstant exponent vector were algebraic, compare it with a transposition of two coordinates having unequal exponents. Their quotient is a nontrivial power of such a root ratio, impossible. In particular every nonconstant alternate pattern has an irreducible orbit polynomial of its multinomial degree. The case \(v\) constant is now impossible already by (2), since an alternate determinant power is in \(K\). For nonconstant \(v\), the monic minimal polynomials of \(\lambda^u\) and \(\omega^{-1}\mu^v\) over \(K\) coincide. Hence their complete charge-pattern product multisets are scalar translates of one another:
\[
 |{\cal O}(u)|=|{\cal O}(v)|,\qquad
          \{\mu^w:w\in{\cal O}(v)\}
            =\omega\,\{\lambda^z:z\in{\cal O}(u)\}.
\tag{5}
\]
This did not assume \(u,v\) have the same multiset.

## 2. Different-profile permutahedra imply a rational projective power relation

For clarity denote the alternate pattern by \(v\), original pattern by \(u\). Apply the lattice extraction of native-same-profile-rigidity.md to (5), now allowing the finite pattern bijection \(\rho:{\cal O}(v)\to{\cal O}(u)\). Work locally at the torus point of the physical literal \(s_*=N10^{-80}\), where original projective independence makes all native pattern products distinct and (5) makes their alternate images distinct.

Let \(d=\gcd\{v_i-v_j\}>0\), and \(L_0=\{z\in\mathbb Z^N:\sum z_i=0\}\). Comparing pattern assignments that exchange any two distinct values between alternate coordinates \(i,N\), and using Bézout, yields \((\mu_i/\mu_N)^d=\lambda^{z_i}\) for an integer \(z_i\in L_0\). Let \(F(e_i-e_N)=z_i/d\) on the real zero-sum subspace \(V_0\). Ratios of the full pattern products, raised to \(d\), cancel \(\omega\), and the native lattice of projective charges is injective by TRACE-1005. Hence
\[
                F(w-w_0)=\rho(w)-\rho(w_0),
                  \qquad w,w_0\in{\cal O}(v).
\tag{6}
\]
Averaging over the patterns sends the centroid \(\bar v\mathbf1\) to \(\bar u\mathbf1\), so \(F\) maps the centered permutahedron of \(v\) bijectively to that of \(u\). Both are full dimensional in \(V_0\), because a swap of two different profile values produces a multiple of any root vector \(e_i-e_j\). Therefore \(F\) is invertible.

Every nonconstant permutahedron has exactly the root lines \(\mathbb R(e_i-e_j)\) as edge directions: a linear functional's maximizing face is a product of the permutahedra over blocks of its equal weights, by sorting/rearrangement. A nonconstant block of \(k\) coordinates has dimension \(k-1\). An edge thus has exactly one nonconstant size-two block; conversely choose any specified two coordinates tied at unequal adjacent sorted profile values to realize that direction. Accordingly \(F\) permutes the root lines. Two root lines span a plane containing a third iff their unordered edges in \(K_N\) have a common endpoint. Hence it preserves adjacency in the complete-graph line graph. For \(N\ge5\) the maximal cliques of size \(N-1>3\) are precisely vertex-stars (pairwise incident edges without a common endpoint must be a triangle). The induced line permutation is therefore a coordinate permutation. After composing with its inverse, the map fixes each basis root line \(e_i-e_N\); also fixing the root line \(e_i-e_j\) forces their scalar eigenvalues all equal. Thus
\[
                      F=(p/q)P_\pi,\qquad
     p\in\mathbb Z\setminus\{0\},\quad q\in\mathbb N,\quad\gcd(|p|,q)=1 .
\tag{7}
\]
Rationality follows from the construction \(dF(L_0)\subseteq L_0\); it also gives \(q\mid d\). Unlike the same-profile case, the two permutahedra can have different sizes, so \(p/q\) need not be \(\pm1\).

Write \(d=qk\). Then (6) in particular implies
\[
        (\mu_i/\mu_N)^d
                =(\lambda_{\pi(i)}/\lambda_{\pi(N)})^{pk}.
\tag{8}
\]
Center the alternate on the joint torus by removing its mean exponent monomial; the original is already centered. This leaves every spectral ratio intact and makes both determinants constant. After taking local analytic roots in (8), the centered alternative satisfies
\[
            \widetilde\mu_i^q=c(X)\xi_i\lambda_{\pi(i)}^p,\qquad \xi_i^k=1 .
\tag{9}
\]
Taking determinants shows \(c(X)^N\) is constant, hence \(c\) is constant on the germ and its analytic continuations. The \(pk\)-th powers of the literal branches are distinct generically by trace1005, and (8) gives a unique matching of alternate \(d\)-powered roots with these literal powers. Consequently continuing along a native monodromy loop sending any root label \(\pi(i)\) to \(\pi(j)\) sends the corresponding alternate branch to the uniquely matched branch \(j\). In (9) this forces \(\xi_i=\xi_j\). Such loops exist by transitivity, and can avoid extra alternate and powered collision divisors as in TRACE-1097. All \(\xi_i\) absorb into the common scalar. Restoring the mean phase on the auxiliary \(s\)-curve (unit modulus for real \(s\)) proves that for all real analytic parameters \(s\), and every \(m\ge1\),
\[
              |\operatorname{Tr}V(s)^{qm}|^2
                         =|\operatorname{Tr}U(s)^{|p|m}|^2 .
\tag{10}
\]
This is a spectral power identity forced by the one initial mixed charge relation, not assumed. It is the only projective inverse conclusion needed below.

## 3. Exclude every nontrivial actual combined alternative

Now specialize \(V\) to one genuine combined Galois/half-character choice. Its bare matrix is \(M_g\); the half shift only changes the kick coefficients. At \(s=0\), both original and alternate bare maps have Weyl permutation covariance. The bare intensity at any \(m\) equals the number of fixed Weyl labels, since conjugation permutes modular raw Weyls with no residual phase, and its Hilbert–Schmidt operator trace is the squared trace. For \(5\nmid m\), \(S^m-I\) is invertible, so \(|\operatorname{Tr} M_g^m|^2=1\) for all \(g\); for \(5\mid m\), every last-digit Weyl label \((N/41)w\), \(w\bmod41\), is fixed, giving intensity at least \(41^2\). Thus (10) at \(m=1,s=0\), with coprime \(p,q\), forces \(5\nmid p,q\): if exactly one were divisible by five the bare values could not coincide.

Differentiate (10) at \(m=1\), \(s=0\). Both clocks \(q,|p|\) are nonresonant. By the actual raw Weyl slope identity already derived for the literal combined family,
\[
 I'_{g,\epsilon,\eta,m}(0)
  =im\sum_j d_j(\epsilon,\eta)
     (\zeta^{g\kappa_mj}-\zeta^{-g\kappa_mj}),\qquad
\begin{array}{c|rrrrrrrr}
 j&1&2&71&72&97&98&127&128\\ \hline
 1000d_j&6(1-\epsilon)\eta&100\epsilon&3\eta&-50&6\epsilon\eta&900\epsilon&3\eta&-50
\end{array}
\]
with \(\kappa_m\) the Cayley unit. The original signs are \(1,1\). The union of the two signed coefficient supports contains at most 32 residues. A nonzero rational polynomial in \(X\) reduced below degree \(N\) and vanishing at a primitive \(41^n\)-th root must have at least 41 nonzero terms by the prime-power cyclotomic polynomial. Hence equality of the two numerical derivatives forces exact coefficient-array equality. Each individual array has distinct signed indices, and its largest coefficient in absolute value is respectively \(.9q\) and \(.9|p|\). Thus \(q=|p|\); coprimality gives \(q=|p|=1\).

The two slopes now agree at the same clock, which is impossible for a different combined choice: uniqueness of the signed magnitude-900 carrier forces the relative twist \(g=1\) or \(-1\) with matching or opposite \(\epsilon\); the fixed \(-50\) carrier at 72 rules out the negative case, and \(3\eta\) at 127 forces identical \(\eta\). Therefore (10) is incompatible with any nonoriginal alternative. This contradiction proves (1).

## 4. Exact product of late orbit laws

At fixed actual \(N,s_0\), choose projective coordinates \(\widehat\lambda=(\lambda_1/\lambda_N,\ldots,\lambda_{N-1}/\lambda_N)\) and likewise \(\widehat\mu\). A torus character of their joint integer-power orbit is a product of a native zero-sum integer charge and an alternate zero-sum integer charge. If the original charge is nonzero, it is nonconstant; (1) rules out an algebraic relation even with arbitrary alternate charge. Thus the annihilator of the joint cyclic orbit closure consists exactly of \(0\) in the original coordinates and annihilating characters of the alternate's own orbit closure. By character separation on tori this is the direct product of the original full torus and the alternate's own orbit closure. Cesàro averages along powers equal its Haar law by the finite geometric-series limit for every character, then by uniform trigonometric-polynomial approximation. It factors, so every pair of bounded continuous projective observables of these two matrices has independent late law. This holds also after any fixed positive clock decimation with the alternate's corresponding decimated orbit closure. The theorem does not assert joint independence of several alternatives simultaneously.

## 5. Dependencies and limits

New inputs developed separately in this research are full \(S_N\) monodromy with isolated actual wall, arbitrary native pattern irreducibility, elementary permutahedron/root-line rigidity, and the previous exact half/Galois slope calculation. Here the key additional mechanism is the Galois **intersection** argument: an arbitrary mixed charge relation would force the whole alternate splitting field to equal the native one, which supplies its full orbit-product irreducibility without hypothesizing alternate wall geometry. The normal subgroup fact for \(S_N\) is the standard simplicity consequence for \(A_N\), \(N\ge5\). No group classification beyond this is used. External analytic input is the algebraic linear independence in Lindemann–Weierstrass. The mean-kick monomial and true frequency basis are chosen on the joint torus including any needed denominator \(N\). No external priority assertion.

This is an exact all-profile, all-support statement for two specified spectral families. It does not bound small but nonzero mixed charge products, fix the value at start \(M=0\), relate the ordered late limit to the Heisenberg limit, prove any averaged-to-pinned comparison, or establish BGS/Sine2 universality.

