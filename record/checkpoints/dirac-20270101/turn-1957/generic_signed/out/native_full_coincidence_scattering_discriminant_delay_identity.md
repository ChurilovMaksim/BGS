# Exact physical coincidence scattering pin: full intensity inverse, commutator determinant and spectral discriminant

**Scope.** The literal zero-character native $U_N=e^{iN10^{-80}A_N}M_N$, $N=41^n$, original midpoint. The full rank physical intensity theorem (2fb0924f) and exact nonstationary gap/coordinate visibility (TRACE1005/1115) give full cyclicity of the synchronized coincidence detector. We now derive an exact coupled spectral–eigenvector scattering invariant at the stationary angular pin and an eigenvector-free determinant formula for the native discriminant. The identities are finite and deterministic. Scalar Heisenberg contact cancellation, the limiting discriminant deficit, and weak Sine₂ remain open. No priority claim is made for elementary unitary-colligation derivative identities or the usual rank-one Clark parameter relation; the point here is their complete rank-$N$ physical native coincidence specialization and exact factorization.

Let $U_N\psi_i=\lambda_i\psi_i$, $M_{xi}=|\psi_i(x)|^2$ be the physical intensity matrix, $B=MM^T$ its stationary Gram. On the pair space let $W=U_N\otimes\bar U_N$, $P$ be the full coincidence projector onto $(x,x)$, $Q=I-P$, and $C=QWQ|_{Q}$ the **unmodified** zero-coincidence exterior. The new full-rank theorem makes $B$ strictly positive and the true exterior C strictly subunit. Set
\[
 H(z)=P(I-zW)^{-1}P|_P,\quad \Phi(z)=I-H(z)^{-1},\quad
 \mathfrak D=\prod_{i<j}|\lambda_i-\lambda_j|^2=|\operatorname{Disc}\det(wI-U_N)|.
\]
All determinants below are on their indicated finite subspaces.

## 1. Stationary full-channel pole and time delay

The exact stationary spectral compression is $B$; all nonstationary eigenvalues of W differ from 1. Thus near the real boundary point $1$,
\[
 H(z)=\frac B{1-z}+H_{\rm rest}(z),\quad
 \Phi(z)=I-(1-z)B^{-1}+O_N((1-z)^2).                          \tag{1}
\]
In particular $\Phi(1)=I_N$, $\Phi'(1)=B^{-1}$. These expansions are analytic at or punctured around 1 at **fixed N**, with no uniform radius inferred. Since $C$ is strictly inside the disk, define at $|z|=1$ the original outgoing exterior wave $Y(z)=z(I_Q-zC)^{-1}QWP$ on the P channels. The exact colligation identity $zW\binom I{Y}=\binom\Phi Y$ and its differentiated form give the full matrix angular-delay identity
\[
 \mathcal Q(z):=\Phi(z)^* z\Phi'(z)=I+Y(z)^*Y(z)\succeq I,
 \qquad \mathcal Q(1)=B^{-1}.                                 \tag{2}
\]
To check, left-multiply the differentiated colligation by the adjoint undifferentiated vector: on the left one obtains $I+Y^*Y+Y^*zY'$, on the right $\Phi^*z\Phi'+Y^*zY'$. Both derivatives are holomorphic and no derivative of a boundary adjoint is used. At z=1 equation (1) supplies the last equality. Consequently the inverse intensity Gram is exactly an exterior resolvent injection Gram $I+P W^* Q (I-C^*)^{-1}(I-C)^{-1}QWP$. This is an actual full matrix identity, not a phase-averaged delay or a scalar derivative of a determinant alone.

Taking the trace of (2) and differentiating the finite Blaschke determinant of the matrix first-return Schur function (Dirichlet degree theorem 5d117172) yields
\[
 \boxed{\operatorname{Tr}B^{-1}=N+\sum_{\gamma\in\operatorname{spec}C}
                    \frac{1-|\gamma|^2}{|1-\gamma|^2}.}       \tag{3}
\]
Eigenvalues of C have algebraic multiplicity, even when it is nonnormal. The determinant is a unit scalar times $z^N\prod_{\gamma}(z-\bar\gamma)/(1-z\gamma)$; each scalar factor contributes its own Poisson kernel at 1. Formula (3) identifies the true critical near-1 resonance Poisson mass with the inverse stationary overlap spectrum. Thus a vanishingly flat intensity direction produces a very large true angular delay, whether or not its width reaches the scale 1/N. The exact degree conservation $\int\operatorname{Tr}\mathcal Q(e^{i\theta})d\theta/(2\pi)=N^2$ holds, but its angular density is not thereby determined. Using only the proven actual stationary upper distribution (8a71f914), (3) gives the finite uniform lower $\operatorname{Tr}B^{-1}\ge cN\log N$ for large N, not the stronger anticipated Haar-scale behavior.

## 2. Positive commutator determinant, exterior determinant and full spectral discriminant

The ordinary complementary determinant relation implies
\[
 \det(I-zC)=\det(I-zW)\det H(z).
\]
Now $\det(I-zW)=(1-z)^N\prod_{i\ne j}(1-z\lambda_i\bar\lambda_j)$ exactly. Combining with (1), letting real $z\uparrow1$, gives the striking finite formula
\[
 \boxed{\det(I-C)=\det B\;\mathfrak D=|\det M|^2\mathfrak D.}     \tag{4}
\]
All factors are real positive: $B\succ0$, nonstationary gap factors pair into $|1-\lambda_i\bar\lambda_j|^2=|\lambda_i-\lambda_j|^2$, and the strict contraction exterior respects the conjugation symmetry exchanging the two pair shores. Thus the exact stationary intercept of the contact log is $\log\det B=2\log|\det M|$ after its known $-N\log(1-z)$ singularity; algebraic nonvanishing alone gives no uniform control of this intercept.

The Hermitian positive definite physical offdiagonal commutator form is $\mathcal L_Q=Q(2I-W-W^*)Q|_Q=2I_Q-C-C^*$. Its quadratic form equals $\|X-U_N X U_N^*\|_{HS}^2$ for matrix units in the offdiagonal position subspace, or equivalently the HS commutator norm; it is positive definite because the entire stationary eigenspace is seen injectively by P. At boundary $|z|=1$, Sylvester's determinant identity and $QWPW^*Q=I_Q-CC^*$ imply
\[
 \det\mathcal Q(z)=\det(I_Q+Y Y^*)=
 \frac{\det(2I_Q-zC-\bar z C^*)}{|\det(I_Q-z C)|^2}.           \tag{5}
\]
Indeed multiply $I+YY^*$ on the left by $I-zC$ and right by its adjoint: the numerator becomes $(I-zC)(I-\bar z C^*)+(I-CC^*)=2I-zC-\bar z C^*$. Set z=1 and insert (2),(4). We get two exact native identities:
\[
 \boxed{\det\mathcal L_Q=\det B\;\mathfrak D^2,\qquad
              \mathfrak D=\frac{\det\mathcal L_Q}{\det(I-C)}.} \tag{6}
\]
One can verify the first independently by expanding the complementary full-rank minor of the positive semidefinite form $(I-W)^*(I-W)$ of corank N: its nonzero eigenvalue product is $\mathfrak D^2$, and the stationary eigenbasis overlap with the deleted P coordinates has determinant squared $\det B$. The derivative proof (5) additionally identifies the entire delay Gram. In particular
\[
 \det(I-C)\det\mathcal Q(1)=\mathfrak D.
\]
The final discriminant ratio in (6) is **eigenvector-free**: both matrices are defined directly from the original native physical $U_N$ and the single actual contact projector, with no spectral eigenbasis input or optional twist. Taking logs gives an alternate exact route to the native discriminant deficit $N\log N-\log\mathfrak D$:
\[
 N\log N-\log\mathfrak D=N\log N-\log\det\mathcal L_Q+\log\det(I-C).
\]
One factor is a positive commutator energy form on the physical offdiagonal space and the other the true nonnormal unhit exterior. Neither determinant is separately approximated by a random matrix. The required cancellation of their order-$N^2$ contributions down to the spectral scale $N\log N$ is not proved here. Nor does an eigenvalue-floor bound establish the actual scalar $J_2$.
