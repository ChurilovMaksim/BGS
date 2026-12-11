# Near-quantum-resolution true periodic shadows at Heisenberg clocks: absolute Gabor path variation

**BGS-TRACE-556 (scoped).**

## 1. Literal matrix, prior boundary, and result

Use the unchanged odd-dimensional \(U_N=e^{iN10^{-80}A_N}M_N\),
\(h=(2\pi N)^{-1}\), the physical linear map
\(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\),
and the [actual map](fixed_model_symmetry_theorem.md)
\(F=\Phi_g^{-\tau/(2\pi)}\circ L\), where g includes the required
ordinary-half correction. Write \(\lambda=3+2\sqrt2\). The [public
odd-comb construction](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md),
(3.6), (5.5), (7.8), already gives exact complex winding classes
\(\beta(n)=\mathfrak T_h(R_{-n}V_h^m)\),
\(n\in\mathcal Q_m=\mathbb Z^2/(L^m-I)\mathbb Z^2\), before the
common factor \(\zeta_N^m\). The [prior winding modulus/pressure
argument](physical_dense_winding_mass_and_sign_20261202.md), §1,
already bounds the *absolute value after coherent summation in each
winding class*, and excludes repetition at least three for those
completed coefficients. Moreover the [prior arbitrary-character theorem](physical_uniform_twist_full_primitive_shadow_20261206.md) treats the physically completed double-repeat sum too. The new statements below concern the absolute
variation **before cancellation among fine Gabor paths inside a shadow**,
their near-quantum spatial/temporal localization, and comparison of the
new and old packets in the aggregate. They are not new evaluations of
the prior completed winding modulus.

Fix a stride r. For m large write m as a sum of steps
\(r_j\in[r,2r-1]\), all r except possibly the last. Put
\(t_0=0,t_{j+1}=t_j+r_j\), \(0\le j<k\).
The finite Weyl translates of the normalized, periodized Gaussian
on \(\Gamma_N=(N^{-1}\mathbb Z/\mathbb Z)^2\) are denoted \(g_z\).
They form a tight frame of redundancy N (§2). A cyclic native Gabor
microhistory \({\bf z}=(z_0,\ldots,z_{k-1},z_k=z_0)\) with its time
origin retained has the actual complex amplitude
\[
 H({\bf z})=N^{-k}\prod_{j<k}\langle g_{z_{j+1}},U_N^{r_j}g_{z_j}\rangle.
\]
Their sum is exactly \(\operatorname{Tr}U_N^m\); the same frame has
no random center, no mask, no external averaging, and positive rank-one
measurement operators. Take \(\delta_N=(\log N)/\sqrt N\), or
\(C_{A,r}\sqrt{\log N/N}\) if only a specified accuracy \(N^{-A}\) is
needed. Call a link bad if
\(d_{\mathbb T^2}(z_{j+1},F^{r_j}z_j)>\delta_N\).
A no-bad cyclic path has a unique true shadow
\(p\in\operatorname{Fix}(F^m)\) with
\(d(z_j,F^{t_j}p)\le C\delta_N\). Following F at the intermediate
integer times between observations gives the same shadow. For a fixed
p write \(b_p=\sum_{\bf z\to p}H({\bf z})\) and
\(A_p=\sum_{\bf z\to p}|H({\bf z})|\). Both depend on the chosen
frame and stride. Write \(J_m^u(p)>1\) for its expanding multiplier,
also for a repeated periodic orbit.

**Theorem.** Uniformly on every compact Heisenberg band
\(aN\le m\le bN\), fixed literal coupling, all sufficiently large odd N:

1. The sum of **nuclear norms of coherent kernels for all nonempty
   exact bad-link time profiles**, on the finite \(N^2\)-dimensional
   frame space, is \(O_{A,r,a,b}(N^{-A})\) for every fixed A at the
   log-radius choice. Arbitrary bounded reweighting by this time profile
   costs the same order. No absolute microscopic-path bound for the
   omitted bad profiles is implied. Thus
   \(\operatorname{Tr}U_N^m=\sum_p b_p+O_A(N^{-A})\).
2. For every \(\epsilon>0\) there is one fixed stride \(r=r(\epsilon)\)
   for which, uniformly over *every single shadow*,
   \[
          A_p\le C_\epsilon e^{\epsilon m}\, (J_m^u(p))^{-1/2}.       \tag{1}
   \]
   This is an upper envelope at the half unstable-Jacobian exponential
   scale, not a phase formula or relative semiclassical approximation.
   In particular the entire absolute sum of paths shadowing orbits
   repeated at least three times is \(O(e^{-c m})\) at a suitable
   fixed stride, stable even under arbitrary uniformly bounded weights
   on the individual retained microhistories.
3. Identify \(p\) with the winding
   \(n(p)=\widetilde F^m(\widetilde p)-\widetilde p\pmod{(L^m-I)\mathbb Z^2}\).
   The correspondence is bijective. The physical packets satisfy
   \[
      \|\zeta_N^{-m} b-\beta\|_{\ell^2(\mathcal Q_m)}
         =O_A(N^{-A}),\qquad
      \sum_p \big||b_p|^2-|\beta(n(p))|^2\big|=O_A(N^{-A}).         \tag{2}
   \]
   In particular the microscopic tube intensities recover the prior
   canonical winding intensities in total variation, not just their sum.
   No relative comparison term by term or unweighted complex
   \(\ell^1\) error across exponentially many packets is asserted.

## 2. A one-step Gaussian graph bound uniform on the physical lattice

Let \(\psi_z\) be the normalized plane Gaussian of odd-comb (6.1), and
\(V_h=e^{itA_h/h}\mu_L\) its plane propagator, \(t=\tau/(2\pi)\).
The [exact analytic one-step amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md)
has kernel \(C_h e^{iF_t(Q,q)/h} B_h(Q,q)\), \(|C_h|=(8\pi h)^{-1/2}\),
\(F_t=-(3Q^2-2Qq+3q^2)/8+G\). The amplitude is bounded by two on a
fixed strip; the real analytic phase correction has strip norm ≤10|t|
on a larger fixed strip. Its derivatives through order two are
uniformly small on a smaller strip. The real generating equations
\(p=-\partial_qF_t, P=\partial_QF_t\) give the prescribed physical
lift \(\widetilde F\).

For plane centers \(z=(x,p),w=(X,P)\), the overlap integral is a
constant of magnitude \(O(h^{-1})\) times the integral of
\(B_h e^{-|u|^2/(2h)}e^{i\varphi(u)/h}\) in the two real variables
\(u=(Q-X,q-x)\), with real-center phase gradient
\(l=(\partial_Q F_t(X,x)-P,\partial_q F_t(X,x)+p)\).
The uniform twist \(1/8<\partial_{Qq}F_t<3/8\) on real inputs and
bounded second derivatives imply \(|l|\asymp|w-\widetilde Fz|\)
globally, by first solving for the outgoing position from the incoming
momentum, then comparing the outgoing momentum. Shift the two contours
by \(iy\), \(y=c l/\max(1,|l|)\), with c fixed sufficiently small.
Analyticity, uniform Hessian bounds and reality give
\(\Im\varphi(u+iy)\ge y\cdot l-C|y|\,|u|-C|y|^2\).
The shifted Gaussian supplies \(-|u|^2/2+|y|^2/2\) in the exponent
times 1/h; completing the square and then choosing c gives
\[
 |\langle\psi_w,V_h\psi_z\rangle|
    \le C\exp[-c_1\min(|w-\widetilde Fz|^2,|w-\widetilde Fz|)/h].
                                                                        \tag{3}
\]
The contour sides vanish by Gaussian decay, also for large real centers.
For every fixed integer s the analogous bound holds for \(V_h^s\)
with \(\widetilde F^s,C_s,c_s\). Insert the identity of the standard
plane Gaussian frame \((2\pi h)^{-1}\int |\psi_u\rangle\langle\psi_u|du=I\)
between successive steps (it follows from Fourier inversion).
Some local defect has size at least \(|w-\widetilde F^s z|/C_s\)
by global Lipschitz continuity; spend half the exponential there.
The remaining Gaussian/linear tails integrate successively with
normalized mass bounded independently of h; this also justifies the
frame compositions absolutely.

On the ordinary finite fibre, \(g_z=\Theta\psi_z/s_0\) on the grid
where \(s_0=\|\Theta\psi_0\|=1+O(e^{-cN})\). In fact from (3.6)
the integer translations of a Gaussian have diagonal overlap of
modulus \(e^{-|n|^2/(4h)}\); the zero term is one. Grid translations
in phase space permute the coordinate residues and modulate them, so
these vectors are the unit Weyl orbit of one fiducial (up to phase).
Averaging its rank-one projector over translations and modulations
kills the off-diagonal entries and makes the diagonal constant.
Hence \(N^{-1}\sum_{z\in\Gamma_N}|g_z\rangle\langle g_z|=I_N\).
Put \((Jv)_z=N^{-1/2}\langle g_z,v\rangle\). The physical transfer
\(T_s=J U_N^s J^*\) is a contraction and \(J^*J=I\).

Comb descent plus (3.6) expresses its entries, up to the common factor
\(\zeta_N^s\), as the sum of (3) over integer images of w with the
correct unit phases, divided by \(N s_0^2\). Uniform summable tails
give \(|(T_s)_{wz}|\le C_s N^{-1}e^{-c_sN d(w,F^s z)^2}\).
Consequently its bad-link truncation E_s obeys
\(\|E_s\|\le C_s e^{-c'_s N\delta_N^2}\) by the Schur test. For
columns use \(N^{-1}\sum_{w\in\Gamma_N}e^{-cN d(w,y)^2}\le C\)
uniformly in y; for rows use the fixed-stride inverse Lipschitz bound.
Each prescribed exact profile has a product of the bad E's and good
\(T_s-E_s\)'s. If \(\eta=\max_s\|E_s\|\), the sum of op norms over
all nonempty profiles is at most
\(k\eta(1+2\eta)^{k-1}\), by the binomial theorem and
\(\|T_s-E_s\|\le1+\eta\). Multiply by \(N^2\) for nuclear norm.
This proves part 1, indeed on any fixed polynomial horizon. More
generally for \(\delta_N=u_N/\sqrt N\), \(u_N\to\infty\), profiles
with at least a fixed positive fraction of bad links have total nuclear
norm \(\le N^2 2^k(1+\eta)^k\eta^{\alpha k}\).

## 3. Uniform periodic shadow and unstable multiplier control

The fixed [small-time bounds](fixed_model_symmetry_theorem.md), (5),
give \(\widetilde F(x)=Lx+f(x)\), f periodic, with
\(\|Df\|_\infty<10^{-70}\). Work in a fixed eigenbasis of L with
bounded condition number (<2); its eigenvalues are \(\lambda,\lambda^{-1}\).
The inverse of \(v_{n+1}-Lv_n\) on periodic sequences, in the sup
norm, is bounded by an absolute C independently of m: sum the stable
inhomogeneity forward geometrically and the unstable one backwards;
the periodic input gives a periodic solution. For any cyclic pseudo-orbit
with one-step defects at most \(\delta_N\), solve for its correcting
sequence by this inverse, treating
\(f(z_j+v_j)-f(z_j)\) as the nonlinear forcing. The contraction
constant is \(C\|Df\|<1/2\); the corrections are \(\le 2C\delta_N\).
Lifts of the small defects are unambiguous. Uniqueness in that tube
uses the same contraction after fixing the nearest lifts, since any
extra integer in a difference equation of two sufficiently close lifted
paths has magnitude less than one. Fill in the unsampled times by
following F exactly to apply this argument for native macrosteps.
A lift conjugacy to L homotopic to the identity (or the same contraction
on the lifted linear periodic sequences) identifies the shadows
bijectively with \(\mathcal Q_m\) in the displayed convention. Its size
is \(\lambda^m+\lambda^{-m}-2\).

For later bounds the stable and unstable directions have a uniformly
transverse basis at each p. This follows directly by applying the
forward and backward invariant cone constructions in the L eigenbasis:
the maps differ there from \(\operatorname{diag}(\lambda,\lambda^{-1})\)
by less than \(10^{-68}\); slopes of absolute value ≤1/100 are mapped
strictly inside, with derivative less than 1/10; the inverse does the
same in the stable chart. Normalize the unstable vector by its expanding
coordinate one and the stable vector by its contracting coordinate one.
The one-step unstable coefficient then exceeds 5.80. In these moving
bases \(D F^{r_j}(p_j)\), \(p_j=F^{t_j}p\), is diagonal with entries
\(a_j\ge5.80^{r_j}\) and \(|d_j|\le C/a_j\); the latter follows from
area preservation and the uniformly bounded moving-basis determinants
(in fact their ratios differ from one by less than .001).
Consequently \(\prod a_j=J_m^u(p)\) and
\(\|D F^{r_j}(p_j)\|\le C_0 a_j\) with an absolute constant
independent of stride. These uniform-in-stride constants, not the
off-graph prefactors \(C_s,c_s\), are what will be absorbed by choosing
r large after \(\epsilon\).

## 4. Quadratic packet envelope and cubature in defect coordinates

For every fixed s and plane centers, original propagation of \(\psi_z\)
is, up to scalar phase, within \(O_s(\sqrt h)\) in L2 of the Gaussian
\(\mathcal T_{\widetilde F^s z}\mu_{D F^s(z)}\psi_0\).
For clarity: a metaplectic step transports a Gaussian exactly. During
the kick solve the *time-dependent quadratic* Hamiltonian obtained by
Taylor expanding the true (signed) Hamiltonian at the classical orbit
through degree two, with its scalar action. Gaussian substitution
in the quadratic Schrödinger equation transports its center by the
linear/constant term and its squeeze by the linearized Hamiltonian
flow (equivalently, apply translation and metaplectic covariance).
All covariances in a fixed number of steps are bounded in h and z.
The true-minus-quadratic Duhamel residual is \(O_s(h^{3/2})\) before
division by h: for each of the finitely many Weyl Fourier modes it is
the remainder of \(e^{iX}\) after degree two, for a selfadjoint
centered linear combination X of position and momentum. By its
spectral theorem its norm on a normalized squeezed Gaussian is bounded
by \(\|X^3\psi\|/6=O_s(h^{3/2})\), using the third Gaussian moment
in L2. Fixed-time integration and exact unitarity give the claimed
error. Iterating finitely many times retains the estimate.

For a real symplectic matrix B the modulus of overlap with the resulting
squeezed Gaussian at displacement v is, by elementary Gaussian
integration,
\[
      c_B\exp[-v^{\mathsf T}(I+BB^{\mathsf T})^{-1}v/(2h)],\qquad
      c_B=\sqrt2\,\det(I+BB^{\mathsf T})^{-1/4}.                    \tag{4}
\]
Thus its absolute integral against \(N\,dv=(2\pi h)^{-1}dv\) is
\(2/c_B\). For a good step only one integer image is within \(\delta_N\)
of the physical lift; all other images have total \(O_r(e^{-c_rN})\)
by (3). The true *finite* normalized overlap on such a link is bounded
by (4) with \(B=D F^{r_j}(z_j)\), plus \(O_r(\sqrt h)\).
An unscaled L2 error is sufficient here: the normalized volume of the
defect region is \(O(N\delta_N^2)=O(\log^2N)\), so its integrated
error per fixed-stride step tends to zero.

Fix a shadow p. Around every grid path in its tube take the product of
the disjoint side-1/N coordinate squares of its centers. These boxes
have volume \(N^{-2k}\), whereas the microscopic weight prefactor
is \(N^{-k}\); the corresponding integral therefore uses the measure
\(N^k dz_0\cdots dz_{k-1}\). For points y in these boxes take local
coordinates around \(p_j\), and set
\[
        v_j=y_{j+1}-F^{r_j}(y_j)
\]
using the unique lift near zero; \(|v_j|\le\delta_N+C_r/N\).
The differential of this map on the enlarged tube has absolute
determinant \(|\det(I-B_{k-1}'\cdots B_0')|\), \(B_j'=D F^{r_j}(y_j)\);
eliminate the k−1 intermediate increments in the cyclic block
system (all eliminated identity blocks have determinant one).
In the moving bases of §3 each factor differs from
\(\operatorname{diag}(a_j,d_j)\) by \(O_r(\delta_N+N^{-1})=o_{N,r}(1)\).
The slope cone is preserved. Its action over a full period has a fixed
slope by continuity of a self-map of the compact slope interval. On
that vector growth in the unstable coordinate is at least
\(\prod a_j(1-o_{N,r}(1))^k\). Because each true derivative has
determinant one, the other eigenvalue is reciprocal. The full determinant
is consequently at least \(c\,J_m^u(p)(1-o_{N,r}(1))^k\).

This change of variables is one-to-one **on the enlarged tube belonging
to p**, not just locally nonsingular. If two close sequences give the
same defects, their differences obey the homogeneous cyclic linear
recurrence with matrices given by the segment averages of the same
derivatives between their native position/momentum coordinates. There
are no extra integers at this radius. In the p-based moving charts those
averages still differ from the same diagonal matrices by
\(O_r(\delta_N+N^{-1})\); hence the large eigenvalue has the same
strict lower exponential bound. In ordinary coordinates the determinant
of each averaged derivative is \(1+o_{N,r}(1)\), since stride is fixed.
Thus the modulus of the other eigenvalue of the cyclic product is
strictly below one, uniformly for large N. There is no nonzero
periodic homogeneous solution. This proves injectivity and justifies
using a single Jacobian inverse, even though the number of grid paths
in a tube can be very large.

Within a cube the defect moves by \(O_r(1/N)\); the matrix in (4)
can uniformly be replaced by \(B_j=D F^{r_j}(p_j)\) with a factor
\(1+o_{N,r}(1)\) on the prefactor and \(1-o_{N,r}(1)\) on its quadratic
form. To absorb the defect shift use
\(|x+y|^2\ge(1-N^{-1/3})|x|^2-C N^{1/3}|y|^2\) in that fixed-stride
elliptic norm. The resulting multiplicative exponential error is
\(e^{o_{N,r}(1)}\) per step. Enlarge the integration region to all
independent defect coordinates, bounded by the defect disks for the
additive \(O_r(\sqrt h)\) term. Every one-step integral in the measure
N dv is then at most \((1+o_{N,r}(1))2/c_{B_j}\). No approximation
error has been multiplied by a fictitious number of independent paths;
this uses positivity of this *majorant*, disjoint cubes, and injectivity.

Since in dimension two \(\det(I+BB^{\mathsf T})^{1/2}=
\sigma_{\max}(B)+1/\sigma_{\max}(B)\), §3 gives
\(2/c_{B_j}\le C_1\sqrt{a_j}\) with \(C_1\) independent of stride.
Multiplying the integrated bounds and the Jacobian inverse yields
\[
     A_p\le C [C_1(1+o_{N,r}(1))]^k (J_m^u(p))^{-1/2}.              \tag{5}
\]
Choose r fixed large enough for \(\log C_1/r<\epsilon/2\), then N
large at that r. This proves (1), with no dependence on the particular
periodic orbit in its onset. A repetition of order at least three has least
period a divisor d of m with d≤m/3, whether or not three divides m.
The number of all such labeled
points is \(O(\lambda^{m/3})\), by summing the fixed-point counts.
Since \(5.80^{1/2}>\lambda^{1/3}\), (1) with a fixed sufficiently
small epsilon is exponentially summable over these shadows. This is
the stated fine-path stability for repetitions at least three; period
m/2 remains outside this *absolute microscopic variation* estimate.
Its completed signed canonical contribution is covered by prior work,
and the transfer below applies to our new coarse signed labels.
More generally any orbit family for which
\(\limsup m^{-1}\log\sum_{p\in E_m}(J_m^u(p))^{-1/2}<0\) contributes
exponentially little even after arbitrary bounded reweighting inside
its individual retained microhistories, on choosing the fixed stride
after the negative margin. This includes primitive families below that
pressure threshold. No such deduction is made for the full primitive set.

## 5. Uniform character comparison, not identification by name

For every character \(\chi\) of \(\mathcal Q_m\) transport the
intermediate fibre by \(\chi_t(n)=\chi(L^{-t}n)\), so \(\chi_m=\chi\).
The [exact character-comb calculation](physical_dense_winding_mass_and_sign_20261202.md)
gives \(P_{\eta}=\sum_n\overline{\eta(n)}R_n\),
\(\langle\Theta_\eta f,\Theta_\eta g\rangle=\langle f,P_\eta g\rangle\),
and \(V_h^s R_n=R_{L^s n}V_h^s\). The map
\(\Theta_{\chi_t}f\mapsto\Theta_{\chi_{t+s}}V_h^s f\) is well-defined
and unitary between fibres, by this equality and the inverse. The same
grid of normalized Gaussian sections gives a tight frame in each
fibre: from the explicit translated grid formula for \(\Theta_\eta\),
a grid translation permutes residues with unimodular seam phase and
a grid modulation acts by the corresponding character, up to scalar.
Its norm \(s_\eta=\|\Theta_\eta\psi_0\|=1+O(e^{-cN})\) uniformly in
the character by the preceding Gaussian lattice sum. The exact matrix
element of a macrostep between its two finite frames is
\[
 (Ns_{\chi_{t+s}}s_{\chi_t})^{-1}\sum_n
       \chi_{t+s}(n)\langle R_n\psi_w,V_h^s\psi_z\rangle .          \tag{6}
\]
Here taking the adjoint of the lattice translation changes n to −n
and produces the displayed positive character convention. These exact
macrotransfer matrices are contractions; their product trace is
\(\sum_{n\in\mathcal Q_m}\chi(n)\beta(n)\) by the same return-fibre
calculation (the common original scalar has not been inserted).

On a good edge select the unique \(n_j\in\mathbb Z^2\) with
\(|w+n_j-\widetilde F^{r_j}(z)|\le\delta_N\), in fundamental representatives.
Replace (6) by
\(\chi_{t_{j+1}}(n_j)\zeta_N^{-r_j}(T_{r_j})_{wz}\) there, and zero on bad
edges. This modified matrix differs in op norm from (6) by \(O_A(N^{-A})\),
uniformly over characters: the omitted bad tail has the Schur bound of
§2; on good edges all noncentral periodization images have sum
\(O_r(e^{-c_rN})\) and the uniform frame normalizations differ from
one by \(O(e^{-cN})\). The grid Schur row/column comparisons apply,
even allowing an extra polynomial factor in these exponential errors.
Products of O(N) such matrices differ in trace by \(O_A(N^{-A})\),
using their closeness to contractions and the frame dimension \(N^2\).

The product of the retained characters on a cyclic path is exactly
\(\chi(n(p))\). Indeed its total lifted winding is
\(\sum_j L^{m-t_{j+1}}n_j\) by the homology equivariance of
\(\widetilde F\); small periodic correcting lifts in §3 keep this same
class for the true shadow. Modulo \((L^m-I)\) the powers
\(L^{-t_{j+1}}\) and \(L^{m-t_{j+1}}\) agree. This proves that the
Fourier transform of \(\zeta_N^{-m}b-\beta\) is uniformly
\(O_A(N^{-A})\) on every compatible character. With the unnormalized
forward Fourier transform, normalized Plancherel bounds the *unweighted*
ell² norm by the same error. Finally \(\|\beta\|_2\le N\) follows
already from the uniform fibre trace bound and Plancherel (the prior
normalized intensity result is sharper). Cauchy–Schwarz and an
arbitrarily higher power A prove the intensity estimate in (2).

More generally the uniform Fourier error acts on a weight a on the
winding group with operator bound
\(O_A(N^{-A})|\mathcal Q_m|^{-1}\sum_\chi|\widehat a(\chi)|\).
In particular a subgroup/coset indicator times any character has
normalized Fourier absolute sum one by finite character orthogonality.
For each d dividing m, the subgroup of points of period dividing d has
winding image
\((L^m-I)(L^d-I)^{-1}\mathcal Q_d\subseteq\mathcal Q_m\):
iterate a lifted d-period orbit and sum its homological corrections;
the integer multiplier is \(I+L^d+\cdots+L^{m-d}\). Thus the signed
packet difference on each such class, even after any ambient character
twist, is superalgebraically small. Divisor Möbius inversion with at
most m terms gives the same for the primitive-only or imprimitive-only
sum. In particular the [known exponentially small completed signed
imprimitive contribution](physical_uniform_twist_full_primitive_shadow_20261206.md)
transfers to the new Gabor labels with a superalgebraically small
error at this shrinking radius. This is not a double-repeat statement
under arbitrary internal microscopic reweighting.

**Unresolved.** These bounds concern one physically specified
microscopic resolution of the original propagator. They permit a
large class of fine changes inside rare retained tubes, not arbitrary
fine reweighting of the discarded time profiles. They do not identify
the complex amplitudes of all sharply conditioned surviving histories,
the coherent interference across surviving primitive orbits, or the
pinned Heisenberg form factor/Sine2 law.
