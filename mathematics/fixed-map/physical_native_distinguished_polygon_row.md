# A distinguished row for full-turn cancellation of separated permutation cycles

**BGS-TRACE-606.** 12 December 2026. This is a new hard cell, not a transfer by positivity to the natural polygon in [the natural polygon theorem](physical_native_separated_polygon_cycles.md) (P). Keep P's actual physical coefficients and rooted convention, directed jumps, all fixed-point-free relinkings whose target is one cycle, good-source restriction, least-midpoint indexing and common long gaps. Use [the natural polygon counting and audit sections](physical_native_separated_polygon_cycles.md) for P's audit and admissible topology counts. For two-graph and inverse-coordinate inputs use [the two-graph theorem](physical_native_intrinsic_cell_two_graphs.md) and [the many-turn chart comparison](physical_native_many_action_turns.md) (V) for the power version, or [the critical Gaussian estimate](physical_native_critical_gaussian_turns.md) (G) for the separate logarithmic endpoint version.

The key is **not** to flatten every row recursively: that would generally make a preceding factor depend on later action variables, invalidating naive multiplication of complete-turn gains. Instead flatten just one row for each directed cycle. The missing initial row in P (10) leaves the first partner free to be integrated conditionally without affecting any other vertical variable. A single additional factor \(N^{-1}\) obtained this way in each entire encounter suffices to balance its combinatorial clock count.

## 1. Statement

Use the original pinned physical \(\tau=10^{-80}\), odd \(N\to\infty\), \(a_*N\le m\le b_*N\), common \(S\ge2,\ S^2\log N=O(N)\), \(J=\lceil C_* S\log N\rceil,\ L=20J\), \(C_*\) sufficiently large. Keep \(2\le n\le2S\), gaps at least \(L\), and the rest of P's conditions. Fix a common integer \(M\ge1\) and put \(h=(2\pi N)^{-1},\ \Delta=\sqrt{M h}\). The two versions are:

* **Power:** \(\sigma_*=99/100\), \(M\le N^{49/50}\), \(\eta_N=N^{-\sigma_*}\).
* **Critical:** \(M=o(N/(\log N)^2)\), \(\eta_N=N^{-1}(\log N)^2\).

Let \(b\) be the number of cycles of the directed relinking \(\sigma\), and \(E=n-b=\sum_{\mathrm{cycles}}(q-1)\), necessarily even. At each encounter apply the fixed *classical* chart and walls of §2. Let \(\mathcal V_{\ge E_0}\) sum absolute values of signed subtotals over complete-turn product bins, schedules and admissible \((n,\sigma)\) with \(E\ge E_0\). One may retain arbitrary disjoint Cartesian grid bins on the common base of each encounter and its scaled horizontal labels, with fixed polynomially many boundary faces per coordinate; no label uses an unresolved point inside an action turn. Coarsening bins only decreases this variation. The physical summands are the ordinary \(\overline{\beta(p)}\beta(q_{\rm target})\), with both root choices, no extra multiplier.

For each fixed integer \(E_0\ge2\),
\[
 \boxed{\mathcal V_{\ge E_0}\le C_{E_0}\,N(M\eta_N)^{E_0}.}
\tag{1}
\]
The complete family has \(E\ge2\) and \(n\ge5\) forces \(E\ge4\), since \(b\le n/2\) and \(E\) is even. At \(M=1\) the power estimates are \(O(N^{-49/50})\) and \(O(N^{-74/25})\), respectively. The critical versions are \(O(N^{-1}(\log N)^4)\) and \(O(N^{-3}(\log N)^8)\). All permitted growing \(M\) give \(o(N)\) for the entire indicated family. At \(M\) comparable to \(N/\log^2N\) the geometric series over cycle lengths need not converge with a controlled constant, so the critical statement here is only for the stated little-o range.

This result includes the triangle and all longer directed polygons, not solely products of transpositions. The selected family is not every close return or arbitrary unselected cell. The upper and lower jump annuli, midpoint choice, fixed full action turns, single target, and separation assumption remain essential to the proof.

## 2. Definition of the hard polygon

For a cycle of length \(q\), follow its directed arrows \(z_0,\ldots,z_{q-1}\) starting at its least label. In the fixed normalized product chart \(\Psi=\Psi_{z_0}\) of P write \(z_i=\Psi(u_i,v_i)\), with \(u_0=v_0=u_q=v_q=0\). Let \(j(u,v)=\int_0^u\int_0^v\rho(a,b)\,db\,da\) and \(J_i=j(u_i,v_i)-j(u_{i+1},v_i)\) as in P. For rows \(i\ge2\) use the ordinary scaled horizontal labels \(x_i=u_i/\Delta\); set \(x_0=x_q=0\). For row one put
\[
 t=u_2\quad(\text{zero if }q=2),\qquad
 u_1=t+\varepsilon s,\quad \varepsilon=\pm1,\quad s>0,
 \qquad J_1=j(t+\varepsilon s,v_1)-j(t,v_1).
\]
Throughout the following construction \(t\) is a fixed parameter. The classical chart depends only on the normalized product chart and fixed small anchor and wedge constants, not on \(M,N\) or any observed amplitude. Set \(C>16\pi/d^2\), \(s_0>0\) fixed sufficiently small and use \(s\le s_0,\ |J_1|\le C s^2,\ |t|\) in a fixed small base interval. For \(a\in[s,s_0]\) solve
\[
 j(t+\varepsilon a,V)-j(t,V)=J_1
\]
for \(V=V(t,\varepsilon,a,J_1)\). The derivative in \(V\) has sign \(\varepsilon\) and absolute value in \([a/2,2a]\). Hence \(|V|\le2|J_1|/a\); shrinking \(s_0\) and the anchor interval puts every solution in the same fixed product chart. Define
\[
 \begin{split}
 W(t,\varepsilon,a,J_1)
 &=\frac{\sqrt{\rho(t+\varepsilon a,V)\rho(t,V)}}
                 {|\int_t^{t+\varepsilon a}\rho(\xi,V)d\xi|},\\
 Z&=s\exp\!\left[\int_{s_0}^{s}
                   \big(W(t,\varepsilon,a,J_1)-1/a\big)\,da\right],
 \qquad x_1=(t+\varepsilon Z)/\Delta .
 \end{split}
\tag{2}
\]
The triangle case \(q=3\) already uses a genuine moving anchor \(t=u_2\). At \(q=2\), \(t=0,\ \rho(0,V)=1\) and (2) is the original pair half-density chart.

Select the same **scaled horizontal region** \(\mathcal R_q\) as P (4), now in these labels:
\[
 |x_i|\le4d\ (1\le i<q),\quad d\le|x_1|\le4d,\quad
 d\le|x_i-x_{i+1}|\le2d\ (1\le i<q).
\tag{3}
\]
For every \(1\le i<q\), take \(|J_i|\le\pi M h\), partitioned half-open into \(M\) consecutive full turns of width \(2\pi h\) with the last right endpoint included. The central half-turn, when specified separately, is \(|J_i|\le\pi h/2\) with the same horizontal annulus.

Because \(\rho(\xi,0)=1\), \(W-1/a\) is \(O(a^{-1}\omega(|J_1|/a))\), where \(\omega(z)=z^{\sigma_*}\) in the power version and \(\omega(z)=z\log(e/z)\) at the critical endpoint, for small positive arguments. Integrating gives \(\log(Z/s)=O(\omega(|J_1|/s))=o(1)\) uniformly on the selected mask, and identically zero at \(J_1=0\). At fixed \(J_1,t,\varepsilon\) one has \(\partial_s\log Z=W>0\). The lower allowed wedge radius \(\sqrt{|J_1|/C}\) is at most \(d\Delta/4\) and maps below \(d\Delta\); the upper one maps to the fixed anchor. Thus every allowed \((x_1,J_1)\) at fixed \(t\) exists uniquely on its sign branch, with fixed margins on a slight enlargement. Conversely \(s\asymp\Delta\) and \(v_1=O(\Delta)\). The other rows have \(|u_i-u_{i+1}|\asymp\Delta,\ |v_i|=O(\Delta)\) by P (6). In particular all \(u_i,v_i\) are \(O(\Delta)\) independently of \(q\).

The area-coordinate change for the distinguished row is the **exact positive measure identity**
\[
 \sqrt{\rho(t+\varepsilon s,v_1)\rho(t,v_1)}\,du_1\,dv_1
     = d\log Z\,dJ_1
     = \frac{dx_1\,dJ_1}{|x_1-x_2|}.
\tag{4}
\]
It follows from Fubini, first changing \(v_1\) to \(J_1\), then \(s\) to \(\log Z\) at fixed action. No transverse derivative of the density is used. At fixed \(t\), walls of thickness \(\delta\) in \(x_1\) or \(J_1/\Delta^2\) cost \(O(\delta \Delta^2)\) in independent physical area by (4) and the uniform density bounds. The kernel and walls have at most polynomial Hölder cost jointly in the base, \(t\), and other local coordinates on slightly enlarged masks. Indeed changing the inverse defining \(V\) costs at most \(C/\Delta\) times the original Hölder modulus, the reciprocal denominator costs at most another fixed power of \(\Delta^{-1}\), and the integration interval in (2) is bounded away from zero by \(c\Delta\). The same estimates handle changes of \(t\) on overlapping masks. No ambiguity at \(J_1=0\) arises.

Finally \(u_1/\Delta=x_1+o(1)\); the other horizontal labels are already scaled coordinate values. The physical affine unstable difference at any switch is therefore between \(d-o(1)\) and \(4d+o(1)\) in modulus after scaling, in either endpoint frame. P's inclusive-slide, shadow uniqueness, primitive and good-source exclusions and exact identification of the directed permutation survive intact, uniformly since \(\Delta\to0\). Multiplicity and root conventions are unchanged.

## 3. Thin mixed observables and within-turn motion

For any sufficiently small product rectangle in one of these charts with unsigned side lengths \(U,V\), the paired four-corner observable of either \(f=\phi\) or \(f=b_1\), the leading scalar phase jet of the physical kernel, satisfies
\[
 |D_f[\mathrm{rect}]|\le
 \begin{cases}
 C (UV)^{\sigma_*},&\text{power},\\
 C UV\log^2(e/(UV)),&\text{critical}.
 \end{cases}
\tag{5}
\]
For \(b_1\) these are V (4) and G (10), respectively. For \(\phi\) the same reasoning is simpler: its \(C^{1,\sigma_*}\) or \(C^{1,\Omega}\) regularity permits using the unstable derivative directly at negative dates, the stable derivative at positive ones, with no central pairing term. For the power version the two geometric sums are \(O(U V^{\sigma_*}+V U^{\sigma_*})\), using \(5.829^{\sigma_*}<5.828\), which is at most \(C(UV)^{\sigma_*}\). For the critical version use the contracting-side estimates and the distinct stopping times of G §5, giving \(O(UV[\log^2(e/U)+\log^2(e/V)])\). A zero side gives zero exactly. Both bilateral sums are additive under rectangular cuts. In particular (5) is \(O(\eta_N)\) when \(UV=O(h)\).

For ordinary rows \(i\ge2\), fixing the horizontal positions and changing \(J_i\) within a turn changes \(v_i\) by \(O(h/\Delta)\) since \(|\partial_{v_i}J_i|\asymp\Delta\). For row one, fix \(t,z_0,x_1\) and vary \(J_1\) by \(\delta\le2\pi h\). At a common radial position \(a\gtrsim\Delta\), the two solutions \(V\) differ by at most \(2\delta/a\), so the change of \(W\) in (2) is \(O(a^{-1}\omega(\delta/a))\). Comparing \(\log Z\) at fixed radius and using its radial derivative \(\gtrsim1/\Delta\) between the nearby radii yields
\[
 |s-s'|\le C\Delta\,\omega(h/\Delta)\le C h/\Delta.
\tag{6}
\]
For the power case the last comparison is \(\Delta^{\sigma_*} M^{1-\sigma_*}=O(1)\), true for \(M\le N^{49/50}\) since \(-\sigma_*/2+(49/50)(1-\sigma_*/2)=-1/10000\). For the critical case use \(\Delta\log N=O(1)\). The derivative of the area in the moving horizontal endpoint is \(O(\Delta)\); therefore \(|v_1-v_1'|=O(h/\Delta)\) as well.

Let \(A_N(u,v)=\tfrac12D_{p_h-p_0}(u,v)+iD_{\theta_h}(u,v)\), as in P. The physical expansions give \(D_{p_h-p_0}=O(h^2\log N)\), \(D_{\theta_h}=hD_{b_1}+O(h^2\log N)\) by near-date sup bounds and geometric tails. At fixed \(t,z_0,x_1\), the variation of either rectangle \((t+\varepsilon s,v_1)\) or \((t,v_1)\) in a turn consists of at most two oriented strips with products \(O(h)\). Consequently
\[
 \operatorname{osc}_{\rm turn}
   \exp[A_N(t+\varepsilon s,v_1)-A_N(t,v_1)]\le C h\eta_N .
\tag{7}
\]
Here \(h^2\log N=O(h\eta_N)\) in both cases. In ordinary rows all \(|\xi|\le C\Delta\) between \(u_i,u_{i+1}\) satisfy \(\log\rho(\xi,v_i)=D_\phi(\xi,v_i)\) by the exact holonomy of A. Thus (5) gives \(\operatorname{osc}_{\rm turn}\rho(\xi,v_i)\le C\eta_N\) uniformly along the entire horizontal interval, since \(|\xi||v_i-v_i'|\lesssim h\).

## 4. Conditional short-word transfer on the distinguished row

The true rooted comparison first factors at the actual \(h\) using the common \(O(S\log N)\) observations and finite-resolution representative \(\widetilde\nu_h\) of P §4. Use this long resolution for positive boundary estimates and the global \(O(N^{-20S})\) errors. On one directed cycle the exact local integrand is P (10),
\[
 K_q=\prod_{i=1}^{q-1}
 e^{-iJ_i/h}\sqrt{\frac{\rho(u_{i+1},v_i)}{\rho(u_i,v_i)}}
        \exp[A_N(u_i,v_i)-A_N(u_{i+1},v_i)] .
\tag{8}
\]
Crucially \(z_1\) appears **only** in the first factor and the first horizontal cell tests at fixed \(t=u_2,z_0\). The zero row disappears because its horizontal axis contribution was already included by telescoping in P (8); it is not silently discarded. No other vertical variable is involved in this conditional first-row integration.

For each fixed admissible \(z_0,t\), let \(B(z_0,t)\) be the vector of the integrals of the restricted first factor in \(z_1\) against the full representative \(\widetilde\nu_h\), retaining its complete-turn and horizontal bin labels. It depends on \(z_0,t\), not on any other vertical variable. Then, uniformly,
\[
                     \|B(z_0,t)\|_1\le C M h^2\eta_N .
\tag{9}
\]
To prove this, use **short** centered words of radius \(C'\log N\) for the one variable \(z_1\); choose the global \(C_1\) for the long words at least this large. Every such short cylinder is a union of long observation cylinders, so \(\widetilde\mu_h\) and \(\mu_h\) agree exactly on its mass. The auxiliary cyclic period of length \(O(\log N)\) gives relative \(O(N^{-2}\log N)\) against \(\mu_0\) for each short word. This is sharper than the \(O(S\log N/N^2)\) available from the global density and is essential here. Approximate the conditional first-row test by one representative label vector on each short atom. Its oscillation off walls is arbitrarily polynomially small by fixed logarithmic kernel truncation and the polynomial chart estimates in §2. Ambiguity strips cost arbitrarily small polynomial positive area uniformly in the parameters, by (4) and the fixed polynomial number of grid faces; the short comparison transfers this to the two laws. Short atoms need not be connected. Therefore the conditional \(\ell^1\) error of replacing \(\widetilde\nu_h\) by area is at most
\[
 C(N^{-2}\log N)\,M h +O(N^{-10}).
\]
This is relative to the **positive** first-row mass, not to the vanishing signed value. The short comparison is made *inside* the exact conditional estimate (9); the \(O(N^{-10})\) is absorbed there and is never propagated as a bare error over exponentially many schedules.

Against physical area use (4), and subtract the value of the last exponential of row one at the left endpoint of each turn, for each fixed \(z_0,t,x_1\). Its constant contribution vanishes under the full interval integral of \(e^{-iJ_1/h}\). The residual by (7) costs \(C h\eta_N\) times positive mass \(O(Mh)\). Summing over the disjoint bins costs no extra factor. The transfer error above is smaller or comparable, proving (9). This argument does not assert that the true equilibrium law has a density.

## 5. All remaining rows and the product norm

For \(i\ge2\), at the fixed horizontal positions the remaining vertical variables are independent under the representative product area with densities \(1+g_N\), \(\|g_N\|_\infty\le C(S\log N/N^2+N^{-35S})=O(N^{-3/2}\sqrt{\log N})\). P (15) applies literally with \(D_i=|u_i-u_{i+1}|\). Its geometric mean divided by the horizontal average density varies by \(O(\eta_N)\) within each turn, by the last conclusion of §3 and the uniform positive denominator. The quantum correction is \(1+O(h)\) uniformly by the boundedness of \(D_{b_1}\); the representative density contributes an \(O(\eta_N)\) or smaller error, with no derivative required. Subtract the constant geometric factor at the start of each turn and charge the other two errors absolutely. Each ordinary row thus has conditional signed norm over turn labels at most
\[
                           \frac{C M h\eta_N}{D_i}.
\tag{10}
\]
The function \(B(z_0,u_2)\) from (9) is independent of every remaining \(v_i\), including \(v_2\). Thus (10) can be multiplied across all remaining rows and by (9) **before** integrating the remaining horizontals. Increments \(u_i-u_{i+1}\), \(i\ge2\), are triangular with unit Jacobian. By (3),
\(\int\prod_{i=2}^{q-1}du_i/D_i\le (2\log2)^{q-2}\)
after dropping the compactness tests and keeping the annuli. The base measure has total mass one. Remaining horizontal/base grid labels can be kept disjoint via the triangle inequality after vertical integration, without counting bins. We conclude that the signed local cycle vector satisfies
\[
 \boxed{\|\mathbf I_{q,N}\|_1\le C^{q-1} h^q (M\eta_N)^{q-1},
                          \qquad q\ge2.}                       \tag{11}
\]
A direct use of the long-word \(g_N\) error on row one would be too costly to justify (11), and a recursively flattened chain of all rows would require additional estimates not used here.

## 6. Entropy, multiplicity and leading terms

The global cyclic comparison, independent least-midpoint rank \(1/n\), and exclusions of P §4 are unchanged. At the enlarged \(\Delta\) use a bound \(C^n\) on kernels and their products when treating approximation errors, not an unwarranted uniform \(O(1)\) product bound. This factor, all polynomially many per-coordinate walls and \(O(n^2)\) rank comparisons are absorbed by the available \(N^{-30S}\) to \(N^{-20S}\) margin after the observation constants are chosen. Use one label vector per joint atom to control \(\ell^1\) errors, supported on at most one label; boundary ambiguity counts walls rather than the number of product labels. There is no root or permutation multiplicity beyond P's \(m^2 \binom{m-nL+n-1}{n-1}\) placements per directed \(\sigma\), multiplied by the independent \(1/n\).

For multiplicities \(c_q\), the upper bound \(n!/\prod q^{c_q}c_q!\) on the admissible permutations and P (18) apply with \(x_q=m^q\|\mathbf I_{q,N}\|_1/q\). By (11), \(x_q\le a^{q-1}\) with \(a=C' M\eta_N\) for a fixed sufficiently large \(C'\). For large \(N\), \(a\le1/2\) in both regimes. Then
\[
 \sum_{\{c_q\}:\,\sum(q-1)c_q\ge E_0}
       \prod_{q\ge2}\frac{x_q^{c_q}}{c_q!}
 \le (2a)^{E_0}\exp\left(\sum_{q\ge2}2^{-(q-1)}\right)
 = e(2a)^{E_0}.
\]
Multiply by \(O(m)\) and add \(O(N^{-10S})\) from all schedule errors. If \(E_0>2S\) the family is empty; otherwise those errors are absorbed in (1). The bound does not require cancellation between directed topologies, lengths, bases, horizontal bins, or action turns.

At \(M=1\) the uniform positive and central half-cell asymptotics are P (5), with exactly its \(C_q\), because the scaled horizontal domain (3) is exactly \(\mathcal R_q\), (4) gives the first increment denominator exactly, and all other ordinary row denominators are \(\Delta|x_i-x_{i+1}|\). In fact the central half-turn \(|J_i|\le\pi h/2\) keeps the same coefficients for **all** stated \(M\). On that smaller interval \(|v_i|\le C h/\Delta\) for the ordinary rows, hence \(\rho(\xi,v_i)=1+O(\eta_N)\) by (5); the first row is already flattened. All other errors are \(O(h+\epsilon_N)\) relatively per row, with the complex leading integral \(2h\) per interval. Thus \(S\eta_N=o(1)\) suffices for the uniform relative asymptotic.

For the full absolute mass, replacing \(N^{-(q-1)}\) by \((M/N)^{q-1}\) in P (5) is justified, for example, if \(S\Delta^{2\sigma_*}=o(1)\) in the power version or \(S\Delta^2\log^2(e/\Delta)=o(1)\) in the critical version. This is because the positive density ratio of each ordinary row differs from 1 by \(O(\Delta^{2\sigma_*})\) or \(O(\Delta^2\log^2(e/\Delta))\), respectively, by (5). Without this additional uniformity condition one should keep the actual positive classical density integrals; the absolute mass is bounded above and below by the indicated product expression times \(\exp(\pm C n[\Delta^{2\sigma_*}+h+\epsilon_N])\) or its critical analogue. No such restriction is required for the signed bound or central half-turn result.

This extension changes the radial wall only through a fixed classical one-row construction and the normalized horizontal labels. It gives no positivity comparison to P's unmodified polygon masks, nor any cancellation statement for their complements or for arbitrary partial-turn endpoint choices.
