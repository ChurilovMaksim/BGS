# Exact higher-rank aperture law kernel and restoration by one determinant phase

The special rank-one property in the earlier passive Fourier inverse is genuine. For rank \(r\ge2\), even the **entire matrix** of a true Haar-oriented compression, rather than only its eigenvalues, need not identify the original finite *projective spectral law*. We classify every invisible central irreducible mode exactly. Remarkably, supplying one determinant phase restores complete distributional identifiability for every \(r\le (N+1)/2\). This is an exact finite group-theoretic theorem with arbitrary singular source laws, all multiplicities and noncyclic cases. It is not a negative result about the weak local BGS law, and it does not contradict a positive all-completion certificate for a particular target.

## 1. The completion fibre is exactly a two-sided subgroup orbit

Let \(U\in U(N)\), lose a prescribed \(r\)-dimensional subspace, \(1\le r<N\), and record the full remaining block \(D\) in orthonormal coordinates on its complement. In a compatible basis
\[
           U=\begin{pmatrix}X&B\\C&D\end{pmatrix}.
\]
Suppose \(U'\) has the same observed block \(D\) and its top-right block is \(B'\). Since \(B^*B=B'^*B'=I-D^*D\), the map \(Bw\mapsto B'w\) is a well-defined isometry between their ranges. Extend it to \(L\in U(r)\), including when the rank defect is smaller than \(r\). Now \(U'\) and \(\operatorname{diag}(L,I)U\) coincide on the retained input space. Being unitary, they differ on the right by some \(\operatorname{diag}(R,I)\), \(R\in U(r)\). Conversely all such two-sided operations preserve \(D\). Put \(H=\operatorname{diag}(U(r),I)\); the completion fibre is precisely \(HUH\). As eigenvalue multisets are unchanged by cyclic similarity, spectra of \(h_1 U h_2\) are the same as those of \(h_2h_1 U\), not necessarily the same matrix. If the determinant \(p=\det U\) is also recorded, then \(\det(h_2h_1)=1\) and the set of compatible spectra is exactly that of \(H_0U\), \(H_0=\operatorname{diag}(SU(r),I)\). This determinant restriction does not assert that the whole matrix fibre is merely a left orbit.

For any continuous central function \(f\), averaging \(f(hU)\) over \(H\) is constant on the completion fibre, hence is a well-defined continuous function of \(D\) on the compact image of the matrix observation. Averaging over \(H_0\) similarly defines a continuous function of \((D,p)\): if \(U'=h_1Uh_2\) and \(\det h_1h_2=1\), cyclic similarity turns \(f(hU')\) into \(f(h_2 h h_1 U)\), and \(h\mapsto h_2 h h_1\) is a Haar-preserving map of \(H_0\) onto itself (an inner automorphism followed by translation).

## 2. Observable characters and exact obstruction

Let \(\chi_\lambda\) be the irreducible unitary character of integral highest weight \(\lambda_1\ge\cdots\ge\lambda_N\), dimension \(d_\lambda\). Write \(G=H\) or \(H_0\) according to the observation. The explicit function \(F_{\lambda,G}\) of the observed full remaining matrix, with determinant if specified, is the average of \(\chi_\lambda(hU)\) over \(G\). For any prescribed \(U\), observing the true block in a Haar-oriented orthogonal decomposition and then taking expectation gives
\[
        \mathbb E_{\rm Haar\,frame}F_{\lambda,G}
         = a_{\lambda,G}\chi_\lambda(U),\qquad
        a_{\lambda,G}=\frac{\dim V_\lambda^G}{d_\lambda}.
\tag{1}
\]
Indeed average the subgroup projection \(\int_G\rho_\lambda(h)dh\) over all unitary conjugations and use Schur's lemma. Frame coordinates only change the observed block by basis conjugacy, which leaves this function invariant. With Haar \(U\) and fixed observation subspace, invariance under left \(G\) and the fibre computation similarly show that \(F_{\lambda,G}\) is the true conditional expectation of \(\chi_\lambda\) given the observed data. In particular for \(a_{\lambda,G}=0\) it vanishes identically.

For completeness, the full observable probability law depends on exactly the character integrals with \(a_{\lambda,G}>0\), not merely in one direction. For a continuous function of the observation, its expectation over the Haar frame gives a continuous central function of \(U\). Haar inner products with the invisible characters vanish by the conditional expectation identity above. Such central functions can be uniformly approximated by finite sums of their nonzero character modes: convolution with central finite Fourier approximate identities from Peter–Weyl, or central heat regularization followed by the absolutely convergent character series, preserves all zero coefficients and approximates uniformly. Therefore equality of the observable character integrals implies equality of the full observation law, even for non-densitized or singular priors. Conversely (1) recovers each observable integral. This is the same exact observation-operator mechanism as for rank one, now with the true full matrix fibre.

## 3. Complete integer criterion for \(U(r)\) and \(SU(r)\)

Restrict the representation along \(U(N)\supset U(N-1)\supset\cdots\supset U(r)\). The ordinary Gelfand–Tsetlin character branching rule, Borodin–Olshanski §2.3 in *The boundary of the Gelfand–Tsetlin graph: a new approach*, Adv. Math. 230 (2012), 1738–1779, gives a positive multiplicity for exactly those rows of length \(r\) attainable by successive integer interlacing. For a constant bottom row \((c,\ldots,c)\), \(c\in\mathbb Z\), attainability is precisely
\[
                  \lambda_r\ge c\ge \lambda_{N-r+1}.
\tag{2}
\]
Necessity follows by iterating the interlacing inequalities along the left and right diagonals. Sufficiency has a direct elementary construction: at each row of length \(s>r\) replace each adjacent interval \([\lambda_{j+1},\lambda_j]\) by its point closest to \(c\) (clamp \(c\) to that interval). This produces a descending integer row of length \(s-1\) interlacing the former row. If the former row satisfied the inequalities at indices \(r,s-r+1\), the shorter row satisfies them at indices \(r,s-r\): the upper endpoint of the former \(r\)-interval is at least \(c\), the lower endpoint of interval \(s-r\) is at most \(c\). Induct down to length \(r\), where both endpoints force every entry equal to \(c\). No asymptotic branching approximation is used.

Trivial \(U(r)\) representation is exactly \(c=0\). A \(U(r)\) irrep is trivial on \(SU(r)\) exactly when its row is constant (a determinant character). Hence
\[
 a_{\lambda,H}>0\ \Longleftrightarrow\ 
                  \lambda_r\ge0\ge\lambda_{N-r+1},\qquad
 a_{\lambda,H_0}>0\ \Longleftrightarrow\ 
                  \lambda_r\ge\lambda_{N-r+1}.
\tag{3}
\]
The entire rank-one Fourier inverse is the \(r=1\) case of the first formula; the determinant-calibrated second formula is then automatic.

Thus for \(r\le (N+1)/2\), recording the full compression matrix **and** the determinant phase gives every irreducible central character, so determines the entire finite closed conjugacy-class law. This requires neither a common-rotation hypothesis nor simplicity. For \(r>(N+1)/2\), strictly descending balanced signatures already violate the second inequality; nontrivial invisible modes exist even with the phase. The statement concerns a full compression matrix, not a higher-rank list of nonnormal eigenvalues; such a list may throw away more information.

## 4. Explicit projective counterexamples, and the precise first invisible degree

Without the determinant phase, for every \(2\le r<N\) there is an invisible balanced representation. Let \(k=N-r+1\), and choose
\[
            \lambda=(k,\underbrace{0,\ldots,0}_{r-2},
                       \underbrace{-1,\ldots,-1}_{k}).
\]
Its entries sum to zero, \(\lambda_r=-1\), so (3) makes it invisible. Under Haar reference set two probability densities
\[
                1+\epsilon\,\Re\chi_\lambda/d_\lambda,\qquad
                1-\epsilon\,\Re\chi_\lambda/d_\lambda,\qquad 0<\epsilon<1.
\tag{4}
\]
They integrate to one by character orthogonality, are strictly positive, and are conjugation- and common-rotation-invariant. They are distinct since the continuous real part is positive at the identity, and they have identical full rank-\(r\) compression matrix laws since the character and its conjugate are invisible. Their projective closed spectral laws are distinct (the distinguishing test is itself projective). This falsifies a universal higher-rank extension of rank-one **law** injectivity even allowing full nonnormal matrix data. It does not assert that two prescribed deterministic spectra have identical observation distributions, or that the two priors have different microscopic limits along a growing tower.

More generally, on the balanced sector \(k(\lambda)=\sum_{\lambda_i>0}\lambda_i\). If the first inequality of (3) fails on the left, at least \(N-r+1\) entries are strictly negative integers; if it fails on the right, at least \(N-r+1\) are strictly positive. In either case \(k(\lambda)\ge N-r+1\). The choice above attains this bound. Hence all balanced irreducibles with \(k\le N-r\) are identifiable, while the first blind degree is exactly \(N-r+1\). This is a sharp algebraic threshold, not a quantitative condition number below it. In particular at fixed rank two it already occurs at \(k=N-1\), within the scale relevant to Heisenberg frequencies. The determinant phase resolves all these invisible modes for \(r\le(N+1)/2\), but (3) alone gives no dimension-uniform inverse multiplier bound.

The positive all-completion certificate of the parallel spectral work is different: relative to CUE all feasible spectra can have a small prescribed diagnostic even if a general law cannot be identified. No result here implies success or failure of the original fixed nonlinear BGS spectrum.
