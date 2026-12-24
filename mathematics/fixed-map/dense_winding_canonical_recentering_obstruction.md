# Actual periodic-offset graphs: singularity and quantified obstruction to canonical recentering

**Claim:** BGS-TRACE-1143.

Literal fixed map \(F\), fixed \(\tau=10^{-80}\), structural conjugacy \(FH=HL\); \(\mu\) denotes normalized physical area, \(\nu=(H^{-1})_*\mu\). This only rules out moving norms/gauges built by smoothly or symplectically tracking the exact periodic-offset partner. It gives **no** signed dense-complement estimate, and does not rule out the analytic independent-date chord extensions, formal Fourier weights, local approximate graphs on small source sets, or a non-geometric oscillation theorem.

Native input: \(\widehat\nu(e_1),\widehat\nu(e_2)\ne0\) at the literal pin, as explicitly certified in [the actual affine-normalizer proof](physical_affine_normalizer_partner_suppression_20261202.md) §1 (both scaled moduli \(>.01\) after fixed-pin remainder \(<10^{-10}\)). The same proof, §3 stationary Gibbs exponential-moment paragraph preceding the periodic-cylinder transfer, gives the following stationary-area estimate: for any bounded Lipschitz family of real observables of bare \(y\) with fixed bounds and deviation \(\zeta>0\), there is a fixed gap \(G\) such that at \(q\) pairwise linearly \(G\)-spaced dates \(j\),
\[
 \nu\left\{y:\left|\sum_j[f_j(L^jy)-\nu(f_j)]\right|>\zeta q\right\}
 \le C_\zeta e^{-c_\zeta q}.
\]
It uses the relative Gibbs block product and Chernoff, not any physical pressure-zero phase cancellation. The stationary equilibrium for \(F\) is area in the quoted proof; its mixing also follows from the same Gibbs mixing, or the area equilibrium for a topologically mixing Anosov conjugate of the cat.

## A. Exact singularity

For every \(m\ge1\) and nonzero \(a\in G_m=\operatorname{Fix}L^m\), let \(\Phi_a=H T_a H^{-1}\), \(T_a(y)=y+a\). Then \(\Phi_a\) commutes with \(F^m\), so \((\Phi_a)_*\mu\) is ergodic for \(F^m\), as is \(\mu\). The bare images are \((T_a)_*\nu\) and \(\nu\). At least one coordinate of \(a\) is nonzero modulo one, so multiplication of the corresponding nonzero basis Fourier coefficient by \(e(-e_k\cdot a)\) makes these measures distinct. Distinct ergodic invariant measures of the same map are mutually singular (apply the pointwise ergodic theorem to a fixed continuous real test separating their means). Thus
\[
                        (\Phi_a)_*\mu\perp\mu .
\]
In particular a genuinely smooth local symplectic identification of this graph on a positive-area patch is impossible. More strongly it has no bi-Lipschitz restriction to a positive-area source subset: after deleting a null source set its image belongs to one fixed target null set, while a bi-Lipschitz inverse on the image preserves measure-zero sets. This does not refer to homoclinic shifts that are not periodic under \(L\).

## B. Tracking complexity at fixed resolution

Let \(a_j\) be the centered lift of \(L^j a\), \(r(a)=\#\{j\bmod m:a_{j+1}-La_j\ne0\}\). There are fixed physical constants \(c,C,\epsilon>0\), independent of \(m,N,a\), such that for any finite or countable family of measurable maps \(A_i\) defined on measurable patches \(D_i\), with \((A_i)_*(\mu|_{D_i})\le M_i\mu\), the union of source points that can be tracked (by at least one of these maps) satisfies
\[
 \mu\!\left(\bigcup_i
  \left\{x\in D_i: d(F^j A_i(x),F^j\Phi_a(x))\le\epsilon
                          \text{ for all }j\in\mathcal J_a\right\}\right)
   \le C e^{-cr(a)}\left(1+\sum_i M_i\right).                         \tag{T}
\]
The selected deterministic set \(\mathcal J_a\) has at least \(c\,r(a)\) dates. Global symplectic diffeomorphisms or injective local symplectic branch maps have \(M_i=1\). If the cyclic word has no blank of length \(B\log(2N)\) and \(m\asymp N\), then \(r(a)\gtrsim N/\log N\) by the longest-gap count. Hence a subexponential budget \(\sum_i M_i=\exp(o(N/\log N))\), in particular polynomially many uniformly nonsingular canonical charts, cannot track a fixed positive fraction of area at these dates. The same chosen dates are used for every proposed chart.

Proof. Since \(\|L\|_\infty=7\), a nonzero digit forces at least one endpoint centered max norm \(\ge1/8\); each endpoint is charged at most twice. Fix one coordinate \(k\) with \(|(a_j)_k|\ge1/8\) at \(\ge r(a)/4\) dates, then take a linearly \(G\)-spaced sublist \(\mathcal J_a\) of \(q\ge r(a)/(4G)\) dates by greedy placement. Put \(z=\widehat\nu(e_k)\), \(d_j=z(1-e(-e_k\cdot a_j))\), and \(\gamma=\min_{k=1,2}|\,2\widehat\nu(e_k)\sin(\pi/8)\,|^2>0\); here \(e(t)=\exp(2\pi i t)\). Then \(|d_j|\le2\) and \(\sum_j|d_j|^2\ge\gamma q\). On physical space let
\[
 Y(y)=\Re\sum_{j\in\mathcal J_a}\overline{d_j}
                    e(-e_k\cdot H^{-1}F^j y).
\]
Its means under \(\mu\) and \((\Phi_a)_*\mu\) are \(M_0\) and \(M_a=M_0-\sum_j|d_j|^2\). Indeed \(H^{-1}F^j\Phi_a x=L^j H^{-1}x+L^j a\). For either law, the summands in bare coordinates are evaluations at dates \(j\) of a uniformly bounded Lipschitz family (the second law merely changes phase by a prescribed number). Choose the separation \(G\) from the stationary estimate at threshold \(\gamma/4\). It follows that
\[
 \mu\{Y(\Phi_a x)>M_a+\gamma q/4\}\le Ce^{-cq},\qquad
 \mu\{Y(y)\le M_0-\gamma q/2\}\le Ce^{-cq}.
\]
Choose \(\epsilon\) with \(4\pi\omega_{H^{-1}}(\epsilon)\le\gamma/4\). For a tracking \(x\) not in the first exceptional set, each summand changes by at most \(\gamma/4\), so \(Y(A_i x)\le M_a+\gamma q/2\le M_0-\gamma q/2\). Thus the first bad set is shared, and the tracked good sets have masses at most \(M_i Ce^{-cq}\) by the second bad set and the given pushforward bound. Sum and use \(q\gtrsim_\tau r(a)\), giving (T).

This result is an operator-design obstruction, not an estimate of quantum amplitudes. An aperture argument tracking only a few dates, or an anisotropic norm not implementing physical canonical tracking, is outside (T).
