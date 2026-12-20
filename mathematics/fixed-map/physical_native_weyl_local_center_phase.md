# Actual Weyl-transfer phase: center mismatch for two local regular kick branches

Registered scope: **BGS-TRACE-955**.

Work in the original odd-N zero-character model, same K_N and M_N in both factors, tau=10^-80. This proves an exact phase derivative on fixed regular branches of the actual one-kick semiclassical kernel and its genuine two-step nonstationarity criterion. A Weyl entry may sum other branches. No statement about all dense histories or the full Heisenberg echo follows.

## 1. Exact finite phase carriers and regular branch action

Use the raw D_(k,l)=W_N(l,k), acting by e(k(q+l/(2N))) f(q+l/N) on the N-grid. Its physical forward chord displacement is -J(k,l)/N, with J(q,p)=(p,-q). Let cap-compatible lifts B=(k,l)/N, C=(k',l')/N be the input and output Weyl labels for a single kick, with C-B the chosen small physical total jump divided by N. Write e_p(q)=N^(-1/2)e(Npq) for mesh p. By trace cyclicity and the exact raw Weyl action on a plane wave,

    <D_C,Ad_K D_B>_(2,N)
      =(1/N) sum_(q,p) (K e_(p+B_q))(q) overline((K e_p)(q+C_p))
       e(N[B_p p-C_q q+(B_q B_p-C_q C_p)/2]).              (1)

Here D_B is shorthand for D_(NB), and all q,p sums are exact finite same-fibre sums. For example D_B e_p=e(N[B_p p+B_q B_p/2]) e_(p+B_q). The conjugated negative-shore D_C insertion supplies the opposite midpoint term in (1). This convention fixes every relative sign.

Let Θ_t(q,p)=q p+S_t(q,p), where S_t is the periodic global pure-kick branch from the [fixed-time native packet construction](fixed_time_wavepacket_trace_bound.md) and [native single-kick calculation](physical_native_macroscopic_kick_gram.md). It solves ∂_t Θ=g(q,∂_q Θ)/(2 pi). Its generating relation carries input (∂_p Θ,p) to output (q,∂_q Θ) by C_t, the time-t flow of Z=(-g_p,g_q)/(2 pi). The sign follows from the actual +iN A_N propagator. Since C_t is close to identity, this mixed plane-wave branch exists for both periodic variables with exact seams. At t=tau set Θ=Θ_tau. The exact geometric scalar phase in the mesh sum (1) is

    Φ(q,p;B,C)=Θ(q,p+B_q)-Θ(q+C_p,p)
                + B_p p-C_q q + (B_q B_p-C_q C_p)/2.       (2)

Concretely if B_N(q,p)=sqrt(N)e(-Nqp)(K e_p)(q), factoring (2) uses the **exact** grid amplitude B_N(q,p)e(-N S(q,p)), not a claim that a finite matrix entry itself has a unique phase. To justify semiclassical branch separation to any fixed polynomial accuracy, use the standard all-order version of the short-time plane-wave construction. For each fixed order J, insert N^(-1/2)e(NΘ_t) sum_(j=0)^J N^-j a_j(t,q,p) into the exact midpoint-shift ODE. Ordinary Taylor at the finitely many shifts l/N produces smooth differential operators in each coefficient; the eikonal equation cancels the top order, and all a_j solve the same first-order transport successively with source from earlier terms, a_0(0)=1 and a_j(0)=0 for j>0. All fixed derivatives stay bounded by the fixed-time smooth flow. The remainder is O_J(N^-J-1) in normalized plane-wave l2, uniformly in mesh p, by unitarity/Duhamel. Thus the mixed grid remainder has the same l2 bound after removing the unit phase and sqrt(N) normalization. Shifts of q or p preserve that grid norm, so Cauchy in (1) gives O_J(N^-J-1) error uniformly in B,C, also with any bounded fixed microlocal cutoff. This permits smooth amplitude expansions before any fixed-step stationary phase.

On the lifted cap chart, |C-B|_infty <=C_0 tau+o(1), ∇S is O(tau), hence every component of ∇_(q,p) Φ is <1/4 everywhere. The affine winding of Φ itself is harmless since N(B-C) is integral; local Poisson summation on a fixed smooth q,p chart has no nonzero integer stationary alias (all such tails are summably superpolynomial). A fixed isolated nondegenerate critical branch gives the leading normalized mesh result N^-1 b(B,C)e(N s(B,C)), with s=Φ at the critical point, b the smooth amplitude times the Hessian determinant and Maslov prefactor. The dimension is two and e(t)=exp(2 pi i t), so the stationary power is exactly N^-1. Higher-order expansions/remainders after localization are uniform on compact regular charts.

## 2. Exact envelope derivatives and the graph regularity test

At a critical (q,p) of (2) put

    Q1=Θ_p(q,p+B_q),       P1=Θ_q(q,p+B_q),
    Q2=Θ_p(q+C_p,p),       P2=Θ_q(q+C_p,p).

Stationarity is Q1-Q2=-B_p and P1-P2=C_q. Positive input/output endpoints are (Q1,p+B_q),(q,P1); negative ones are x=(Q2,p), y=(q+C_p,P2). Thus the positive input is x-JB, the positive output y-JC, and y=C_tau(x). This is precisely C=Gamma_x(B), the literal chord graph in the dense-wrap tracking note. The lifted physical midpoints are

    X=(Q1+B_p/2,p+B_q/2)=x-JB/2,
    Y=(q+C_p/2,P2+C_q/2)=y-JC/2.

Taking the envelope derivative of s at its stationary point gives exactly

    ∇_B s=X,              ∇_C s=-Y.                        (3)

For clarity the B_q derivative is Q1+B_p/2, the B_p derivative is p+B_q/2, the C_q derivative is -q-C_p/2, and the C_p derivative is -P2-C_q/2. This is the reason the raw midpoint convention, rather than a bare asymmetrized Weyl convention, is useful.

Nondegenerate stationary Hessian is equivalent to the regular-center condition of the graph theorem. For fixed B,C, x=(Q2,p) is a local coordinate since Θ_pq is close to one. Off the critical point, the positive input x1 differs from x-JB by e_q Φ_p, and the positive output C_tau(x1) differs from C_tau(x)-JC by e_p Φ_q. Linearize at criticality:

    -J (∂_x Gamma_x(B)) dx
       = e_p dΦ_q - DC_tau(x1)e_q dΦ_p.                   (4)

The 2-by-2 coefficient on the right is invertible: DC_tau(x1)e_q has nonzero first coordinate close to one. Together with the coordinate change to x this proves equivalence and local uniform regularity without assuming that all branches are regular.

## 3. Exact two-step wrap lifts and transfer derivative

Let A=S^T=[[3,2],[4,3]], L=S^-1; then JA=LJ. The modular midpoint M kernel gives exact covariance of the modular Weyls by A. This is a direct completion of the affine chirp terms: for the shift l and modulation k the new shift is l'=3l+4k, modulation k'=3k+2l, and the constant terms agree because (4k'-3l')l'/8=-kl/2-3l^2/8. Since A is I mod 2, the same exact covariance holds for the raw W gauges, with no extra phase of its own.

Fix a local chart with true wrap integers d1,d2 constant on the composed support, for centered endpoint labels ell0,ell2 and variable centered intermediate ell1:

    A ell0+u1=ell1+Nd1,       A ell1+u2=ell2+Nd2.

Take coherent raw lifts a0=A ell0, z=ell1+Nd1, a2=A z and c2=ell2+N(d2+A d1). In each step its chosen raw W output minus raw kick input is precisely u1 or u2. These small differences are the cap chart used in (2). The exact raw alias is

    D_(v+Nd)=sigma_d(v)D_v,
    sigma_d(v)=(-1)^(d_q v_p+d_p v_q+N d_q d_p).

The first raw matrix factor has extra overline(sigma_d1(ell1)). The second factor has sigma_d1(ell1) from D_(A z) (exact M covariance), and overline(sigma_(d2+A d1)(ell2)) from its output. Hence their product has only this latter FIXED endpoint phase, independent of ell1. The lifted cap coefficient differs from the corresponding phase-corrected finite matrix element by the already established exponential alias tail, not by an uncontrolled phase error. This verifies the actual two-step lattice model on a fixed deck chart; no separate boundary sector or independent twist is being averaged.

Now denote normalized intermediate coordinate by z/N=Z. Two chosen regular branch phases are s_1(B1,Z)+s_2(AZ,C2), with B1=a0/N and C2=c2/N fixed. Their exact derivative is

    ∇_Z [s_1(B1,Z)+s_2(AZ,C2)]
         = -Y1+A^T X2 = -Y1+L^-1 X2.                     (5)

With coherent lifts, B2=AZ and JA=LJ cancel the half-chord terms in (5), leaving exactly L^-1 x2-y1 where x2 is the negative-shore input center of kick 2 and y1 the negative-shore output of kick 1. On the N lattice stationary aliases are integer vectors. Thus the stationary condition is the genuine physical center-tracking equation x2=L y1 mod Z^2, or equivalently X2=L Y1 mod Z^2. The condition tracks the CENTER across the intermediate metaplectic step, not just the input/output chord. Endpoint alias cancellation does not erase it.

## 4. Quantitative local nonstationarity and scope

With H(Z)=s_1+s_2, incrementing the intermediate integer label by e_i gives the exact exponent step N[H(Z+e_i/N)-H(Z)]=∂_i H(Z)+O(1/N) on a fixed regular chart. If one component of the displayed center mismatch stays bounded away from integers on a smooth compact supported patch, its finite phase-step factor e(NΔ_i H)-1 is bounded away from zero. Summing by lattice differences in that direction is then arbitrary-order O(N^-A): each difference on smooth amplitudes or reciprocal denominator gains N^-1. The two one-step stationary coefficients each have order N^-1, and summing over at most N^2 intermediate labels leaves the same normalized bound. Expanding one-step amplitudes to sufficiently many fixed orders controls their remainders faster than this prescribed rate. This is a signed local branch composition result; it is not a bound for uncut arbitrary entrywise masks.

If the separation and smooth tag transition shrink at scale delta_N, and their fixed-order derivative bounds have the usual delta_N^-j, the reciprocal denominator has C^j bounds O(delta_N^(-j-1)); each ordinary lattice partial summation therefore costs O((N delta_N^2)^-1) on smaller supported charts (N delta_N large enough to keep the translated support away from resonances). This gives rapid polynomial decay at delta_N=N^-1/2+epsilon, not at delta_N=N^-1+eta with small eta as in the dense graph tracking theorem. On that attainable Planck scale the naive graph codebook entropy costs (delta_Planck/delta_graph)^2 per dense wrap, exhausting even the ideal regular N^-1 step bound after row/column and Q costs. A stronger oscillatory block or sub-Planck localization input is required to bridge the two theorems.

**Explicit literal nonstationary chart, not merely a formal formula.** Take B1=B0=(1/4,0) and x1=x0=(1/4,alpha/(2 pi)) as in [the native tracking graph theorem](physical_native_native_wrap_graph_tracking.md). Choose C1=Gamma_x0(B1), next B2=A C1 approximately (3/4,1), hence congruent to (-1/4,0), x2=x0, and C2=Gamma_x0(B2). Both actual kicks are regular by the vertical signed-quarter Hessian witness and its tiny perturbation, and belong to true-wrap charts. Their impulses are nonzero: the first q component of the vector field changes by +/-1/100 at the shifted p, and the literal first-jet error is O(tau^2); this persists in the nearby second chart. Here (5) after midpoint cancellation is S x0-C_tau(x0). Its second component is 1/2+2(alpha/(2 pi))+O(tau), in (7/6,5/4)+O(tau) because alpha/(2 pi) is between 1/3 and 3/8. It stays uniformly off integers in a fixed small neighborhood. Approximating admissible endpoint lifts on the N grid does not change this margin. Thus even two individually stationary, actual native kick branches with fixed smooth center templates may be genuinely nonstationary upon joining. This example does not identify their signed contribution with other branches of the same entries.

The finite replay checks raw Weyl covariance, deck phases, and midpoint cancellation using exact integers and rationals. It does not check semiclassical asymptotics by numerical fitting.
