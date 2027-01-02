# Exact unitary feedback scattering reduction of the native open map and rank-one cot-level renormalization

**General exact physical reduction.** This uses the maintained actual absorbing contraction Q and FUP ||(UQ)^ell|| superpolynomially small, rather than a random substitute for U. It reorganizes the literal closed quantum map spectrum as the unitary scattering equation for a short-memory open system; a rank-one external feedback phase becomes *exactly* a physical rank-one reflector with an aperture-transformed direction and explicit cot-level scale. This is a new potential bridge to optical return/feedback dynamics, not an assertion that the resulting scattering matrix is Haar or the BGS law holds.

## 1. Unitary colligation and exact closed feedback

For any finite unitary U, positive contraction 0<=Q<=I, set G=(I-Q²)^1/2, A=UQ, B=UG, C=G, D=-Q. The block matrix

    C_full = [[A,B],[C,D]] = diag(U,I) [[Q,G],[G,-Q]]

is unitary since Q,G commute and Q²+G²=I. This is the exact unitary dilation of the actual open step A. Its external channels are physical absorption channels G, not abstract eigenvectors. If Q has an exact eigenvalue1, that external complement is decoupled with D=-1 and may be removed; for smooth AW aperture Q rank of G may be full. No reduction of dimension to effective rank without a separate projection approximation is asserted.

Let K be any unitary feedback on the external space such that I-DK=I+QK invertible. Impose u=K v on input/output channels, with x'=Ax+Bu, v=Cx+Du. Solving gives the closed system

    U_K=A+B K(I-DK)^-1 C.                                                   (1)

It is unitary: the conservation law ||x'||²+||v||²=||x||²+||u||² and ||u||=||v|| give ||U_K x||=||x|| for all x. For K=I,

    U_I=U[Q+G(I+Q)^-1G]=U,

exactly the literal fixed operator. No parameter averaging has altered the starting spectrum.

## 2. Scattering determinant identity and positive time delay

Assume A strictly stable, in particular the actual deep FUP supplies ||A^ell||<=epsilon<1. The transfer/scattering function is

    S(z)=D+z C(I-zA)^-1 B, |z|<=1.                                      (2)

The resolvent exists on the closed disk. For |z|=1 the internal feedback x=z x' preserves its norm, and unitary conservation of the block colligation proves S(z) unitary. More generally the exact identity

    I-S(z)^* S(w)=(1-conj(z) w) B^*(I-conj(z) A^*)^-1 (I-wA)^-1 B       (3)

follows by block unitarity, or by applying conservation to the two internal solutions x_z,x_w before polarization. In particular S is a matrix inner function on the disk. Matrix determinant lemma and Schur complement give the exact characteristic polynomial relation

    det(I-z U_K)=det(I-zA) det(I-S(z)K)/det(I-DK).                        (4)

Proof: factor I-zA from I-zU_K, switch finite rectangular product order using det(I-XY)=det(I-YX), then multiply by I-DK to identify the numerator. The sign and feedback K placement are as in (1). For A stable and K admissible, det(I-zA) is nonzero on the closed disk. Therefore all actual closed eigenangles are exactly encoded by eigenvalue1 crossings of S(z)K on the unit circle; K=I is the native spectrum. This is equality of actual determinants, not a local-law approximation.

Differentiate (3) in w at w=z on |z|=1 to obtain the Wigner-Smith phase derivative

    T_S(z)=S(z)^* z S'(z)=B^*(I-conj(z)A^*)^-1 (I-zA)^-1 B >=0.          (5)

Thus the scattering eigenphases flow monotonically (with multiplicities understood via the matrix derivative form), and

    (1/2pi) integral Tr T_S(e^(i theta)) dtheta
       = sum_(j>=0) Tr[B^*(A^*)^j A^j B]
       = Tr sum_(j>=0) A^j (I-AA*) (A^*)^j = N.                         (6)

The last exact telescoping uses block unitarity BB*=I-AA* and stability. This is an exact weighted count of total delay. It gives no independence or local eigenphase statistics of S(z).

The actual FUP memory estimate is quantitative: if ||A^ell||<=epsilon_N=O(N^-D) for every fixed D and ell=log^{1+o(1)}N, then block contraction implies

    sum_(j>=ell) ||A^j|| <= ell epsilon_N/(1-epsilon_N).

Thus S(z) is approximated uniformly on |z|<=1 to arbitrary inverse power by the actual finite return kernel

    S_ell(z) = -Q + sum_(j=0)^(ell-1) z^(j+1) G (U Q)^j U G.             (7)

All fixed z derivatives have analogous superpolynomial errors, since the geometric block tail costs only fixed polynomial powers of ell. S_ell itself need not be exactly unitary and determinant zeros must not be perturbed by a uniform matrix error without spacing/continuity control. The exact S and (4) are the spectral definition. Equation (7) isolates a genuinely SHORT physical scattering memory despite arbitrarily long closed periods; abstract matrix inner functions can encode arbitrary spectra, so additional genuine dynamical structure is mandatory for universality.

## 3. Exact rank-one external feedback becomes a physical reflector, with cot scale

Let external y be normalized, K=I+(u-1) yy*, u on the unit circle, alpha=u-1. Set T=I+Q and beta=y*Q T^-1 y, so beta in [0,1/2]. Sherman--Morrison yields the exact rank-one feedback difference

    K(I+Q K)^-1 - (I+Q)^-1
       = alpha T^-1 y y* T^-1 /(1+alpha beta).                            (8)

For admissible feedback this is continuous; potential singularity when Qy=y and u=-1 only concerns a decoupled channel, treat on its coupled complement or by a limit. Let b=G T^-1 y, t=||b||²=y*[(I-Q)/(I+Q)]y=1-2beta, in [0,1]. For t>0 put w=b/sqrt(t). Combining (1),(8) gives

    U_K = U [ I + alpha t/(1+alpha(1-t)/2) ww* ] = U R_w(u_eff).          (9)

If u=(z+i)/(z-i), z=cot(phi/2) real, exact algebra gives

    u_eff=(z+i t)/(z-i t),    cot(phi_eff/2)=z/t.                          (10)

At t=0 the coupled system does not change, as expected from the decoupled channel. Equivalently U_K=R_(Uw)(u_eff) U. This is an exact normalized physical rank-one reflector direction and its phase parameter, not a small phase approximation. The physical aperture covariance is built from D_eff=(I-Q)/(I+Q), with scalar t determined by the external port weight. Boundary cot Lebesgue measure dz pushes, conditional y, to t dz_eff. Thus the rank-one cot-level generator of feedback K about I equals the **t-weighted** native physical system reflector generator with direction Uw; rescaling by 1/t when t>0 exactly compensates the measure if desired. The port selection law and its t weighting are not replaced by Haar without a justified relative aperture covariance or norm comparison. In particular making an external Gaussian y normalized maps to a normalized physical Gaussian with covariance D_eff; the extra t weight can be controlled only with an actual norm estimate. This establishes a deterministic physical feedback representation of rank-one scattering production.

## 4. Scalar external phase and exact ensemble count (not a frozen-spectrum proof)

At scalar K=e^(i chi) I, (1) gives U_K=U f_chi(Q) with f_chi(q)=q+(1-q²)e^(i chi)/(1+q e^(i chi)); its infinitesimal phase direction at chi=0 is exactly D_eff=(I-Q)/(I+Q), since f_chi(q)=1+i chi D_eff(q)+O(chi²). This is a genuine broad physical aperture phase shift, whose actual first-order local stationarity may be studied by relative QE (do not substitute an uncontrolled rank-one version at higher order). Alternatively (4) says its spectrum consists of the scattering eigenphase crossings at level -chi. Averaging over chi gives the positive delay counting density Tr T_S/(2pi) by spectral flow of the matrix inner function; the total count is N from (6). This scalar feedback average is AN ADDITIONAL ensemble and does not prove fixed K=I equivalence. The apparent short memory (7) and many aperture channels could allow future scattering-specific signed cancellation, but must be exploited through the actual fixed U/Q and exact feedback phases, not through an assumption of independent channel phases. In particular a generic finite inner function is not CUE, and the rank-one microscopic generator equality still requires the actual signed optical production=radial-drift balance at K=I.

This is a nontrivial exact open-to-closed correspondence with a cot-level renormalization and physical delay Ward normalization for the maintained native FUP aperture. It may help turn the full marked stationary sewing into a boundary scattering problem. It is not a proof of native rank-one stationarity, the canonical J₂, or all-odd weak Sine₂.
