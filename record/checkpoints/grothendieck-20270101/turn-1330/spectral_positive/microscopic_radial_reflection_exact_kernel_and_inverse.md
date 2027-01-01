# Explicit microscopic radial reflection kernel and retrospective homogeneous-character energy

**General result; not actual BGS evaluation.** For odd N, use the actual central cyclic rank-one reflector V with Haar direction and phase density proportional to sin(φ/2)^(N−1), as in `native_covariance/general_central_Jacobi_reflection_beta_duality_for_neutral_ratios.md`, equation (7). Its positive radial character transform has a closed-form microscopic kernel. This gives a retrospective theorem for a generally unbounded observable, distinct from weak rooted Sine₂ retrospectivity. The native residual remains the actual old radial character measure, equivalently signed complete homogeneous-character expansion. The unbounded tests here cannot be inferred merely from weak Sine₂.

## 1. Kernel and scaling

Let h_m(U)=Tr Sym^m U, r=e^(−s/N), s>0, N=2M−1. For independent B,C~Beta(1,M−1), set u=1−B, v=1−C, K the larger root of K²−[1−r²+r²(u+v)]K+uvr²=0, and q=r√uv. Define η=log(K/q)>0 on the interior of the square. Then

    cosh η = (1−r²)/(2r√uv)+r(u+v)/(2√uv),
    r_B r_C=exp(−2η).

The companion exact finite transform reads

    E_ref,θ |P_V(r e^{iθ})|^(−2)=Σ_{m≥0}|h_m(U)|² A_N(s,m),
    A_N(s,m)=E_{B,C} K^(−N) exp(−2mη).                    (1)

For every fixed s>0 and bounded t=m/N, we prove

    A_N(s,m) → A_s(t)=e^(−2st)[(1+2t)^(−2)+2/(s(1+2t)^3)] (2)

uniformly on compact t≥0. Moreover for all m≥0 and all sufficiently large N,

    c_{s,ε} exp[−(2s+ε)m/N] ≤ A_N(s,m) ≤ C_s exp(−2sm/N) (3)

for every ε>0. Constants depend only on indicated fixed parameters, not on spectrum.

Proof of domination: write u=e^(−b/N), v=e^(−c/N), b,c≥0. By Beta density and its Jacobian, the exact kernel is

    A_N(s,m)=[(M−1)/N]^2 e^s ∫_0∞∫_0∞ exp[(b+c)/(2N)−(N+2m)η] db dc.

(Indeed powers of u,v from the Beta densities and K^(−N) yield exponent M−2−N/2=−3/2, and the two Jacobians supply +1.) Write x=(b+c)/(2N). Then

    coshη−1 ≥ (r+r^(−1))/2−1 + (1−r²)(e^x−1)/(2r)
             ≥ c_s (e^x−1)/N;      η≥s/N.                    (4)

Here (u+v)/(2√uv)≥1; the base contribution is exactly cosh(s/N)−1. We claim the integrand at m=0 is dominated by C_s exp(−c'_s√(b+c)). To see this, when x≤3 log N, use e^x−1≥x in (4) and arcosh(1+y)≥c√y on y in a fixed bounded range. Since x/N≤3logN/N is bounded, this gives Nη≥c_s√(Nx). For large N, x≤(c_s/2)√(Nx) throughout this range (the ratio is √(x/N)); hence e^(x−Nη)≤exp(−c_s√(Nx)/2). When x>3 log N, (4) gives η≥log(c_s e^x/(2N))≥x/2 for all sufficiently large N (depending on s). Thus x−Nη≤−Nx/4 for N≥4. This is bounded by an integrable stretched exponential in b+c, since Nx=(b+c)/2. All bounds hold uniformly in sufficiently large N. Integrability on the quadrant follows by integrating f(b+c) against (b+c)d(b+c). Since η≥s/N, the remaining m factor gives the upper bound in (3).

At fixed b,c, compact-uniform Taylor expansion gives

    coshη = 1+[(b−c)^2+4s(b+c)+4s²]/(8N²)+O(N^−3),
    Nη → D/2,      D=sqrt[(b−c)^2+4s(b+c)+4s²].

Thus dominated convergence yields A_s(t)=(e^s/4)∫∫exp[−(t+1/2)D] db dc; convergence is uniform for t in compact subsets because Nη→D/2 uniformly on compact b,c and the domination is independent of t≥0. For the lower bound in (3), choose δ>0 sufficiently small that D/2 ≤ s+ε/4 throughout [0,δ]^2. For all sufficiently large N, Nη ≤s+ε/2 throughout this square. Restricting the positive exact integral to that square yields the lower bound with a strictly positive constant.

To evaluate the integral, put a=1+2t, w=(b+c)/2, z=(b−c)/2, with Jacobian 2 and w≥|z|. Then D=2sqrt(z²+2sw+s²), and symmetry in z gives

    A_s(t)=e^s ∫_{z≥0} ∫_{w≥z} exp[−a sqrt(z²+2sw+s²)] dw dz.

Set y=sqrt(z²+2sw+s²), dw=y dy/s, lower limit z+s. The inner integral is e^(−a(z+s))[(z+s)/a+1/a²]/s. Integrating z≥0 gives precisely (2). In particular A_s(0)=1+2/s. The extra polynomial damping is microscopic, not a transfer to the sub-Heisenberg range, and positive; every old coefficient remains visible.

## 2. Retrospective theorem for the full positive homogeneous-character measure

For any deterministic U_N, let

    ν_N=N^(−1) Σ_{m≥0}|h_m(U_N)|² δ_{m/N},
    G_N(s)=N^(−1) E_ref,θ|P_V(e^(−s/N+iθ))|^(−2)=∫ A_N(s,Nt) dν_N(t).

For finite N these series converge: |h_m|≤binom(N+m−1,m), a polynomial in m at fixed N. Suppose G_N(s)→G(s)<∞ for every s>0. Then the ν_N converge vaguely to a unique positive measure ν with every positive exponential moment ∫ e^(−a t)dν(t)<∞, and

    G(s)=∫ A_s(t)dν(t).                                      (5)

Indeed (3) and bounded G_N(s') at any fixed smaller s' imply sup_N∫ e^(−a t)dν_N<∞ for every a>0 (take 2s'+ε<a, ignoring finitely many N or bounding them individually). This gives local mass bounds and subsequential vague compactness; for any s, the upper (3) and the exponential moment at an exponent <2s bound tails uniformly after multiplication by the kernel. Compact-uniform convergence (2) and vague convergence then give (5). The same argument bounds ν's Laplace transforms by lower semicontinuity.

To prove uniqueness, put F(s)=∫ e^(−2st)(1+2t)^(−3)dν(t). All exponential moments justify differentiation for s>0, and (2) gives the exact ODE

    G(s) = −F'(s)+(1+2/s)F(s).                               (6)

Any two solutions from positive such ν differ by C e^s s², which is impossible since each is bounded on s≥1. Equivalently

    F(s)= e^s s² ∫_s∞ e^(−v) v^(−2)G(v) dv.

Finite Laplace measures are unique: weight by e^(−2t)(1+2t)^(−3) and use the density of polynomials in e^(−2t) on the compact interval [0,1] to determine the finite pushforward from F(1+j), j≥0. No mass at t=∞ is involved. Thus (5) determines ν uniquely and every subsequence has the same limit. Conversely, if ν_N→ν vaguely and their exponential moments are uniformly bounded at every exponent, the same compact/tail proof gives (5) for each s.

In particular the CUE benchmark is ν=dt: exact Haar Schur orthogonality E|h_m|²=1 gives normalized unreflected radial energy 1/[N(1−e^(−2s/N))]→1/(2s). The kernel satisfies

    A_s(t)=−(1/(2s)) d_t [ e^(−2st)/(1+2t)^2 ],
    ∫_0∞ A_s(t)dt=1/(2s).

Therefore G_N(s)→1/(2s) at every s>0 if and only if the unreflected normalized inverse-determinant radial moments converge to 1/(2s) at every s>0: forward follows from the preceding inverse theorem and exponential moment convergence; reverse follows from Laplace uniqueness, uniform smaller-exponent bounds and the direct theorem. This is an exact retrospective equivalence of complete radial energy profiles, not of point processes.

## 3. Native interface and limitations

For actual fixed BGS U_N, (2) makes the signed character comparison after reflection a smooth positive test of exactly the old canonical complete homogeneous square, with explicit microscopic weights. There is no inverse conditioning, no beta tail, and no unspecified implicit kernel left in this sector. It also shows no universal improvement can be inferred from central reflection alone: for an exact regular clock |h_m|²=1 at multiples N and zero otherwise, ν_N⇒0 and G_N(s)→0. For U_N=I, h_m=binom(N+m−1,m) generates divergent radial energy; neither obstruction can be smoothed into CUE by the kernel.

This observable is unbounded, and ν_N depends on a hierarchy of signed orbit products inside |h_m|². The theorem does not follow from weak Sine₂ or yield weak Sine₂ by itself. In particular it would be incorrect to substitute it for the complete bounded neutral determinant-ratio hierarchy or use it to identify J₂. The native actual evaluation is still open; the present result supplies a rigorous exact positive *energy* transform and inverse with complete finite-scale estimates, and characterizes which residual survives one central reflection.

**Actual dimension echoes and a microscopic adverse.** The maintained native `mathematics/fixed-map/native_dimension_echo_full_schur_partition_condensation.md`, equations (1),(6), gives |h_m(U_N)|∼|c_*|R^m for growing m≤H_N=O(loglog N) on its actual dimension set, R>1. Thus the raw fixed-radius generating functions are obstructed by expanding Schur characters. But the normalization used here is N^−1, and even the whole certified echo prefix contributes O(R^(2H_N)/N)=o(1): the theorem's absolute weighted transfer (9) yields a uniform bound of this order on the prefix squared sum by the reference analytic one-row estimate. Hence the actual known echo does not alone imply divergence of G_N(s) or of the normalized unreflected radial moments. Nor does it imply their convergence, since m comparable to N is uncontrolled. The fixed-radius and microscopic normalized tests are different.

Even adding only a fixed number of coincident labels can destroy the unbounded test while preserving weak Sine₂. Start with any sequence of (N−k)-dimensional arrays with common-origin weak Sine₂, k=3 fixed, and append k identical eigenvalues while changing the unfolding scale from N−k to N, asymptotically indistinguishable locally. The added labels change the common-origin configuration in a fixed bounded window with probability ≤O(k/N), hence preserve weak Sine₂. They also preserve pair UI if the original sequence has pair UI (the local count changes by at most k, and the original local second moment tail already vanishes). Fix s>0; take r=e^(−s/N), and choose cluster eigenvalue e^(−iθ_N) where |P_remaining(r e^(iθ_N))|≤1, which exists by the exact angular mean log|P_remaining|=0 inside the disk. Over |θ−θ_N|≤N^−3, each nonadded factor's log-modulus derivative is bounded by r/(1−r)≤C_s N and the sum by C_s N², hence |P_remaining(r e^(iθ))|≤exp(C_s/N). Meanwhile each added factor |1−r e^(i(θ−θ_N))|≤C'_s/N. Therefore the normalized radial energy is bounded below by c_s N^−4(N/C'_s)^(2k)→∞, even with k fixed. Using the retrospective equivalence above, the reflected output cannot have its complete CUE radial profile, regardless of the preserved weak law. This explicit adverse is why the radial theorem is a diagnostic only, never a necessary weak-Sine criterion.
