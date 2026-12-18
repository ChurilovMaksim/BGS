# Uniform classical Fourier dispersion from the true contracting leaves

**BGS-TRACE-844 (scoped analytic theorem).** Keep the ordinary midpoint Weyls on the odd zero-boundary fibre, the prescribed \(\tau=10^{-80}\), and \(U_N=\exp(i\tau N A_N)M_N\). Write
\[
 L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\quad
 F=\Phi_g^{-\kappa}L,\quad \kappa=\tau/(2\pi),\quad
 \lambda=3+2\sqrt2,\quad
 \mathcal Q_N X=U_N^*XU_N.
\]
The physical symbol and its descent are [OT §5](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), and the exact bare Egorov and signs are [FM-016](egorov_overlap_rigidity.md). No boundary, coupling, or clock is averaged.

## 1. Statement

Let \(e(t)=\exp(2\pi i t)\) and \(M=\max(|v|,|w|)\) for integer Fourier labels \(v,w\), not both zero. There exist finite \(R_\tau,C_\tau\), independent of every signed clock \(k\ne0\), such that
\[
 \left|I_k(v,w)\right|
 :=\left|\int_{\mathbb T^2}e\bigl(v\cdot F^k x-w\cdot x\bigr)\,dx\right|
 \le C_\tau(1+M)^{-1/R_\tau}.                                    \tag{1}
\]
The phase uses the canonical lifts; its exponential is well defined on the torus.

Let \(\langle A,B\rangle_{2,\mathrm{av}}=N^{-1}\operatorname{Tr}(A^*B)\). For centered quantum labels suppose \(k=k_1+k_2\) with both shores of the same sign (zero allowed), and
\[
   (1+|v|)6^{|k_1|},\ (1+|w|)6^{|k_2|}
      \le N^{2/3-\gamma}                                       \tag{2}
\]
for a fixed \(\gamma>0\). Then for any fixed \(A>0\),
\[
 \langle W_w,\mathcal Q_N^k W_v\rangle_{2,\mathrm{av}}
       = I_k(v,w)+O_{\tau,\gamma,A}(N^{-3\gamma}+N^{-A}).          \tag{3}
\]
In particular, if \(|v|,|w|\le N^{1/2+\eta}\) and \(\eta+\gamma<1/6\), the conclusion holds through
\[
    1\le |k|\le
       \frac{2(1/6-\eta-\gamma)}{\log 6}\log N-4.                 \tag{4}
\]
For \(N=41^n\), \(\eta=\gamma=.01\), this includes the explicit window \(1\le |k|\le .163\log N\) for \(n\ge700\), with quantum error \(O_\tau(N^{-.03})\). The comparison also holds for arbitrary centered \(w\) if only the incoming \(v\) obeys \((1+|v|)6^{|k|}\le N^{2/3-\gamma}\), using a one-shore comparison. If \(M\ge N^a\), (1) and (3) give a power gain \(N^{-\min(a/R_\tau,3\gamma)}\).

## 2. A finite-clock input directly from the physical symbol

Set \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\) and \(r_1(q)=r(q+1/2)\). The actual symbol is
\[
 g(q,p)=\cos14\pi q+r(q)/10+r(q)\sin(2\pi q)/100-1/10
                       +r_1(q)\cos(2\pi p-\alpha_0)/100 .
\]
Its Fourier support has \(|m_q|\le9,\ |m_p|\le1\), and its Fourier \(\ell^1\) norm is below 2 by the product triangle inequality. In particular
\(\operatorname{Re}\widehat g(1,0)=.05\) and
\(\widehat g(0,1)=.005e^{-i\alpha_0}\). The lift drift \(\Phi_g^{-\kappa}-\mathrm{id}\) equals \(-\kappa X_g+O(10^6\kappa^2)\) in sup norm, since \(\|X_g\|_\infty<200\) and \(\|DX_g\|_\infty<10^4\) by the finite Fourier support. The two axis coefficients of \(X_g\) point in independent coordinate directions. Every real unit projection of that drift therefore has a Fourier coefficient of modulus greater than \(.02|\kappa|\) at one of the axes. Composing with \(L\) shows that no nonzero projection of \(F-L\) is constant.

There is an especially short all-clock way to check **nonconstant**, without trying to bound the full high-order Cartesian jets of \(F^k\). The origin is an exact fixed point. There \(D^2g=\operatorname{diag}(b,0)\), with \(b/\pi^2=-156.8+.08\cos\alpha_0\ne0\); this follows by expanding \(r\) and \(r_1=4\cos^2(7\pi q)\sin^2(\pi q)\) at zero. Thus the exact derivative is
\[
 M(t)=DF(0)=
 \begin{pmatrix}3&-4\\3t-2&3-4t\end{pmatrix},\qquad t=\kappa b,
\]
where \(0<|t|<1/4\). The generating function for this linear symplectic step, with \(p=-\partial_q S_t,\ P=\partial_Q S_t\), is
\[
    S_t(q,Q)=qQ/4-3q^2/8+(t/2-3/8)Q^2.
\]
For \(k\ge2\), take the stationary value \(A_{k,t}(q_0,q_k)\) of
\(\sum_{j=0}^{k-1}S_t(q_j,q_{j+1})\) in the intermediate coordinates. Its Dirichlet Hessian has diagonal \(t-3/2\) and off-diagonal \(1/4\), hence is strictly negative on \(|t|<1/4\). There is one stationary path for given endpoints. Differentiating its stationary value gives
\[
        \partial_t A_{k,t}=\tfrac12\sum_{j=1}^{k}q_j^2 .
\]
This quadratic form is positive definite in the two endpoints: if \(q_1,\dots,q_k=0\), the first interior equation forces \(q_0=0\). Hence \(A_{k,t}-A_{k,0}\) is definite for every nonzero \(t\) in this interval. If \(M(t)^k\) and \(L^k\) send some same initial phase vector to the same final one, both endpoint derivatives of these two actions agree there. Definiteness forces both endpoint positions to be zero; the unique stationary path then forces both endpoint momenta to be zero. Thus \(M(t)^k-L^k\) is invertible. The inverse-matrix identity gives the same conclusion for \(k\le-2\).

It follows that for all \(|k|\ge2\), no nonzero scalar projection of the periodic drift \(F^k-L^k\) can be constant: its derivative at the origin is onto. The case \(k=1\) is the axis argument above. The case \(k=-1\) follows from \((F^{-1}-L^{-1})\circ F=-L^{-1}(F-L)\) in the lifts. In particular, for a finite collection of nonzero clocks a compact real-analytic finite-type argument in Cartesian charts applies: if all derivatives of order at least 2 of a real projection of a periodic drift were zero at a point, analyticity would make it affine and then constant. Compactness, directional polarization of each nonzero jet, and the usual localized one-dimensional van der Corput estimate give a common finite order and constants for the finite collection. The linear \(w\cdot x\) does not enter those jets. Area substitution \(y=F^k x\) interchanges \(v,w\) and changes \(k\) to \(-k\), up to conjugation of the integral, so this finite-collection bound uses the larger frequency.

## 3. Common true leaf charts and a uniform longitudinal derivative

Use the fixed real adapted eigenbasis of \(L\). In coordinates centered along any real orbit, \(F\) or \(F^{-1}\), ordered expanding coordinate first, has holomorphic local form
\[
   (z,\zeta)\longmapsto(\lambda z,\lambda^{-1}\zeta)+E(z,\zeta),
   \qquad E(0)=0,\quad |\partial E|<10^{-4}
\]
on a common polydisc. For example an adapted radius \(10^{-4}\) suffices: on a physical imaginary strip of width .01 the finite-symbol bound gives \(\|DX_g\|<2\cdot10^4\), and on a half-width strip the complex flow stays inside it and differs from identity in derivative by at most \(\exp(2\cdot10^4|\kappa|)-1\). The fixed basis and \(\|L^{\pm1}\|<8\) leave the stated margin. The real adapted first derivative of \(F^{\pm1}\) has norm below 6.

For a holomorphic graph \(\zeta=f(z)\), with \(f(0)=0,\ |f'|\le .01\), solve the horizontal graph transform equation by
\(z\mapsto\lambda^{-1}(z'-E^u(z,f(z)))\). It maps the disc into its quarter, preserves the slope cone, and the vertical graphs contract in sup distance by a factor less than \(1/4\): two inverse horizontal arguments differ by at most
\[
 \frac{10^{-4}}{\lambda-10^{-4}(1+.01)}\|f_1-f_2\|_\infty,
\]
and the vertical difference is bounded by
\((\lambda^{-1}+10^{-4})\|f_1-f_2\|_\infty+
(\lambda^{-1}.01+10^{-4}(1+.01))|z_1-z_2|\).
Iterate from flat graphs at earlier centers to obtain uniform holomorphic plaques. The real slopes coincide with the true invariant line fields, since past tangents in the cone contract under the projective transform at their real points. Applying the same construction to \(F^{-1}\) gives the other foliation.

Both real line fields are globally \(C^1\). For \(G=F\) or \(F^{-1}\), the slope iteration at an output point uses \(\Psi(t)=(c+dt)/(a+bt)\) with \(|\partial_t\Psi|=(a+bt)^{-2}<1/25\), composed with \(G^{-1}\). The top derivative factor is \(6/25\). The iterates from zero have bounded first derivative; the difference of successive first derivatives contracts by \(6/25\) plus a constant times their previous sup difference, which decays as \(25^{-j}\). Thus they converge in \(C^1\). The lifted leaves are complete graphs in their fixed horizontal coordinate by the bounded real slope ODE. The local analytic charts glue on this real line. In real plaque coordinates \((s,t)\), with transversal label \(t\), the vertical graph satisfies \(f_s=\sigma(s,f)\). Its positive Jacobian factor \(J=f_t\) obeys \(J_s=(\partial_\zeta\sigma)(s,f)J\); hence a fixed smooth ambient partition has uniformly \(C^1\) longitudinal area amplitudes in these charts. No transverse analyticity or high derivative of a holonomy is required.

Let \(X_x(z)\) be the centered stable plaque at \(x\), or the unstable one, in this horizontal parameter. Use \(H=F\) in the stable case and \(H=F^{-1}\) in the unstable case. Its horizontal map \(a_x(z)\) has derivative below \(1/4\); this time the horizontal linear entry is \(\lambda^{-1}\). On the real interval and therefore analytically,
\[
  H(X_x(z))=X_{Hx}(a_x(z)),\qquad a_x(0)=0 .
\]
The identity uses consistent local lifts, and can be iterated on the same initial complex disc because each \(a_x\) maps it into its quarter. Cauchy's estimate gives, for each \(j\ge1\),
\[
        |\partial_z^j(H^\ell X_x)(0)|\le A_j4^{-\ell}           \tag{5}
\]
uniformly in \(x\) and \(\ell\ge0\). Recentring at any point of a small chart gives the same derivative bound in the fixed horizontal parameter.

Neither foliation has an affine arc. Analyticity of a complete graph would extend it to a full straight line. A rational such line has two points with nonzero integer displacement \(d\); applying \(H^\ell\) contracts their finite segment to zero, whereas their lift displacement is \(L^{\pm\ell}d\), a nonzero integer. An irrational straight line is dense in the torus and its continuous invariant slope would then be constant globally. If this invariant line is spanned by \(e_0\) and \(\ell_0\) annihilates it, \(\partial_{e_0}[\ell_0(F-L)]=-\ell_0 L e_0\). Averaging the derivative of the periodic drift gives zero, so the projection is constant on the dense line flow, contradicting §2 for \(k=1\).

Consequently there exist \(c>0\) and \(R_0<\infty\) such that for all plaque centers and unit real covectors \(\omega\), one derivative of \(\omega X_x\) of order \(1,\dots,R_0\) has modulus at least \(c\). Otherwise compactness of centers and covectors, real slope ODE continuous dependence and uniform holomorphic plaque bounds would give a limiting plaque with every positive derivative of that nonzero projection zero. The analytic graph would have an affine arc. Higher fixed longitudinal derivative upper bounds are also uniform by Cauchy.

## 4. All-time classical estimate

For \(k>0\) and \(|w|\ge |v|\), integrate along the stable input plaques. Divide the phase by \(M=|w|\). The contribution \(-w\cdot X/M\) has the derivative certificate of §3, while \(v\cdot F^k X/M\) has its positive derivatives bounded by (5). For \(|v|\ge |w|\), first change exactly to \(y=F^k x\) by area preservation and integrate along the unstable output plaques. The certified term is \(v\cdot X/M\); the other one, \(-w\cdot F^{-k}X/M\), is contractive. For \(k<0\) interchange stable and unstable. Choose a fixed \(K_\tau\) such that \(4^{-K_\tau}\max_{1\le j\le R_0}A_j<c/2\). Beyond this threshold every normalized phase has a derivative of order \(1,\dots,R_0\) of size at least \(c/2\) at each point, with a uniform upper bound through order \(R_0+1\).

Choose a fixed fine longitudinal mesh in each plaque chart, and choose the derivative order at its center separately for each transverse parameter. The upper derivative bound keeps the chosen derivative bounded below on the whole subinterval. Apply one-dimensional van der Corput with the \(C^1\) amplitudes of §3 for order at least 2; for order 1 integrate by parts using the first derivative lower bound and second derivative upper bound. The bounds are pointwise in the transversal and uniform, so derivative-order selection does not need transverse differentiability. Integrate in the transversal and sum the finite mesh and charts. This proves the bound \(C_\tau M^{-1/R_0}\) for \(|k|\ge K_\tau\); the finite-clock argument of §2 handles the remaining signed nonzero times. Thus (1) holds.

## 5. Standalone quantum comparison

Use \(\operatorname{Op}_N(a)=\sum_{b\in\mathbb Z^2}\widehat a(b)W_b\). Centered Weyls are orthonormal in normalized Hilbert–Schmidt norm. Noncentered labels alias with modulus-one scalars. Exact bare midpoint Egorov has no sign discrepancy because \(S\equiv I\bmod2\).

For one signed physical kick, compare the exact Weyl sine commutator with the classical linear Poisson generator. Each of the finitely many symbol shifts of the incoming coefficient at \(b\) has multiplier error at most \(C N^{-2}(1+|b|)^3\), and also at most \(C(1+|b|)\) by \(|\sin u-u|\le2|u|\). Take centered coefficients in \(\ell^2\) and the other ones in \(\ell^1\). Every noncentered output has incoming \(|b|\ge N/3\) for \(N\) large, so Cauchy–Schwarz on the crude tail gives the one-generator normalized HS bound
\[
        C N^{-2}\|a\|_{H^3}+C_r N^{2-r}\|a\|_{H^r},\qquad r>2. \tag{6}
\]
Duhamel over the fixed kick time and exact bare Egorov give the one-step comparison evaluated on the intermediate real flow symbols. For inverse steps the same formula uses the opposite kick and the opposite bare order. The true quantum conjugations are unitary in this norm.

The chain rule, with the adapted first derivative cap 6, gives
\(\|D^j F^k\|_\infty\le C_j6^{j|k|}\). For \(j\ge2\) the highest derivative recurrence has coefficient at most 6; lower-derivative partition terms are bounded at the \(6^{j|k|}\) scale, so the geometric sum closes. The \(H^r\) norm of the classical evolving Fourier mode is at most \(C_r(1+|v|)^r6^{r|k|}\), also through any fixed intermediate kick. Sum (6) with the geometric powers for each derivative order. Whenever \((1+|v|)6^{|k|}\le N^{2/3-\gamma}\), the one-shore normalized HS error is \(O(N^{-3\gamma}+N^{-A})\), using a sufficiently high fixed \(r\) for the latter power. The noncentered final Fourier tail is bounded by \(C_rN^{1-r}\|a\|_{H^r}\), also arbitrarily small under the same condition.

For two shores use the exact identity
\[
  \langle W_w,\mathcal Q_N^k W_v\rangle_{2,\mathrm{av}}
     =\langle \mathcal Q_N^{-k_2}W_w,\mathcal Q_N^{k_1}W_v\rangle_{2,\mathrm{av}}.
\]
Both comparisons now satisfy (2). Their centered Hilbert–Schmidt pairing is the classical \(L^2\) pairing up to the noncentered Fourier tails. The classical symbols have unit \(L^2\) norm, and the substitution \(x=F^{k_2}y\) gives exactly \(I_k(v,w)\). This proves (3).

For the explicit clock \(.163\log N\), the two almost equal halves have length at most \((.163\log N+1)/2\). The elementary exact bounds \(\log6<1.792,\ \log2<.694,\ \log41>3.7\) give per-half exponent slack
\(2/3-.01-.51-.163(1.792)/2>.000618\). For \(N=41^n,\ n\ge700\), this slack times \(\log N\) exceeds \(\log2+\frac12\log6\), absorbing rounding and \(1+|v|\), \(1+|w|\). The [finite replay](../../computations/verification/replay_bgs_contracting_leaf_window.js) checks these rational inequalities and the finite midpoint phase identities, not the analytic proof.

## 6. Existing low–low clipping improves the compact Planck window

For raw centered endpoint labels \(|v|,|w|\le C\sqrt N\) with \(C\) fixed, one can instead invoke the **joined low–low paths** sublemma of [TRACE-843 §5](physical_native_fixed_tau_smooth_planck_pairs.md#5-interlaced-pair-the-two-endpoint-clipped-estimate). It compares the actual unmodified adjoint block \(P_B\mathcal Q_N^dP_A\) with the **full** classical Fourier transport block \(P_B\mathscr U^dP_A\) in operator norm \(O_C(N^{-.496})\), for \(d\le.560\log N\), \(A=\{|\delta|\le C\sqrt N\}\), \(B=\{|b|\le 2N^{.501}\}\). The block is on the raw Weyl basis, not on averaged probes. The interlaced carrier uses it later, but is not part of its hypothesis. Exact integer joining of the two retained half-paths lets the same clipped contraction represent each **whole** endpoint block before applying the sine–Poisson comparison. It requires neither a mask nor an internal pulse. The TRACE-843 block therefore gives the quantum comparison (3) in this compact Planck scope for \(1\le |k|\le .560\log N\) with error \(O_C(N^{-.496})\); reverse and exchange the two labels for negative \(k\). Combining it with the classical estimate (1) gives individual quantum power decay when \(M\ge N^a\).

All-time (1) is a statement about **individual classical coefficients**. The quantum bounds above are logarithmic-time bounds and concern individual coefficients or the precisely stated clipped block. They do not sum the full Planck carrier coherently, estimate the microscopic unmarked form factor, or justify any replacement of a true long return by the bare cat.
