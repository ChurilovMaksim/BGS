# Physical half-translation separation after odd-level action filtering

**BGS-TRACE-783.** Use the original zero-character pinned operator at \(\tau=10^{-80}\), odd \(N\), and its physical map \(F=\Phi_g^{-\tau/(2\pi)}L\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), as in [FM-001](fixed_model_symmetry_theorem.md). There is an exponential separation between the actual positive two-root weights in the corrected orbit expansion and their simultaneous nontrivial half-translate. This survives odd-level action filtering, including a positive two-kernel filter on opposite vertical winding parity. The attempted bare half-translation pairing therefore cannot remove appreciable absolute variation by pairing individual coefficients. This is not a value or strict bound on the signed scalar form factor.

## 1. Physical weights and statement

Let \(H\) be the structural conjugacy \(HL=FH\) close to the identity, and let \(t\in\{0,1/2\}^2\setminus\{0\}\). The involution on physical roots is \(J_t=H\,{\rm trans}_t\,H^{-1}\), **not** physical translation by \(t\). Since \(L\equiv I\bmod2\), \(J_t\) commutes with \(F\), preserves primitive periods, and acts without fixed points. Write \(T_t(x,y)=(J_tx,J_ty)\) for its simultaneous action on ordered pairs.

Write \(\phi\) for the physical unstable log multiplier of \(F\), using any fixed norm on the one-dimensional unstable bundle. At an \(m\)-root \(x\), put \(\Lambda_m(x)=\exp(S_m\phi(x))\). The adapted expansion satisfies \(\Lambda_m(x)\ge5^m\) and its multiplier is positive; area preservation gives the other multiplier \(\Lambda_m(x)^{-1}\). Thus the root modulus is exactly
\[
 a_m(x)=|\det(I-DF_x^m)|^{-1/2}
       =\frac{e^{-S_m\phi(x)/2}}{1-\Lambda_m(x)^{-1}}.
\]
Let \(\Gamma_m=\sum_{x\ {\rm primitive}}a_m(x)\), let \(\pi_m(x)=a_m(x)/\Gamma_m\) on the primitive roots, and let \(W_m=\pi_m\otimes\pi_m\) be the ordered primitive-pair law. These are the moduli of the [corrected physical orbit expansion](physical_native_corrected_prequantum_bridge.md), since the extra vertical factor has exactly unit modulus on each real periodic fibre. No identification of this factor with the older implicit orbit subprincipal phase is used.

For probability laws \(\mu,\nu\) on the same finite set set \({\rm Aff}(\mu,\nu)=\sum_z\sqrt{\mu(z)\nu(z)}\). With \(P=P_F\), define
\[
 p=P(-\phi/2)>0,\qquad
 \Delta_t=p-P\big(-(\phi+\phi\circ J_t)/4\big).
\]
Then \(\Delta_t>0\) and, for all \(m\),
\[
 {\rm Aff}(\pi_m,(J_t)_*\pi_m)=O_\tau(e^{-\Delta_t m}),
 \qquad
 {\rm Aff}(W_m,(T_t)_*W_m)=O_\tau(e^{-2\Delta_t m}).
 \tag{1}
\]
The three exact quadratic coefficients of this literal rate are
\[
 \Delta_t=c_t\pi^2\tau^2+E_t,\qquad |E_t|<2\cdot10^{-184},
 \quad
 \begin{array}{c|c}
 t & c_t\\ \hline
 (1/2,0)&972491317/4000000\\
 (0,1/2)&735211/32000000\\
 (1/2,1/2)&311188991/1280000 .
 \end{array}                                                     \tag{2}
\]
This very small fixed exponent does not give a practical dimension threshold.

## 2. Pressure proof and arithmetic of the rate

Each of the four half-lattice points is fixed by \(L\) on the torus and by the kick: \(r,r'\) vanish at both horizontal positions, where \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\). The near-identity continuation matches these four fixed points, so \(H(a)=a\) at each. At these points \(g_{pp}=g_{pq}=0\). There \(D\Phi_g^{-\kappa}\), \(\kappa=\tau/(2\pi)\), is the exact lower shear with entry \(\kappa g_{qq}\), since the variational matrix is nilpotent. Therefore \({\rm tr}\,DF=6-4\kappa g_{qq}\). Direct differentiation of the ordinary midpoint symbol gives
\[
 1000\,g_{qq}/\pi^2=(-156848,-156752,194448,199152)
\]
in the order \((0,0),(0,1/2),(1/2,0),(1/2,1/2)\). In particular all four unstable multipliers differ. For the arithmetic, \(r''(0)/\pi^2=392\), \(r''(1/2)/\pi^2=8\), and at \(p=0,1/2\) the last cosine is \(-3/5,+3/5\); the \(r\sin(2\pi q)\) term has zero second derivative at these horizontal points. The shift in the \(p\)-dependent term of the true Weyl symbol is essential to this table.

Conjugacy by \(J_t\) gives \(P(-\phi\circ J_t/2)=P(-\phi/2)=p\). If the pressure of the midpoint were \(p\), its equilibrium law, by the variational principle, would be an equilibrium law for each endpoint potential. For a common Hölder Gibbs law, comparison of the two Gibbs estimates along a fixed orbit repeatedly traversed \(n\) times implies \(n[\phi(a)-\phi(J_ta)]=O(1)\), since the pressures agree. Take \(a=0\) and use the exact multipliers above. Thus \(\Delta_t>0\).

For (1), the periodic partition sums of fixed Hölder potentials on this mixing Anosov map have uniform upper bounds \(C e^{mP}\) and, for the primitive \(-\phi/2\) partition, two-sided bounds \(\Gamma_m\asymp e^{mp}\). These follow by the [periodic partition argument](physical_primitive_diagonal_phase_modulus_joint_20261208.md#3-the-gaussian-marginal-under-true-periodic-diagonal-weights) (also [positive mass, §1](physical_native_relinking_positive_mass.md)): the \(1+O(5^{-m})\) determinant correction is uniform; imprimitive labels cost \(O(m\lambda^{m/2})\) in count while \(a_m=O(5^{-m/2})\), with \(\lambda=3+2\sqrt2\). The latter error is exponentially smaller than the full \(-\phi/2\) partition, since \(p\ge\log\lambda-\tfrac12\log6\) in the adapted gauge. Likewise \(\sum_{F^m x=x}a_m(x)^2=O(1)\) since \(P(-\phi)=0\) by area preservation. The numerator of the first affinity in (1) is bounded by the periodic sum for \(-(\phi+\phi\circ J_t)/4\), up to a bounded factor. The product identity for affinity gives the second bound.

For (2), use the [holomorphic one-coordinate unstable potential and Haar coding](physical_exact_tripling_pressure_sign.md), in the \(S=L^{-1}\) gauge of \(F^{-1}\), pulled back to linear labels. The period sums agree with those of \(\phi\) by determinant one; the same is true after translating the labels, since translation commutes with \(L\). Equivalently compare real pressures by periodic partition sums. Write the analytic potential as \(h+\tau B+\tau^2 C+\cdots\), \(h=\log\lambda\), where \(B=(g_{pp}-2g_{qq})/(4\pi\sqrt2)\), centered for Haar. Translation is an isometry of the fixed \(1/4\)-Hölder torus norm. Both normalized potentials are therefore bounded by \(\tfrac12(3\cdot10^{10})|\tau|\) in that norm, and the same centered code norm and rank-one Riesz disk \(|\tau|\le R=10^{-19}\) from [the one-coordinate pressure disk](physical_primitive_diagonal_phase_modulus_joint_20261208.md#5-numerical-variance-and-nondegeneracy) apply to the two potentials. This uses the fixed coding at \(\tau=0\), not a pressure expansion in a scalar coefficient near another real temperature. Each pressure differs from \(h/2\) by less than .06 on the complex disk.

The order-two mean contribution cancels because the Haar means of \(C\) and \(C\circ{\rm trans}_t\) are equal. The pressure second variation (the bilateral correlation variance of the centered first perturbation under Haar) gives
\[
 [\tau^2]\Delta_t
  =\{4\,{\rm Var}(B)-{\rm Var}(B+B\circ{\rm trans}_t)\}/32
  = {\rm Var}(B-B\circ{\rm trans}_t)/32.
\]
Translation preserves Haar and commutes with the cat, which proves the last equality. The nonzero derivative modes \((k,\ell)\) satisfy \(|k|\le9,|\ell|\le1\); the expanding projection ratio is at most \(19+10\sqrt2<\lambda^2\) so only lags \(0,\pm1\) enter. In Gaussian integer units \(4000(2k^2-\ell^2)\widehat g(k,\ell)\), the translated difference keeps the modes with \(2(k,\ell)\cdot t\) odd and doubles them. The exact zero-lag/one-lag sums are respectively \((248957777600,-224)\), \((23527200,-224)\), and \((248951192800,0)\). Multiplication by \(\pi^2/(64\cdot4000^2)\), using both signed lags, gives (2). Cauchy's bound for the difference after the quadratic term is \(.12(|\tau|/R)^3/(1-|\tau|/R)<2\cdot10^{-184}\). This fixes the rate for the one unchanged literal coupling; no coupling average is taken.

## 3. Genuine filtered and winding-conditioned weights

Let \(A_x\in\mathbb R/\mathbb Z\) be the actual level-one prequantum action and \(b_x\in i\mathbb R\) the corrected fibre scalar, in the convention of [TRACE-778](physical_native_global_odd_level_shift_action_localization.md). Put
\[
 f_K(\theta)=K^{-2}\Big|\sum_{j=0}^{K-1}e(j\theta)\Big|^2,\quad
 \widetilde f_K=(f_K+f_{K+1})/2,\quad \theta=2(A_y-A_x),\quad e(s)=e^{2\pi i s}.
\]
Let \(I\) be the event that the primitive shores lie on distinct geometric orbits. Let \(D\) denote opposite vertical winding parity: for \(c(x)=(L^m-I)\widetilde{H^{-1}x}\bmod2\), the \(p\)-components of \(c(x),c(y)\) differ. This is independent of lifts and cyclic roots. The map \(T_t\) preserves \(I\) and \(D\): both winding colors add the same displacement \((L^m-I)t\bmod2\). In particular \(D\subset I\). In the following choices condition by multiplying \(W_m\) by \(G\) and normalizing:
\[
 G=1_I f_K(\theta),\qquad 1_I\widetilde f_K(\theta),\qquad
       1_D\widetilde f_K(\theta).
\]
In each case \(\mu_G=G W_m/W_m(G)\) and its actual translate satisfy
\[
 {\rm Aff}(\mu_G,(T_t)_*\mu_G)\le C_\tau(K+1)^2e^{-2\Delta_t m}.          \tag{3}
\]
For \(1_If_K\) the factor can be \(C_\tau K\). These estimates are uniform for polynomially bounded \(K\), in particular in the full \(K=o(\sqrt{X\log X})\), \(m\asymp X\) regime of TRACE-778. More generally the same proof applies whenever the corresponding displayed lower bound on \(W_m(G)\) holds. The translated weight is allowed to be a **different action test as a function of the underlying pair**; no invariance of \(A_x\) under \(J_t\) is assumed.

Indeed, \(0\le G\le1\). The affinity numerator after inserting the two masks is at most that of (1). For pure \(f_K\), bin \(2A_x\bmod1\) in \(4K\) equal intervals; the within-bin probability is at least \(1/(4K)\), and their action differences have \(f_K\ge4/\pi^2\). Removing same-orbit pairs costs \(m\sum_x a_m(x)^2/\Gamma_m^2=O(m e^{-2pm})\). For the two-kernel gate, \(S_{K+1}(\theta)-S_K(\theta)=e(K\theta)\) implies \(|S_{K+1}|^2+|S_K|^2\ge1/2\), hence \(\widetilde f_K\ge1/[4(K+1)^2]\) everywhere. The \(p\)-parity masses are \(1/2+o(1)\) each: on the mixing double torus cover whose integer lattice has even \(p\) component, every even root lifts twice and every odd root lifts zero times. Real pressure is unchanged by finite projection and the exact leading coefficient 1 of the base and cover periodic partitions gives the ratio \(1/2\). The [proved four-color count](physical_native_relinking_positive_mass.md#1-three-quarters-of-absolute-mass-is-outside-every-zero-circulation-relinking) is stronger and already includes primitive deletion. In this application use its partition proof and \(a_m=e^{-S_m\phi/2}(1+O(5^{-m}))\) for the corrected weights. Thus \(W_m(D)=1/2+o(1)\). This proves the claimed normalizers and (3).

For concreteness, if \(z(x,y)=G(x,y)a_m(x)a_m(y)e(N(A_y-A_x))\exp[(b_y+\overline{b_x})/N]\), then pairing on the \(T_t\)-orbits loses at most
\[
 \sum_{x,y}\sqrt{|z(x,y)|\,|z(T_t(x,y))|}
\]
from the original sum of complex moduli. This follows by the reverse triangle inequality on an orbit of size two; the original loss is at most twice the smaller modulus. Thus \(1-O_\tau((K+1)^2e^{-2\Delta_t m})\) of the original complex variation survives. The losses of the separate positive and negative real-part masses have the same absolute upper bound; a fractional statement for either real mass would require a separate lower bound. Pairing alone does not bound the signed scalar, which could still cancel between involution orbits.

The same assertions hold with nonnegative clock and odd-level weights, retaining \((N,m)\) as part of the index and applying \(T_t\) only to the roots. In particular with the smooth odd-level averaging weights and canonical clocks of TRACE-778 the relative error in (3) is exponentially small. Linearity separately gives the prior signed identity \(\overline{C_N[\widetilde f_K]}=\overline{V_N}-4+o(1)\) **without** the parity mask \(1_D\). No signed identity for the parity-conditioned part follows from (3).

## 4. Fixed covering-graph pairs and prior scope

Let \(J=H\,(B\cdot+t)\,H^{-1}\) where \(B\) is nonsingular integral and commutes with \(L\), and \(Lt=t\bmod1\). Suppose this map moves at least one of the four protected fixed points to another one (in particular any nonzero protected \(t\) works). It is a finite-to-one factor of \(F\) of degree \(|\det B|\), not in general a symmetry diffeomorphism. The dynamics maps each fiber bijectively to the next, so life histories over a full base orbit have at most \(|\det B|\) choices. Relative entropy is zero, and every invariant base probability lifts by the invariant uniform fiber law. Consequently \(P(-\phi\circ J)=P(-\phi)=0\). The same midpoint Gibbs comparison at the moved fixed point gives \(P(-(\phi+\phi\circ J)/2)<0\). For each source there are at most \(m\) cyclic roots of the image orbit, with identical determinant weights; the periodic partition bound therefore gives
\[
 \sum_{\substack{F^m x=x\\y\in\{F^jJx:0\le j<m\}}}a_m(x)a_m(y)
 \le C e^{-c_\tau m}.
\]
Each pair in this sum has both roots at clock \(m\), including when the image has smaller least period. The stated bound absorbs the factor \(m\), and is valid after all absolute-bounded masks. It is not uniform over moving slopes. The broader [fixed rational-correspondence theorem](rational_correspondence_rigidity_20261202.md), §§3–4, already bounds these graphs for the original implicit coefficients, including the remaining non-power slopes and fixed nonzero translations of powers. The pressure argument here is only a shorter protected-point proof for this subclass. It must not be added as a new independent signed compensator.

## Appendix. An explicit exceptional primitive witness to failed termwise matching

This example is independent of the positive-law estimate. It shows the filter itself need not agree across a pair and its simultaneous translate, although the exact relative winding does. Both witness graphs are exponentially negligible by §4.

Take \(t=(1/2,0)\), \(D_m=L^m-I\), \(n=(1,0)\), \(X_m=D_m^{-1}n\), and \(Z_m=2X_m\), in linear labels. The pair \((X_m,Z_m+t)\) is translated to \((X_m+t,Z_m+2t)\). For large \(m\) all four labels are primitive: with \(\mu=(3+2\sqrt2)^{-1}\) and bare eigenprojections \(P_u,P_s\),
\[
 L^j D_m^{-1}n=\frac{\mu^{m-j}P_un-\mu^{j}P_sn}{1-\mu^m},\quad 0\le j<m
\]
(and likewise for \(2n\)). The middle half of the orbit converges uniformly to \(0\), while the time-zero limits \(-P_sn,-2P_sn\) are nonzero on the torus. A proper period divides \(m\), is at most \(m/2\), and has a positive multiple in the middle half, a contradiction. Translations by \(t\) commute with the bare map and preserve least period.

The bare prequantum action in the \(p\,dq\) gauge at a lift \(z\) with winding \(v=D_m z\) is
\[
 A_0(z)=\tfrac12[\sigma(v,z)+v_qv_p]\bmod1,\qquad
 \sigma(v,z)=v_q z_p-v_p z_q.
\]
It is the bare endpoint primitive \(\tfrac12[(L^mz)_p(L^mz)_q-pq]\) minus the closing gauge \(v_p q\); see [the odd deck convention](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), (9.3), (9.6). For \(r=D_m t\) exact expansion gives \(A_0(z+t)-A_0(z)=A_0(t)+\sigma(v,t)\bmod1\), by bilinear symplectic invariance and integrality of \(v_q r_p\). If \(m\equiv1\bmod4\), \(r\equiv(1,3)\bmod4\) by \(L^4=I\bmod8\), and \(A_0(t)=3/4\bmod1\). Relative winding is \(n+r\) on both sides, with color \((0,1)\); the two shores cannot be on the same orbit. At zero kick the bare action-gap shift is \(1/2\), giving exact opposite odd carriers at equal modulus and equal \(f_K\).

At the pinned kick this filter equality fails. For \(F_s=\Phi_g^{-s}L\), \(0\le s\le\kappa=\tau/(2\pi)\), let \(H_s\) be the near-identity structural conjugacy and set
\[
 b(v)=\int_0^\kappa g(H_s v)\,ds .
\]
The level-one principal action at \(H_\kappa z\) differs from \(A_0(z)\) by \(S_m^L b(z)\bmod1\) up to a common clock scalar: differentiate the periodic stationary action in the parameter with fixed winding. The critical-position derivatives vanish, and the explicit time derivative is the sum of \(g\) at the ports. In the corrected prequantum lift this uses the same \(p\,dq\) connection and closing gauge, as in [TRACE-765 B–G](physical_native_corrected_prequantum_bridge.md), not an identification of subprincipal phases. The periodic root branch is differentiable by the implicit-function theorem at each fixed \(m\); this does not differentiate the conjugacy in its spatial argument.

The protected values give \(b(0)=.9\kappa,\ b(t)=-1.1\kappa\). The uniform \(1/4\)-Hölder conjugacy estimate from the analytic construction in §2 gives \([b]_{1/4}\le 4\cdot10^4\kappa\) in the fixed eigenmetric, with ample slack. Split the exact hyperbolic orbit formula at \(m/2\) to obtain, for \(a=0,t\) and \(v=n,2n\),
\[
 S_m^L b(a+D_m^{-1}v)=m b(a)+C_a(v)+O(e^{-c m}),
\quad
 C_a(v)=\sum_{j\ge0}[b(a-\mu^jP_sv)-b(a)]
       +\sum_{j\ge1}[b(a+\mu^jP_uv)-b(a)].
\]
Indeed on each half the discarded opposite tail is \(O(\mu^{m/2})\); Hölder powers, the denominator \(1-\mu^m\), and truncation of the convergent tails leave an exponential error. The four series together have modulus at most \(10^{11}\tau\), using \(\mu^{1/4}<.65\), bounded vectors \(P_s v,P_u v\) and the displayed Hölder constant.

The two actual principal action gaps in the displayed order of pairs, denoted \(\delta_m,\delta'_m\), therefore satisfy
\[
 \begin{split}
 \delta_m&=3A_0(X_m)+3/4-2\kappa m+C_t(2n)-C_0(n)+O(e^{-cm}),\\
 \delta'_m&=3A_0(X_m)-3/4+2\kappa m+C_0(2n)-C_t(n)+O(e^{-cm})
 \end{split}
 \qquad(\bmod1).
\]
Since \(A_0(X_m)\to-1/(4\sqrt2)\), their sum stays separated from the half-integers in the limit: its real limit is \(-3/(2\sqrt2)+O(10^{11}\tau)\), and \(21/20<3/(2\sqrt2)<11/10\). For \(m=4j+1\) the first gap is \(\alpha j+\beta+O(e^{-cm})\bmod1\) with irrational \(\alpha=-4\tau/\pi\). For every convergent \(p/q\) to \(\alpha\), select \(0\le j<q\) so \(jp/q\) lies within \(1/(2q)\) of the target \(-\beta\). The true error is \(\le3/(2q)\). If the selected indices are unbounded this supplies an unbounded subsequence with \(O(1/j)\) error. Otherwise a recurring \(j_*\) hits the target exactly and one uses \(j_*+q\) along the convergents. Thus on infinitely many odd clocks \(\operatorname{dist}(\delta_m,\mathbb Z)\le10/m\). For any \(N\asymp m\) in the original odd canonical band and \(K\to\infty\), \(K=o(m)\), this gives \(f_K(2\delta_m)\to1\), \(f_K(2\delta'_m)=O(K^{-2})\); the same is true of \(\widetilde f_K\). The underlying determinant modulus products are comparable by the same two-tail argument for the Hölder log unstable multiplier, since both have bulk exponent \(-m(\phi(0)+\phi(t))/2\). An identical compatible winding character on the two pairs cannot repair the discrepancy: translation adds exactly the same \(r\) to both decks. No conclusion for the sum over other primitive pairs follows.

In physical coordinates the two witness graphs have slopes \(2I\) with offsets \(t\) and **zero**, respectively. The zero-offset graph is also covered by §4: \(2I\) maps every nonzero protected fixed point to \(0\), where the unstable multiplier differs. In particular these exact witnesses alone are not a macroscopic spectral discrepancy.

## Reproducibility

The accompanying [exact Python replay](../../computations/verification/replay_native_half_translation_pressure.py) independently assembles the ordinary Weyl Fourier polynomial, checks the four protected Hessians, covariance numerator and quadratic rate for each half-translate, and the exact modular and rational finite ingredients of the witness. It uses no floating-point summation and fails closed under ordinary Python and under -OO. Neither it nor a finite physical computation certifies the analytic pressure/Gibbs comparison, the spectral asymptotic, or the continued-fraction subsequence.

[Exact finite verification and scope](../../evidence/research/20261215_half_translation_majorant_separation/README.md).
