# Actual diffuse phase transfer for bounded positive Ward tests and their exact generator-diagonal bilinear reduction

**Status.** The finite bilinear identity below concerns the true native generator-diagonal phase family, without replacing it by Haar. The bounded marked residuals transfer in the actual rigorously available slowly super-Planck phase-stability regime. New conditional route: all cubic/profile and Ward evaluation may be done in such a *weak-law-transferable small phase ensemble*, with no requirement to transfer its unbounded third moments to the pin; then the weak Sine₂ law at the pin follows. The actual weighted Gram errors and score cancellation are not proved. This does not give the unmarked canonical statistic at the pin without its own pair UI, and does not solve BGS.

Inputs: TRACE-1953, `native_generator_phase_diffuse_super_planck_local_rigidity.md`, especially Theorem 1 (exact centered RMS matching), §3 (same-origin coupling), §4 (explicit scalar parameter width); TRACE-1963, `native_generator_phase_brownian_weighted_dyson_residual.md`, equations (1)--(5). New companion hierarchy `native_positive_poisson_probes_generate_screened_marked_ward.md` (source SHA 02a40a5f1b6dd18e9e2f6ba7fc42fee8ca9cebc22437ce433ba13899359a0ae7), its screened identification theorem and positive cubic-profile compactness. No priority claim is made for elementary transport of smooth linear statistics or the previously known weighted Dyson integration by parts.

## 1. Uniform Lipschitz comparison of the entire bounded marked residual, with no count UI

Fix one of the compact positive-coordinate-cutoff probe tests of the preceding hierarchy. In dimension $N$ its scalar functions are finite real linear combinations of genuine positive circular Poisson kernels $b_w(x)=-\Im k_N(w-x)$, $k_N(u)=(\pi/N)\cot(\pi u/N)$, at finitely many fixed upper probes $w$. Put $B_w=S_{b_w}$ and $a_w(x)=\Re k_N(w-x)$; $S_h=\sum_j h(x_j)$ for the true common-origin spectrum. Let $u,v,a_0,\ldots,a_d$ be the probe combinations, with $a_0$ a nonzero nonnegative combination, and $g$ a bounded smooth scalar of their linear statistics with bounded first two derivatives and compact support in the first positive coordinate $S_{a_0}$. Its field is $f_i=G(S_vu_i-S_uv_i)$, $G=g(S_{a_0},\ldots,S_{a_d})$. Denote the finite unweighted screened residual averaged over one origin by $\mathscr W_N(U;f)$.

Let two arbitrary $N$-labelled spectra be matched with circular unfolded distances $\delta_j\ge0$, allowing a common rotation of either spectrum first, and put $d=N^{-1}\sum_j\delta_j$. For any $C^1$ periodic scalar function $h$ the coupling with the same uniform origin satisfies exactly
\[
        E_s|S_h^{(1)}-S_h^{(2)}|\le d\int_{\mathbb T_N}|h'(x)|dx.     \tag{1}
\]
To check, integrate each difference along a shortest displacement arc, average its derivative over the whole circle and sum; a label with displacement $\delta_j$ contributes at most $\delta_j N^{-1}\int |h'|$. The common rotation does not change either marginal expectation. No maximal matching displacement or point-count assumption appears.

The full residual of a fixed probe wedge is a fixed finite polynomial in linear spectral statistics, multiplying values of $g$ and its first derivatives. This follows from the trace-loop companion and $\mathcal A_N(b_w)=2S_{a_w}B_w$. The leading terms take the form
\[
          2 G B_wB_z S_{a_w-a_z}                                      \tag{2}
\]
for two elementary probes, summed by bilinearity. The other linear statistics are same-label products such as $S_{uv'}$ and $S_{u a_j'}$. In particular use the **difference** $a_w-a_z$, not an unbounded real drift individually.

All kernels entering these linear statistics have uniformly bounded $L^1(\mathbb T_N)$ derivative norms for sufficiently large $N$. The positive probes and their derivatives are periodizations of integrable line Cauchy kernels and their derivatives; for a product use the uniform sup norms and the product rule. For $a_w-a_z$, integrate the Cauchy--Riemann derivatives of $b$ along any fixed compact path joining $w,z$ in the upper half-plane: the integrals of the resulting $x$ derivatives of the Poisson kernels are bounded by the corresponding line integrals and the fixed path length. This also proves the same statement for any further fixed probe derivative. Moreover every kernel in this finite list is pointwise bounded in absolute value by $C_f a_0(x)$, since each positive fixed probe is comparable to $(1+d_N(x,0))^{-2}$, products and derivatives have at least its decay, and the conjugate difference is the stated compact path integral. These are deterministic kernel bounds.

Use the vector $Y$ of these finitely many linear statistics, with first component $Y_0=S_{a_0}\ge0$. Every spectrum gives a vector in the closed convex cone $\{|Y_l|\le C_fY_0\}$. The finite residual polynomial times $g$ or $\partial_jg$ defines a smooth function $\Phi_N(Y)$ whose gradient is bounded on this cone by a constant depending on the fixed test only, uniformly in $N$: where $Y_0>K_g$ all marks and derivatives vanish, and on $Y_0\le K_g$ the cone is compact and the polynomial coefficients (the actual elementary probe coefficients) are bounded. The gradient uses at most the bounded second derivatives of $g$. Thus the mean value theorem on the segment between observation vectors gives global Lipschitz comparison on the feasible cone, regardless of how big the unclipped observations could be when the mark is zero. Apply (1) to each component. We have proved the **actual uniform deterministic transport bound**
\[
       |\mathscr W_N(U_1;f)-\mathscr W_N(U_2;f)|\le C_f d .           \tag{3}
\]
It also holds in expectation for a random matching. This is stronger than merely knowing continuity under an unverified process limit and requires no microscopic count bounds, because the fixed positive mark makes the residual bounded and globally Lipschitz on the feasible observation cone. It is not a bound for unmarked cubic or bare trace-square energies.

## 2. Exact application to the literal near-pin and diffuse-generator phase regimes

Keep $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, and the actual generator-diagonal phase perturbation $V_N=e^{iD_N}U_N$ of TRACE-1953 in its original exact generator eigenbasis. Denote by $P_N$ its centered diagonal projector on normalized HS, $H_N\le P_N$ the actual high-rank diffuse subprojection, and $E_N=P_N-H_N$ of rank $r_N=o(N)$, with the exact same definitions as that theorem. To avoid a collision of notation here $\mathcal E$ below is a scalar Gram error, not this projector. That theorem supplies a slow $a_N\to\infty$ and a uniform $\epsilon_N$ with $a_N\epsilon_N\to0$, $a_N\sqrt{r_N/N}\to0$, and centered matched RMS radian displacement
\[
 \sigma_N\le\epsilon_N\|D_N^0\|_{2,N}+\|E_ND_N^0\|_{2,N},\qquad
       D_N^0=D_N-\operatorname{Tr}(D_N)I/N,
       \quad\|D_N\|_{\mathrm{op}}\le C a_N/N.                      \tag{4}
\]
Subtract the exact common scalar shift (which origin averaging ignores). Mean unfolded displacement $d$ is then at most $N\sigma_N/(2\pi)$; taking geodesic distance cannot increase the lifted distance in (4). It follows from (3) that for every fixed positive marked screened test
\[
 |\mathscr W_N(V_N;f)-\mathscr W_N(U_N;f)|\le C_f N(\epsilon_N\|D_N^0\|_{2,N}+\|E_ND_N^0\|_{2,N}).        \tag{5}
\]
Thus it tends to zero for the deterministic diffuse directions $N\|E_ND_N^0\|_{2,N}\to0$, uniformly when that bound is uniform. It tends to zero in mean for the actual independent bounded centered phase entries of TRACE-1953: indeed $N^2 E\|E_ND_N^0\|_{2,N}^2\le C a_N^2 r_N/N\to0$. For the explicit scalar-parameter corridor $|t-\tau|\le B_N/N^2$, $B_N=o(\sqrt{\log N})$, the same result holds uniformly with error $O_f(B_N/\sqrt{\log N})$, because the actual RMS radian displacement is $O(B_N/(N\sqrt{\log N}))$ by the logarithmic quantum-ergodic argument in TRACE-1953 §4. This is a true physical noise-removal estimate for every bounded marked residual of the sufficient positive hierarchy. No square-root transfer for the unbounded positive cube is claimed from (5).

## 3. Exact weighted phase-family Ward as finitely many generator-diagonal spectral bilinear forms

For the same actual phase family $V(d)=\operatorname{diag}(e^{id_i})U_N$, fix a phase of simple spectrum, an orthonormal Floquet eigenbasis $\psi_a$, intensities $p_{ia}=|\langle e_i,\psi_a\rangle|^2$, and the real symmetric stochastic intensity Gram $C_{ab}=\sum_i p_{ia}p_{ib}$. These are the exact inputs of TRACE-1963, not the one-step transition matrix. For functions of unfolded eigenangles write $x,y$ also for the vectors of their evaluations. Their weighted bilinear is
\[
          x^T C y=\sum_i\langle e_i,x(V_s)e_i\rangle\langle e_i,y(V_s)e_i\rangle,                  \tag{6}
\]
where $V_s$ includes the common scalar origin shift in the functional calculus and $x(V_s)$ denotes the corresponding spectral function, not a generator derivative. For real functions this is the true generator-diagonal HS scalar product (unnormalized) of the diagonal projections. Both $x,y$ can be positive resolvent probes, decaying differences or derivatives. The exact weighted unfolded divergence is
\[
 R_C(f)=\sum_{a,b} C_{ab}\partial_{x_b}f_a+2\sum_{a<b} C_{ab} k_N(x_a-x_b)(f_a-f_b).               \tag{7}
\]
As in TRACE-1963 use the simple phases of the actual phase family; degeneracies cause no problem in the unweighted comparison, and we do not require a separate weighted formula at a collision phase. In a smooth phase integration the simple set is full measure when a simple phase exists, as in that input.

For any single-coordinate probe function $u$ put
\[
  \mathcal A_C(u)=\sum_a C_{aa}u'_a+2\sum_{a<b}C_{ab}k_N(x_a-x_b)(u_a-u_b).
\]
For $u=b_w=-\Im r_w$, the exact cotangent identity in the companion yields
\[
 k_N(x_a-x_b)(b_w(x_a)-b_w(x_b))=a_w(x_a)b_w(x_b)+a_w(x_b)b_w(x_a),\qquad b_w'=2a_w b_w.
\]
Using symmetry of $C$ and adding the diagonal part gives the **closed weighted loop**
\[
                        \mathcal A_C(b_w)=2a_w^T C b_w .             \tag{8}
\]
It holds for every $C$ of the stated symmetric form (indeed every symmetric weight matrix), hence also for the real linear combinations of probes.

Now differentiate the full marked wedge $f_a=G(S_vu_a-S_uv_a)$ in every coordinate, *including* the derivatives of the two linear statistics. The result is
\[
 \begin{split}
 R_C(f)={}&G[S_v\mathcal A_C(u)-S_u\mathcal A_C(v)+u^TCv'-v^TCu']\\
          &+\sum_{j=0}^d(\partial_j g)(S_{a_0},\ldots,S_{a_d})
                         [S_v u^T C a_j'-S_u v^T C a_j'] .           \tag{9}
 \end{split}
\]
For verification, $\partial_b f_a=(\partial_bG)(S_vu_a-S_uv_a)+G[v_b'u_a-u_b'v_a+1_{a=b}(S_vu'_a-S_uv'_a)]$, which yields (9) with linearity of the weighted pair term. Thus all weighted physical discrepancies in this genuine positive probe test involve finitely many **generator-diagonal bilinears of linear spectral functions**. There is no need to compare a full $N\times N$ intensity Gram entry-by-entry on all angle pairs for this sufficient family.

For the exact Haar benchmark $C_*=(I+\mathbf1\mathbf1^T)/(N+1)$, screening gives $(N+1)R_{C_*}(f)=\mathcal W_N(f)$: the extra all-one derivative contribution is $\sum_b\partial_b(\sum_a f_a)=0$, while offdiagonal weights are exactly $1/(N+1)$. Write
\[
                \mathcal E_C(x,y)=(N+1)x^T C y-S_xS_y-S_{xy}.         \tag{10}
\]
The full Gram discrepancy $(N+1)R_C(f)-\mathcal W_N(f)$ is exactly obtained by replacing each bilinear in (8)–(9) by (10), leaving all the scalar factors and marks unchanged. This is a finite collection of explicitly signed marked bilinear targets, not a uniform pairwise overlap condition. For the leading conjugate terms, choose one reference real probe $a_{\rm ref}$; since $a_w-a_{\rm ref}$ decays as a positive probe by Cauchy--Riemann, all but one term have both arguments controlled by the positive mark. The remaining pairing has the precise screened form
\[
  2G\,\mathcal E_C\bigl(a_{\rm ref},S_vu-S_uv\bigr)
  =2G\left[(N+1)\sum_i\langle e_i,a_{\rm ref}(V_s)e_i\rangle\langle e_i,(S_vu-S_uv)(V_s)e_i\rangle-S_{a_{\rm ref}(S_vu-S_uv)}\right],                  \tag{11}
\]
because $S_{S_vu-S_uv}=0$. This isolates the single centered generator-diagonal pairing carrying the potentially nonsummable real conjugate tail; one cannot simply declare the weighted tail screened from the unweighted zero-sum property.

For the exact phase score term, let $s_i=\partial_{d_i}\log\rho$ for a $C^1$ phase density as in TRACE-1963, $S=\operatorname{diag}(s_i)$ and $h_a^{\rm sc}=\langle\psi_a,S\psi_a\rangle$. Set the angular vector field $F_a(\theta)=(2\pi/N)E_s f_a(x(s))$, where $s$ here denotes the common origin, distinct from the phase scores $s_i$. It is smooth, equivariant and rotation-invariant globally for these probe tests (unlike count-discontinuous fibre tests). Angular differentiation and averaging give $\mathcal R_C(F)=E_s R_C(f)$ by the units conversion, and the exact TRACE-1963 identity is
\[
 E_\rho\mathcal R_C(F)=-E_\rho\sum_i\left(\sum_a p_{ia}F_a\right)s_i .
\]
The right hand side is exactly
\[
 -\frac{2\pi}{N}E_{\rho,s}G\sum_{a<b}(u_a v_b-u_b v_a)(h_a^{\rm sc}-h_b^{\rm sc}).                  \tag{12}
\]
This is the screened **relative diagonal score** target. A common shift of the score in Floquet coordinates drops out. Equivalently the score contracts the centered generator-diagonal vector of the screened spectral operator $G(S_vu-S_uv)(V_s)$. The same vector occurs in (11). The finite formulas (9)–(12) give the exact necessary sign convention and normalization for future native estimates: both the score expression (12) multiplied by $N+1$, and the signed marked bilinear discrepancy from (8)–(10), must tend to zero to infer the unweighted residual by this route. The existing qualitative high-rank microscopic overlap estimates do not establish these rates. In particular subtracting the common real drift/score is not an assertion that the whole weighted pairing disappears.

## 4. Weak-law transfer without importing a phase ensemble's unbounded cube to the physical pin

There are two legitimate uses. First one may evaluate bounded unweighted screened probe tests in any of the small actual phase regimes of §2 and transfer each bounded expectation by (5); to apply the preceding deterministic screened criterion at the pin then supply its own cubic/variance hypothesis. Second, and more usefully, the cubic/variance hypothesis may instead be proved for the *annealed* small phase ensemble itself, with no assertion of transferring the unbounded cubic statistic. For completeness, the preceding positive-probe density and screened identification arguments use only exact stationary intensity, finite local count moment bounds, weak tightness, and zero expectations of the finite residuals. Every random $N$-point spectrum with an independent uniform origin has exactly the same intensity one and stationarity; taking the additional expectation over that spectrum leaves every finite identity and estimate used in those arguments valid. Thus those theorems apply verbatim to its annealed one-origin laws. If the ensemble has the positive upper cubic profile bound of the cubic companion and (9)–(12) yield zero unweighted marked residuals, the annealed local law is weak Sine₂. The original literal local law is then weak Sine₂ by the actual spectral matching/weak transmission of TRACE-1953. No cubic-count UI at the pin is needed for this weak conclusion. However the canonical unbounded pair value at the pin still requires a genuine pair-UI input there (for example its previously studied one-width log-Abel cap or a cube cap), and no such input is inferred merely from stability of bounded probe residuals. The actual score and marked physical bilinear evaluations and the requisite positive profile in the available small ensemble remain the hard finite tasks.
