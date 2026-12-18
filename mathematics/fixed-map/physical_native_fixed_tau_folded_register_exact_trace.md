# Full ternary folded register: exact original winding coefficients with an arbitrarily wide plane plateau

This establishes the exact plane-register Fresnel representation for the entire legal ternary language at the original fixed quantizer. The register, not the wide plane plateau, selects the winding digits. The [norm transfer](physical_native_fixed_tau_folded_register_supported_gap.md) is a separate step. The [general finite-type theorem](physical_native_fixed_tau_near_full_weighted_pressure_register.md) gives the nine-digit bounds for thin seams.

## 1. Exact finite register and the corresponding rooted torus points

Use the exact physical plane propagator \(V_{\rm pl}\), with kernel
\[
 K(q',q)=C_h e^{iF(q',q)/h}B_h(q',q),\qquad h=(2\pi N)^{-1},
\]
and exact phase conventions of [odd trace and algebraic rigidity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) (the physical classical one-step map is denoted \(\Psi\) here to distinguish it from the generating function \(F\)). Its bare linear part is \(L=\begin{psmallmatrix}3&-4\\-2&3\end{psmallmatrix}\). The sampling quotient is \(\Theta\), with \(U_N\Theta=\zeta_N\Theta V_{\rm pl}\), \(|\zeta_N|=1\); every integer deck \(R_n\) descends to identity. Keep \(N\) odd, physical \(\tau=10^{-80}\).

There are \(3^2\cdot4=36\) states \(s_i=(l_{i-1},l_i,j_i)\) where \(l\in\{0,1,2\}\) and \(j\in\{0,1,2,3\}\). Allow \(s_i\to s_{i+1}=(l_i,l_{i+1},j_{i+1})\) precisely if
\[
 1\le l_{i-1}+l_i+l_{i+1}\le4,\qquad
 j_{i+1}\equiv3(j_i-l_i)\pmod4 .
\]
Set \(k_i=(j_i-3j_{i+1}-l_i)/4\in\mathbb Z\). The edge operator \(E(s_{i+1},s_i)\) is
\[
 \zeta_N\,\mathcal T_{(0,-k_i)}V_{\rm pl}\mathcal T_{(j_i,0)},       \tag{G1}
\]
with exact kernel \(\zeta_N e^{-ik_iQ/h}K(Q,q+j_i)\), coordinate \(q_{i-1}\) at its source and \(q_i\) at its target. Its continuous map is \(\Psi_{j_i,k_i}:(q,p)\mapsto\Psi(q+j_i,p)-(0,k_i)\). Both translations in (G1) separately equal their integer deck \(R_n\), so **each** edge descends to the same zero-character \(U_N\), with no change of fibre/projection and no additional hidden sign. Since \(j_{i+1},k_i\) are determined by \((l_i,j_i)\), outgoing edges from a given state have the same unfolded canonical map, but different next labels.

A closed register walk leads to the exact real folded action
\[
          S_{\rm fold}(q)=\sum_{i=1}^m
                   [F(q_i,q_{i-1}+j_i)-k_iq_i],\qquad q_m=q_0.     \tag{G2}
\]
Its Hessian is the uniformly negative cyclic Jacobi matrix of the original exact kernel, with bare gap at least one and fixed tiny perturbation; it therefore has exactly one stationary vector on \(\mathbb R^m\). The actual one-step stationary equations give
\[
 6q_i-q_{i-1}-q_{i+1}=l_i+e_i,\qquad |e_i|<10^{-55},
\]
because the coefficient \(j_i-3j_{i+1}-4k_i\) equals \(l_i\) exactly and the known derivatives of the analytic phase correction are uniformly tiny. With \(c_l=5/56+l/7\), the triple rule gives \(|6c_{l_i}-c_{l_{i-1}}-c_{l_{i+1}}-l_i|\le3/14\). The bounded Green/max-norm inverse of \(6-\mathcal R-\mathcal R^{-1}\) has norm \(1/4\). Thus every stationary q is within \(3/56+10^{-54}\) of its given center, in particular strictly in the hard strip of radius .06 with a fixed margin. The stationarity is exactly the composition of (G1)'s canonical branches, producing closed folded phase-space states; projection to the torus gives the physical hard ternary periodic points.

Conversely, take any actual ternary torus orbit (finite or bi-infinite) with these legal q labels, and use the q lift in the corresponding strip contained in \((0,1)\). At each edge start with any p lift of the physical torus point, and let the actual lifted \(\Psi\) output q be \(q_i+r_i\) with \(r_i\in\mathbb Z\). By the exact deck law \(\Psi(z+w)=\Psi(z)+Lw\), \((q_{i-1}+j_i,p+b_i)\) outputs q equal to \(q_i\) iff \(r_i+3j_i-4b_i=0\). There is a unique \(j_i\bmod4\) and then unique integer \(b_i\). Thus the canonical input lift \((q_{i-1},p+b_i)\), the register j and the residual momentum shift \(k_i\) between its output and the next input are uniquely determined. Their integer stationarity digit equals \(l_i\): the displayed recurrence and the nominal centers force that integer, since the next integer is at distance at least \(11/14\) from the nominal value, and \(8\cdot.06+O(\tau)<11/14\). Thus the register law is exact. For a periodic torus orbit the unique folded lifts close. A rooted fixed point of \(\Psi^m\) has one register walk, not a sum over arbitrary incoming image residues or a quotient by rotations; imprimitive points retain their ordinary rooted counting. Both time directions of the register are unique on the trapped physical code.

## 2. Equality of folded *integrands*, including original odd phases and amplitudes

The exact plane deck covariance is \(V_{\rm pl}R_w=R_{Lw}V_{\rm pl}\). For \(w=(b,d)\), \(Lw=(a,c)\), \(L\equiv I\bmod2\), this is equivalently the following exact kernel identity, not a leading action comparison:
\[
 K(Q+a,q+b)=\exp\!\left(\frac i h[cQ-dq+(ca-db)/2]\right)K(Q,q).   \tag{G3}
\]
Derive it by changing variables in \(V_{\rm pl}\mathcal T_w=\mathcal T_{Lw}V_{\rm pl}\); the two \(R\)-signs agree because \(L\equiv I\bmod2\). The scalar \((ca-db)/2\) is integer on these integer translations. In particular the exact \(B_h\) obeys the deck invariance after factoring \(F\), with no amplitude approximation.

Given a closed folded root, choose its true full orbit lift by integer vectors \(D_i\) relative to the folded phase point at date \(i\). We can choose \(D_0=0\). Set \(w_i=D_{i-1}-(j_i,0)\), \(D_i=(0,k_i)+L w_i\), and \(n=D_m-D_0\), the true original winding. Use the affine q change \(q_i^{\rm lift}=q_i+D_{i,q}\) for every integration variable, with \(q_m^{\rm lift}=q_0^{\rm lift}+n_q\). This change is independent of the integration variables. In (G3) at edge \(i\) the input base is \(q_{i-1}+j_i\), output base \(q_i\), integer output momentum shift \(D_{i,p}-k_i\) and input momentum shift \(D_{i-1,p}\). Summing the variable part of the deck exponent gives exactly
\[
 \sum_i (D_{i,p}-k_i)q_i-D_{i-1,p}q_{i-1}
               =n_p q_0-\sum_i k_iq_i .
\]
All additional constants \(-D_{i-1,p}j_i+(ca-db)/2\) are integers. The original winding scalar in odd trace (8.5),
\((-1)^{n_qn_p}\exp[-in_p(q_0+D_{0,q}+n_q/2)/h]\),
is exactly \(e^{-in_pq_0/h}\) at odd \(N\): the integer \(D_{0,q}\) is immaterial and the half-exponential cancels the odd sign. Hence the **entire folded integrand** \(\prod_i e^{-ik_i q_i/h}K(q_i,q_{i-1}+j_i)\) is identically the original shifted winding integrand, including all amplitudes and the common \(\zeta_N^m\). This proves equality of the cyclic Abel coefficients, not just equality of their critical values. Affine integer shifts of the Gaussian Abel regulator leave its limit unchanged: expand the fixed-\((h,m)\) kernels in the absolutely summable translated-metaplectic series as in (8.5); after finite variable translations the common negative-definite Hessian is unchanged, and the completed-square Gaussian bound and limit hold with an arbitrarily translated regulator center. The factors \(e^{-ik_iq_i/h}\) are only additional real linear terms. The same equality follows with the actual centered Gaussian contour.

There is no double counting from torus deck copies. The standard winding-class quotient represents fixed points by (8.5); changing the starting lift changes \(n\) by \((L^m-I)w\) and is just the same term. Here \(D_0=0\) at the uniquely chosen folded point is one such representative. Other image residues at fixed physical data are excluded by the unique congruence in §1. All edges are on the same original comb character, as just checked. Cyclic comparison therefore applies to the **full** hard rooted sector, even at odd m.

## 3. Huge plateau (real line, not a periodic mask) removes the word-count barrier

For a fixed huge \(A=10^7\) define on the real line the entire convolution
\[
 b_h(z)=(2\pi\,100h)^{-1/2}\int_{-A}^{A}e^{-(z-v)^2/(200h)}\,dv .
\]
Use the same \(b_h\) on every register component, and \(L_h=b_h E b_h\) on their finite direct sum of line spaces; \(E\) is the matrix of (G1). On real inputs \(0\le b_h\le1\). \(L_h\) is Hilbert-Schmidt, with \(\|L_h\|_{\mathcal S_2}^2\le C_A h^{-1}\): the finite branch kernels have magnitude bounded by \(C h^{-1/2}\) and the product of \(b_h\)'s makes them square integrable. At \(m\ge2\), the trace of \(L_h^m\) is the absolutely convergent cyclic kernel integral summed over all closed register walks (use cyclic products of two Hilbert-Schmidt kernels or finite-rank approximants). Each position date carries \(b_h(q_i)^2\), exactly. Thus §2 compares this trace with the desired sum of original winding coefficients, by inserting only a large/universal analytic plateau around **already selected** folded stationary points.

The real-line Gaussian contour argument in the earlier exponential analytic mask bridge applies with arbitrarily large fixed plateau width. Each stationary \(q_i\) is bounded by 1. On \(z=q_i+u-i\psi(u)\), the exact GC contour has \(D=u\psi(u)+u'\psi(u')\), \(\psi^2\le u\psi\), fixed saturation scale \(a=10^{-5}\), and coercivity \(\exp[-D/(4h)]\) before masks. The squared mask gains at most \(\exp[\psi(u)^2/(100h)]\), leaving \(\exp[-.24D/h]\). For \(|u|\le A/2\), the real Gaussian center has distance \(\ge A/3\) to the complement of \([-A,A]\), so the difference \(b_h-1\) contributes \(\exp[-(A/3)^2/(800h)]\) after derivative/polynomial slack. For \(b_h^2-1=(b_h-1)(b_h+1)\), use the same decay with the two already-budgeted imaginary factors. For \(|u|>A/2\), \(u\psi(u)\ge a A/2\); spend .1 of the \(D/h\) coefficient to gain \(\exp[-.05a A/h]=\exp[-5/h]\) and retain .14 for integrability. A fixed finite number of scaled derivatives obey the same bounds modulo harmless polynomials, by differentiation of the Gaussian; the same trace-class kernel criterion as GC §4 and the earlier mask bridge gives \(\|\widetilde K_i-K_i\|_{\mathcal S_1}\le C_A e^{-10N}\). The deformation is legitimate exactly as in that earlier analytic bridge: the additional Gaussian growth in bounded imaginary displacement is absorbed by the original contour coercivity, fixed m and h first, then obtain uniform bounds. The integrand for the fully unmasked cycle remains the original Abel term of §2. Both remainder exponents would still substantially exceed \(10N\).

At each folded root the original exact rank-one graph normalization conjugates the unmasked edge kernels to \(\operatorname{diag}(1,B_i)\) with \(\|B_i\|<1\), as in the original mask note. Hence telescope this now **all-good** perturbation before the scalar, with one difference in trace norm and all others in op norm \(1+O(e^{-10N})\). The scalar size is \(\le C\lambda^{-m/2}e^{10^{-35}m}\le C\) in the relevant band by W5/W6. The resulting error per rooted register walk is \(C_A m e^{-10N}\). There are at most \(4\cdot3^m\) such walks, each specifying its digit word and one incoming image. For \(5N/4\le m\le7N/4\), this proves
\[
 \left|\operatorname{Tr}L_h^m -
       \sum_{\substack{x\in\mathrm{Fix}(\Psi^m)\\
              \text{entire legal ternary hard code}}}\beta_{N,m}(x)\right|
                        \le e^{-7N}                              \tag{G4}
\]
for all sufficiently large odd \(N\). \(A\) is fixed before \(N\) and can be increased if desired. This choice is possible precisely because the branches, not the plateau, select the geometric digits, and this plateau is on an unfolded plane register. It would be impossible to take such an arbitrarily wide plateau as a periodic ternary q mask directly on the torus.

## 4. Scope and significance

This covers the entire previously constructed legal ternary class, no guards or phase choices. Its absolute Fresnel sum grows at least \(\exp[(\log(5/2)-\tfrac12\log 6)m-O(1)]\) by the 36-state graph census, exact code conjugacy, and two-sided W6. The exponent is \(>0.0204\), compared to the previous \(10^{-14}\)–\(10^{-13}\) positive pressure. The upper absolute pressure of the whole unconstrained orbit set is of order \(\tfrac12\log\lambda\); this is not a claim that the ternary class has a nonvanishing fraction of the full unconstrained absolute *mass*. Equations (G1)–(G4) are independent of whether the plane-register operator has a norm gap. The local transfer and gap proof are a separate obligation: the raw register adjacency norm can exceed one, so this bridge alone does not make its signed trace small.
