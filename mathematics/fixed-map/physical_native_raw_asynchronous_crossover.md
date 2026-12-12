# Sharp boundary layer for the asynchronous critical response

12 December 2026. Addendum to **raw_asynchronous_couplings** (A1)–(A9), with D and C as there; Z = **raw_uniform_winding_damped**. The time scale below is measured in total weight displaced from the synchronized alignment, not relative strength at a single date.

## 1. Statement

Let \(B=(1-\epsilon)I+\epsilon C_*\), \(0\le\epsilon\le1\), with arbitrary doubly stochastic \(C_*=(c_{jk})\). Put \(d=\epsilon m\). Take \(\ell(j,k)\) to be a shortest representative of \(k-j\bmod m\), and let \(\nu\) be its probability law when \((j,k)\) has mass \(c_{jk}/m\). Set
\[
 \kappa_\ell=\int_{\mathbb T^2} V_0(z,F^\ell z)\,dz,\qquad
 \omega=\sum_\ell\nu(\ell)\kappa_\ell.
\]
These are symmetric in the sign of the lag at the level of \(\kappa_\ell\). We have \(\kappa_0=0\), \(\kappa_\ell>0\) for \(\ell\ne0\) by isolated periodic points, and \(\kappa_\ell\to1\) by area mixing. Assume
\[
 \lim_{J\to\infty}\limsup_{N\to\infty}
             \nu\{J<|\ell|\le 3N^{.97}\}=0.                      \tag{B1}
\]
This allows arbitrary mixtures of tight short offsets and diffuse long offsets. For \(d=O(1)\) impose no spectral condition. For an unrestricted sequence of d assume in addition that \(m\eta(B)\to\infty\) on each subsequence on which \(d\to\infty\); a uniform singular gap of \(C_*\) suffices by the triangle inequality.

Let D be any fixed bare Wiener mark, or a unit-Wiener sequence on the polynomial window of Z. Write \(I_D=\int D(H^{-1}z,H^{-1}z)\,dz\) and \(K_2(u)=2\int_0^1 t e^{-tu}\,dt\). Then at every fixed \(0<t\le1\), and uniformly on compact subintervals thereof,
\[
 \boxed{\displaystyle L_B(t;D)=e^{-td\omega} I_D+o(1),\qquad
     2\int_0^1 t L_B(t;D)\,dt
       =K_2(d\omega)I_D+\frac{2L_0(D)}{m^2}+o(1).}               \tag{B2}
\]
For distinct primitive orbits drop the \(I_D\) terms; either complete or restricted \(L_0\) then works. The unmasked term can equally be written \(2|\operatorname{Tr}U_N^m|^2 m^{-2}\int D\,d(\mu\times\mu)\), up to \(o(1)\), on Z's window or by Wiener approximation, with \(\mu=(H^{-1})_*\mathrm{area}\). For a different principal cyclic alignment one may first rotate the second root, using the stated mark condition in that rotated frame.

In particular for \(C_*=\Pi\) the expressions use \(d\) in place of \(d\omega\), since \(\omega\to1\); here \(\eta(B)=\epsilon\). Thus \(m\eta(B)\to\infty\) is the sharp order for a uniform vanishing conclusion at fixed t over all B, not a necessary condition on every individual B. For \(d\to c\in(0,\infty)\) the flat perturbation gives the strictly fractional surviving diagonal \(e^{-ct}\), or \(K_2(c)\) at the critical integral. For a single short alternative lag r and bounded d the corresponding factor is instead \(e^{-t d\kappa_r}\).

## 2. Proof

First let d be bounded. Keep the synchronized factor \(\exp[-t(1-\epsilon)S_I]\), whose strength stays bounded below on each indicated compact t interval. Apply (A3) only to the remaining \(\exp[-t\epsilon S_{C_*}]\): the extra list is Poisson of mean \(td\), with iid edge law \(c_{jk}/m\) and uniform harmonics n. Conditional on a list of size p, the extra mark is
\[
             \prod_{a=1}^p e(n_a\cdot (x_{j_a}-y_{k_a})).
\]
Its bare Wiener norm is at most \(C_0^p\) by the fixed harmonic set, the Wiener conjugacy in D §D4 and isometric composition with \(L^{j_a},L^{k_a}\). Consequently R2 bounds each conditional signed total, also restricted, by \(C C_0^p\|D\|_{\mathcal A_m}\). This sums against the Poisson tail uniformly for bounded d. Fix p.

We use the following direct version of (D9). A bounded number of additional fixed-size probe windows centered at dates mutually separated by \(2N^{.97}\) and also so separated from the mark at zero give, for the **physical** synchronized sum, the product of their diagonal area integrals times \(I_D\), up to \(o(1)\). This follows from D §D6: exclude each extra window when selecting the correction centers, at additional cost \(O_{p,A,k}(h^k m^{k-1}N^{.97})=o(1)\) for each fixed positive degree k and lag cutoff A. Apply (D9) to all remaining windows together; all correction terms vanish to leading order by (D12). The constant term gives the claimed product. For the moving mark use the zero window of Z §§3–4, whose (D9) includes the other fixed windows. Distinct primitive orbits have zero leading term: the unrestricted leading value is exactly the area product of the windows, and the actual coincident-root positive measure gives the same product. To check this last identification without any moving-mark regularity, one can first drop imprimitive roots and nontrivial rotations by D §D7 uniformly in the total Wiener norm. For the remaining coincident-root term, the confirmation is given in §3 below.

Choose a fixed J. Discard lists with \(J<|\ell(j_a,k_a)|\le3N^{.97}\) for any a, at cost bounded by a constant depending on p times the corresponding mass in (B1). Also discard lists having two endpoints **from different edges**, or any endpoint and zero, within \(3N^{.97}\). Each endpoint is marginally uniform, independently across edges, so this costs \(O_p(N^{.97}/m)=o(1)\). Each retained edge of lag \(|\ell|\le J\) is one fixed-size window, with diagonal integral
\[
              \int e(n\cdot(z-F^\ell z))\,dz .
\]
Its average over n equals \(1-\kappa_\ell\). Every longer retained edge gives two separated windows; each is a single nonconstant physical Fourier character on the diagonal, with zero integral. Replacing this zero product by \(1-\kappa_\ell\) costs uniformly \(o(1)\) by mixing. All other separations exceed \(2N^{.97}\) for large N. Thus for a complete sum, after averaging harmonics and edges and letting J tend to infinity, the conditional answer is \(I_D(1-\omega)^p+o(1)\) by independence. For distinct primitive orbits it is \(o(1)\). Removing the p cutoff gives \(e^{-td\omega}\) by the Poisson generating function.

If \(d\to\infty\) with \(m\eta(B)\to\infty\), apply (A1) and its restrictions. Moreover \(d\omega\ge c\,d(1-\nu(0))\ge c(m-1)\eta(B)\) by the positive lower bound of \(\kappa_\ell\) off zero and the trace estimate in A §6. This proves the first formula of (B2) on every subsequence, since a further subsequence has d bounded or tending to infinity.

Finally the small-t part through \(t_0=A\log^2N/N\) is \(2L_0/m^2+o(1)\) uniformly by A §5. Between \(t_0\) and any fixed small positive threshold a the integrand before the factor \(2t\) is \(O(1)\) by (A1); the omitted part of the predicted diagonal is also \(O(a^2)\) after integration. Use the fixed-strength result on \([a,1]\), then let a decrease to zero. For the restricted integral the primitive corrections below \(t_0\) cost \(O((N+m)t_0^2)=o(1)\) by A §6. Above \(t_0\), imprimitive slices are bounded and all but at most one rotation contribute \(O(m e^{-cmt})\) by (A9), so the same integration applies.

## 3. Coincident-root verification for separated probes

For the phase-free positive squared measure, I (1) as cited in R gives the normalized periodic area-Gibbs law up to a uniform \(o(1)\) error and total mass \(1+o(1)\). Use one centered interval of radius \(C\log N\) per window in the mixing Markov coding of this law. Hyperbolic coding shrinks the diameter exponentially in the radius; the inverse conjugacy is Hölder. Thus every fixed probe and also the moving mark on Z's polynomial frequency window oscillate by \(o(1)\) there, choosing C sufficiently large and using the unit Fourier norm. The fixed number of intervals have gaps \(\gg N^{.97}\). The cyclic Gibbs comparison gives the product of the stationary cylinder probabilities with relative \(o(1)\) error. Indeed the transfer operator for each specified word has norm at most a constant times its stationary probability by bounded distortion and positive terminal masses; replace each intervening gap by its rank-one limit with exponentially small residual, sealing one unused gap with the periodic endpoint comparison as in the one-word argument of L §5 (**raw_leclerc_pressure_prefix**), now at the area potential. The geometric coding boundary has exponentially small total mass. Sum over the words and use the same oscillation bound on the stationary side. This proves the area product uniformly on the stated marked windows, as used above.
