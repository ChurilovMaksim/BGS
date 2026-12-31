# Actual anti-compatible half-clock scattering at the canonical RMS scale, and uniform cross-Kraus purity

**Scope.** Literal odd tower $N=41^n$, $\tau=10^{-80}$, the original one-copy unitary $U=U_N$ and exact dual Bloch returns. We identify the positive character average defining the static difference Half fold with a two-seam echo of actual physical deformed Weyl holonomies, to an error $o(\sqrt N)$ in the root-second-moment norm. This is the scale needed for the original canonical $o(1)$ Half deletion, not merely an $o(1)$ error in normalized scalar traces. We also give the exact cross-calendar Kraus block identity and a uniform shifted-displacement extension of the separately proved one-kick center-Kraus purity estimate. Neither result evaluates the remaining echo energy or the complete signed $J_2$; in particular no independence of the two opposite winding loops is presumed.

## 1. Conventions and anti-compatible root set

Put $L=(3,-4;-2,3)$, $\lambda=3+2\sqrt2$, $B=L^{-\mathsf T}$ and $J=(0,1;-1,0)$. Thus $LJ=JB$; the exact scalar-free/dual dictionary of `native_scalar_free_dual_holonomy_coordinate_dictionary.md` (SHA256 `6f79c90db72ce1d4a6fe386593fd81df8749b8d7029d3ef067fc03692763439f`) maps a dual twist lift $\xi$ to physical center $x=J\xi$ and integer winding $l$ to $Jl$. The signs and lifts apply to the actual physical matrix Hamiltonian including the required half-period shifted p term. A common unit chart scalar disappears in the modulus of a trace or in adjoint action.

Set $m=2h$ and assume $cN\le h\le CN$ with fixed $c,C>0$. TRACE1972 writes its annihilator in the $R=T^{\mathsf T}=L^{-1}$ twist coordinate $\xi_0$, with $J_0=(-d_2,d_1)$ the positive quarter-rotation. Relabel to the TRACE1253 dual coordinate $\xi=J_0\xi_0$; $J_0 R J_0^{-1}=B$, so the anti-compatible set maps exactly from $\ker(R^h+I)$ to $\ker(B^h+I)$, and $x=J\xi=\xi_0$. This relabeling is unimodular, preserves normalized counting, and is the same change in the character pairing (its orientation sign has no effect on the modulus or annihilator). In TRACE1972 (`native_proper_period_displacement_exact_cyclic_difference_fold.md`, SHA `ff7fc9d672d4e21096673effbd5335cf82576bd9dcdcc26df50184eb78e3223b`) the resulting compatible twist average for the period-h structural displacement subgroup is

$$E_+(h)=\mathbb E_{\xi\in\ker(B^h+I:\mathbb T^2\to\mathbb T^2)} |\operatorname{Tr}V_{\xi,2h}|^2.$$

We use uniform probability on this finite group, not counting measure. The character pairing orientation can reverse the signs of both twists without changing the set or energy. Equivalently average over $x\in\ker(L^h+I)$ and let $n=(L^h+I)x\in\mathbb Z^2$ for a chosen lift. The labels $n$ are exactly $\mathbb Z^2/(L^h+I)\mathbb Z^2$, with one representative per coset, of cardinality $|\det(L^h+I)|$. In particular these are anti-compatible roots, not all $2h$-periodic roots. The original structural root pair formula, primitive trims, and scalar pedestal are those of TRACE1972/1974; we do not use a different primitive convention.

Let $j=\lfloor h/2\rfloor$ (lowercase clock, distinct from the fixed matrix $J$). Since $L^{-j}$ is integral unimodular, $(L^h+I)L^{-j}$ is another basis of the same integer lattice. Choose integer representatives $n$ in its half-open real fundamental parallelogram. On the stable and unstable eigenlines its multipliers are $(1+\lambda^{-h})\lambda^j$ and $(1+\lambda^h)\lambda^{-j}$, both $\asymp\lambda^{h/2}$ uniformly also at odd $h$. Hence $|n|\le C_0\lambda^{h/2}$; the shape is uniformly nondegenerate. This is a full set of balanced integer representatives at the **half** clock; the full-period winding $z=(L^h-I)n$ instead occupies a sparse sublattice and must not be substituted into a rectangular frame theorem as if consecutively sampled.

## 2. Exact leaf factorization and improved compact-midpoint error

Take the scalar-free shifted cocycle $U(x)=\exp(iN\tau A(Lx))M$ in the preceding exact chart, with $U=U(0)$. Write $P_q(x)=U(L^{q-1}x)\cdots U(x)$, and $P_{-q}(x)=P_q(L^{-q}x)^*$ for $q\ge0$. For $x-y$ in the stable or unstable leaf respectively set

$$S(x,y)=\lim_{q\to\infty}P_q(y)^*P_q(x),\qquad T(x,y)=\lim_{q\to\infty}P_{-q}(y)^*P_{-q}(x).$$

Use shorthand $S(s)=S(s,0)$ and $T(u)=T(u,0)$. These are norm limits of exact matrices with tail bounded by $C_\tau\lambda^{-q}|x-y|$. They are unitary, have exact same-leaf composition and satisfy

$$S(Lx,Ly)U(x)=U(y)S(x,y),\quad T(Lx,Ly)U(x)=U(y)T(x,y).$$

The global relative Lipschitz bound $\|U(x)-U(y)\|\le C_\tau |x-y|$ and same-leaf product telescope give the endpoint bounds $\|S(x,y)-I\|,\|T(x,y)-I\|\le C_\tau|x-y|$ and the same Lipschitz modulus in their contracting displacement along a fixed centered leaf. All are uniform in dimension and base. These exact ingredients and then the factorization below are the earlier source `native_uniform_all_periodic_center_scattering_trace_bridge.md`, SHA `1f0ac9b837d08a5a45713e1931ab80d7fb8454b1759ac8eb94052f25a104ed09` §§1–3. The factorization only uses local leaf covariance and applies to arbitrary lifts, not solely periodic ones.

Write $n=s-u$ with $s$ stable, $u$ unstable (minus the unstable projection of $n$). From $(L^h+I)x=n$:

$$x_s=\frac{s}{1+\lambda^{-h}},\quad x_u=\frac{-u}{1+\lambda^h},\quad e=L^hx=n-x,\quad e_u=-\frac{u}{1+\lambda^{-h}}.$$

Thus $|x_s-s|+|x_u|+|e_u+u|+|e_s|\le C\lambda^{-h/2}$. Put $a=L^j x_s$, $b=L^j x_u$, $c=a+b$. The two midpoint components lie in one fixed compact ball. Exact covariance first along the unstable leg to $a$ and then along the stable leg to zero yields

$$P_j(x)=T(c,a)^*S(a)^*U^j S(x_s)T(x,x_s).$$

The complementary segment via stable leg to $e_u$ and unstable leg to zero yields

$$P_{h-j}(c)=S(e,e_u)^*T(e_u)^*U^{h-j}T(b)S(c,b).$$

Multiplying gives the exact (uncompressed) half-return formula

$$P_h(x)=S(e,e_u)^*T(e_u)^*U^{h-j}W(a,b)U^jS(x_s)T(x,x_s),$$
$$W(a,b)=T(b)S(a+b,b)T(a+b,a)^*S(a)^*.$$

The earlier compact-midpoint estimate was only $O(N^{-\nu})$. We may now use the strictly stronger, independent fixed-winding estimates of `native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md`, SHA `81400a4538307d3de6fc3b711b7cc427568dc9987e0c028a533fdddb5bf51743` equations (10) and (13). Their proofs give (10) for arbitrary bounded real base differences and stable or unstable real increments, and (13) for fixed compact real stable/unstable displacement sets; neither is restricted to integral winding labels. More explicitly, on the present fixed compact set:

$$\|S(a+b,b)-S(a,0)\|+\|T(a+b,a)-T(b,0)\|\le C(1+\log N)^2N^{-b_1},$$
$$\|[S(a,0),T(b,0)]\|\le C(1+\log N)^2N^{-b_*},$$

where $b_1=\log\lambda/\log\Lambda\ge b_*=\log\lambda/(2\log\Lambda-\log\lambda)>.99$ and $\Lambda=\lambda e^{C_\ast\tau}$ is the actual homogeneous fixed-generator commutator propagation constant. Indeed the antecedent bounds are polynomial in these displacement sizes and base differences, so are uniform here. Telescoping the four fixed unitary factors and applying the commutator bound shows

$$\|W(a,b)-I\|\le C(1+\log N)^2N^{-b_*}.$$

This is not a long-time Egorov estimate. Together with the exact endpoints, it gives

$$P_h(x)=T(-u)^*U^hS(s)+O_{\rm op}(\delta_N),\quad P_h(-x)=T(u)^*U^hS(-s)+O_{\rm op}(\delta_N),$$
$$\delta_N=C\big((1+\log N)^2N^{-b_*}+\lambda^{-h/2}\big).\tag{A}$$

The second formula is the first applied to $-x$ and $-n$, without requiring that $-n$ be the selected representative of its coset. All errors are uniform in the actual balanced anti-root set. In particular $N\delta_N=o(\sqrt N)$.

## 3. Exact seam decks and RMS consequence

Let $G_n$ be the actual scalar-free integer deck Weyl with its exact projective deck convention (for example $G_z=W_N(-z_2,z_1)$ in the modulation-first convention of the maintained dictionary). From exact covariance at arbitrary integer base translations,

$$P_h(y+n)=\mathrm{phase}\ G_{L^h n}P_h(y)G_n^*.$$

The full $2h$ winding is $z=(L^{2h}-I)x=(L^h-I)n$. The correctly closed return is $V_{2h,x}=\mathrm{phase}\ G_{-z}P_h(L^h x)P_h(x)$, in the chosen physical center chart. Since $L^hx=n-x$ and $-z+L^hn=n$, this is exactly

$$V_{2h,x}=\mathrm{phase}\ G_n P_h(-x)G_{-n}P_h(x).\tag{B}$$

All phases have modulus one; $G_n^*$ equals $G_{-n}$ up to its fixed projective scalar (and in the usual ordinary convention exactly). Define the true zero-centered deformed Weyl winding

$$H_n=S(s)G_nT(u)^*,\qquad H_{-n}=S(-s)G_{-n}T(-u)^*.$$

Do **not** substitute $H_n^*$ for $H_{-n}$ at these exponentially large windings. Inserting (A) into (B), telescoping unitaries and cyclically moving the outside factors gives, for a known unit scalar phase,

$$\big|\operatorname{Tr}V_{2h,x}-\mathrm{phase}\ \operatorname{Tr}(U^hH_{-n}U^hH_n)\big|\le C N\delta_N.$$

Hence with

$$\mathscr E_{N,h}=\mathbb E_{n\ {\rm balanced}}|\operatorname{Tr}(U^hH_{-n}U^hH_n)|^2,$$

we have the exact-scale comparison

$$\boxed{|\sqrt{E_+(h)}-\sqrt{\mathscr E_{N,h}}|\le C N\delta_N=o(\sqrt N).}\tag{C}$$

This is the reverse $L^2$ triangle inequality, applied after matching the chart scalar pointwise; it does not multiply an additive normalized trace estimate by an uncontrolled full trace. In particular the stronger per-clock $E_+(h)=o(N)$ and $\mathscr E_{N,h}=o(N)$ are equivalent. More generally let $w$ be the actual bounded nonnegative compact canonical weight on $2h/N$. Apply the same reverse triangle inequality to the direct weighted sum of all finite probability spaces, with coefficient $N^{-1}\sqrt{w(2h/N)}$ per clock. Since there are $O(N)$ clocks and the error in (C) is $o(\sqrt N)$ uniformly, the two nonnegative weighted energies $N^{-2}\sum_h w(2h/N)E_+(h)$ and $N^{-2}\sum_h w(2h/N)\mathscr E_{N,h}$ have square roots differing by $o(1)$. Their convergence to zero is equivalent. The $O(1)$ scalar/diagonal pedestals and the exponentially small improper/same-geometric terms in TRACE1972/1974 are harmless at this normalization; thus the actual canonical signed proper-Half deletion is equivalent to zero limit for this echo energy.

No local rectangle one-design for a *single* $H_n$ controls this product with the correlated $H_{-n}$. The near-perfect inverse-match bound `native_terminal_antigraph_gap_and_polynomial_nearperfect_tail.md` already gives a constant gap and a polynomial tail near maximal normalized scalar overlap for arbitrary unitary terminal matrices. That does not imply $\mathscr E=o(N)$. The present new contribution is the precise anti-root two-seam identity and the RMS error at the scale required by Half.

## 4. Exact relative center cross-Kraus action

For this finite algebra statement use modular periodic Weyl labels $v=(a,b)\in(\mathbb Z/N)^2$ in shift-first notation, $T_v f(j)=e_N(b(j+a/2))f(j+a)$, $e_N(t)=e^{2\pi it/N}$, all halves modular, $\sigma((a,b),(c,d))=ad-bc$. Then $T_vT_w=e_N(\sigma(v,w)/2)T_{v+w}$. The physical ordinary-coefficient alias signs are included by expanding the literal kick $K=\sum_v\kappa_v T_v$ in this exact modular basis; no sign has been removed. Let the bare metaplectic matrix route this basis by the exact $T\in SL_2(\mathbb Z/N)$ (write $\mathsf T$ for this routing matrix below to distinguish it from the Weyl family and the unstable holonomy).

On the two physical copies change coordinates $j_+=(j_1+j_2)/2$, $j_-=(j_1-j_2)/2$ exactly. Put $D_v=T_{(a,2b)}$ in shift-first notation, so $D_vD_w=e_N(\sigma(v,w))D_{v+w}$. With $x=(v+w)/2$, $d=(v-w)/2$ the two Weyls become $D_x\otimes D_d$ (direct substitution in the given formula for the action on $j_+,j_-$). In modulation-first notation the same doubled family is $T_{(2b,a)}$. Both doubled label representations are irreducible since 2 is a unit. Consequently, by exact Weyl covariance and uniqueness up to scalar of its finite metaplectic implementer, the transformed $M\otimes M$ is, up to scalar, $M_2\otimes M_2$ with $M_2D_rM_2^*=D_{\mathsf T r}$. Thus the transformed $U\otimes U$ is (ignore its irrelevant common scalar)

$$\widetilde U=\sum_d R_d\otimes D_dM_2,\qquad R_d=\left(\sum_x\kappa_{x+d}\kappa_{x-d}D_x\right)M_2,\qquad R_{-d}=R_d.$$

Orthogonality of the modular Weyls in normalized HS and partial trace of $\widetilde U^*\widetilde U=\widetilde U\widetilde U^*=I$ give $\sum_d R_d^*R_d=\sum_dR_dR_d^*=I$ exactly. For a center matrix $X$, define

$$\mathcal C_{g,a}(X)=\sum_d e_N(\sigma(a,d))R_{d+g} X R_d^*.$$

Its full center/relative transfer block from relative Weyl label $r$ to $r'$ is, by double Weyl multiplication, exactly

$$g=r'-\mathsf T r,\quad a=-(r'+\mathsf T r),\qquad (\operatorname{Ad}\widetilde U)_{r',r}(X)=e_N(\sigma(g,\mathsf T r))\mathcal C_{g,a}(X).\tag{D}$$

Indeed with left pulse $d+g$ and right pulse $d$, the phase is $\sigma(d+g,\mathsf Tr)+\sigma(d+g+\mathsf Tr,-d)=\sigma(g,\mathsf Tr)-\sigma(2\mathsf Tr+g,d)$, as stated. This is the forward physical routing convention; reversing the order of the calendar changes the recurrence accordingly but not the purity estimate. The tape swap is relative parity conjugation, sending $D_r$ to $D_{-r}$, so the exact seam trace runs over $r_h=-r_0$ with actual intermediate relative masks. Equation (D) applies with these masks unchanged at every date. No interchange of a selected intermediate projected path with a different one is assumed.

The row/column completeness above and the block-row Cauchy inequality prove $\|\mathcal C_{g,a}\|_{{\rm op}\to{\rm op}}\le1$ and the same for its HS adjoint. For example factor the sum as the block row of $e_N(\sigma(a,d))R_{d+g}$, times $\oplus_d X$, times the column of $R_d^*$; both outside factors have norm 1. The adjoint uses the other completeness relation. These are exact finite identities.

## 5. Uniform cross-purity extension

Let $\tau_N=\operatorname{Tr}/N$ denote normalized trace, not the physical coupling. Assume the actual one-kick center-Kraus purity estimate established for the literal symbol in the companion GIPR proof:

$$\Gamma=\sum_d\tau_N((R_d^*R_d)^2)\le C N^{-1-\eta},\qquad\eta>0.$$

The estimate for $R_dR_d^*$ is identical by cyclic trace. Then for **every** $g$ and every physical center matrix $X$ (not necessarily normalized or positive), finite symplectic character orthogonality and Schatten Hölder give

$$\begin{aligned}
\sum_a\|\mathcal C_{g,a}(X)\|_{2,N}^2
&=N^2\sum_d \|R_{d+g}XR_d^*\|_{2,N}^2\\
&\le N^2\|X\|_{\rm op}^2\sum_d\sqrt{\tau_N((R_{d+g}^*R_{d+g})^2)\tau_N((R_d^*R_d)^2)}\\
&\le N^2\Gamma\|X\|_{\rm op}^2
\le C N^{1-\eta}\|X\|_{\rm op}^2.
\end{aligned}\tag{E}$$

The final Cauchy inequality uses the bijective translation $d\mapsto d+g$ on the entire residue group and hence loses no factor for the shift. The HS-adjoint counterpart is identical, replacing $R^*R$ by $RR^*$. This is an actual all-shift estimate for the crossed pulse difference and arbitrary contraction terminals, rather than only the matched $g=0$ scalar Gram term. It depends only on the already established actual GIPR, not an independence assumption or arbitrary replacement of one kick coefficient.

**Boundary.** The number of allowed $g$ variables in the actual broad mask is not small. Summing (E) naively over $g$ is actually weaker than exact unitarity $\sum_{r,r'}\| (\operatorname{Ad}\widetilde U)_{r',r}(X)\|_{2,N}^2=N^2\|X\|_{2,N}^2$. The new gain concerns fixed $g$ while the symplectic twist $a$ ranges. For the coherent signed trace the variables $a,g$ are tied together by (D) across dates; an independent Fourier sum or CP instrument cannot silently replace the exact neutral calendar sum. The echo in (C), and hence full native Half, remains open.
