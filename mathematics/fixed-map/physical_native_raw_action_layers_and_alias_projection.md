# Single action aliases and exact all-alias cancellation at the original clocks

**Claim ID:** `BGS-TRACE-828`.

The map and coupling here are the literal odd-dimensional, zero-boundary physical \(U_N\) of [FM-001](fixed_model_symmetry_theorem.md), at \(\tau=10^{-80}\). All clocks below satisfy \(m/N\in[5/4,7/4]\); there is no late shift or time/dimension average beyond the stated canonical weight. The companion [exact-sector amplifier](physical_native_exact_geometric_level_one_amplifier.md) concerns a nonzero mark. Neither paper evaluates the original unmarked limit.

## 1. Exact sectors and the single-layer theorem

Write \(e(u)=e^{2\pi i u}\), \(h_N=(2\pi N)^{-1}\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), and \(F=F_\tau\). At \(x\in\operatorname{Fix}F^m\) let \(A_x\in\mathbb T=\mathbb R/\mathbb Z\) be the actual winding-corrected level-one action, and \(\beta_x\) the exact unnormalized Fresnel sector, with a common clock scalar of modulus one suppressed. Set \(b_x=|\beta_x|\), \(Z=\sum b_x\), and write \(\beta_x=b_xe(NA_x)e^{i\delta_x}\). Define \(w(t)=(4-16|t-3/2|)_+^2\). The [TRACE-802](physical_native_full_exterior_action_pressure.md) pressure estimates give \(P=P_{\rm top}(-\phi/2)>0\), \(Z=e^{Pm}(1+O(N^{-1})+O(e^{-cm}))\), and \(|Z^{-1}\sum b_xe^{i\delta_x}|=1+O(N^{-1})\); \(\phi\) is the expanding Jacobian potential.

Let \(\mathcal E\) be the TRACE-802 geometric exterior: discard equal cyclic codes (in particular same-cycle roots), the specified displacement saturation of near codes, and optionally roots with an imprimitive shore. The discarded absolute mass is \(O(Z)+e^{o(m)}\), uniformly on this band. These Boolean selections concern the geometric sector expansion, not quantum position masks. Put \(\mathcal A_N=N^{-2}\sum_m w(m/N)\sum_{\mathcal E}b_xb_y\).

**Theorem A (one raw alias).** For some \(\kappa>0\), uniformly over circle arcs \(I\) and the stated clocks,
\[
 Z^{-2}\!\!\sum_{(x,y)\in\mathcal E}\!\overline{\beta_x}\beta_y
 {\bf1}_{A_y-A_x\in I}
 =
 \left|Z^{-1}\sum b_xe^{i\delta_x}\right|^2
       \int_I e(Nu)\,du+O(e^{-\kappa m}).
\tag{1}
\]
The corresponding absolute sum is \(|I|+O(e^{-\kappa m})\) after division by \(Z^2\). For \(I=\alpha+[a/N,b/N]\bmod1\), \(a<b\) fixed, the weighted signed subtotal is
\[
 \frac{\mathcal A_N}{N}\left[e(N\alpha)\int_a^b e(u)\,du+O(N^{-1})\right].
\tag{2}
\]
In particular symmetric half-width \(1/(4N)\) at \(0\) gives \(+1/\pi\) in the bracket; at \(1/2\) it gives \(-1/\pi\) for odd \(N\). At \(0\) with half-width \(3/(4N)\) it gives \(-1/\pi\). For \(N=41^n\) the first positive subtotal is
\[
 \frac{256+o(1)}{\pi N^5}\,e^{(7/2)PN}
        \sum_{j\ge0}(j+3/4)^2e^{-2P(j+3/4)} .
\]
This follows from the TRACE-802 absolute prefactor or directly from \(m=7N/4-(j+3/4)\) at the right edge. The entire signed exterior is at most \(O(N)\) plus its absolutely discarded mass, hence the complement of any one such layer cancels its leading contribution. This is a raw single layer in \(A_y-A_x\), not the union of all \(N\) aliases in the rapidly oscillating angle \(N(A_y-A_x)\).

## 2. Level-one frequency control and hard arc recovery

On the bare torus pull the exact sector weights through the structural conjugacy. [TRACE-625 W3–W6](physical_native_exact_wiener_sector_harmonics.md) supplies
\[
 b_{K,m}^{\rm exact}
 = c_{K,m}\lambda^{-m/2} e(KA)\exp B_{K,m},\qquad
 B_{K,m}=S_m a_{h_K}+\log(1+R_{K,m}),\quad |c_{K,m}|=1 ,
\]
where \(\|a_{h_K}-a_0\|_{\mathcal A}=O(K^{-1})\), \(a_0\) is real, \(\|R_{K,m}\|_{\mathcal A}\le .22^m\), and \(\lambda^{-m/2}e^{S_ma_0}=\exp(-S_m\phi/2)\) on periodic roots. Here \(\mathcal A\) is the absolute Fourier algebra. The [exact all-character cap](physical_primitive_diagonal_phase_modulus_joint_20261208.md) at the actual integer level \(K\) is \(K\), also for even auxiliary \(K\).

Put \(R_\ell(k)=Z^{-1}\sum b_x e(kA_x)e^{i\ell\delta_x}\), \(\ell=0,1\). For \(|k|\) large, compare to **integer level \(|k|\)**, not to \(|k|N\). The comparing multiplier is \(\exp(\Re B_{N,m}+i\ell\Im B_{N,m}-B_{k,m})\) for \(k>0\), with the opposite-level coefficient conjugated for \(k<0\). Its algebra norm is \(O(\exp[C(m/N+m/|k|)])\), since the real reference cancels. In particular \(|R_\ell(k)|\le C|k|e^{-7Pm/8}\) for \(|k|\ge K_0\), by fixing \(K_0\) large. This bound is valid well beyond the physical frequency \(N\).

For each fixed \(0<|k|<K_0\) use the prequantum twist on a Markov coding. The one-step exact contour kernels are uniformly trace-class Hölder in the physical base by the fixed complex strip, and remain uniformly Hölder after structural conjugacy. The normalized left and right graphs are contractions \(<.172\) in their graph balls. Taking a small positive exponent \(\alpha_1\) for which \(.172\max(\|L\|,\|L^{-1}\|)^{\alpha_1}<1\) gives a uniform Hölder bound for the graph scalar logs \(a_h\). The uniform \(O(h)\) difference from \(a_0\) then implies convergence in a smaller Hölder norm. Thus this step does not infer a Hölder estimate just from the Wiener norm.

The exact twist is a connection-preserving circle lift of nonzero Chern number. On the cover take \(\lambda_s=(p\,dq-q\,dp)/2\), \(Fz=(Q,P)\), \(b(z)=F_{\rm gen}(Q,q)-(QP-qp)/2\), and deck angle \(\rho_n(z)=\sigma(z,n)/2+n_qn_p/2\), \(\sigma(z,n)=z\cdot Jn\). Then \(db=F^*\lambda_s-\lambda_s\); the generating deck identity and \(L\equiv I\bmod2\) give equivariance of \((z,u)\mapsto(Fz,u e(b(z)))\). The connection \(d\arg_{\rm turn}u-\lambda_s\) descends and is preserved, with curvature of integral absolute value 1. At a root \(F^m z=z+n\), the period turn \(S_m b(z)-\rho_n(z)\) is \(\sum_{j<m}F_{\rm gen}(q_{j+1},q_j)-n_p q_0\bmod1\), exactly the level-one winding action in W6, including repeats.

There cannot be a peripheral-period relation \(e(k' A_x)=\Lambda^m\) at **all** physical periodic points for \(k'\ne0\), \(|\Lambda|=1\). Otherwise propagate a unit vector on a dense orbit in the \(k'\)-fold tensor circle bundle by \(\Lambda^{-1}\widetilde F^{(k')}\). For positions \(x,F^m x\) at distance \(\epsilon\), take a lift of \(z=H^{-1}x\) under the Hölder frozen conjugacy. Then \(L^m z-z=n+d\) with \(n\in\mathbb Z^2\) and \(|d|=O(\epsilon^\alpha)\) for some \(\alpha>0\). The lift \(z_*=z-(L^m-I)^{-1}d\) has displacement \(n\). In the stable and unstable eigenspaces, for \(0\le i\le m\), \(|L^i(z-z_*)|\le C|d|(\lambda^{-i}+\lambda^{i-m})\). Pulling back to the physical orbit with Hölder \(H\), the sum of stepwise discrepancies is \(O(\epsilon^\gamma)\) for some \(\gamma>0\). Compare the fibres by short parallel transports; connection preservation makes each step discrepancy a holonomy around a small loop, whose absolute turn is bounded by the stepwise displacement. The endpoint identifications contribute another \(O(\epsilon^\gamma)\). The periodic relation cancels the period phase. This gives a continuous global nowhere-zero section, contradicting nonzero Chern number.

To apply this to the coding, use smooth frames on small rectangles and pull back the step twist to a primitive two-sided finite type shift. A Hölder phase lift exists on a finite clopen cylinder refinement. A past chosen per first symbol and the convergent difference sum over forward iterates convert it and the real Hölder potential to one-sided potentials, with a possible smaller Hölder exponent. Normalize the \(h=0\) real transfer by its positive Perron eigenfunction and \(e^P\). The twisted transfer has sup norm at most one; the inverse-branch Hölder inequality gives essential radius below 1. A peripheral eigenfunction must have constant modulus and equality on each branch by the triangle inequality and dense predecessors. Its periodic multiplier relation holds on every periodic code. Each physical \(m\)-periodic root, even on a boundary, has a code of period \(dm\) with \(1\le d\le D\), because the shift by \(m\) permutes a uniformly bounded finite fibre. Raising to \(D!\) contradicts the preceding all-periodic obstruction. A fixed sufficiently high transfer power therefore retains a strict operator gap for the small Hölder perturbation \(\Re a_{h_N}+i\ell\Im a_{h_N}\).

To pass from this gap to periodic sums, evaluate transfer iterates at reference tails in cylinders of length \(j=\lfloor\epsilon m\rfloor\) and insert the corresponding cylinder indicators. In each cylinder the prewords are exactly the admissible length-\(m\) periodic words. Appending the reference tail gives an agreement of \(m+j\) symbols with the corresponding periodic tail, costing \(O(e^{Pm}\theta^{\alpha j})\) in total in the periodic weights. Summing the gap estimate over \(O(e^{h_{\rm top}j})\) cylinders costs also the indicator seminorm \(O(\theta^{-\alpha j})\), still losing only a sufficiently small exponential for small \(\epsilon>0\). Stable boundaries are forward invariant and unstable boundaries backward invariant. A periodic orbit meeting one lies entirely in the union of boundaries; its codes lie in the closed proper invariant subsystem projected to this union. That subsystem has strictly smaller real pressure by uniqueness/full support of the real equilibrium state. One coded word per boundary orbit point is enough: two period-\(m\) points sharing that word cannot differ by expansivity. Thus boundary weights cost exponentially little, whether or not a boundary point has a code of period exactly \(m\). Restore the exact transverse \(.22^m\) remainder and divide by \(Z\). This proves \(|R_\ell(k)|\le Ce^{-c m}\) on the finitely many remaining nonzero \(k\)'s.

The normalized absolute two-root difference measure \(\nu_0\) and the corresponding measure \(\nu_1\) with mark \(e^{i(\delta_y-\delta_x)}\) satisfy \(|\nu_1|\le \nu_0\), and their Fourier coefficients (using \(e(ku)\) in the transform) are \(|R_\ell(k)|^2\). Through \(2K+N\), \(K=\lfloor e^{Pm/8}\rfloor\), their total nonconstant coefficient mass is exponentially small, by the two bounds just proved. The order-\(K\) Fejér lower envelope gives \(\nu_0\)-mass \(O(1/K)\) on arcs of width \(1/K\). The normalized squared-Fejér Jackson kernel has degree below \(2K\), first moment \(O(1/K)\), and tails controlled by \(CK(1+K\|u\|)^{-4}\). Approximating a hard arc by its convolution costs \(O(1/K)\) in \(\nu_0\)-mean by endpoint annuli. This also controls the signed error for \(\nu_1\) after multiplication by \(e(Nu)\). Its constant-coefficient contribution in the smoothed integral is \(|R_1(0)|^2\int_I e(Nu)\,du\) up to \(O(N/K)\); all other coefficients cost exponentially little. The exterior deletions quoted in §1 are exponentially small relative to \(Z^2\). This proves (1)–(2).

## 3. Exact paired aliases and the failed triangle bound

Retain **all** roots and pairs in this section. Put \(c_x=\beta_xe(-NA_x)\), \(\mu=\sum_x c_x\delta_{A_x}\), \(\nu=\mu*\widetilde\mu\) with \(\widetilde\mu(E)=\overline{\mu(-E)}\). Then \(\widehat\nu(k)=|\sum_x c_xe(kA_x)|^2\ge0\), not necessarily even. In particular \(\widehat\nu(N)=|\operatorname{Tr}U_N^m|^2\). Let \(d\eta(u)=e(Nu)d\nu(u)\), \(h=1/(2N)\), \(J_c=[c-1/(4N),c+1/(4N))\) and
\[
 B_m(c)=\eta(J_c)+\eta(J_{c+h}).
\]
The half-open cells tile exactly and a constant raw angle density cancels inside each cell. For every \(c\),
\[
 \sum_{j=0}^{N-1} B_m(c+j/N)=\widehat\nu(N),\qquad
 \widehat B_m(k)=M_N(k)\widehat\nu(N+k),\quad
 M_N(k)=e(-k/(4N))\,\frac{\sin(\pi k/N)}{\pi k},\quad M_N(0)=1/N .
\tag{3}
\]
Indeed integrating in the center against \(e(kc)\) gives the arc sinc times \(1+e(-kh)\). \(M_N(qN)=0\) for \(q\ne0\). Thus the exact global alias projection at residue zero discards every nonzero harmonic of its input; in particular it annihilates the raw pressure mode \(N+k=0\), rather than trying to bound it.

For a quantitative contrast, convolve only the center variable with positive Fejér \(F_{2N}\), multiplier \(f_N(k)=(1-|k|/(2N))_+\). Write \(v_j(c)=N^{-2}\sum_m w(m/N)(F_{2N}*B_m)(c+j/N)\). This preserves (3). A discrete DFT at residue \(1\) retains just \(k=1-2N,1-N,1,1+N\) (strictly \(|k|<2N\)); their raw levels are \(1-N,1,N+1,2N+1\), none zero. At the three levels \(|K|\asymp N\) the exact W6 comparison at integer level \(|K|\) gives \(\widehat\nu(K)\le CN^2\): the multiplier \(e^{B_{N,m}-B_{|K|,m}}\) (conjugate the second term for negative \(K\)) has uniformly bounded Wiener norm since \(m/|K|=O(1)\). Their total DFT error for one clock is \(O(N^2)\), since \(|M_N(1)|\le N^{-1}\) and \(|M_N(1\pm N)|,|M_N(1-2N)|\le N^{-2}\). Thus, with \(k_*=1-N\) and \(V_N^{\rm geom}[1-N]=N^{-2}\sum w(m/N)\widehat\nu(1)\),
\[
 \sum_j v_j(c)=V_N,\qquad
 \sum_j e(j/N)v_j(c)=N f_N(k_*)M_N(k_*) e(-k_*c)V_N^{\rm geom}[1-N]+O(N).
\tag{4}
\]
Both hold uniformly in the center, with the time sum already taken. Here \(|N f_N(k_*)M_N(k_*)|=\frac{N+1}{2}\frac{\sin(\pi/N)}{\pi(N-1)}\sim(2N)^{-1}\).

**Theorem C (barrier to absolute alias bounds).** On \(N=41^n\), (4) and [the exact marked theorem](physical_native_exact_geometric_level_one_amplifier.md) imply
\[
 \sum_j |v_j(c)|\ge (\tfrac12+o(1))V_N^{\rm geom}[1-N]/N

\]
uniformly in \(c\); the right-hand side is of order \(N^{-5}e^{(7/2)\rho N}\), where \(\rho>0\) is as in that theorem. The known unmarked upper bound is \(V_N=O(N/\log N)\) for precisely this squared tent: [TRACE-115 §4 and TRACE-116 §5](../trace-bridge/microscopic_unitary_stability_20261027.md) supply the Abel bound from [TRACE-113](fixed_kick_uniform_trace_bound.md), and \(w(t)\le16e^{7s/4}e^{-st}\) for \(t\ge0\). Thus taking absolute values after pairing adjacent opposite raw layers, even after positive smoothing and the entire signed clock sum, yields an exponentially oversized bound on this actual map. The original alias residue zero is exactly (3)–(4); no estimate of its limiting value or signed CUE discrepancy follows.

For an exact finite guard on regrouping, integer coefficients \(a_j\) eliminate the offending residue \(1\) iff \(\sum_j a_j e(j/N)=0\). On \(N=41^n\), dividing by \(\Phi_{41^n}(X)=\sum_{l=0}^{40}X^{lN/41}\) shows this occurs iff they are constant on the fibres modulo \(N/41\). A contiguous proper block cannot kill that residue. This does not say the allowed groupings determine residue zero.
