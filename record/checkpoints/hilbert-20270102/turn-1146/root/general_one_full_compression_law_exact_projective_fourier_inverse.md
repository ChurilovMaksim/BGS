# A single full passive spectrum law determines every finite projective closed spectral law: exact representation-theoretic inverse

This is a distributional, not pathwise, theorem. It complements the two-port exact sample reconstruction of the current companion, and TRACE2036's earlier weak-local recognition of Sine by a single open spectrum. At any finite \(N\ge2\), for an arbitrary closed spectral distribution with one uniform common rotation (or an arbitrary deterministic spectrum modulo rotation), the probability law of **one true complete rank-one compression spectrum with a genuine independent Haar port** determines the entire original closed spectral law modulo common rotation. No separation, simplicity, or conditioning of individual cofactor roots is required. More generally the exact observable and invisible irreducible character modes for a non-rotational conjugacy law are classified. We prove an exact \(L^2\) inverse spectrum under finite Haar comparison and a uniform bound in balanced sublinear degrees. This is not an inverse assertion from merely weak local convergence of strictly interior zeros.

## 1. Observable phase integration and the exact scalar multiplier

Let \(U\in U(N)\), let \(Q_v\) be the complete monic characteristic polynomial of the genuine compression to \(v^\perp\), including any zero or dark eigenvalues, and \(Q^*\) its degree-\((N-1)\) reversal. With \(p=P(0)\), TRACE2036 gives \(P=zQ+pQ^*\). For any phase \(a\in\mathbb T\) define the actual rank-one reflector \(R_v(a)=I+(a-1)vv^*\). Its left multiplication of \(U\) preserves the compression and replaces the determinant by \(a\det U\). Consequently all polynomials
\[
       P_b=zQ+bQ^*,\qquad |b|=1,
\tag{1}
\]
are genuine closed polynomials of that actual one-port phase orbit. This statement remains true at dark or repeated eigenvalues and does not rely on inverting an arbitrary nonunitary input. For an irreducible unitary representation \(\rho_\lambda\) of \(U(N)\), signature \(\lambda_1\ge\cdots\ge\lambda_N\) integral, its character \(\chi_\lambda\) and dimension \(d_\lambda\), form the measurable bounded function
\[
       F_\lambda(Q)=\int_{\mathbb T}
          \chi_\lambda(\operatorname{roots}(zQ+bQ^*))\,db .
\tag{2}
\]
The integrand is the character of a diagonal unitary with those unordered eigenvalues. Phase integration is not a phase-annealing claim about the original source; it defines an observable of the single realized open spectrum.

For the subgroup \(H=\{\operatorname{diag}(a,1,\dots,1):|a|=1\}\) let \(E_\lambda=\int_H\rho_\lambda(h)\,dh\), the orthogonal projection onto its invariant space. The Haar-random unit vector \(v\) is the conjugation of the first basis vector by a Haar unitary. By (1), Schur's lemma and normalization,
\[
 \mathbb E_v F_\lambda(Q_v)
 =\operatorname{Tr}\left(\mathbb E_g[\rho_\lambda(g)E_\lambda\rho_\lambda(g)^*]\rho_\lambda(U)\right)
 =a_\lambda\chi_\lambda(U),\quad
 a_\lambda=\frac{\dim V_\lambda^H}{d_\lambda}.
\tag{3}
\]
This is exact for every prescribed \(U\), not only after averaging it over Haar. No independence of different spectral weights beyond the actual Haar direction is stipulated.

## 2. Observable modes and the classification of the kernel

By the ordinary type-A interlacing branching identity,
\[
 \chi_\lambda(z_1,\ldots,z_{N-1},a)
   =\sum_{\lambda_1\ge\mu_1\ge\lambda_2\ge\cdots\ge\mu_{N-1}\ge\lambda_N}
      \chi_\mu(z_1,\ldots,z_{N-1})a^{|\lambda|-|\mu|}.
\tag{4}
\]
Here \(|\lambda|=\sum_j\lambda_j\) is the signed sum, including negative entries; the formula for integer signatures follows by determinant twist from the ordinary Schur branching identity. See Borodin–Olshanski, *The boundary of the Gelfand–Tsetlin graph: a new approach*, Adv. Math. 230 (2012), 1738–1779, §2.3 finite branching rule (preprint https://bibos.math.uni-bielefeld.de/preprints/11-10-391.pdf). Thus
\[
      d_\lambda a_\lambda=
            \sum_{\mu\prec\lambda,\,|\mu|=|\lambda|}d_\mu.
\tag{5}
\]
The integer sums \(|\mu|\) run through every integer in \([|\lambda|-\lambda_1,|\lambda|-\lambda_N]\): the intervals for the entries of \(\mu\) are independent, and their sumset is the full integer interval; the descending order is automatic from interlacing. Since each dimension is positive, \(a_\lambda>0\) **if and only if** \(\lambda_1\ge0\ge\lambda_N\). In particular all characters with zero central charge \(|\lambda|=0\) have a strictly positive multiplier. This proves identifiability of the projective class law: central characters linearly span the symmetric Laurent polynomials by the irreducible character basis, which are uniformly dense in continuous class functions by Stone–Weierstrass. Averaging over common rotation retains precisely the characters with zero central sum. A closed rotation-invariant class law is therefore determined by its \(F_\lambda\) expectations divided by \(a_\lambda\). This is compatible with an individual complete compression not determining the original relative gaps; it uses the full observable probability law.

For a general central probability law, its observed open law depends exactly on the observable character modes. To verify the converse kernel assertion, let \(U\) be Haar with a fixed vector \(e_1\) and \(Q\) its compression spectrum. The phase \(p=P(0)\) is conditionally uniform given \(Q\): left multiplication by \(R_{e_1}(a)\) preserves Haar and \(Q\), and hence all nonconstant conditional phase Fourier coefficients vanish. By (1) the conditional expectation of the closed character given \(Q\) is exactly \(F_\lambda\). If \(a_\lambda=0\), \(E_\lambda=0\) and the phase integral vanishes identically on every actual \(Q\). For any continuous function \(g(Q)\), averaging \(g(Q_v(U))\) over the independent port gives a continuous class function \(G(U)\). Its Haar inner product with \(\chi_\lambda\) is zero for invisible modes, by the conditional Haar identity and conjugation invariance. To upgrade this to arbitrary singular source laws, use a central heat or other positive central approximate identity on \(U(N)\); smooth \(G\) uniformly by convolution and its Fourier series converges uniformly after a fixed positive time (or use finite character polynomial approximate identities from Peter–Weyl). Convolution leaves the zero coefficients zero. Thus \(G\) can be uniformly approximated by finite sums of observable characters. Equality of all observable character integrals implies equality of open laws, by testing all continuous \(g\) on the compact space of complete eigenvalue multisets in the closed disk. The invisible set is exactly the signatures lying entirely strictly above or entirely strictly below zero. For example Haar densities \(1\pm \epsilon\Re\det U\) (\(0<\epsilon<1\)) are positive distinct central laws with identical complete compression spectra, and projectively identical closed laws.

## 3. Exact singular values and stable sublinear degree comparison

With Haar reference \(U\) and the fixed port above, define \(T f=\mathbb E[f(U)\mid Q]\) on the central \(L^2(U(N),dU)\) space. By (2), \(T\chi_\lambda=F_\lambda\). Matrix-coefficient orthogonality (or (3) and conjugation invariance) gives
\[
       \langle F_\lambda,F_\nu\rangle_{L^2(Q)}
             =\delta_{\lambda\nu}a_\lambda .
\tag{6}
\]
Indeed \(\langle Tf,Tg\rangle=\langle f,Tg\rangle\), and averaging the port before computing the central inner product replaces \(T\chi_\nu\) by \(a_\nu\chi_\nu(U)\). Thus \(T^*T\) is diagonal in this complete orthonormal central character basis, with eigenvalues \(a_\lambda\); the exact nonzero singular values are \(\sqrt{a_\lambda}\). For a finite character combination \(f=\sum c_\lambda\chi_\lambda\) of observable modes, the unbiased single-open-spectrum estimator
\[
                 \widehat f(Q)=\sum_\lambda c_\lambda F_\lambda(Q)/a_\lambda
\tag{7}
\]
has conditional expected value \(f(U)\) for every \(U\), and Haar-reference squared norm \(\sum_\lambda |c_\lambda|^2/a_\lambda\). No other square-integrable function of \(Q\) unbiased against every closed conjugacy class has a smaller Haar norm: its inner product against \(F_\lambda\) must equal \(c_\lambda\) (with the same convention for the complex inner product), so its projection onto the span of the orthogonal functions (6) is (7). This is a minimum reference variance, not a uniform-in-source variance bound.

For any zero-central-charge signature let \(k=\sum_{\lambda_j>0}\lambda_j=-\sum_{\lambda_j<0}\lambda_j\). The representation is a subrepresentation of \((\mathbb C^N)^{\otimes k}\otimes (\overline{\mathbb C^N})^{\otimes k}\): choose the positive and negative Schur components and their tensor highest-weight vector, which yields the stated highest weight (zeros in between allowed). All its torus weights have total absolute coordinate magnitude at most \(2k\) by the displayed tensor, and their multiplicities are permutation invariant by Weyl symmetry. Under the dimension-normalized weight law, the fraction with last coordinate nonzero is at most \(\mathbb E[\#\{j:w_j\ne0\}]/N\le2k/N\). This proves
\[
                  a_\lambda\ge 1-2k/N.
\tag{8}
\]
Therefore for every fixed \(0<\alpha<1/2\), (7) for any combination with \(k\le\alpha N\) costs at most \((1-2\alpha)^{-1}\) its closed Haar-reference \(L^2\) norm squared. The operator bound is nonasymptotic, uniform over the entire indicated band, and applies to moving combinations and arbitrarily high dimensions. For \(k=o(N)\) there is no asymptotic reference \(L^2\) loss. It does not by itself control the band \(m/N\in[1.25,1.75]\) of the native canonical variance: extending (8) or exploiting its actual character support remains a separate problem. Nor is the convergence of these finite full-spectrum statistics on the native matrix supplied by a local zero-process hypothesis. The exact finite injectivity supplies a new representation-theoretic route for passive spectral inverse problems, not the desired cold Sine law itself.
