# Gaussian transition of the unmatched fraction at the information radius

12 December 2026. **BGS-TRACE-620.** Absolute periodic-root law only. This concerns the fraction of dates left unmatched, not the spectral law and not the probability of a completely exact covering at the smaller exponent \(1/d_+\). It gives a different regime from the \(C/\sqrt N\) power-law deficit: here the radius is smaller by a power at the literal coupling, although the exponent difference is tiny.

## 1. Statement

Use the physical half-potential notation of global assignment I, IV and the pressure-deficit proof (PD):
\[
 p(t)=P_F(-t\phi),\quad P=p(1/2),\quad \chi=-p'(1/2),
 \quad D=1+2P/\chi,\quad V=p''(1/2),\qquad
 \sigma^2=\frac{2P^2 V}{D\chi^3}.
\]
The independently checked pressure disk gives \(0<V,\ 1<D<2\), hence \(\sigma>0\). Let \(x,y\) be independent rooted samples under the original \(w\), \(m\asymp N\) and fixed \(\tau=10^{-80}\). Let \(U_\delta(x;y)\) be the number of source dates with no target date within \(\delta\), and \(J_\delta\) the deficit of an optimal partial one-to-one matching (no chronology imposed). If \(c\in\mathbb R\) is fixed and
\[
 \delta_m=m^{-1/D}\exp(c\sqrt{\log m}+o(\sqrt{\log m})),
\]
then, with \(\Phi\) the standard normal cdf,
\[
 \frac{U_{\delta_m}(x;y)}m,\qquad
 \frac{U_{\delta_m}(y;x)}m,\qquad
 \frac{J_{\delta_m}}m
 \ \longrightarrow\ \Phi(-Dc/\sigma)
 \quad\text{in probability}.
 \tag{1}
\]
For every fixed tolerance the probability of an error larger than that tolerance is \(O(e^{-c' m/\log m})\), eventually (the onset and \(c'\) depend on the tolerance). In particular at the radius \(m^{-1/D}\) times any fixed positive constant **exactly one half in the limit** lack a target, and one half can be matched injectively. The quantitative ambiguity of full coverage at the bottleneck radius is not involved. The conclusion persists after restriction to distinct primitive orbits. By monotonicity at ratios \(\log(\delta_m m^{1/D})/\sqrt{\log m}\to+\infty\) the fractions vanish; at ratios tending to \(-\infty\) they tend to 1. Those are fraction conclusions, not a rate for a sublinear deficit.

## 2. Distribution of the stopped mass

Take the balanced stopping partition of PD §4 with \(R=\log(C/\delta_m)\), \(C\) a sufficiently large fixed constant. Write \(A(z)\) for the label containing a symbolic sample \(z\), with past and future lengths \(n_-(z),n_+(z)\), and let \(p_A=\nu_{1/2}[A]\) be its **stationary** probability. The labels partition the two-sided code and use at most \(C_0\log m\) letters in either direction. The projected diameter of each atom is at most \(\delta_m\). From bounded overshoots and Gibbs comparison,
\[
 S_{n_\pm}^\pm\phi=R+O(1),\qquad
 \log p_{A(z)}=-R-P(n_-+n_+)+O(1)
 \tag{2}
\]
uniformly. For a point \(u\) projected from \(A\) and any fixed \(C_1>0\) one also has
\[
 \mu_{1/2}(B(u,C_1\delta_m))\le C' p_A .
 \tag{3}
\]
Indeed the two stopping sums in (2) put each length within \(O(1)\) of the actual first time to reach \(\log(1/\delta_m)\), by \(\inf\phi>0\). Now use the fixed-tolerance first-exit inclusion and the upper Gibbs tube estimate of IV (25), or the direct calculation in EI §1. Formula (3) does not assume other labels adjacent to \(A\) have exactly identical probability.

Work for the moment in the stationary symbolic process. For \(n=\lfloor R/\chi\rfloor\), both \(S_n^\pm\phi-n\chi\) are \(O_{\Pr}(\sqrt n)\), and the sum of those two random variables divided by \(\sqrt{2n}\) converges to the centered Gaussian of variance \(V\). In fact their sum is one centered Birkhoff sum of length \(2n\) starting at \(-n\). This avoids any assumption that the past and future variables are independent. For a direct justification of the CLT use the same normalized mixing Ruelle gap as in I §4 and the complex neighborhood of the half potential. Replace \(\phi\) by its one-sided Hölder representative up to a bounded coboundary. The analytic weighted transfer \(\mathcal L(e^{iu\phi}\,\cdot)\) has, for small \(u\), the continued simple eigenvalue \(\exp(p(1/2-iu)-P)\), its rank-one projection continuous at zero, and exponentially decaying remainder uniformly in \(u\) by the isolated spectral gap. Integrating its \(k\)-th iterate on 1 against the invariant marginal, and taking \(u=v/\sqrt k\), the centered characteristic function tends to \(\exp(-Vv^2/2)\) by Taylor expansion of the pressure. The coboundary changes the normalized sum by \(O(k^{-1/2})\).

By the first part of (2) and the uniform positive lower bound of \(\phi\), \(n_\pm-n=O_{\Pr}(\sqrt n)\). For every fixed \(A_0<\infty\), on all lengths \(|j-n|\le A_0\sqrt n\) one has
\[
 \max_j\left|S_j^\pm\phi-S_n^\pm\phi-(j-n)\chi\right|
                     =o_{\Pr}(\sqrt n).
\]
For a fixed tolerance \(\epsilon\sqrt n\), lengths \(|j-n|\) below a sufficiently small fixed multiple of \(\sqrt n\) are harmless by boundedness of \(\phi\). On the remaining lengths use the exponential deviation estimate of I §4, with fixed relative tolerance at least \(\epsilon/A_0\) and stationarity, then sum over \(O(\sqrt n)\) intervals. Sending \(A_0\) large proves
\[
 n_\pm=\frac R\chi-\frac{S_n^\pm\phi-n\chi}{\chi}
                      +o_{\Pr}(\sqrt n).
\]
Together with (2) this gives
\[
 \frac{\log(m p_{A(z)})}{\sqrt{\log m}}
  =\frac{\log m-DR}{\sqrt{\log m}}
    +\frac P\chi\frac{S_n^+\phi+S_n^-\phi-2n\chi}{\sqrt{\log m}}
    +o_{\Pr}(1)
 \ \Longrightarrow\ \mathcal N(Dc,\sigma^2)
 \tag{4}
\]
under \(\nu_{1/2}\). The pressure variance in (4) is at the **half** tilt, not at area tilt 1. The first term tends to \(Dc\), and \(2n/\log m\to2/(D\chi)\).

## 3. Sparse labels lack a target, dense labels match injectively

Write \(L=\log m\), \(a_m=L^{1/4}\). Call a label low if \(mp_A\le e^{-a_m}\) and high if \(mp_A\ge e^{a_m}\). All remaining labels are intermediate. By (4), low mass tends to \(\Phi(-Dc/\sigma)\), high mass to \(1-\Phi(-Dc/\sigma)\), and intermediate mass tends to zero, since there is no atom at zero in the limiting law. The empirical low and high masses on either orbit differ from those stationary masses by \(o_{\Pr}(1)\) by I (7) for the respective padded label events.

Here and below discard boundary roots at exponentially small cost. **Condition on the target first.** For each of its \(m\) dates \(y_j\), take all low labels whose projections meet the closed radius-\(\delta_m\) ball about \(y_j\). If the family is nonempty, choose \(u\) in the projection of one such atom \(A\) within that ball. All projections of labels in the family lie in \(B(u,3\delta_m)\) by the diameter bound. By (3) the total stationary mass of this family is \(\le C p_A\le C e^{-a_m}/m\). Thus the union of the \(m\) families has mass \(\le Ce^{-a_m}\), uniformly in the target. For the independent source this is a single deterministic union of padded labels, and **every** low date touched by the target is counted by it, with multiplicity of visits allowed. No bound on multiplicities in a cell is needed. By concentration, only \(o_{\Pr}(m)\) low dates are touched, proving the lower limit in (1). Interchange roles for the other orientation.

Conversely, for each high label pair as many identical occurrences on the two lists as possible, in arbitrary order. Their projections agree within \(\delta_m\). Since \(\#\{A\ {\rm high}\}\le m e^{-a_m}\), all high-label counts divided by \(m\) on each list have aggregate \(\ell^1\) difference from the stationary high probabilities tending to zero, by the class argument below. The matched fraction is therefore at least \(1-\Phi(-Dc/\sigma)-o_{\Pr}(1)\), proving the upper for the injective deficit. Since it always dominates both unsupported counts, this proves (1).

## 4. Quantitative concentration

Let \(a>0\) be any deterministic threshold replacing \(a_m\), and \(\epsilon>0\) a tolerance. For one union of padded labels partition the \(m\) dates into two half-period intervals and each half by residue classes with integer step \(\lceil C_1\log m\rceil\) large enough for the cyclic observation lemma I §4. There are \(O(L)\) classes, **each** with \(k\asymp m/L\) dates. A deviation of the total by \(>\epsilon m\) forces a class deviation by \(>\epsilon k\). Relative product domination and independent Hoeffding within this class give a bound \(C L\exp(-c\epsilon^2 m/L)+Ce^{-c'm}\). The same holds conditioning on any independent target and using the target-dependent family above. To bound the aggregate high-label discrepancy take all subsets of high labels: a discrepancy \(>2\epsilon m\) forces a subset with deviation \(>\epsilon m\) by choosing the larger sign part. There are at most \(\exp((\log 2)m e^{-a})\) subsets. The rare boundary event need be paid only once.

Consequently, writing \(p_{\rm low},p_{\rm high}\) for the corresponding stationary total probabilities, except with probability
\[
 C L \exp\big((\log 2)m e^{-a}-c\epsilon^2 m/L\big)+Ce^{-c'm},
\]
both unsupported fractions and the injective deficit fraction lie in
\[
 [\,p_{\rm low}-C e^{-a}-2\epsilon,\quad 1-p_{\rm high}+4\epsilon\,].
\]
Indeed the lower side loses only the error in low mass and in the touched low event, and the upper side loses at most the summed high histogram errors. In particular with \(a=L^{1/4}\) and fixed \(\epsilon>0\) the stated tail in §1 follows. The argument also permits variable tolerances whenever the displayed probability tends to zero.

This critical-radius comparison is not an ensemble average of Floquet phases. It supplies neither an unsigned nor a signed spectral correlation law.
