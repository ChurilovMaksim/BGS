# Independent audit of fixed-support calibrated one-step inverse rigidity

**Audited SHA:** 2c06595060238275bd9e65661e402d2b8709e31f5ca8fd7417d87a89094b1917, native-one-step-calibrated-inverse.md. **Verdict: PASS.** This is an exact one-step common-cover inverse theorem conditional on *complete operator-valued* four moments, with the dimension-free approximate Hausdorff comparison and small-kick stability stated in the draft. It is not a reconstruction from scalar trace moments or long-clock deck means. I found no flaw in algebraic projective exponentiation injection, support extraction, the atom-selection argument, or numerical constants. The following independently checks all requested interfaces.

## 1. Exact fibre, actual support and calibration

\(R-I=2\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)\), inner determinant \(-1\), so its torus kernel is exactly the four half-periods. Common-cover return at \(m=1,h=0\) has closing identity and exactly equal weights \(1/4\). This is the actual ordinary Weyl cover of TRACE-522, not an auxiliary random-walk law.

I independently reconstructed the actual symbol from [TRACE-826 §1 raw model dictionary](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md) in exact Gaussian rational arithmetic. Conversion of raw to ordinary Weyls multiplies coefficients by \((-1)^{k\ell}\), so in the \(p\)-hopping term use \(r(q+1/2)\). The centered symbol has exactly 32 nonzero Fourier coefficients, every one in \(|k|\le9,|\ell|\le1\), and no constant coefficient. Distinct indices cannot alias modulo \(N\ge41\) (maximal coordinate differences 18 and 2, both strictly below 41). No nonzero support index aliases zero. For general fixed finite support the assumed sufficiently large odd N nonalias condition is necessary and sufficient for this extraction.

The exact complex axis calibrations in these conventions are
\[
           g_{(1,0)}=\frac1{20}-\frac{i}{200},
          \qquad
           g_{(0,1)}=\frac{-3-4i}{1000}.
\]
The real parts \(1/20,-3/1000\) in the draft are therefore correct, and both coefficients nonzero. The horizontal sine contribution is \(-i/200\) from \(r_0=1,r_2=0\); the vertical coefficient follows from \(r_0=1\) and \(e^{-i\alpha}=(-3-4i)/5\). Their parities span \(\mathbb F_2^2\). Thus a half shift preserving both exact complex coefficients must have both half-period signs plus one. I recommend citing TRACE-826 §1 directly beside these values (or include the full complex expressions above); that is an editorial addition, not a mathematical correction.

## 2. Four complete moments and projective injection

Ad(U) acts orthogonally on the real Hilbert space of Hermitian matrices with real trace inner product and its complexification is full Hilbert--Schmidt space. Equality of the full tensor operator moments is equality in the tensor powers of this real operator vector space (natural finite-dimensional identification). A real linear functional can separate the finitely many distinct atoms across both four-element multisets, with repeats allowed. Its powers evaluate the given equal tensors to equal scalar power sums of four values through degree four. Newton identities determine their polynomial of degree four; multiplicities are included. Injectivity of the chosen functional on the finite union then gives equality of the unordered full matrix atoms. This does not follow from scalar trace moments; the draft states the stronger assumption correctly.

For a matching Ad atom its quotient lies in the commutant of the entire matrix algebra, so it is scalar. Cancel the common actual M on the right, preserving the scalar factor. For an algebraic-entry Hermitian matrix and nonzero real algebraic \(\beta\), exponential values of distinct eigenvalues cannot coincide: equality implies \(\beta(a-b)=2\pi k\), and for \(k\ne0\) this contradicts transcendence of \(\pi\); \(k=0\) gives \(a=b\). This is also a consequence of linear Lindemann--Weierstrass. At the half-periods the Fourier multipliers are signs, so the scores are algebraic. Equality up to one scalar of the two matrix exponentials gives their common full eigenspace partitions, without any need to assume simple generator spectrum. On corresponding eigenspaces the differences of algebraic eigenvalues all have the same exponential. The same injectivity proves all differences equal; trace-zero centering makes the difference zero. There is no assumption that the scalar phase itself is algebraic, nor a use of a global matrix logarithm. Weyl orthogonality under nonaliasing then recovers each coefficient times its half-period sign. Conversely every half shift is R-fixed and translates every compatible affine sampling fibre bijectively with the right Weyl endpoint unchanged (as in the independently audited half-character deck result). This proves exactly the stated complete ambiguity.

## 3. Approximate four-atom Hausdorff radius and Newton constants

For each candidate atom Z with \(d>0\) minimal operator distance to the four original atoms, choose real unit domain/range vectors realizing a signed matrix coefficient of magnitude at least d for the difference to each original Y_j. The real norm of these real matrices agrees with their norm on the complexification. Form \(\ell=\frac14\sum_j t_j\ell_j\) with independent uniform \(t_j\in[-1,1]\). Conditional on other coefficients, \(\ell(Z-Y_j)\) is uniform on an interval of length at least \(d/2\); the event \(|\ell(Z-Y_j)|\le d/32\) has probability at most \(1/8\). The union over four j has probability at most \(1/2\). A deterministic choice of \(\ell\) separates this candidate from all original atoms by more than \(d/32\). Its sum of absolute rank-one coefficient weights is at most one; after tensor expansion its power functional has operator-norm dual bound one on every tensor difference, with no factor of N. Atom values belong to \([-1,1]\), while scalar power-sum differences through degree four are \(\le4\epsilon\).

Newton's identity for e_k, using \(|p_i|\le4\), \(|e_j|\le\binom4j\) and \(|p_i(Y)-p_i(Z)|\le4\epsilon\), yields
\[
 k d_k\le 4\sum_{i=1}^k d_{k-i}
     +4\epsilon\sum_{i=1}^k \binom4{k-i},\quad d_0=0.
\]
The directed constants are exactly \(4,18,44,81\), sum \(147\). At the scalar candidate root \(z\) with \(|z|\le1\), the difference of the two monic polys is at most \(147\epsilon\), while the original polynomial value is greater than \((d/32)^4\). This proves the claimed \(d\le32(147\epsilon)^{1/4}\). Swapping the lists proves reverse containment. It gives Hausdorff rather than multiplicity-stable matching, except under the stated separation threshold and count argument.

## 4. Physical projective distance and stable small logarithm

For unitaries U,V, compose \(\operatorname{Ad}(U)^*\) on the left. The norm is \(\|I-\operatorname{Ad}(U^*V)\|\), exactly \(\max_{i,j}|1-\lambda_i\overline\lambda_j|\) by spectral diagonalization of the adjoint. Fix an eigenvalue \(c=\lambda_{j_0}\) of \(U^*V\); then \(\|V-cU\|=\max_i|\lambda_i-c|\) is at most that norm. The selected candidate is genuinely close to some projective original atom even for large beta, but not necessarily calibrated at large beta under approximate data. The draft's distinction is essential and correct.

Under \(2|\beta|C_A\le1/4\), after cancelling the same M factor the two adjoint exponentials are \(e^{i\beta C_H}\), \(C_H(X)=[H,X]\) selfadjoint in complex HS with norm the spectral diameter of H. Each exponential is within \(1/4\) of identity; its principal logarithm agrees with \(i\beta C_H\). Term-by-term telescoping of the convergent logarithm series at radius \(1/4\) gives Lipschitz sum \(\sum_{k\ge1}(1/4)^{k-1}=4/3\), not an illicit general operator-Lipschitz logarithm estimate on the whole cirle. Thus the commutator norm differs by at most \(4\delta/(3|\beta|)\). The centered Hermitian difference has norm at most its diameter, and normalized Weyl extraction is bounded by normalized HS, in turn at most op norm. The coefficient calibration inequality and \(\epsilon=o(|\beta|^4)\) sufficient condition follow with the claimed explicit constants.

## 5. Independent finite replay

audit-one-step-calibrated-inverse-replay.py reconstructs the native coefficients exactly (32 support, both exact complex axes), checks nonalias at \(41,41^2,41^3\), exact Newton identities and unique unordered recovery for all 495 four-root multisets on a nine-point rational grid including repeats, and the precise scalar constants \(4,18,44,81,147\) and \(1/8\) small-ball ratio. Optional dense synthetic tests of the exact projective adjoint-distance formula at 60 unitary pairs in dimensions 2 through 6 agree to \(1.34\cdot10^{-15}\). They are not direct native large-dimension spectral simulations. The analytic audit supplies the full operator-valued tensor and phase-injectivity steps.

**Boundary.** This theorem calibrates the four half-character alternatives and the exact fixed-support symbol class using one-step complete moment data. It neither recovers those one-step moments from long-time conditional data nor gives a metric inversion at arbitrarily large physical beta. Algebraic injection at exact data is a proof of equality, not quantitative conditioning. No uniform Heisenberg-time pin law is implied.

