# Arbitrary signed-profile one-product inverse rigidity via native symmetric monodromy and permutahedra

**Registry:** BGS-TRACE-1744. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**New scoped theorem.** This is an exact spectral reconstruction statement for matching charge multiplicity patterns. It uses the full symmetric secular monodromy of native-full-symmetric-wall.md and the exact native projective phase independence TRACE-1005. It makes no quantitative approximate-relation or Heisenberg-time claim.

Let \(N=41^n,n\ge1\) be in the actual native toric certificate range, \(U(s)=e^{isA_N}M_N\) the literal family, and \(V(s)=e^{isA'}M'\) any other algebraic-entry Hermitian kick and algebraic-entry unitary bare matrix of the same size. Fix a **nonconstant** integer vector \(u=(u_1,\ldots,u_N)\), with arbitrary signs and multiplicities. Call its permutation orbit \({\cal O}(u)\). At a nonzero real algebraic \(s_0\), suppose just one product in the literal signed-charge orbit and one in the alternate orbit agree up to a nonzero algebraic multiplier:
\[
       \prod_i \mu_i(s_0)^{w_i}
          =\omega\,\prod_i\lambda_i(s_0)^{v_i},
             \qquad v,w\in{\cal O}(u),\quad
             \omega\in\overline{\mathbb Q}^{\times}.
\tag{1}
\]
Then the full analytic projective spectra agree or are inversions. More precisely some fixed \(\sigma\in\{+1,-1\}\) and constant \(c_0\ne0\) satisfy
\[
 \operatorname{spec}V(s)
       =c_0 \exp\!\left(is\,\frac{\operatorname{Tr}A'
                                    -\sigma\operatorname{Tr}A_N}{N}\right)
                 \operatorname{spec}U(s)^\sigma
       \quad\text{for all auxiliary complex }s.
\tag{2}
\]
Consequently the two trace-intensity functions coincide for **every** clock on the real \(s\)-axis. If the centered profile \(u-\bar u\mathbf1\) is not invariant as a multiset under sign reversal, only \(\sigma=+1\) is possible. If \(\sum_i u_i=0\), necessarily \(\omega=1\).

**Application to the actual four boundary characters and all Galois twists.** For every nonoriginal combined choice of cyclotomic substitution \(g\in(\mathbb Z/N)^\times\) and actual half-lattice one-step boundary translation \(a\in(\frac12\mathbb Z/\mathbb Z)^2\), for every **nonconstant** profile \(u\) and every nonzero real algebraic \(s\), every ratio of an alternate pattern-product to a literal pattern-product of the **same multiplicity pattern** is transcendental. This holds for unbounded order, support and integer coefficients at every fixed dimension, not only paired gaps or distinct-label quartets. The two branches may use any distinct permutations of the common profile. It is not a claim for differing multiplicity patterns or approximate equalities.

## 1. One product forces full orbit-product equality

Form a common algebraic phase torus with true eigenvalue frequencies of both kicks in an integral basis representation, as in TRACE-1097. Clear also the denominator \(N\) so the alternate mean kick frequency is represented by an integral vector \(b_0\) (a finite étale power change, under which the full native \(S_N\) monodromy remains true). Use algebraic secular families \({\cal U}(X),{\cal V}(X)\). On the common torus the polynomial
\[
 F_{U,u}(X,z)=\prod_{v\in{\cal O}(u)}
        \left(z-\lambda(X)^v\right)
\tag{3}
\]
is irreducible of degree \(D=|{\cal O}(u)|\) by full symmetric monodromy and exact charge independence, as proved in native-full-symmetric-wall.md. Its coefficients are Laurent-polynomial in the torus coordinates over \(\overline{\mathbb Q}\): factoring a common minimum exponent in every product leaves ordinary symmetric polynomials in the secular roots times a determinant power; the determinant is a nonzero algebraic constant times a torus monomial. The corresponding alternate polynomial is monic of the same degree, regardless of spectral multiplicities.

At \(X_k=e^{is_0 b_k}\), equation (1) makes the resultant of (3) and \(\omega^{-D}F_{V,u}(X,\omega z)\) vanish. The coordinates are algebraically independent by [Lindemann–Weierstrass](https://arxiv.org/abs/2306.14352). Hence the resultant vanishes identically; irreducibility, equal degree and monicity give the polynomial identity
\[
                   F_{V,u}(X,z)=\omega^D F_{U,u}(X,z/\omega).
\tag{4}
\]
At the actual physical \(s_*=N10^{-80}\), the original orbit-product roots are all distinct: any equality of two distinct permuted patterns would be a zero-sum algebraic charge relation violating TRACE-1005. By (4) the alternate products are also all distinct there, and every alternate eigenvalue is simple there (otherwise exchanging two different exponents between two coincident eigenvalues yields a repeated product). Thus use local analytic branch germs at this torus point and a unique bijection of charge patterns \(\rho:{\cal O}(u)\to{\cal O}(u)\) such that
\[
                         \mu^v=\omega\lambda^{\rho(v)} .
\tag{5}
\]
All branch functions here can be taken on a small regular neighborhood, so no numerical sorting or arbitrary discontinuous matching enters.

## 2. Extract a linear automorphism of the native charge lattice

Let \(L=\{z\in\mathbb Z^N:\sum_i z_i=0\}\), \(V_0=L\otimes\mathbb R\). Whenever \(\lambda^{z}\) is algebraic at \(s_*\) for \(z\in L\), TRACE-1005 says \(z=0\); thus the map \(z\mapsto\lambda^z\) on this lattice is injective, also as local analytic functions. Put \(d=\gcd\{u_i-u_j:i,j\}>0\).

For each \(k<N\), assign two distinct profile values \(r,t\) to coordinates \(k,N\), and compare that pattern against the pattern with those two entries swapped. By (5) the quotient \((\mu_k/\mu_N)^{r-t}\) equals \(\lambda^z\) for some \(z\in L\); the common \(\omega\) cancels. Bézout using the finitely many distinct profile differences gives
\[
                    (\mu_k/\mu_N)^d=\lambda^{z_k},\quad z_k\in L.
\tag{6}
\]
This construction works for any nonconstant profile, including when all exponents lie in one congruence class modulo \(d\). Define a linear map \(F:V_0\to V_0\) by \(F(e_k-e_N)=z_k/d\). For any pattern difference \(v-v_0\in L\), (6) gives \((\mu^{v-v_0})^d=\lambda^{dF(v-v_0)}\). On the other hand (5) gives \((\mu^{v-v_0})^d=\lambda^{d(\rho(v)-\rho(v_0))}\). Injectivity of the native zero-sum charge map forces
\[
                  F(v-v_0)=\rho(v)-\rho(v_0).
\tag{7}
\]
The affine map \(T(v)=\rho(v_0)+F(v-v_0)\) therefore permutes the actual finite set \({\cal O}(u)\). Its centroid \(\bar u\mathbf1\) is fixed. Pattern differences span \(V_0\): choose any coordinates \(i\ne j\), place distinct profile values there and swap them, giving a nonzero multiple of \(e_i-e_j\). Therefore the centered permutahedron
\[
 P=\operatorname{conv}\{v-\bar u\mathbf1:v\in{\cal O}(u)\}
 \subset V_0
\]
is full dimensional in \(V_0\), and \(F(P)=P\) implies \(F\) is invertible there.

## 3. Elementary root-line rigidity of every nonconstant permutahedron

We give the complete needed geometric argument, with \(N\ge5\) (here \(N\ge41\)); no external polytope automorphism classification is needed.

An exposed face of \(P\) maximizing a linear functional is described by sorting its weights. Assign the sorted profile components in the same order as the sorted weights, by the rearrangement inequality. Within each equal-weight block one can permute the assigned profile values arbitrarily, and different blocks vary independently. Thus the face is a Cartesian product in independent coordinate blocks of the smaller corresponding permutahedra. A size-\(k\) block with nonconstant assigned values has affine dimension \(k-1\), by the same two-coordinate swap span argument; a constant block contributes dimension zero. Hence every one-dimensional face has precisely one size-two nonconstant block, with edge direction \(\mathbb R(e_i-e_j)\). Conversely every such direction occurs, by choosing the tied pair to receive two unequal adjacent values in the sorted profile and making all other weights strictly ordered. All edge directions are therefore exactly these root lines.

An invertible map preserving \(P\) permutes this root-line set. Two distinct root lines span a plane containing a third root line if and only if their unordered edges in the complete graph \(K_N\) share an endpoint. If disjoint, any combination with both coefficients nonzero has four nonzero coordinates and cannot be a root; if incident, their span contains the third edge of the triangle. Thus the line permutation preserves adjacency of the edges in the line graph of \(K_N\). Pairwise incident edges of size at least four must share a common vertex: if three form a triangle with no common vertex, no fourth distinct edge meets all three. The maximal cliques of size \(N-1>3\) are precisely the full vertex-stars. Their permutation induces a permutation \(\pi\) of the native vertices, and an individual edge is the intersection of its two vertex-stars. Hence the root-line permutation is the coordinate permutation \(P_\pi\).

After composing \(F\) with the inverse coordinate permutation, it fixes every root line. In particular it acts by a scalar \(c_i\ne0\) on each basis vector \(e_i-e_N\). Preservation of the line of \(e_i-e_j=(e_i-e_N)-(e_j-e_N)\) forces \(c_i=c_j\) for every \(i,j<N\). Thus the original \(F=c P_\pi\). As the centered bounded full-dimensional nonzero polytope \(P\) is invariant under \(P_\pi\) and \(cP=P\), its maximal Euclidean norm gives \(|c|=1\). On the real subspace, \(c=\sigma\in\{1,-1\}\). A negative sign requires the centered profile multiset to be sign-symmetric, since the finite permutation orbit itself is preserved. This proves the claimed projective permutation/reflection geometry with no assumptions about strictly ordered distinct profile entries.

Using (6), the conclusion is
\[
       (\mu_i/\mu_N)^d
         =(\lambda_{\pi(i)}/\lambda_{\pi(N)})^{\sigma d}
         \quad\text{on the local analytic germ}.
\tag{8}
\]
At this point individual \(d\)-th root phases could in principle be different, especially for profiles divisible by some integer. The next step is essential for the arbitrary-profile assertion.

## 4. Remove the individual root phases by full native monodromy

Center the alternate matrix on the joint torus by the monomial \(X^{-b_0}\); this is its mean-kick removal and a harmless common scalar on every eigenspace. Denote the centered roots by \(\widetilde\mu_i\). Both determinants \(\det{\cal U}\) and \(\det\widetilde{\cal V}\) are constant nonzero algebraic numbers because both kicks are centered. Centering does not change any root quotient in (8).

By (8) there are local root labels with
\[
              \widetilde\mu_i(X)=c(X)\xi_i\lambda_{\pi(i)}(X)^\sigma ,
                   \qquad \xi_i^d=1,
\tag{9}
\]
where the root phases \(\xi_i\) are locally constant. Taking the determinant in (9) makes \(c(X)^N\) a fixed nonzero constant, so \(c(X)\) itself is locally constant and remains the same under continuation. Also the original powers \(\lambda_i^{\sigma d}\) are distinct generically (and at \(s_*\)), by TRACE-1005. Thus the correspondence between \(\widetilde\mu_i^d\) and \(c^d\lambda_{\pi(i)}^{\sigma d}\) is unique on the regular locus. Along any monodromy loop taking original label \(\pi(i)\) to label \(\pi(j)\), continuation of (9) sends the corresponding alternate branch to \(c\xi_i\lambda_{\pi(j)}^\sigma\). By uniqueness of the powered matching it must be the alternate branch \(j\), forcing \(\xi_i=\xi_j\). Such loops exist by transitivity of the native full symmetric monodromy on the enlarged joint torus. The regular locus can exclude both actual and alternate discriminants and powered collision divisors: removing extra complex hypersurfaces from the original path space does not prevent realization of its monodromy loops, since paths can be perturbed away from these real-codimension-two sets, exactly as in TRACE-1097. Therefore all individual root phases in (9) coincide, and absorb into \(c\).

Return the common mean-kick scalar of the alternate on the \(s\)-curve. This proves (2) locally and hence globally in \(s\) by analyticity of the unordered secular coefficients. Both Floquet matrices are unitary on the real axis, so the scalar has modulus one there and the entire analytic trace-intensity families agree on the real axis. If \(\sum_i u_i=0\), the common scalar cancels in every pattern product; the reflected case has the same pattern orbit because that case required centered sign symmetry. Thus (4) reduces to invariance of the literal orbit-product multiset under \(\omega\). Its distinct elements cannot have a nontrivial algebraic ratio by TRACE-1005, so \(\omega=1\). This finishes the inverse theorem, including divided profiles and arbitrary order.

## 5. Application and boundaries

The exact nonresonant first-response formula in half-character-deck-rigidity.md §§2–3 and single-root-projective-rigidity.md shows that any nonoriginal combined Galois/half-character choice has different analytic intensity slope at every \(5\nmid m\). The signed support difference has at most 32 residues, below 41, and its unique magnitude-900 coefficient at \(\pm98g\kappa_m\), fixed coefficient at \(72g\kappa_m\), and signed coefficient at \(127g\kappa_m\) force identical \(g,\epsilon,\eta\) if the slopes coincide. Consequently (1) is impossible for every other combined choice, regardless of whether \(d\) is divisible by 41 or 5 or any other integer: §4 used monodromy, not a differentiation at a resonant decimation.

The theorem only compares the **same** profile of integer charges, not arbitrary multiplicative combinations with different ordered-charge multiplicity patterns. It does not show two different asymptotic limiting spectral measures or provide any quantitative estimate of near-coincidences. Standard rearrangement and elementary line-graph arguments in §3 are included in full; the actual native analytic input is the full symmetric monodromy implication of the isolated wall and TRACE-1005 exact charge independence. External theorem used to move the single-product identity is Lindemann–Weierstrass. No literature priority assertion, approximate inverse spectral stability, or complete Lean formalization is made.

