# Actual two-port ANOVA: vanishing signed transmission correction and simultaneous diagonal-resolvent covariance

**Native scope.** Along all odd dimensions for the literal fixed-coupling, zero-boundary physical map, we isolate and eliminate two entire coherent corrections in the second factorial support moment of the genuine positive determinant-ratio ANOVA. The diagonal positive support product is **not** evaluated, and its upper bound below still contains the actual wide-radius pair Poisson moment. No microscopic Sine₂, marked Ward, actual scalar positive-ratio upper, or canonical pair limit is claimed.

Use the same actual generator eigenbasis, $U=U_N$, and fixed $0<a<b<\infty$, $r=e^{-a/N}$, $t=e^{-b/N}$, $h=1-t^2$ as the audited positive Poisson phase ANOVA. Let $z$ have normalized circle Haar measure and independent auxiliary phases $w_i\sim\nu_t$. Set $W=\operatorname{diag}(w_i)$, and
\[
 F_z(w)=\det(rI-zWU)/\det(I-rzWU),\qquad
 I_{2,N}=\sum_B |B|(|B|-1)h_B.
\]
Here $h_B$ are the genuine nonnegative orthogonal support probabilities of the prior ANOVA, not a phase-averaged replacement of the physical pin. By orthogonal projections, $I_{2,N}=\sum_{i\ne j}\int\|\Delta_i\Delta_j F_z\|_2^2 dz$ (ordered pairs throughout).

**Statements.** For the pair $S=\{i,j\}$, hold all other phases fixed on the boundary. Put
\[
 M=M_S(rz)=rz\, C_S(rz),\quad
 K=(M-tI)(I-tM)^{-1},\quad
 \alpha=K_{ii},\ \beta=K_{jj},\ \delta=K_{ij}K_{ji},\quad
 d_i=1-|\alpha|^2,\ d_j=1-|\beta|^2.
\]
$C_S$ is the actual two-port first-return colligation, with the two own phases initially one. Let $G^0_S=(I-tM)^{-1}$ be the two-port compressed resolvent when both rows are reset to $t$, and $H_i^0=2\Re (G_S^0)_{ii}-1$. The genuine terminal pair interaction $J_{ij}$ is the squared mixed ANOVA norm in the two remaining phases. Then the pointwise exact identity is
\[
 J_{ij}=d_i d_j-2\Re(\alpha\beta\bar\delta)
   -\left(1+\frac{|\alpha|^2}{d_i}+\frac{|\beta|^2}{d_j}\right)|\delta|^2.       \tag{1}
\]
Both correction terms vanish after the literal total sum and integration, including the absolute sum for the nonnegative quartic correction and the **absolute sum of the signed origin integrals** for the cross term:
\[
 \sum_{i\ne j} E_{w_{\hat S}}\left|\int\Re(\alpha\beta\bar\delta)dz\right|\to0,
 \qquad
 \sum_{i\ne j}\int E_{w_{\hat S}}
  \left(1+\frac{|\alpha|^2}{d_i}+\frac{|\beta|^2}{d_j}\right)|\delta|^2 dz\to0.  \tag{2}
\]
In particular $I_{2,N}=\sum_{i\ne j}\int E_{w_{\hat S}} d_i d_j dz+o(1)$.

For the full common boundary phase sample let $G=(I-rzWU)^{-1}$ and $H_i=2\Re G_{ii}-1\ge0$, with $X_a(WU,z)=N^{-1}\sum_i H_i$. We additionally prove the weighted absolute conditional covariance estimate
\[
 h^2\sum_{i\ne j}\int E_{w_{\hat S}}
       \left|\operatorname{Cov}_{w_i,w_j}(G_{ii},\overline{G_{jj}})\right|dz\to0. \tag{3}
\]
Here covariance means the centered product of the displayed arguments, i.e. the ordinary complex sesquilinear covariance. This is not a positivity claim for each covariance. Consequently
\[
 h^2\sum_{i\ne j}\int E_{w_{\hat S}}H_i^0 H_j^0 dz
   =h^2\int E_w\left[(\sum_i H_i)^2-\sum_i H_i^2\right]dz+o(1).              \tag{4}
\]
Moreover $h^2\sum_i\int E_w H_i^2 dz\to0$. In particular the actual upper estimate is
\[
 I_{2,N}\le (hN/t^2)^2\int E_w X_a(WU,z)^2 dz+o(1)
 \le (hN/t^2)^2\left[\int X_{a+b}(U,z)^2dz+
          \frac{4(1-t^2)r^2}{N(1-r^2)^2}\right]+o(1).                     \tag{5}
\]
The second inequality uses the prior exact mean and coarse-density variance bound at these same widths. The coefficient $hN/t^2\to2b$ and the explicit noise bound tends to $2b/a^2$. No bound on the actual first term is supplied by (5); it may not be replaced by its CUE value. The small-error conclusions (2),(3),(4) do not require a priori boundedness of that moment.

## 1. Exact two-port algebra

With own phases set to one and other phases as fixed, write the one-body unitary in $S,S^c$ blocks $V$. Schur complementation gives $C_S(v)=V_{SS}+V_{S S^c}(I-vV_{S^c S^c})^{-1}v V_{S^c S}$. Then the block of $(I-vV)^{-1}$ on S is $(I-vC_S(v))^{-1}$. The usual unitary colligation norm identity, applied to any vector on S and its return through the other block, gives $\|C_S(v)\|\le1$ for $|v|<1$. Thus $\|M\|\le r$. With variable row phases in S, the denominator factor is $\det(I-W_S M)$. Put $w_k=(t+\zeta_k)/(1+t\zeta_k)$ with independent uniform $\zeta_k$, $Z=\operatorname{diag}(\zeta_i,\zeta_j)$. Then
\[
 I-W_S M=(I+tZ)^{-1}(I-ZK)(I-tM).
\]
In particular $K$ is strictly contractive (the matrix disk-automorphism identity below), and
\[
 K=(hG_S^0-I)/t,\quad
 I-K^*K=h(G_S^0)^*(I-M^*M)G_S^0.                                  \tag{6}
\]
The original $F_z$ is inner in the two variables on the distinguished boundary with other coordinates fixed. Its actual determinant self-inversion gives, up to a unit factor independent of the two variables, the reciprocal numerator of the two-port denominator; the determinant of the full unitary on the boundary contributes $w_iw_j$ times a constant. Under the variable automorphism that factor combines with the reflected denominators to give $\zeta_i\zeta_j$ (use $(t+\zeta)/(1+t\bar\zeta)=\zeta$ on the circle). Thus the transformed rational inner function is, up to a unit factor,
\[
 f(x,y)=\frac{xy-\bar\alpha y-\bar\beta x+\overline{\alpha\beta-\delta}}
              {1-\alpha x-\beta y+(\alpha\beta-\delta)xy}.
\]
This identity holds also if a coefficient vanishes, by the boundary identity and analytic continuation. The total squared norm is one. The constant squared norm is $|\alpha\beta-\delta|^2$; the one-axis squared nonconstant norms are
\[
 \frac{|\bar\beta-\alpha\overline{\alpha\beta-\delta}|^2}{1-|\alpha|^2},
 \quad
 \frac{|\bar\alpha-\beta\overline{\alpha\beta-\delta}|^2}{1-|\beta|^2}.
\]
These follow by geometric-series Parseval. Subtract all three from one, expand the squares, and obtain (1). In particular $0<d_i,d_j\le1$, and contraction gives $|K_{ji}|^2\le d_i$, $|K_{ij}|^2\le d_j$. Also $\delta(z)$ is analytic on a neighborhood of the closed origin disk, and $\delta(0)=0$ because $M(0)=0$, $K(0)=-tI$. Hence $\int\bar\delta dz=0$ for every fixed other-phase configuration.

## 2. Actual large regular set, good pair gap, and weighted bad-label estimate

For each fixed finite date list $1\le d\le D$ and each $\varepsilon>0$, choose a fixed compact regular energy slab $\mathcal K$ avoiding the finite exceptional sets of these dates, with limiting omitted fraction at most $\varepsilon$. This is allowed by the actual all-odd atomless energy Weyl law. We use the dimension-free finite-joint-fibre argument and fixed-symbol all-odd Egorov already audited in the all-odd influence extension, now for possibly distinct source and target energies. Explicitly,
\[
 \max_{i,j:E_i,E_j\in\mathcal K}|(U^d)_{ij}|\to0\quad(1\le d\le D).       \tag{7}
\]
For if not, pass to limiting source and target energies $E,E'$ in the compact good slab. Semiclassical measures of the source eigenstate and its actual evolved state exist by that extension; the source measure is atomless on the regular energy level, invariant under its generator flow. The intersection with the other pulled-back target energy level is finite by the very same joint-fibre theorem, which concerns both energies, not just equal energies. A fixed smooth cutoff separating the source level outside a neighborhood of the finite intersection from the target pulled-back level, followed by Cauchy--Schwarz and shrinking that neighborhood, shows the overlap tends to zero (equivalently apply the extension's cutoff proof to the two distinct limiting energies). All exact eigenbasis choices are included. No collective WKB compactness extension is used.

For a full independent boundary phase sample $W$, fix $\eta>0$. Let $B(W)$ be the set of labels outside $\mathcal K$, those with $|w_i-1|>\eta$, or those for which any $1\le d\le D$ has
\[
 \|[(WU)^d-U^d]e_i\|>\eta.
\]
Using $E\|W-I\|_{HS}^2=2N(1-t)=O_b(1)$ and unitary telescoping $\|(WU)^d-U^d\|_{HS}\le d\|W-I\|_{HS}$, the expected number of labels in the last two classes is $O_{b,D,\eta}(1)$. Thus $\limsup_N E|B(W)|/N\le\varepsilon$.

Call a pair and its fixed other phases good if, with its own phases set to one, all first D return blocks $P_S(V^{(S)})^d P_S$ have norm at most a specified small tolerance. For every full extension W for which neither label is in $B(W)$, resetting the two phases to one changes a single step in op norm by at most $\eta$, hence its dth power by at most $d\eta$. Its actual low return entries on S are small by (7) and the good column condition. For all sufficiently large N choose $\eta$ small in terms of D and the prescribed tolerance; the 2-by-2 block op norm is at most twice its maximal entry. Hence any bad pair (a condition depending only on the other phases) touches $B(W)$ for **every** full boundary extension W.

Fix $D$ and $0<\eta_0<1$. Take the prescribed tolerance so small that the first D scalar Schur parameters of $c(v)=\langle y,C_S(v)x\rangle$ have modulus at most $\eta_0$ for all unit x,y on good pairs. Indeed the first D Taylor coefficients of $C_S$ are continuous polynomials with zero constant terms in the first D return blocks, by $(I-vC_S(v))^{-1}=P_S(I-vV^{(S)})^{-1}P_S$ on S and formal inversion. The finite scalar Schur recursion is continuous at the all-zero coefficient vector, with denominators equal to one there; the initial scalar coefficient norms are uniformly small for all x,y. This argument avoids any unproved matrix Schur-parameter assertion. Applying the scalar recursion gap proof of the influence theorem uniformly to c and then taking the supremum over x,y gives, on the whole origin circle of every good pair,
\[
 I-M^*M\succeq \gamma I,\qquad
 \gamma=(1-r^2)L,\quad L=1+\sum_{d=1}^D q^d r^{2d},\quad
 q=(1-\eta_0)/(1+\eta_0).                                               \tag{8}
\]
On every pair without exclusion the bound holds with $L=1$.

We use the following weighted estimate throughout. At any pair reset pattern (both reset to t, or one reset to t with the other still boundary sampled), every actual Green entry is analytic in the missing phase variables on the closed polydisk; Poisson mean value and Jensen upper bound its squared magnitude by the conditional full-boundary squared entry. Thus, for example,
\[
 \sum_{i\ne j}\int E|G^0_{ij}|^2 dz\le N/(1-r^2).
\]
The exact reason is that for every full phase W the unitary resolvent satisfies
\[
 \sum_j\int |G_{ij}|^2dz=\sum_j\int |G_{ji}|^2dz=(1-r^2)^{-1}
\]
by coefficient Parseval and unitarity at every clock. With an indicator of a bad pair (measurable in the other phases), the same Jensen argument and the previous all-extension implication upper bound each such total by $2E|B(W)|/(1-r^2)$. This uses the row/column identity **after** the full random phase sample is fixed, so the exceptional label set may depend on that sample. No independence of exceptional labels and resolvents is assumed. The scaled totals $h^2\sum\int E|G_{ij}^{\rm reset}|^2$ are bounded by $h^2 N/(1-r^2)=O_{a,b}(1)$, and their bad portions have limsup $O_{a,b}(\varepsilon)$. This holds separately for each orientation of the off-diagonal entry.

## 3. Vanishing signed correction in the total terminal pair interaction

From (8),
\[
 \|K+I\|\le 2(1-t)/(1-t\|M\|)\le4(1-t)/\gamma,
 \qquad
 |K_{ji}|^2\le \frac{h}{t^2\gamma}(I-K^*K)_{ii}\le\frac{h}{t^2\gamma}d_i
\]
on good pairs, by (6) and the off-diagonal identity $K_{ji}=hG^0_{ji}/t$; analogously for the other orientation. For the signed correction, $\int\alpha\beta\bar\delta dz=\int(\alpha\beta-1)\bar\delta dz$ by the exact analytic zero mean. On a good pair $|\alpha\beta-1|\le2\|K+I\|$ (since $|\alpha|\le1$); in the bad case use 2. The pointwise bound $2|\delta|\le |K_{ij}|^2+|K_{ji}|^2$ and the weighted estimates from §2 give a summed bound $O_{a,b}(1/L+\varepsilon)$ in the limsup (at fixed D,$\eta_0$ take $L\to1+\sum_{d=1}^D q^d$).

For the nonnegative quartic term,
\[
 |\delta|^2/d_i\le[h/(t^2\gamma)]|K_{ij}|^2,
 \quad |\delta|^2/d_j\le[h/(t^2\gamma)]|K_{ji}|^2
\]
on good pairs; $|\delta|^2$ itself is dominated by either quotient since $d_i,d_j\le1$. On bad pairs the factor in these two inequalities may be replaced by one by contractivity of K. Thus the same summed bound holds. Take first N→∞, then $\varepsilon\downarrow0$, $\eta_0\downarrow0$, and $D\to\infty$. This proves (2) with the stated absolute scope. The cross term is signed **only within its origin integral**; no pointwise absolute variation deletion is asserted.

## 4. A polarized exact one-row covariance and native elimination of the two-port covariance

For functions $f,g$ both affine rational in one phase, with the same denominator $1-\mu w$, the exact polarized version of the earlier one-row variance formula is
\[
 \operatorname{Cov}_{\nu_t}(f,\bar g)
 =\frac{h f'(t)\overline{g'(t)} |1-t\mu|^2}{1-|\mu|^2}.                 \tag{9}
\]
This follows either by geometric-series Parseval after disk automorphism or by polarization of the squared norm, since the nonconstant functions share their geometric factor. The complex means are their values at t.

For the diagonal Green entries $G_{ii},G_{jj}$, hold every other phase fixed, including w_j when varying w_i. The rank-one row perturbation has this common denominator. At w_i=t, $G_{ii}=(1-t\mu_i)^{-1}$ and $\partial_{w_i}G_{ii}=\mu_i G_{ii}^2$. The full differentiable resolvent identity $w_i\partial_{w_i}G=G P_i(G-I)$ gives $\partial_{w_i}G_{jj}=G_{ji}G_{ij}/t$ for $j\ne i$. Hence (9) yields the exact equality at the one-row-reset Green entries
\[
 \operatorname{Cov}_{w_i}(G_{ii},\overline{G_{jj}})
 = \frac{h\,\mu_i (G_{ii}/\bar G_{ii})\,\overline{G_{ij}G_{ji}}}
                {t(1-|\mu_i|^2)},\qquad
 |\operatorname{Cov}_{w_i}|\le \frac{h|G_{ij}G_{ji}|}{t(1-|\mu_i|^2)}.       \tag{10}
\]
The denominator is positive and $G_{ii}$ nonzero.

The scalar return $\mu_i$ after eliminating the other port in M retains the matrix contraction gap $\gamma$ from (8), whether that other phase is boundary or t. Indeed set input $x_i=1$, $x_j=w_j y_j$, output $y=M x$, and solve for $y_j$ (uniquely as $\|M\|<1$). The effective return is $\mu_i=y_i$. Then
\[
 1-|\mu_i|^2=\|x\|^2-\|y\|^2+(1-|w_j|^2)|y_j|^2\ge\gamma.
\]
Symmetrically for the other port. By total complex covariance first in w_i, then in w_j, the pair covariance is the sum of the average of (10) and the covariance of the conditional means $G_{ii}(t,w_j),G_{jj}(t,w_j)$. Those means are exact analytic evaluations at t, so the latter covariance obeys (10) with i,j interchanged and both rows reset at the derivatives. For good pairs $h/[t(1-|\mu_i|^2)]\le h/(t\gamma)=O_{a,b}(1/L)$; for bad pairs use $L=1$. After scaling by $h^2$, apply $2|G_{ij}G_{ji}|\le |G_{ij}|^2+|G_{ji}|^2$ and the reset-weighted bounds of §2. Their good and bad limsup costs are again $O_{a,b}(1/L+\varepsilon)$. The identical ordered limits prove (3).

Under the two independent phase measures, products of two *analytic* Green entries have exact means equal to the products of their means at t. Thus the conditional covariance between $H_i=2\Re G_{ii}-1$ and $H_j$ equals twice the real part of the sesquilinear covariance in (3). Their conditional means equal $H_i^0,H_j^0$. This proves (4), with an **absolute** control of the omitted covariance terms, without a positivity assumption.

## 5. The remaining diagonal product, exact upper and disappearing self term

From (6) the diagonal deficit satisfies the exact scalar formula
\[
 d_i=\frac{h}{t^2}\left[H_i^0-h|(G_S^0)_{ii}|^2\right]\le\frac{h}{t^2}H_i^0,
 \qquad H_i^0\ge0.                                                   \tag{11}
\]
Here positivity follows from $G_S^0+(G_S^0)^*-I=(G_S^0)^*(I-t^2M^*M)G_S^0$. On a good pair (8) gives the further relative lower bound $d_i\ge (h/t^2)(1-h/(t^2\gamma))H_i^0$. The latter does not justify replacing all diagonal products by their undamped values: the bad-product sum, unlike the bad off-diagonal resolvent sum, has no known negligible bound. We use only the global upper.

The diagonal self term in (4) is nevertheless negligible. For fixed full W the scalar positive field $H_i(z)$ has origin mean one. For every label outside $B(W)$, (7) and the good column condition give small first D diagonal returns of the full WU itself; its scalar Schur first-return recursion as in §2 gives a gap $(1-r^2)L$ for its first return function including the factor rz. Thus $H_i\le4/[(1-r^2)L]$ on the whole origin circle (use the scalar formula $(1-|\mu|^2)/|1-\mu|^2$). On all labels $H_i\le(1+r)/(1-r)$. After integrating $H_i^2\le(\sup H_i)H_i$ and summing, $h^2\sum_i\int E H_i^2$ has limsup at most $O_{a,b}(1/L+\varepsilon)$. The same ordered limits give the claimed vanishing.

Finally use (1),(2),(11),(4) and drop the nonnegative self subtraction, proving the first inequality of (5). The exact mean $E_w X_a(WU,z)=X_{a+b}(U,z)$ and the previously proved universal positive coarse-density variance upper yield the second by variance decomposition. The unmarked actual pair moment at width a+b remains unresolved. In particular the Bonferroni bound $\sum_{B\ne\varnothing}h_B\ge I_N-I_{2,N}/2$ and the sharp actual $I_N\to2b$ do not evaluate the nonempty-support mass at the CUE threshold without a further diagonal-product bound. This proof isolates actual simultaneous covariance and transmission cancellations; it does not treat the terminal phase noise as an independent time-by-time phase law or claim cancellation of arbitrary coherent occupation calendars.

**Dependencies and credit.** Native fixed-date ingredients are the classical finite joint fibres of TRACE1447 and the independently audited all-odd fixed-symbol scope extension (source SHA 328c7d95280ec83df81105b43498f4428a8dbd7f62c5e1901bffb019102ab97a). Scalar Schur recursion, Poisson means and one-row variance are the preceding ANOVA theorem (abc478823db80ace28dd5fc0d2db6b5eb42b88c47d9b7fcc9c8c99d857b6c49e); coarse noise variance is its radial-mask companion (f00bb32d48e68cb74fbbd0fbb71feecb62c95f0729982e5fe0b68655d1d2c7a0). No new external dependency or priority claim for elementary two-port rational inner, resolvent, or Schur algebra. Finite tests and the bounded Lean kernels are separate from the analytic native limit.
