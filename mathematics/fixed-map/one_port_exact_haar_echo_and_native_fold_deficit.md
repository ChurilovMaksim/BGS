# Complete finite Haar coherent echo covariance, and a literal full first-detection intensity gap through level 33

Use one port v for the entire experiment. B=1-1/<v,(I-zU)^-1v> is the Schur function of true monitored returns b_m=<v,U[(I-vv*)U]^{m-1}v>; using U* instead conjugates coefficients and changes none of the ordinary clock probabilities below. Put b_(m,k)=[z^m]B(z)^k (k>=1), a k-fold **coherent amplitude** convolution, not the convolution of probabilities. At a uniform angular origin, the single depth-H intensity is I_H=|B(exp(-H/N+i theta))|². It is the same observable as the preceding inverse theorem with unfolded height h=H/(2 pi). We do not change the pinned map in its actual evaluations; Haar U(N) occurs solely as the reference.

## Exact finite unitary reference

For Haar U(N), N>=2, any fixed port, all distinct positive clock/echo indices (m,k) are mutually orthogonal in complex L². With R_k(a)=(a falling k)/((N+a-1) falling k) for integer a>=k and 0 for a<k, the exact diagonal is

    E |b_(m,k)|² = (k/m)[R_k(m)-R_k(m-N)] .                    (1)

In particular E|b_m|²=1/(N+m-1) for 1<=m<=N, and N(N-1)/[m(m-1)(N+m-1)] for m>=N. It is <=1/N at every clock. These are full actual *first-detection* probabilities averaged over the reference matrix, not its raw form factor min(m,N). Neither a large-N Gaussian trace replacement nor independent phases give (1).

**Proof.** R_zeta=I+(zeta-1)vv* and the determinant lemma give det(I-z R_zeta U)/det(I-zU)=(1-zeta B)/(1-B). Taking the log series, the coefficient of zeta^k in p_m(R_zeta U)=Tr(R_zeta U)^m is (m/k)b_(m,k) for k>=1. Rotation U→e^(i phi)U proves orthogonality across m. For the same m, use the standard single-cycle hook identity p_m=sum_{j=0}^{min(m-1,N-1)}(-1)^j s_((m-j),1^j), and unitary matrix coefficient orthogonality. Thus

    E p_m(R_zeta U) conjugate(p_m(R_omega U))
       = sum_hooks s_lambda(1^(N-1),zeta conjugate(omega))/s_lambda(1^N).

This also proves orthogonality across k. Each coefficient of fixed exponent k on its right is a nonnegative dimension ratio; do not extend this Haar integration to the frozen map. For lambda=(a,1^j), a=m-j, use the semistandard-tableau branching rule: boxes with symbol N form a horizontal strip, giving at most the two residual diagrams (a-k,1^j) and (a-k+1,1^(j-1)); omit invalid diagrams and count the empty diagram once. The hook dimension from Weyl's product is d_N(a,j)=(N+a-1)!/[(N-j-1)!(a+j)(a-1)!j!]. Direct ratios for k<m combine by

    (a-k)(N-j-1)+j(N+a-1-k)=(m-k)(N-1).

For a>=k the coefficient ratio is m(N-1)(a-1 falling k-1)/((N+a-1) falling k+1); for a<k it is zero. At k=m only the row can survive and the direct reciprocal binomial dimension yields the identical formula. The finite difference R_k(a)-R_k(a-1) is k(N-1)(a-1 falling k-1)/((N+a-1) falling k+1) for a>=k. Summation over a from max(1,m-N+1) to m and multiplication by (k/m)² gives (1).

At fixed k the probability law with these masses at m/N has the continuous density limit

    f_k(t) = (k/t)[(t/(1+t))^k - (((t-1)_+)/t)^k],   t>0.    (2)

Indeed finite products give the pointwise N times mass limit, uniformly on compact intervals strictly inside (0,1) and (1,infinity); at 1 the two pieces join. Tightness at infinity follows from the mean k of the scaled measure (the unitary winding degree of B^k is kN almost surely). Near zero with m/N<=epsilon, R_k(m)<= (m/(N+m-1))^k, so sum of (1)'s masses there is O_k(epsilon^k). The mean is seen directly by Parseval of the derivative and unit boundary norm, or by integrating (2). For k=1 this is 1/(1+t) below 1 and 1/[t²(1+t)] above 1. Thus the Sine first-detection reference has finite p-moment precisely for p<2 among p>=0 (infinite at the quadratic endpoint). This establishes explicit bounded Laplace predictions whenever the true marked local law is the Sine reference and the moment passage is by bounded transforms; the second moment cannot be assumed. Large-k scaling of **this limiting density** satisfies k f_k(ks)→s^-3 exp(-1/s) for s>0 by Taylor of the two kth powers. This sequential statement is not a diagonal k_N assertion on the frozen map. Scattering correlators and one-channel delay laws have a long random-matrix literature, e.g. [Savin–Fyodorov–Sommers, arXiv:nlin/0506040](https://arxiv.org/abs/nlin/0506040); no priority claim for the continuum first-channel profile. Equations (1) and its use here are derived without importing a continuum formula.

## Finite deterministic monitored-loss rank bound from a single folded calendar

For an arbitrary U,N and unit v let u_s=U^{-s}v and let S_M=N^-1||Q_M ... Q_1||_HS² with Q_s=I-u_su_s*. Exact censored Kac is

    N(1-S_M)=sum_(k>=1) min(k,M)|b_k|² .                       (3)

For completeness Q_M...Q_1 unitarily differs from W^M, W=(I-vv*)U. Since I-WW*=vv*, the difference ||W^j||_HS²-||W^(j+1)||_HS²=||W^j v||². The latter is 1−sum_{k<=j}|b_k|² by telescoping the loss from that port. The finite-dimensional Schur B is rational inner so sum_{k>=1}|b_k|²=1 also for noncyclic v on its cyclic subspace. Sum j=0,...,M-1 to get (3), including dark states.

For q,T>=1, M=qT, let C_q=(<U^{-iT}v,U^{-jT}v>)_{0<=i,j<q}, eigenvalues lambda_i>=0. Define Ceff=sum_i min(1,4 lambda_i). Then

    N(1-S_M)<=T Ceff,
    sum_(k<M)|b_k|² >= E[(1-k/M)_+] >= 1-Ceff/q.              (4)

Here E is for the finite first-detection law. For arbitrary vectors u_s as above, initial unit x, successive unnormalized survivors x_s=Q_s x_(s-1), and loss L=1-||x_M||²=sum||x_(s-1)-x_s||², we have

    L <= 2 Re <x,x-x_M> <= 2 (sum_s |<u_s,x>|²)^(1/2) L^(1/2).

The first inequality is just ||x-x_M||²>=0. Thus L<=4 sum_s|<u_s,x>|² (the elementary sequential projection union bound; see [Gao, Phys. Rev. A 92, 052331](https://doi.org/10.1103/PhysRevA.92.052331)). Choose a subspace E spanned by the best d left singular directions in each of the T column families (u_(a+iT))_{0<=i<q}, 1<=a<=T, taking their span, not their purported direct sum. All have the same Gram spectrum C_q by unitarity. E costs dimension at most Td and leaves total squared residual <=T sum_{i>d}lambda_i (lambda in decreasing order). Charge at most 1 loss on each of its dimensions, and the factor 4 bound on an orthonormal basis of E-perp. Optimize d, use (3) and sum |b_k|²=1. This proves an inequality on the complete unmodified chronological return, not on independent detections or a selected path schedule. In particular q=2 and d_v=1-|<v,U^Tv>| give E[(1-k/(2T))_+] >= 1/2-2 d_v. For a Haar v, E_v d_v<=1-|tr_N U^T| by convexity. For the flat seed d_v=1-|tr_N U^T| exactly. This is a lower test, not an upper bound on the early return mass.

## Literal physical first 33 levels against the exact finite reference

Take N=41^n, T=5N/41, exponential fixed kick at 10^-80, raw midpoint, zero characteristic. Write d=1-|tr_N U^T|. For n=33 TRACE832 certifies d<.03585. For 1<=n<=32 the native full-spectrum unfolded W_1 to the identically rotated bare spectrum is <.043 by `literal_native_cayley_spectral_flow_transport_through32.md` (1); all bare phases at the Tth power equal a single unit scalar, so d<.043 (2 pi T/N)<.033. This uses all eigenlabels, no finite Dirichlet weight derived from a random matrix. Consequently at **every n=1,...,33** the full Haar-port averaged (and also flat-port) probability of first detection strictly before 2T exceeds .4283. In the exact finite Haar reference the probability before 2T is sum_{j=0}^{2T-2}1/(N+j) <= log(1+(2T-1)/(N-1)) < log(51/41)<.219. At positive fixed angular damping H=123/40, consider the intensity (1) of the inverse companion at t=0. Exact Parseval gives

    E_(v,theta) I_H = E exp(-2H k/N)
            >= (3/2)e^(-1/2) E[(1-k/(2T))_+]
            > .3895 .                                         (5)

Indeed 2H(2T)/N=3/2 and the minimum of e^(-3x/2)/(1-x) for 0<=x<1 occurs at x=1/3. In the finite Haar unitary reference, diagonal (1) bounds the same intensity by sum_{k>=1} exp(-2Hk/N)/N =1/[N(exp(2H/N)-1)]<1/(2H)=20/123. The strict *absolute* finite-reference gap is therefore >.226. The flat spectral seed also satisfies the physical side of (5); the reference quoted is for the single Haar physical port. The Haar average over v is not averaging the physical matrix U_N, its coupling or its characteristic. This does not certify the corresponding finite numerical constants for every single fixed nonflat v or every sample of a pulse preparation. A variance bound for Haar d_v can strengthen the statement probabilistically at large finite N but is not needed. The tower restriction n<=33 is essential. The native length-N limit and the dimension-first eta↓0 early Kac density pin are open.

**Interpretation.** One identical positive bounded amplitude detector (with prescribed radial attenuation, one physical port and no spectral-phase readout) has both an exact accumulated finite discrepancy and a full weak Sine characterization by its translation correlations in the companion theorem. Neither its first moment nor 33 finite-level separations prove or disprove an infinite-subsequence limit. The benchmark is a comparison, not a surrogate computation for U_N.
