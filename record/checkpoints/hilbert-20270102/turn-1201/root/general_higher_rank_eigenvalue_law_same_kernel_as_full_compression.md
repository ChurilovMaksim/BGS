# The higher-rank compression eigenvalue LAW has exactly the full-matrix central kernel

This strengthens the preceding full-matrix aperture classification (d21ac37d): for arbitrary finite conjugacy-invariant input laws, the unordered **complex eigenvalue multiset** of one genuine Haar-oriented rank-\(r\) compression has exactly the same information about the original closed class law as its entire matrix. This refers to probability laws, not individual samples or matrix unitary equivalence. Without determinant data, the observable signatures are exactly \(\lambda_r\ge0\ge\lambda_{N-r+1}\) and all balanced degrees up to \(N-r\) are visible. With the single original determinant phase, observability is exactly \(\lambda_r\ge\lambda_{N-r+1}\), hence complete for \(r\le(N+1)/2\). Individual spectral completion fibres can still be strictly larger than the corresponding full-matrix fibres; the positive all-completion certificate for a matrix cannot be used unmodified on an eigenvalue-only sample.

## 1. Mixed Schur observables of a genuinely retained subspace

Let \(M=N-r\) and \(D=P_WU|_W\) for the Haar-uniform retained \(M\)-space \(W\). For any ordinary partition \(\alpha\) of length at most \(M\), let \(S_\alpha\mathbb C^N\) be its Schur functor with the unitary invariant inner product inherited from tensor powers, and \(P_\alpha(W)\) the orthogonal projection onto \(S_\alpha W\). For every \(U\), even if \(D\) is nonnormal or singular, the Schur polynomial on the unordered complex eigenvalues of \(D\) satisfies
\[
             s_\alpha(D)=\operatorname{Tr}[P_\alpha(W)\rho_\alpha(U)].
\tag{1}
\]
Indeed \(S_\alpha(P_W U|_W)\) is the corresponding compression of the Schur functor of \(U\), by functoriality on finite-dimensional maps. One may realize the Schur functor with a fixed orthogonal irreducible-slot projection commuting with all tensor powers of endomorphisms; restriction to \(W\) is then the same slot projection inside \(W^{\otimes|\alpha|}\). Its trace is the Schur polynomial on eigenvalues by triangularizing \(D\) and the standard weight expansion; the identity extends to every \(D\) by continuity (both sides polynomial in entries). In particular no diagonalizability or inverse of \(D\) is needed. The empty partition is the trivial one-dimensional factor.

Given \(\alpha,\beta\) with both lengths at most \(M\), and integer \(c\), consider the actual scalar observable
\[
        (\det U)^c\,s_\alpha(D)\,\overline{s_\beta(D)}
\tag{2}
\]
using determinant phase if \(c\ne0\). Its conditional expectation given any fixed \(U\) after Haar orientation is a finite **nonnegative coefficient** character combination. To see it, form the unitary tensor representation
\[
       V=S_\alpha\mathbb C^N\otimes \overline{S_\beta\mathbb C^N}
                                      \otimes(\det)^c
\]
and the orthogonal projection \(P=P_\alpha(W)\otimes\overline{P_\beta(W)}\otimes I\) in the corresponding space. By (1), (2) is \(\operatorname{Tr}(P\rho_V(U))\). Averaging \(P\) over unitary conjugation gives a positive block operator commuting with the representation. On an isotypic component \(V_\nu\otimes E_\nu\) it acts by \(I_{V_\nu}\otimes B_\nu\), with \(B_\nu\ge0\). Thus the averaged (2) is \(\sum_\nu b_\nu\chi_\nu(U)\) with \(b_\nu=\operatorname{Tr}B_\nu\ge0\); it is strictly positive in coefficient exactly when the projection's trace on the isotypic component is positive. These are known finite representation constants independent of the source.

## 2. The Cartan component is never annihilated by retained pure tensors

The tensor's highest weight is the Cartan sum of its factors, twisted by \(c\). Its multiplicity-one Cartan summand contains \(e_\alpha\otimes e_{\bar\beta}\) for nonzero highest weight vectors of the two factors. Importantly, the projection onto that summand of **any nonzero pure tensor** \(u\otimes v\) in the two factors is nonzero. Here is a direct proof. The two functions of \(g\in U(N)\),
\(\langle \rho_\alpha(g)e_\alpha,u\rangle\) and
\(\langle \overline{\rho_\beta}(g)e_{\bar\beta},v\rangle\),
are real-analytic and each is not identically zero by irreducibility. The connected real-analytic group \(U(N)\) has no interior zero set for a nonzero analytic function, so there is a \(g\) at which both factors are nonzero. Their product is the pairing of the transformed Cartan vector against \(u\otimes v\). The Cartan component is invariant, proving the assertion. This argument also covers one factor being trivial. Twisting by a determinant character merely multiplies that matrix coefficient by a unit scalar.

Since each \(S_\alpha W\) and \(S_\beta W\) is nonzero by the respective length bounds, the range of \(P\) contains a nonzero pure tensor. Therefore the coefficient of the highest Cartan character in (2) is strictly positive. In particular this still works when the two partition lengths together exceed \(M\) and a disjoint-coordinate highest-weight vector cannot fit inside \(W\); simply requiring such a vector would give a false extra invisibility condition.

## 3. Triangular recovery and no additional spectral-law kernel

Let \(\lambda\) obey the full-matrix visibility criterion proved in d21ac37d. Without determinant data set \(c=0\). With determinant phase choose an integer \(c\) in \([\lambda_{M+1},\lambda_r]\), possible precisely in the calibrated visibility region. The positive entries of \(\lambda-c\) give the partition \(\alpha\), and its negative entries with signs reversed and order reversed give \(\beta\). The chosen inequalities imply both lengths at most \(M\): at most \(M\) entries above \(c\), and at most \(M\) below \(c\). Their lengths together are at most \(N\) automatically. The Cartan sum in §2 is exactly \(\lambda\). All other occurring highest weights \(\nu\) have the same central sum and are strictly below \(\lambda\) in dominance order, by the usual highest-weight tensor product rule. This rule follows because every tensor weight is the sum of weights of the factors, each differing from its highest weight by a nonnegative integral combination of positive roots, and the Cartan highest-weight vector is unique up to scale.

There are only finitely many dominated integral signatures at a prescribed central sum: dominance bounds the first entry above and the last below, hence all entries within a finite interval. By the full-matrix kernel theorem, any coefficient in the averaged (2) on an invisible character is zero (the observable is itself a full-matrix observation test). The same holds after determinant calibration using the \(SU(r)\) criterion. Thus a triangular induction in the finite dominance downset of \(\lambda\) recovers its character expectation from the expectation of (2) and previously recovered strictly lower visible characters, dividing by the positive Cartan coefficient. The argument works independently for each signature and requires no uniform quantitative lower bound on that coefficient. Every test used is a function of the actual **complex compression eigenvalues only**, together with the recorded determinant when requested; no nonnormal eigenvectors or singular values are inserted.

The converse follows immediately because this eigenvalue multiset is a measurable function of the full observed matrix. Consequently exact equality of the observable central character integrals is equivalent to equality of the full compression-eigenvalue probability laws, with or without determinant calibration as stated. By the preceding theorem it is also equivalent to equality of the full compression-matrix data laws for conjugacy-invariant priors (or with genuinely Haar-oriented frames). The exact first blind degree and the explicit distinct projective probability priors constructed there thus remain sharp for spectral data. This does not claim that a single eigenvalue sample determines a higher-rank full matrix or its individual completion spectrum; nor does it supply a microscopic open-zero inverse, a dimension-uniform triangular condition number, or verification of the original deterministic cold BGS law.
