# Gauge-free cot-level averaged rank-one Lévy generator on arbitrary rooted weak spectral laws

**31 December 2026. General exact and limiting statement.** The one uniform common origin is kept. Fixed-level rank-one reflection has a genuine escaped Hilbert-field obstruction for non-unit-density weak laws (the separate rank-one companion). Here a symmetric principal-value integral over the entire real cot-level removes that obstruction *exactly*, even for weak limits losing intensity. The resulting bounded positive-ratio generator is defined solely by the initial weak law, is continuous under finite-spectrum realization, and admits explicit scalar and character formulas. On the literal native odd tower the Haar vector can be replaced by the actual short closed design pulse (same fixed-degree moment hypothesis). This neither proves stationarity under the new generator for the native pin nor a uniqueness theorem for its stationary laws. The construction is not an ensemble substitution for the original spectrum.

## 1. Finite level and positive observables

Let U be any N-dimensional unitary, let X be one uniform turn origin, and v an independent Haar complex unit vector. Set V_z=(I+(e^{i phi(z)}-1)vv*)U, where z=cot(phi(z)/2) ranges over R, 0<phi<2pi. For a finite fixed set of strictly interior radial probes use the ordinary common-origin normalization

 F_N(U,X)=prod_l e^{-d_l}|D_U(w_{C,l})/D_U(w_{A,l})|^2=exp[-sum_i g_N(x_i)],

 where D_U(w)=det(I-wU), w_A=e^{-H/N} e^{i shift/N}e^{-2pi i X}, w_C=e^{-h/N} e^{i shift/N}e^{-2pi i X}, 0<h<H fixed per pair, d_l=H-h. (Changing all angular signs consistently is harmless.) Let R_N be the unweighted positive Poisson density at one fixed reference height/shift in the compact probe set, i.e. (1/N)Re Tr[(I+w_0U)(I-w_0U)^-1]. The finite radial integral identity gives 0<F_N<=exp(-c R_N)<=1, with c>0 fixed. Indeed each g_N is the integral of a positive Poisson density per point on its fixed radial interval, and fixed heights/centers' periodized positive kernels are uniformly comparable. The periodized profiles have uniform summed/continuous derivative L1 norms and inverse-square tails in unfolded distance. These claims are elementary from the sinh/(cosh-cos) formula and are also the already used positive ratio definitions in the rooted heat companion. The empty product is trivial (generator zero), so take at least one pair.

Under every rank-one unitary reflection the distinct angles weakly interlace, with multiplicities. This follows from the determinant lemma and strictly decreasing real cot field with positive residues, followed by continuity for zero weights. For each arc, its count changes by the difference of two cumulative functions of oscillation at most one (intervals joining old point to successor reflection point are disjoint cyclically). Integrating g_N' against this periodic signed difference gives for every origin and every level z, every vector v,

                 e^{-C} F_N(U,X) <= F_N(V_z,X) <= e^C F_N(U,X).        (1)

C is the uniform total variation of g_N. This is a relative bound, not just 0<=F_N(V_z)<=1, and is crucial when local counts are arbitrarily large.

For each probe w define marked Herglotz H_v(w)=v*(I+wU)(I-wU)^-1v, with Re H_v>0. The exact determinant lemma gives

 D_{V_z}(w)/D_U(w)= e^{i phi/2}(cos(phi/2)-i sin(phi/2)H_v(w)),
 |D_{V_z}(w)/D_U(w)|^2=|z-iH_v(w)|^2/(1+z^2).                       (2)

These statements allow repeated eigenvalues. Put Y_v=Im H_v(w_0) at the reference probe. Translate the level coordinate u=z+Y_v and write

 Z(w) = -[Im H_v(w)-Y_v] + i Re H_v(w),  Im Z(w)>0,
 F_N(V_z,X)=F_N(U,X) P_Z(u),
 P_Z(u)=prod_l |u-Z(w_{C,l})|²/|u-Z(w_{A,l})|².                     (3)

The global scalar (1+z²) factors cancel pairwise. In particular P_Z tends to one as u→±∞ and has expansion 1+A_Z/u+O_Z(u^-2) for each finite source and vector. Equation (1) shows 0<P_Z(u)<=e^C for all real u.

## 2. Symmetric principal value and exact gauge cancellation

Define the actual averaged finite generator on the bounded observable F_N by

 J_N(F;U)=PV integral_R E_{X,v}[F_N(V_z,X)-F_N(U,X)] dz
          =integral_0^infty E_{X,v}[F_N(V_z,X)+F_N(V_{-z},X)-2F_N(U,X)] dz.   (4)

For each fixed N all H_v fields are uniformly bounded in U,X,v (by a constant depending on N and the strictly inside radii). Therefore the symmetric integrand in (4) has integrable O_N(z^-2) tails. One may interchange the finite expectation with PV via this bound. For each fixed realization of U,X,v the translation u=z+Y_v preserves the symmetric PV integral of F_N(P_Z-1): the endpoints of the translated and centered [-T,T] intervals differ by |Y_v| fixed, and the difference integrals are O_{U,X,v}(|Y_v|/T) by the large-u expansion. Nothing in that identity requires Y_v be small or have a stable weak limit. It follows exactly that

                  J_N(F;U)=integral_0^infty E_{X,v} F_N[P_Z(u)+P_Z(-u)-2]du. (5)

Unlike (4), (5) depends on no absolute marked conjugate field. The finite level average is the physical fixed-level operation averaged with the Lebesgue measure dz, not a change to the actual input or a phase chosen using origin data. The origin-dependent shift is used only as a change of integration variable in the generator. Equivalently dz is the symmetric Lévy measure dphi/(2 sin²(phi/2)) on the reflection angle; (4) is the corresponding finite central jump generator on this class of smooth bounded rooted tests. No path-valued limit semigroup is asserted here.

## 3. Uniform integrable tail after gauge removal

Write H_v(w)=sum_i N w_i c_{w,i}, where w_i=|v_i|² in any eigenbasis and c_{w,i}=N^-1(1+w lambda_i)/(1-w lambda_i). Re c_{w,i} is the positive unfolded Poisson summand. Uniformly in the fixed set of probes,

 Re c_{w,i} + |Im(c_{w,i}-c_{w_0,i})| <= C Re c_{w_0,i}.              (6)

The positive-kernel comparability is direct. For the difference integrate the angular/height derivative of c along the fixed off-real unfolding probe path; the derivative is bounded by the positive Poisson kernel at comparable height, with same inverse-square tail. This is exactly the difference estimate used to screen the finite Burgers field. Thus max_w |Z(w)|<=C R_v with R_v=sum_i N w_i Re c_{w_0,i}. For Haar, E_v(Nw_i)^p<=p! for each integer p>=1 by the Dirichlet(1) formula. Fixed-degree balanced design accuracy superpolynomial in N gives the same uniform bounds (with a harmless constant) for the actual native short closed bridge state Y v_0 for deterministic v_0. Jensen with weights Re c_{w_0,i}/R_N proves conditional E_v R_v^p<= C_p R_N^p, independently of any microscopic count moments. In particular

                 E_v max_w|Z(w)|² <= C R_N².                         (7)

Let W=max_w|Z(w)|. On W<=|u|/2, write P_Z(u) as a smooth rational function of t=1/u, each numerator |1-tZ|² and denominator >=1/4 at all t in [-1/|u|,1/|u|]. Its second derivative there is bounded by C W² (product derivative formula), hence |P_Z(u)+P_Z(-u)-2|<= C W²/u². On the complementary event use (1) and Markov with (7). Multiplying by F_N<=exp(-c R_N), whose R_N²-weighted value is uniformly bounded, gives

             |E_{X,v} F_N[P_Z(u)+P_Z(-u)-2]| <= C/(1+u²),             (8)

for all real u, all N, all starting spectra. The bounded-u bound again uses (1). The same domination holds for expectation of the absolute symmetric difference. This estimate uses no hypothesis about convergence, ergodic density, second counts, or tightness of the unsubtracted Hilbert field. In particular the unshifted large-level estimate need not be uniform: it is (5) after exact gauge translation that carries the uniform tail.

## 4. Weak-limit continuity without component density or intensity retention

Suppose the finite common-origin spectra converge weakly vaguely to a stationary law mu (mean intensity <=1). For random input spectra independent of marks, the same arguments apply after expectation. Attach independent mean-one exponential marks to every label of a mu configuration, including multiplicities. Fixed local marked joint convergence follows from the Haar Dirichlet finite moments, or the native design's identical uniform fixed-monomial limit: restrict to at most L labels in a fixed bounded window, apply uniform finite-label moment convergence, then send L->infty by exact unit prelimit first-count tightness. Moment determinacy is that of independent exponentials. No first-count UI is needed for this bounded local-law argument. Integrable tails are controlled using the exact first root intensity and bounded auxiliary mean marks. For fixed probe list the unmarked positive-profile statistic F_N and the finite vector Z converge jointly in law to F and Z given by the corresponding line formulas: Re H's are positive integrable Cauchy sums over marked labels, and Im(H-H_0) sums have integrable inverse-square tails by (6); compact kernel convergence is the usual cot-to-line limit. None of these variables uses the omitted Y_v. If the limiting realization is nonempty, its positive marked Cauchy fields are strictly positive. If empty, they and all centered differences are zero. At every fixed u>0, the rational expression F(P_Z(u)+P_Z(-u)-2) is continuous at the resulting vector almost surely: nonempty configurations have strictly positive imaginary denominators, and in the empty case all Z=0, for which u!=0 suffices. The finite bound from (1), or bounded clipping that fixes its actual range and hence its limit, permits expectation convergence at each u. Integrate with (8) to obtain the exact weak-limit generator formula

 J_N(F;U_N) -> J(F;mu):=integral_0^infty E_{mu,marks} F[P_Z(u)+P_Z(-u)-2]du.   (9)

This functional depends only on the rooted weak law, even under escaped Hilbert gauge or lost first intensity. The same holds with the actual native bridge state replacing Haar. If a sequence of stationary laws mu_j->mu is realizable by suitable finite arrays, the right side is continuous for the same bounded-test/truncated-tail argument (the first intensities <=1, marks preserve these means, interlacing bound passes to each limit); alternatively diagonal realization and uniform finite estimates give the result. The vacuum contribution is exactly zero.

## 5. Exact one-ratio integral, and finite character eigenvalues

For a single ratio pair put Z_C=a_C+i b_C, Z_A=a_A+i b_A, b_A>0. Translating u by a_A and taking the symmetric PV, the difference rational function has odd part -2(a_C-a_A)u/(u²+b_A²) and even part [(a_C-a_A)^2+b_C²-b_A²]/(u²+b_A²). Thus

 J(F;mu)=pi E F [(a_C-a_A)^2+b_C²-b_A²]/b_A
        =pi E F [2(b_C-b_A)+|Z_C-Z_A|²/b_A].                         (10)

In the vacuum set the expression is defined as zero. Comparability (6) makes its absolute value <=C F R_v and integrable; this also follows from (8). This is a signed algebraic positive/linear balance: the second term is nonnegative, the first is signed. It is not pure nonnegative dissipation or an actual stationarity identity for the native map. For several ratios, one obtains the rational upper-half-plane residue sum after subtracting the 1/u odd term, or ordinary symmetric real integration; repeated probe denominators cause only higher order poles. No exact multi-ratio evaluation is presupposed.

There is also a simple finite group diagonalization of the new jump generator. For any irreducible unitary representation rho of U(N), of dimension d, let W be the integer multiplicity-weighted character weights under diag(e^{i phi},1,...,1). Haar v conjugation of the reflector is central. Schur's lemma therefore gives eigenvalue (character ratio minus one) E[e^{i phi W}-1] for the averaged update minus identity on each matrix coefficient. Symmetric cot-level integration, dz=dphi/(2 sin²(phi/2)) with orientation reversed, yields

                         generator eigenvalue = -2pi E|W|.          (11)

Indeed the imaginary term cancels under phi->2pi-phi, and integral_0^{2pi}(1-cos(n phi))/(2sin²(phi/2)) dphi=2pi |n| by the elementary finite Fejer identity (geometric-series squared magnitude). The fixed finite representation has finitely many integer weights, so linearity and PV are legitimate. Haar invariance for each reflector implies J(F;Sine_2)=0 by finite Haar calibration, (9), and unchanged finite CUE eigenangle law; for a scaled sine process of intensity lambda>0 the line H fields scale by lambda (with probe heights and centers multiplied by lambda on scaling to the unit-density process), and a change of integration variable u/lambda multiplies the generator by lambda, so it vanishes there as well. This last assertion is about the line formula, including components whose intensity exceeds one, not a unit-root finite realization of that individual component. Formula (11) identifies positive decay rates in finite dimension for nontrivial charged weights; it is not the quadratic Casimir heat generator, nor a uniform microscopic contraction estimate.

## 6. Exact broad-Poisson jump entropy identity

For the unweighted positive density R=X_h at one fixed height h>0 and bounded convex C² Phi (in particular Phi(x)=exp(-D x)), the same gauge-free weak continuity proof applies to Phi(R): rank-one interlacing gives bounded density change, the marked Herglotz derivatives are controlled by the local marked density, and for Laplace Phi the same exponential damping covers large R. At finite N this gives the following exact identity, with h dimensionless as in §1. Since partial_h log |D_U|² = R-1, equation (2) gives the density increment ΔR=2 Re[-i partial_h H_v/(u-Z)], keeping the original unshifted z fixed during differentiation, then translating to u. If Z=a+i b, H_v=b+i Y, this is

 ΔR(u)=2[(partial_h Y)(u-a)+b partial_h b]/[(u-a)^2+b²].

 Direct PV and ordinary square integration give

 PV integral ΔR du=2pi partial_h b,
 integral (ΔR)^2 du=2pi |partial_h H_v|²/b.

 The last follows by the identical integrals of y²/(y²+b²)² and b²/(y²+b²)², each pi/(2b); the mixed odd term vanishes. The signed derivative expectation of b over marks is partial_h R for Haar (exact mean Nw=1). Decompose Phi(R+ΔR)-Phi(R) into its linear term and nonnegative convex Taylor remainder. Consequently for Haar marks the exact finite relation is

 J_N(Phi(X_h);U)=2pi partial_h E_X Phi(X_h) + E_{X,v} integral_R [Phi(R+ΔR)-Phi(R)-Phi'(R)ΔR]du.  (12)

The right remainder is nonnegative. It is absolutely integrable: |partial_h H_v|<=C b/h by each positive Poisson summand, so integral ΔR² du<=C b/h²; average b is one, and Phi'' is bounded. The finite identity includes Phi(x)=x² with the exact quadratic remainder; for unbounded Phi no weak passage is asserted absent moment control. In particular for bounded Laplace tests, stationarity of the new generator imposes the actual radial convex-entropy balance (12) with a nonnegative jump-production term. It need not be the same as the prior Dyson diffusion chain rule. Comparing the finite central charge-zero character rates, rank-one second-moment covariance gives E W²=C_2/[N(N+1)] in the unnormalized Hilbert--Schmidt metric, whereas the microscopic Dyson rate is 2pi² C_2/N². Since integer |W|<=W², the new central decay rate 2pi E|W| is at most N/[pi(N+1)] times that Dyson rate. No reverse comparison uniform over irreps is claimed.

**Frontier and attribution.** The rank-one weighted interlacing, reflection equation and invariant sine law are prior: Najnudel--Virag, *The bead process for beta ensembles*, arXiv:1904.00848, equation (1) printed p.1 / PDF index 1 and Theorem 9 printed p.16 / PDF index 16 (locators already independently checked in the rank-one companion). Their far-field constant is prior. The new statement here is exact cot-level Lebesgue PV translation, positive damping uniform tail, gauge-free generator weak continuity (including nonunit density/lost mass), native fixed-design implementation, and explicit generator identities. If actual stationary weak-law constraints J(F;mu)=0 for the complete positive ratio hierarchy could be proved for the native pin and then identified, they would bypass the *fixed-level* far-gauge problem. Neither native stationarity nor a uniqueness law for this new generator is proved here; do not identify its vanishing with Dyson heat stationarity without an additional argument.
