# Independent audit of the actual simultaneous Archimedean escape floor

Analytic PASS, frozen author source fea89b0ff2adadf3bd64f6b854f5ccc4a13d16ba0858a4f941204060d9cbaa7d.
Checked primary Roy, Theorem 1.1 in https://arxiv.org/pdf/1607.00579
and the native FM-011 proof, especially its equations (4)--(7) and the
coefficient-field norm, as well as native nonvanishing from 99df4056….

* Intensities at the multivariate algebraic torus are forward trace times
  true inverse trace, not an informal conjugate at a general complex
  argument. Each inverse factor is M^-1 times P_j, with negative
  monomial exponent. The ordinary unit torus gives exactly squared
  magnitudes under every coefficient embedding. Projectors remain
  orthogonal: the abelian initial field embedding commutes with complex
  conjugation and all generator root embeddings are real; Lagrange
  interpolation of the embedded Hermitian generator gives its Hermitian
  spectral projectors. Cyclotomic Fourier modulus and the possible common
  square-root sign preserve metaplectic unitarity.
* N^4 D and N^4 V integer weights are correct. Every word contributing to
  the degree-d G product has at most (7N/2)d <=N(N-1) forward/inverse
  factors for d<=N/8. This word count, not the Laurent exponent after
  cancellation, clears each denominator. K M^-1 P_j is the adjoint of
  K P_j M and is an algebraic integer matrix. The sup norm of sigma G is
  at most (d+1)^2*2^(N^2/8)*(17N^5)^d <=2^J since 17N^5<=2^N for
  N>=41, comparison persists by ratios. There are <(2N^2)^N integer
  exponent vectors. Scaling by K^J before field norm is essential.
* After torus substitution collisions can occur; 99df4056… ensures
  nonzero *actual evaluation* and thus the Laurent polynomial is nonzero.
  Conjugating only coefficients preserves each independent-unit-torus
  bound also when evaluated at the unchanged physical e^alpha. Their
  multiplicative product has integer coefficients after scaling/norm,
  with clearing monomial of modulus one at the physical point, degree
  <=2N d_* J Q_* and l1 height <=H_*. The identity-embedding contribution
  K^J G and all the remaining upper bounds yield the stated last
  J d_* log(2K_*) loss, with slack.
* r independent algebraic exponents satisfy genuine common denominator
  q=800g*10^80, not the larger q_* as a presumed clearing integer. All
  conjugates bounded by 2N. Roy's bound uses S=6dr(r!)D; increasing
  the factors monotonically to the source's constants yields the claimed
  lower bound. The same huge H,D bound works for every polynomial floor;
  simultaneous nonvanishing is unconditional at this fixed algebraic
  native pin, and no union bound or Diophantine generic parameter is
  invoked. At d=0 the trivial integer lower bound is consistent. Taking
  P=Y and 3Y-8 gives the two displayed specific conclusions. Asymptotic
  log S*=O(N^2 log N) and double-exponential upper estimate on B_N
  are consistent, and produce no useful uniform plateau or its negation.
* The independent finite budget replay checks the rational scalar weight
  numerator formula, degree/height arithmetic and an elementary example
  why an upper bound on the common denominator is not a denominator.
