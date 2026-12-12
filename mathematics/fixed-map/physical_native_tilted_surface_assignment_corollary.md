# Abstract surface corollary: tilted Gibbs pairs, optimal quantum-radius deficit, and bottleneck power

12 December 2026. **BGS-TRACE-619 supplement.** **Conditional on the analytic and geometric source contract below.** This is a general classical statement about absolute-product periodic-orbit probabilities. It requires no quantization beyond the pointwise absolute-weight comparison if a quantum family is to be used. The existing physical map at tilt \(t=1/2\) is the separately verified instance, not a transfer of its signed trace law to other maps.

## 1. Source contract

Suppose \(F\) is a mixing area-preserving Anosov diffeomorphism on a compact connected smooth surface, in a fixed metric bi-Lipschitz equivalent to a smooth Riemannian metric. Use a strictly positive Hölder unstable log expansion \(\phi\) in an adapted gauge. Assume the following inputs.

* A genuine mixing finite Markov coding of arbitrarily small diameter. For \(p(r)=P_F(-r\phi)\), the Gibbs laws at the real tilts in use project to full-support equilibria \(\mu_r\), the pressure is differentiable with \(-p'(r)=\chi_r=\int\phi\,d\mu_r\), \(p(1)=0\), and \(p\) is strictly convex on \([t,1]\). Use the usual variational principle and Gibbs cylinder inequalities. If using the bottleneck proof at arbitrary real tilts, require these laws at all finite \(r\ge t\); such Gibbs states have positive entropy. A fixed sufficiently small distortion radius gives uniformly bounded oscillation of Birkhoff sums on any close segment. A finite coding bridge gives uniform segment bounds between the two extremal invariant averages times the length, up to \(O(1)\), as in global assignment IV (27).
* The actual normalized root probability at period \(m\) is pointwise uniformly comparable to \(e^{-t S_m\phi-mp(t)}\) on \({\rm Fix}F^m\), including nonprimitive roots. Off an exponentially small boundary set, the relative joint upper estimate of global assignment I §4 holds with \(\mu_t\)'s symbolic measure, for any union of atoms of \(O(m)\) word intervals separated cyclically by at least \(C\log m\). In fact a fixed constant factor, not convergence of the ratio, suffices here. Require also the periodic coarse Bowen upper bound for the \(t\)-weights as in I (4). These are the only periodic inputs. Compound statements for primitive orbits require negligible discarded probability.
* Uniform two-sided first-exit control and the projective diameter estimate: a ball of radius \(s\) about \(z\) lies in a fixed coarse tube up to the two first times \(S_n^\pm\phi(z)\ge\log(1/s)\), shortened by a uniform constant, and a tube extended by a uniform constant projects into the ball. Any two-sided common word has central diameter \(\le C\max(e^{-S_u^-\phi(z)},e^{-S_v^+\phi(z)})\) for any extension \(z\) and its backward and forward lengths \(u,v\) (allowing a bounded endpoint shift). Require the elementary local product property and uniform contraction of stable and unstable plaques for the optional leaf-relay statement below.
* For the injective upper use finitely many bi-Lipschitz square patches, disjoint up to assigned boundaries, with uniform dyadic subdivisions into four children, a cell of side \(v\) having diameter \(O(v)\) and containing a ball of radius \(cv\). The finest grid with side \(\asymp\delta\) is chosen sufficiently fine that assignments across any used neighbors are within \(\delta\). Require a deterministic placement for each \(m\) with \(\mu_t\)-measure \(\le m^{-15}\) within \(m^{-C}\) of the grid seams, for some sufficiently large fixed \(C\). On the flat torus this follows by translation averaging. More generally, if such a finite square complex is available on a smooth surface, allow its small smooth deformations: finitely many coordinate patches with smaller interiors covering the surface give smooth vector fields supported inside the patches, equal on the smaller interiors to each coordinate direction. Compose their flows at small independent uniform times. For each fixed point, the inverse image under this random diffeomorphism has uniformly bounded area density: on at least one patch the point and all intermediate images remain inside the region of exact translations, so conditioning on all but that patch's two times gives a translated rectangle of bounded density, then a diffeomorphism with uniformly bounded Jacobian ratios. Use a uniform interior buffer from a finite subcover, and choose the common time range accordingly. The deformed maps and inverses have bounded Lipschitz constants. A tubular neighborhood of width \(m^{-C}\) of the undeformed grid has area \(O(m^{-C}/\delta)\) by the bi-Lipschitz cell bounds (cover the finitely many edge curves by balls). Fubini gives the claimed placement on polynomial scales, without a regular density for \(\mu_t\) itself.

The observed empirical and moment bounds then follow exactly as in I (7) and the exact-injection note (5)–(6): sparse decimation into \(O(\log m)\) classes, the product upper bound applied to each nonnegative statistic, and inner/outer cylinders of logarithmic radius at the deterministic seams. No concentration over a randomly selected grid is used.

## 2. Optimal exponent at the quantum radius

Take \(0<t<1\), \(P=p(t)>0\), and independent roots with the preceding law. Set
\[
 \chi_c=\frac{P}{1-t},\qquad \chi_{r_*}=\chi_c,\qquad
 q=\frac{p(r_*)}{P},\qquad b=2r_*-2tq,\qquad
 d=1-r_*-(1-t)q .
\]
Strict convexity implies \(\chi_1<\chi_c<\chi_t\), \(t<r_*<1\), \(0<q<1\). Equivalently \(r_*\) minimizes \(r+(1-t)p(r)/P\) on \([t,1]\), so \(d>0\). Write
\[
 \underline\chi=\min_{\rho\ {\rm invariant}}\int\phi\,d\rho,\quad
 \overline\chi=\max_{\rho\ {\rm invariant}}\int\phi\,d\rho,\quad
 d_+=2t+2P/\underline\chi,\quad d_-=2t+2P/\overline\chi .
\]
At radius \(\delta=m^{-1/2+o(1)}\), both unsupported-date counts have logarithmic exponent \(1-d\) in probability, as in the two-sided bounds of PD. The optimal injection deficit has this same exponent provided there is a constant \(C_*>2(d_+-1)\) with
\[
 C_*(1/2-q)_+<b.
 \tag{A}
\]
It suffices to replace \(d_+\) in this condition by the weaker \(2t+2P/\inf\phi\). Under these hypotheses \(1-d>1/2\): either \(q\ge1/2\), or \(b>2(1/2-q)\) since \(d_+>2\), and \(1-d=q+b/2\). This allows the \(O(\sqrt m\,{\rm polylog}(m))\) expected discrepancy of finitely many top-level cells to be charged outright when matching separately in their interiors. Condition (A) is automatic as soon as the exponent ratios are uniformly close to their constant-potential values: \(d_+\to2\) and \(b-2(1/2-q)=2r_*-1+2(1-t)q\to1\), uniformly for \(r_*\in[t,1]\) when \(p(r)\) is uniformly close to \((1-r)H\) and \(P\) bounded below. This includes the literal map separately checked in the pressure-deficit proof.

For clarity, the changes to the earlier proofs are these:
1. At a good word of central tilt \(r>r_*\) and length \(2n\), the source hit exponent with \(n\sim(\log m)/(2\chi_r)\), before arbitrarily small losses, is
\[
  \frac{P-p(r)+(t-r)\chi_r}{\chi_r}\longrightarrow d
 \quad (r\downarrow r_*).
\]
The one-target probability exponent is \(P/\chi_r+t>1\). The same first-exit, cyclic hit and multiplicity argument as in the rare-center and stretched-tail notes applies.
2. The balanced stopped-word mass at tilt \(r\) is comparable to \(\exp(-2rR-\ell p(r))\) for \(R=\log(C/\delta)\). Raising the \(t\)-mass to power \(q\) cancels the variable length against tilt \(r_*\), giving the same-label unsupported upper \(m^q e^{bR}=m^{1-d+o(1)}\) up to logarithms. The same calculation gives \(\sum_{Q:\,\operatorname{side}v}\mu_t(Q)^q\le C v^{-b}\). No relay assumption is needed for either unsupported bound.
3. The two-sided coarse-tube and ball proof (global assignment IV §§2–3) gives
\[
 \mu_t(B(z,s))\asymp s^{2t}\exp[-P(T_+(z,s)+T_-(z,s))],\qquad
 c(s/v)^{d_+}\le\frac{\mu_t(B(z,s))}{\mu_t(B(z,v))}\le C(s/v)^{d_-}.
\]
In particular every finest descendant \(D\) of a parent \(Q\) satisfies \(\mu_t(D)\gtrsim(s/v)^{d_+}\mu_t(Q)\). In the exact-injection proof define good parents by \(m\mu_t(Q)\ge(\log m)^{16}(v/s)^{C_*}\). Per-parent load divided by descendant capacity is then \(O((\log m)^{-4}(v/s)^{d_+-1-C_*/2})\); this is summable over the \(O(\log m)\) levels. Bad-parent charges form the same level sum with power \(C_*(1/2-q)_+-b<0\), proving the upper. The partial Hall rounding is unchanged. For the finite top cells, where the parent chain stops without a common root, include their discrepancies as residual fields constant over their respective finest descendants, with \(\ell^1\) cost the sum of their absolute discrepancies; (5) of the exact-injection proof bounds this cost. The stretched-tail version follows on replacing logarithmic good-parent thresholds and errors by sufficiently small fixed powers as before.

## 3. Bottleneck power

No hypothesis (A) is needed here. Under all the above hypotheses including local product geometry, the bottleneck radius satisfies
\[
 \frac{\log\mathcal R}{\log m}\ \longrightarrow\ -1/d_+
 \quad\text{in probability}.
\]
Indeed for \(\alpha>1/d_+\), use the same finite-tilt argument as PD §6: take \(r\) large enough that \(2\alpha(P+t\chi_r)/\chi_r>1\), then work just above \(\chi_r/(2P+2t\chi_r)\) where the source exponent is still below 1 because \(h_r>0\). This shows that even one complete assignment fails with high probability. Equivalently one may use the minimizing centers and the relative power bounds as in IV.

For \(\alpha<1/d_+\) it suffices to construct an unrestricted bijection, without a bound on chronological switches. Uniform concentration at all grid scales and the capacity estimate of global assignment IV apply with \(\mu_t\); at the strict subcritical scale the minimal expected finest count is \(\gtrsim m\delta^{d_+}\), a positive power. The one-leaf saturation bound has exponent \(t+P/\underline\chi=d_+/2\): one branch is stopped at scale \(s\), the other at \(v\). Join neighboring points by the same local bracket paths and use their edge probabilities in the proportional relay argument of IV. In a finite square complex one can use as neighbors all cells whose centers are within \(C s\): sampling each short arc at intrinsic steps \(\le s\) gives such a path, with bounded vertex degree and boundedly many contributing parent patches per scale by the inscribed-ball property. Coarse connectedness is supplied by a finite chain of nearby top cells after fixed subdivision, since the surface is connected and cells have diameter \(O(v_c)\); all constants can be absorbed in choosing \(s\) sufficiently smaller than \(\delta\). This proves existence with probability tending to one. The argument is geometric and does not determine the phase, spectral contribution, or minimum switch count of the constructed bijections.

The only application asserted here is to families satisfying the stated contracts. In particular no extension of the operator quantization, exact unitarity, or pinned spectral comparison to arbitrary manifolds is claimed.
