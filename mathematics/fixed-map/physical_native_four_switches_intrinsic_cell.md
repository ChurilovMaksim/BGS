# Signed cancellation for four separated links in a fixed classical half-density cell

**BGS-TRACE-599.** 12 December 2026. This is a different cell from the affine product cell in “Four separated switches: near-linear link range by local parity and true Gibbs correction”. The chart here is classical, independent of \(N,m\), and uses no quantum data. The sum has no smooth cutoff or extra multiplier. The sharp cell is nevertheless designed using the classical phase and amplitude: this result cannot be transferred by positivity to the undeformed cell, its complement, or the whole trace.

## 1. Statement

Use the original fixed physical \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), \(\tau=10^{-80}\), the original odd-\(N\) rooted geometric coefficients \(\beta\), and a compact band \(a_*N\le m\le b_*N\) with \(0<a_*<b_*<\infty\). Let \(r_N=(2\pi N)^{-1/2}\), \(h=r_N^2\), \(J=\lceil C_*\log N\rceil\) with \(C_*\) a sufficiently large fixed constant. Use the eigenbasis sup metric. A good source has no two distinct offsets modulo \(m\) that stay within a fixed small cone tolerance for \(J\) consecutive dates anywhere on the cycle.

Take cyclic cuts \(A<B<C<D<A+m\) and denote the four source strings by \(W=[A,B)\), \(X=[B,C)\), \(W'=[C,D)\), \(Z=[D,A+m)\). Write their lengths as \(k,x_0,\ell,z_0\), respectively. Require only
\[
                    \min(k,x_0,\ell,z_0)\ge20J .
\tag{1}
\]
Orient the cycle by taking the lexicographically least **cyclic rotation** of the length word \((\ell,x_0,k,z_0)\), the target order starting at \(W'\). In case of an exact tie choose the smallest \(p_A\) in lexicographic \([0,1)^2\) coordinates among the tied starts, **before** testing the cells. Good sources are primitive, so this is unambiguous. One may instead discard all rotationally tied length words; the leading constants do not change. The simpler rule “\(W'\) uniquely shortest” gives the same asymptotic statements after deleting also the cases of a tied shortest length.

The actual target \(q\) is the periodic shadow of \(W Z W' X\). At the two independent pairs \((p_A,p_C)\) and \((p_B,p_D)\) use the fixed classical chart \(\mathcal C_a(b)=(U',V')\) constructed in §§2–3, with base the first argument of each pair. Require at both pairs the **hard cell**
\[
 (x,y)=r_N^{-1}(U',V')\in\mathcal D,\qquad
 \mathcal D=\{d\le |x|\le2d,\quad |xy|\le\pi\}
 \quad(d>0\ \text{fixed}).
\tag{2}
\]
Take the set \(\mathcal E\) of ordered distinct primitive orbit pairs admitting this description with good source. For each orbit use the coefficient at any one root, and set
\[
 T=m^2\sum_{(P,Q)\in\mathcal E}\overline{\beta(P)}\beta(Q),\qquad
 T_{\rm abs}=m^2\sum_{(P,Q)\in\mathcal E}|\beta(P)\beta(Q)|.
\]
Let \(T_+\) refer to the subset with \(|xy|\le\pi/2\) at **both** encounters. The following estimates hold uniformly in the band:
\[
 \boxed{\quad |T|\le C N^{1/100},\qquad
 T_{\rm abs}\sim\frac{(\log 2)^2}{6}\frac{m^5}{N^2},\qquad
 \operatorname{Re}T_+\sim\frac{(\log 2)^2}{6\pi^2}\frac{m^5}{N^2}.\quad}
\tag{3}
\]
In particular the real sum on the hard complement within this same family has the opposite leading coefficient. The estimates are for the unweighted, once-counted ordered pair family, with \(m^2\) accounting exactly for the two choices of roots. Omitting rotational ties avoids §8's tie refinement. Using only exponent \(1/2\) instead of \(99/100\) in the scalar jet regularity gives the independent weaker bound \(O(\sqrt N)\), also \(o(N)\).

For the established relative cyclic cylinder lemma use [the absolute two-short-link bound](physical_native_two_short_links_absolute_bound.md), §3. The four separated links, physical scalar jet, and classical half-density chart are treated directly below.

## 2. A real four-corner identity for phase and half-density

Write \(\omega=dq\wedge dp\), with primitive for the action \(p\,dq\), and use the symplectic frame \(E_z=(e^u_z,e^s_z)\), unstable vector in the oriented unit eigenbasis gauge, stable vector rescaled so \(\omega(e^u_z,e^s_z)=1\). Then
\[
 DF^t(z)E_z=E_{F^t z}\operatorname{diag}(r_t(z),r_t(z)^{-1}),
 \qquad r_t=e^{S_t\phi},\quad r_1\ge5.
\]
We need \(C^{1,\gamma}\) frames and product charts only for \(\gamma=1/2\). The derivative in eigenbasis is within \(10^{-70}\) of \(\operatorname{diag}(\lambda^{-1},\lambda)\), \(\lambda=3+2\sqrt2\), and \(F^{\pm1}\) have Lipschitz bound \(B<5.829\). On the narrow projective cone, the slope transform has fibre derivative at most \(1/25\) by determinant one and denominator \(>5\). Iterate smooth slopes. Differentiating gives a uniform gradient bound and exponential convergence in \(C^1\) by the factor \(B/25<1\) and the exponentially small differences of successive slopes. Taking the \(\gamma\)-Hölder seminorm of the derivative recurrence gives \(M_{n+1}\le C+(B^{1+\gamma}/25)M_n\): all remaining terms have uniformly Lipschitz coefficients by smoothness and the first derivative bound. Since \(6^{3/2}<25\), this proves the required regularity, for the inverse as well. Flowing each field from local transversals, the variational equation and Gronwall give \(C^{1,\gamma}\) flow charts; combining the two transverse labels and inverting gives a finite atlas of \(C^{1,\gamma}\) product charts.

For each \(a\), choose the product chart \(\Psi_a(u,v)\) sending \((0,0)\) to \(a\), with horizontal leaves unstable, vertical leaves stable, \(D\Psi_a(0,0)=E_a\). Its area density \(\rho=\omega(\partial_u\Psi_a,\partial_v\Psi_a)>0\) can be uniquely normalized by
\[
                  \rho(u,0)=\rho(0,v)=1 .                 \tag{4}
\]
Indeed from any chart with the stated tangent frame replace the two labels by the primitives of \(\rho(u,0)\) and \(\rho(0,v)\) starting at zero. Any transition between two such normalized systems is separated, \((u,v)\mapsto(f(u),g(v))\); the initial derivatives are 1 and (4) forces both derivatives to equal 1 throughout. The chart germs thus agree on overlaps. Take a uniform small rectangle by compactness. Throughout that rectangle \(\rho\) is uniformly \(C^\gamma\) in the local variables, bounded between \(1/2\) and 2, and all charts, their first derivatives and their inverses have at least a fixed positive Hölder exponent jointly in the base and the local variables. For the last assertion work in one fixed product patch: translate the two labels by their values at \(a\), rescale using the tangent lengths at \(a\), integrate the two axis densities, and invert strictly increasing functions whose derivatives have a common lower bound. Composition may reduce the exponent but keeps it positive. A finite smaller cover suffices.

Put \(b=\Psi_a(u,v)\), \(R=\Psi_a(u,0)\), \(S=\Psi_a(0,v)\). Thus \(R=W^u(a)\cap W^s(b)\), \(S=W^u(b)\cap W^s(a)\), using local leaves. For a Hölder function \(f\) set
\[
 D_f(a,b)=\sum_{i\in\mathbb Z}\left[
 f(F^iR)+f(F^iS)-f(F^ia)-f(F^ib)\right].
\tag{5}
\]
Here and below \(D_f\) means both opposite jumps together. For \(i\ge0\) pair \(R\) with \(b\) and \(S\) with \(a\), and for \(i<0\) interchange these pairings. Each distance is \(O((|u|+|v|)5^{-|i|})\), proving absolute convergence.

The paired action is the integral around \(a\to R\to b\to S\to a\) along the four leaves, equal to \(-j_a(u,v)\) with
\[
 j_a(u,v)=\int_0^u\int_0^v\rho(s,t)\,dt\,ds .
\tag{6}
\]
Indeed the isolated two-sided jumps have central shadows \(R,S\). In the small-loop action ribbon replace negative-date tracking chords by unstable segments and nonnegative-date chords by stable segments. Differences of integrals between two paths with common endpoints are preserved under \(F\) as small-loop signed areas. The replacements telescope; the ends vanish by tracking and the only remaining transitions are the two at date zero. Their direct chords cancel in opposite orientations. The four sides above remain, with sign from \(d(p\,dq)=-\omega\). The global deck correction has already been accounted for by the odd geometric sector formula: the half-period boundary term of odd_trace_and_algebraic_rigidity.md (9.3) cancels the odd sign (9.6), leaving the prequantum deck phase \(-n_p q_0\). Equivalently one compares the holonomies of the same original strings, and opposite inserted chords cancel exactly. No sign is assigned by taking a square root of the local area.

There is an exact **amplitude** identity as well:
\[
 e^{D_\phi(a,b)}
   =\frac{\rho(a)\rho(b)}{\rho(R)\rho(S)}
   =\rho(u,v),\qquad
 e^{-D_\phi(a,b)/2}\,dm_0(b)=\sqrt{\rho(u,v)}\,du\,dv .
\tag{7}
\]
Here \(m_0\) denotes normalized physical area, and the density at each corner is evaluated in this one chart. To prove (7), write \(\partial_u\Psi=A e^u\), \(\partial_v\Psi=B_1 e^s\), so \(\rho=A B_1\). For a stable pair, e.g. \(R,b\), the entire intervening stable arc is mapped by \(F^t\) inside a single uniform chart for large \(t\), with diameter tending to zero. For each fixed \(t\), a narrow common tube of that arc also maps into this chart by continuity. The outgoing unstable label depends only on the incoming unstable label, not on the point along each stable fibre. Differentiating it at \(R,b\) gives
\[
 \frac{A(R) r_t(R)}{A_{\rm out}(F^tR)}
   =\frac{A(b) r_t(b)}{A_{\rm out}(F^tb)} .
\]
The two outgoing factors have ratio tending to 1 by the uniform chart bounds; no uniform width for the tube is required. Thus \(r_t(R)/r_t(b)\to A(b)/A(R)\), and \(r_t(S)/r_t(a)\to A(a)/A(S)\). On the two unstable pairs use \(F^{-t}\) and \(DF^{-t}(z)e^s_z=r_t(F^{-t}z)e^s_{F^{-t}z}\) to obtain the negative-date product \(B_1(a)B_1(b)/(B_1(R)B_1(S))\). Multiplication proves (7). In particular no infinite-orbit amplitude data are needed to define the chart.

## 3. Flattening at fixed action, including the zero-action line

Fix \(C>16\pi/d^2\) and a small common \(r_0>0\). On a sign branch \(u=\varepsilon r\), \(\varepsilon=\pm1,\ 0<r\le r_0,\ |j|\le C r^2\), let \(v=V_a(\varepsilon r,j)\) solve (6). The derivative \(j_v=\int_0^{\varepsilon r}\rho(s,v)\,ds\) has sign \(\varepsilon\), with \(r/2\le |j_v|\le2r\). Thus the solution is unique, \(|v|\le2|j|/r\), and exists on the whole wedge by taking \(r_0\) sufficiently small. The same holds for all \(s\in[r,r_0]\) in place of \(r\). Define
\[
 \begin{split}
 G_a(\varepsilon,s,j)&=
 \frac{\sqrt{\rho(\varepsilon s,V_a(\varepsilon s,j))}}
 {|j_v(\varepsilon s,V_a(\varepsilon s,j))|}-\frac1s,\\
 Z_a(\varepsilon,r,j)&=r\exp\left(\int_{r_0}^{r}
                                  G_a(\varepsilon,s,j)\,ds\right),\\
 U'&=\varepsilon Z_a(\varepsilon,r,j),\qquad V'=j/U'.
 \end{split}
\tag{8}
\]
These formulas use only \(F\), the fixed frame and a fixed chart radius, not \(N\) or any observed orbit coefficient. By (4), for \(s\ge r\) one has \(|\rho(\varepsilon s,V)-1|+\big||j_v|/s-1\big|\le C'(|j|/s)^\gamma\). Consequently
\[
 |G_a|\le C' |j|^\gamma s^{-1-\gamma},\qquad
 \log(Z_a/r)=O((|j|/r)^\gamma)=O(r^\gamma).
\tag{9}
\]
In particular \(G_a(\varepsilon,s,0)=0\), \(Z_a(\varepsilon,r,0)=r\). **There is no singular integration down to zero:** \(s\) never falls below \(r\), and on the enlarged mask \(r\gtrsim r_N\). This removes the need to cut out a strip around \(j=0\). More explicitly on \(r\ge c r_N\), \(|j|\le C r^2\), the inverse estimate for \(V_a\) loses at most \(O(r_N^{-1})\) times a fixed Hölder modulus in all input parameters (compare the two equations at the same \(v\), using monotonicity). The reciprocal denominator in \(G_a\) loses at most \(O(r_N^{-2})\) times another such modulus. Integrating on common intervals and bounding the difference of the lower endpoints by the sup estimate proves polynomial-in-\(N\) Hölder bounds for the coordinates in (8) and their scaled versions, **including** points of opposite signs of \(j\). There is no need to estimate derivatives of \(\rho\). The two signs of \(u\) are separated on the mask.

For fixed \(a,\varepsilon,j\), \(d\log Z_a/dr=\sqrt\rho/|j_v|>0\). By Fubini with \(j\) fixed, a one-variable change of variable gives exactly
\[
              \sqrt\rho\,du\,dv=d\log Z_a\,dj=dU'\,dV'
\tag{10}
\]
as positive measures on each branch. This does not differentiate the coordinates transversely to a constant-\(j\) line. The whole target cell is covered for large \(N\): for \(|j|\le\pi r_N^2\), the allowed lower radius \(\sqrt{|j|/C}\) is at most \(d r_N/4\), and its image is strictly below \(d r_N\) by (9); for \(j=0\) the lower limit is zero. The upper endpoint maps to \(r_0>2d r_N\). The same holds on a fixed slight enlargement of (2). Conversely (9), with \(r_0\) shrunk to keep \(Z_a/r\) between \(3/4\) and \(4/3\), implies \(r\asymp r_N\) and \(|v|=O_d(r_N)\) throughout this enlargement. In the original affine moving frame, \(E_a^{-1}(b-a)=(u,v)+O(r_N^{1+\gamma})\), so the scaled unstable gap has absolute value between \(d-o(1)\) and \(2d+o(1)\).

In particular for \(0<H\le\pi\), at fixed \(a\),
\[
 \begin{split}
 \int_{\mathcal D_H} e^{-D_\phi/2}\,dm_0(b)
   &=4 H r_N^2\log 2,\\
 \int_{\mathcal D_H} e^{-D_\phi/2-2\pi iN j_a}\,dm_0(b)
   &=4 r_N^2(\log 2)\sin H,\qquad
 \mathcal D_H=\{d\le|x|\le2d,\ |xy|\le H\}.
 \end{split}
\tag{11}
\]
Indeed the scaled measure is \(r_N^2\,d\log |x|\,d(xy)\) on each of the two branches. The signed integral vanishes **exactly** at \(H=\pi\), and equals \(2\log 2/(\pi N)\) at \(H=\pi/2\). The positive mass at \(H=\pi\) is \(2\log 2/N\). Equations (7) and (10) imply the corresponding physical areas of scaled boundary strips of thickness \(\eta\) are \(O(\eta/N)\), uniformly in \(a\).

## 4. The actual scalar phase through the first physical jet

Use the physical, not conjugated, variables in gaussian_cocycle_and_modulus.md (4.8), (5.1)–(5.4), (5.11), (6.1), (7.1), (8.5)–(8.7), (9.5), and physical_dense_guarded_core_20261202.md under “Physical inputs and uniformity”. For every root, including nonprimitive ones, the actual coefficient is, up to a common unit phase,
\[
 \beta(p)=e^{2\pi iN\mathcal A(p)}
       \exp\big(\tfrac12 S_m p_h(p)+i S_m\theta_h(p)\big)
       (1+O(e^{-c m})),\qquad
 p_h=-\log\lambda+2\log|\gamma_h|,\quad
 \theta_h=\arg(\gamma_h/\gamma_0).
\tag{12}
\]
The real branch is defined since \(|\gamma_h-1|<0.0002\). The complete periodic sums satisfy \(S_m p_0=-S_m\phi\), not necessarily the pointwise potentials. Put \(f_h=p_h-p_0\). We have \(\|f_h\|_\infty=O(h^2)\), uniform \(C^{1/2}\) bounds on \(p_h,p_0,\theta_h\), and \(\theta_h=h b_1+O(h^2)\) in sup with real \(b_1\).

We record why \(b_1\) is \(C^\sigma\) in physical coordinates for \(\sigma=99/100\). The Gaussian operator expansion through order two in \(s=\sqrt h\) has coefficients that are finite sums of polynomials times uniformly decaying Gaussians with coefficients obtained by differentiating the analytic centered phase and amplitude, including the first amplitude jet in \(h\). One base derivative has the same polynomial-times-Gaussian majorant, by the smaller-strip derivative bounds and the deck gluing, so each of \(K_0,K_1,K_2\) is Lipschitz in operator norm (already the Hilbert–Schmidt integral suffices). No differentiability of the whole operator in \(h\) is claimed. In the rank-one graph recurrence (5.1) the zeroth section has Hölder seminorm bounded by iterating \(M_{n+1}\le C+.172 B^\sigma M_n\). The coefficient is strictly below 1 since \(B<5.829\) and \(172^{100}5829^{99}<1000^{199}\). For each of the next two section coefficients, the fixed equation in §7 is \(w_j=\mathcal T w_j+g_j\), where
\[
 (\mathcal T w)(x)=D_w g_{F^{-1}x}(w_0(F^{-1}x))\,w(F^{-1}x)
\]
uses the **zeroth** graph map. Its coefficient field is \(C^\sigma\) by the formula for the graph, bounded denominator and the zeroth section regularity. Its sup norm is at most \(.172\). The right side \(g_j\) is \(C^\sigma\) inductively, being a finite expression in the already bounded jets and lower sections. Iteration from zero has uniformly bounded sup norm and seminorm via
\([ \mathcal T w]_\sigma\le .172 B^\sigma [w]_\sigma+C\|w\|_\infty\).
The uniform limit is the unique continuous solution. The scalar \(\gamma\) jets follow by contraction with the fixed ground-state functional. Evenness and the imaginary first \(h\) jet imply the claimed regularity of \(b_1\).

Using (5) with \(|u|+|v|\le C_d r_N\) gives
\[
 D_{f_h}=O(N^{-2}\log N),\qquad
 D_{\theta_h}=O(N^{-1} r_N^\sigma+N^{-2}\log N)
             =O(N^{-1-\sigma/2}).
\tag{13}
\]
For \(D_{f_h}\), charge the \(O(\log N)\) near dates at its sup bound and the remaining dates by uniform \(1/2\)-Hölder regularity against the geometric tails. For \(D_{\theta_h}\) use \(h D_{b_1}=O(h r_N^\sigma)\), then apply that same argument to the uniformly \(1/2\)-Hölder remainder of sup \(O(h^2)\). A sup estimate \(O(h)\) with no spatial control of the first jet would not have sufficed at all lengths.

## 5. Separate the two full local factors before making any approximation of the positive measure

Define
\[
 K_N(a,b)=
   \exp\left(-2\pi iN j_a-\tfrac12D_\phi(a,b)
                      +\tfrac12D_{f_h}(a,b)+iD_{\theta_h}(a,b)\right).
\tag{14}
\]
For each selected schedule, prior to deleting bad roots,
\[
 \overline{\beta(p)}\beta(q)
  =e^{S_m p_h(p)}
      \big[K_N(p_A,p_C)K_N(p_B,p_D)+O(N^{-10})\big].
\tag{15}
\]
In particular there is **no** common relative \(O(N^{-1})\) or \(O(N^{-2}\log N)\) remainder from prematurely replacing \(p_h\) or discarding \(D_{f_h}\).

Here are the localization details. At the four jumps the displacements are \(O(r_N)\). The bounded inverse of \(w_{i+1}-S^{-1}w_i\) on periodic sequences costs less than 2 by the stable and unstable geometric sums; the nonlinear correction is \(10^{-70}\)-Lipschitz. Thus the shadow exists uniquely at distance \(O(r_N)\). Two close true orbit segments at all dates \(0\le i\le t\) satisfy
\[
           d_i\le \max(5^{-i}d_0,5^{i-t}d_t)               \tag{16}
\]
by the two broad cones on small difference lifts. The comparison threshold is chosen small enough that the lifts do not change lattice branch in one step. The same inverse and estimate on the whole line give the isolated jump shadows used in §2. Around each switch the finite reference agrees with its infinite single-jump reference through dates \([-2H_0,2H_0]\), \(H_0=\lceil40\log N\rceil\), because \(C_*\) is taken large. The two genuine trajectories are \(O(r_N)\)-close there and hence \(O(r_N5^{-H_0})\)-close on \([-H_0,H_0]\) by (16). Outside these disjoint central windows the finite corrections are \(O(r_N5^{-H_0+1})\) by (16) along the four strings. The infinite tails decay geometrically.

For scalar sums the replacement error is \(O((m+H_0)5^{-H_0/2})\). For the action, the ribbon at each step is the integral difference between the image of the straight tracking segment and its chord, a smooth function of the base point and the small correction, vanishing when the correction vanishes. At a switch also include the triangle between the incoming and outgoing endpoints and the shadow, after canceling the opposite direct chords. The smooth triangle and ribbon comparison costs \(O(N(m+H_0)5^{-H_0})\) in scaled phase. Both errors are \(O(N^{-10})\). The infinite pair ribbon sums are exactly (6) with a minus sign. In (12), take the difference between the entire periods of \(q\) and \(p\); for \(p_0\) it equals the negative difference of the \(\phi\) sums. For \(f_h,\theta_h\) use the actual sums. Permutation of the reference strings does not affect their total. Applying the just proved localization to these three differences proves (15).

The functions in (14) are uniformly bounded on the selected region. Truncating (5) to \([-H_0,H_0]\) changes them by \(O(N^{-10})\). Their Hölder seminorms on the slightly enlarged mask then grow at most polynomially since the brackets in §2 are Hölder and \(B^{H_0}\) is polynomial. The collar \(H_0\) was chosen independently of the coding precision and of \(C_*\).

## 6. Relative Gibbs transfer on hard cells

Write \(P_h=P_F(p_h)\), so \(P_0=0,\ |P_h|\le C h^2\) and \(e^{mP_h}=1+O(N^{-1})\). Let \(\mu_h\) denote the equilibrium law on a fixed primitive Markov code for \(p_h\), and \(\nu_h\) its projection to the physical torus. Then \(\nu_0=m_0\) by the periodic identity for \(p_0\) and the area-preserving unstable Jacobian normalization. No density claim about \(\nu_h\) for \(h\ne0\) is made.

Use the relative cyclic cylinder lemma of [the absolute two-short-link bound](physical_native_two_short_links_absolute_bound.md), §3 with pressure-normalized weights. Its real cylinder bounds are uniform at small \(h\) by the uniform \(C^{1/2}\) bound and sup convergence on a weaker Hölder space, including after future normalization; this spectral uniformity is also recorded in physical_dense_guarded_core_20261202.md. In particular, for a fixed number of specified words separated by at least \(g\) free symbols in a cyclic period, the normalized symbolic periodic mass of the joint atom equals its independent \(\mu_h\) product times \(1+O(e^{-c g})\), uniformly in the word lengths. Recall the proof: for a normalized transfer \(\mathcal L\), distortion and positive one-symbol probabilities give \(\|\mathcal L^u1_{[w]}\|_{\rm Höl}\le C\mu_h[w]\) for every \(u\)-word. The spectral gap gives a relative rank-one estimate after the free symbols by positivity. Close the cycle at one block start using one terminal future for each \(j_0=\lfloor g/2\rfloor\) prefix and impose that prefix on the predecessor. Each periodic word is represented once, the potentials incur distortion \(O(\vartheta^{j_0})\) by matching the first \(m+j_0\) letters, and the extra prefix consumes at most half the free symbols. This is a relative estimate for each atom, with no factor for the number of possible words.

For any word \(w\) of length \(u\le C'\log N\), choose the auxiliary **symbolic** period \(m'=u+\lceil C''\log N\rceil\) with \(C''\) large. At both \(h\) and zero the one-block cyclic comparison on this period gives the cylinder mass up to arbitrary fixed relative polynomial precision. On each closed word the ratio of the two pressure-normalized weights is \(\exp(S_{m'}f_h-m'P_h)=\exp O(m'/N^2)\), since cohomological normalizations disappear on cycles. Positivity proves
\[
 \mu_h[w]/\mu_0[w]=1+O(N^{-2}\log N)                       \tag{17}
\]
uniformly even for rare words. The auxiliary period is not used as a physical quantum clock. On the true period the geometric/symbolic discrepancy is exponentially small for any bounded mark by weighted_periodic_equidistribution.md §5, first for \(p_0\), then for \(p_h\) by the pointwise \(e^{O(m/N^2)}\) weight comparison on problematic boundary roots and their codes.

Here are precise steps for sharp indicators. Write \(L_N(a,b)=1_{\mathcal D_H}K_N(a,b)\), optionally replacing \(K_N\) by its modulus. Use centered words of radius \(C'\log N\), so each physical position is determined up to a polynomially small diameter with exponent as large as needed. On any product of two such atoms meeting the selected region all points lie in a slightly larger wedge \(|u|\asymp r_N,\ |v|\le C_d r_N\), \(|j|<C u^2\) for sufficiently large \(C'\), by the strict margins in §3. Choose that radius to make the oscillation of the truncated kernels and of \((|x|,xy)\) at most \(N^{-12}\), using the polynomial Hölder bounds of §§3,5. All atoms meeting both sides of the mask thus lie in scaled strips of thickness \(2N^{-12}\), of area \(O(N^{-13})\) under \(m_0^{\otimes2}\) by (10). This argument uses diameter only, not connectedness of a cylinder image. By (17), the same union has \(\mu_h^{\otimes2}\)-mass \(O(N^{-13})\). Truncation errors are \(O(N^{-10})\). Hence for **one** factor,
\[
 \left|\int L_N\,d\nu_h^{\otimes2}-
              \int L_N\,dm_0^{\otimes2}\right|
 \le C N^{-2}\log N \int|L_N|\,dm_0^{\otimes2}+O(N^{-10})
 =O(N^{-3}\log N).
\tag{18}
\]
Indeed use the finite approximants on product words and sum the relative bounds by the triangle inequality. The relative rate in (18) is relative to the **absolute** test mass \(O(N^{-1})\), not to a potentially vanishing signed integral.

For the four positions, increase \(C_*\) after choosing the coding radius. The \(20J\) gaps give arbitrary fixed polynomial relative accuracy for joint atoms against the independent \(\mu_h\) product. The same positive enlargement controls the hard strips for the periodic sum. Thus (15) with its indicators, summed over all source roots, is
\[
 e^{mP_h}\left[\left(\int L_N\,d\nu_h^{\otimes2}\right)^2
                  +O(N^{-10})\right].
\tag{19}
\]
The two factors may also be different, in which case take their product. It is essential to factor **before** applying (18). Comparing all four words directly to area would permit an error \(O(N^{-4}\log N)\) per schedule, which is not sufficient here.

From (11), (13), (14) and (18), at \(H=\pi\) the single signed integral is bounded by
\[
 C N^{-1}(N^{-1-\sigma/2}+N^{-2}\log N)+O(N^{-3}\log N)
       =O(N^{-2-\sigma/2}) .                                  \tag{20}
\]
The positive integral is \((2\log 2/N)(1+o(1))\), and the signed integral at \(H=\pi/2\) is \(2\log 2/(\pi N)+o(N^{-1})\). The unstructured absolute errors of (18) are each smaller than (20). The per-schedule signed bound in (19) is therefore \(O(N^{-4-\sigma})\).

## 7. Root exclusions and exact identification of four switches

At a bad source, (16) gives midpoint closeness \(O(5^{-J/2})\) for two distinct offsets. Use the shorter forward separation \(1\le n\le m/2\), pad the whole span by a sufficiently large multiple of \(J\), and use the one-block upper bound of §6 at \(h=0\) and the true single-lag estimate of displacement_density_trace_bound.md §1. The endpoint positions in each padded word vary by less than \(5^{-J/2}\); under area the enlarged event costs \(O(5^{-J})\) uniformly in \(n\). The free gap remains \(\gtrsim m\). Union over \(m^2\) choices, and the same \(e^{O(m/N^2)}\) weight comparison, give \(O(N^{-10})\) bad mass by choice of \(C_*\). A good source is primitive. For each fixed schedule the map to the shadow rooted at the start of \(W\) is injective by expansivity: undoing the same permutation would otherwise give two distinct source trajectories \(O(r_N)\)-close for the entire cycle. There are \(O(m\lambda^{m/2})\) imprimitive target roots, and each antecedent has \(e^{S_m p_h}\le C 5^{-m}\). This exclusion costs exponentially little. All products are bounded by a constant times the source mass by (15).

For fixed root clocks on both orbits, let \(Q_0\) be the target start of \(W\), \(T_0=Q_0+k+z_0\) the start of \(W'\). In target order the four **closed** arcs have endpoints \(Q_0,Q_0+k,T_0,T_0+\ell,Q_0+m\). Their source offsets are respectively
\[
 d_W=A-Q_0,\quad d_Z=C-Q_0-(k-\ell),\quad
 d_{W'}=C-T_0,\quad d_X=C-Q_0\pmod m .
\]
The outgoing minus incoming offsets at the four switches are \(A-C,D-B,C-A,B-D\), all nonzero modulo \(m\). Two nonadjacent offsets may agree. Predictions by either incident arc are valid within \(O(r_N)\) at a switch: the outgoing one by tracking and the incoming one by the jump bound. In particular a target rotation of the good source is impossible, since some arc would have an offset distinct from that rotation and supply at least \(J\) dates of a forbidden self-track.

For two descriptions of the same ordered pair, any common run of \(J\) dates forces the predicted offsets to agree. Each switch has a match within \(J\) dates in the other description, since otherwise the preceding \(J\) and following \(J\) dates would force its distinct adjacent offsets to agree. Matches are bijective and preserve cyclic order by (1). For matched switches \(S_0,S_1\) compare the \(J\) dates starting at \(S_0+J+1\), and likewise on the other side. The two outgoing offsets coincide, as do the incoming ones. If the switches differ by a nonzero slide, the source points given by the two offsets stay \(O(r_N)\)-close over the entire **inclusive** interval from the earlier to the later switch. This uses the outgoing arc from the earlier and the incoming arc from the later description, including both endpoints.

At either endpoint of this interval the scaled unstable component of the displacement between those two points has absolute value between \(d-o(1)\) and \(2d+o(1)\) by §3; reversing the orientation changes its sign and changing the base frame costs \(O(r_N)\) after scaling, since the frame is Lipschitz. Throughout the inclusive interval Taylor expansion and moving-frame covariance give
\[
             |H_{i+1}|\ge5|H_i|-O(r_N)
\]
for that scaled component. The first step exceeds \(2d+o(1)\) and subsequent steps cannot restore it, so even a one-date slide is impossible. The switches and offsets coincide exactly.

The common target circle now gives all four arc lengths and the source starting point of each arc from the common offsets. The cyclic orientation rule of §1 assigns the labels uniquely, including ties. Consequently all four source cuts and \(Q_0\) agree. This proves at most one description on fixed primitive root clocks and justifies counting all \(m^2\) rotations on unrooted pairs.

## 8. Counting all macroscopic configurations, including rotational ties

Let \(L=20J\). The number of ordered length compositions in (1) is \(\binom{m-4L+3}{3}\). Rotation orbits of size four give exactly one chosen length word each. The exceptional words of size one or two satisfy \(k=\ell,\ x_0=z_0\), hence number \(O(m)\). The number of nonexceptional schedules including target rotations is
\[
 m^2\left[\tfrac14\binom{m-4L+3}{3}+O(m)\right]\sim m^5/24 .
\tag{21}
\]
The first factor \(m\) chooses \(A\), the second chooses the target root, and the source root is already summed in (19). Combining (19)–(21) gives the signed bound \(O(m^5N^{-4-\sigma})=O(N^{1/100})\). The other two asymptotics in (3) follow from their two products of single integrals. Restricting to unique shortest \(W'\) changes the length count by \(O(m^2)\); the signed estimate is per schedule, so it remains valid on that restricted collection.

For a rotational orbit of length two, the lexicographically least length word has two possible starts, \(A,C\). The additional restriction is exactly \(p_A<p_C\) in the stated torus order. This depends on the **first** pair only, and the second signed factor is unchanged. For the sharp comparison of this extra mark, use product words of physical diameter at most \(N^{-14}\). Any atom where the comparison can change lies within \(2N^{-14}\) of a first-coordinate seam of either point, or of equality of their first coordinates. Under independent area this costs \(O(N^{-14})\) even without the cell. The same atom estimate transfers by (17) and the cyclic estimate. This includes the case of exact first-coordinate equality, so the second-coordinate tie break is harmless. Hence the first factor is bounded in absolute value by \(O(N^{-1})\), the second by (20), and the \(O(m^3)\) such schedules including rotations contribute \(O(m^3N^{-3-\sigma/2})=O(N^{-\sigma/2})\). If all lengths agree there is just one composition; even the total absolute mass over its \(m^2\) schedules including rotations costs \(O(m^2N^{-2})=O(1)\). Both exceptional classes together cost \(O(m^3N^{-2})=O(N)\) absolutely, negligible in the two leading asymptotics. This completes (3).

## 9. Interpretation and verification boundaries

The gain comes from two independent **full** local factors against a pressure-normalized product at the physical \(h\), a local half-density identity, and a fixed action-preserving change of transverse area. The weight-one hard family includes every placement of the four gaps obeying (1), with a deterministic orientation. It does not include every close return, short-gap schedules, all other classical cells or all reconnections. The chart differs from affine by a small displacement, not by an error controlled on the signed \(o(N)\) scale through positivity. In particular (3) cannot be asserted for the original affine cell by simply replacing coordinates there. The estimate is not a trace asymptotic or a spectral-law result. The algebraic replay accompanying this draft is only a finite guard, not a proof of the analytic inputs or a Lean certificate.


## Comparison with semiclassical encounter expansions

Two interleaved parallel encounters and their action pairing are established motifs in [Müller–Heusler–Braun–Haake–Altland, Phys. Rev. E 72 (2005), 046207, eqs. (18)–(22), (31), and Table I](https://arxiv.org/abs/nlin/0503052). That paper derives expansion coefficients at small fractions of Heisenberg time and their cancellation across encounter types. The statement here does not claim that topology or cancellation of the full expansion as new. It concerns a fixed classical hard cell, actual rooted coefficients of the prescribed nonlinear torus quantization, a counted set of physical orbit pairs, and error control uniformly on a compact Heisenberg band. The hard half-density cell is intentionally adapted to the local classical action and amplitude; its signed estimate is not the standard unsectioned encounter contribution.
