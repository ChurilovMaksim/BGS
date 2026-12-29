# Uniform coherent hyperbolic dispersion, all-center quantum spectral uncertainty, and full one-sided microscopic incidence deletion

Use the literal zero-character $U_N=e^{iN10^{-80}A_N}M_N$ at every odd $N$, with the actual ordinary signed Weyl convention. Let $G_z$, $z\in X_N=(N^{-1}\mathbb Z/\mathbb Z)^2$, be the actual normalized periodized isotropic Gaussian packets of TRACE2218. There exist system-only $a,c,C>0$ such that, for every deterministic forward word $Y_m$ of $m$ actual dates with arbitrary individually prescribed Weyl translations before, between or after dates,
$$ \boxed{\quad \sup_{x,y\in X_N}|\langle G_y,Y_mG_x\rangle|
                  \le C e^{-cm},\qquad 1\le m\le a\log N.\quad}       \tag{1}$$
In particular there is **no** exceptional packet center, even one following a fixed or drifting periodic orbit. The marks are not random. We use exactly the native ordinary-Egorov convention and uniform expanding cone of TRACE2218, not a propagation ansatz that a nonlinear map preserves Gaussian shape.

For a fixed deterministic period $Q=Y_p$ repeated identically with $p=o(\log N)$ put $L=\lfloor a\log N/p\rfloor$. For its actual spectral projection $\Pi_I(Q)$ in any turn-circle arc $I$, endpoint atoms allowed, one has
$$ \boxed{\quad\sup_{z\in X_N}\langle G_z,\Pi_I(Q)G_z\rangle
                      \le C(|I|+L^{-1}).\quad}                         \tag{2}$$
For the literal unmarked $Q=U_N$ take $p=1$. If $E_N\subset X_N$ is arbitrary, $|E_N|\le B_N N$, and $\mathcal A_N(1_{E_N})=N^{-1}\sum_{z\in E_N}|G_z\rangle\langle G_z|$, then
$$ \boxed{\quad \|\Pi_I(Q)\mathcal A_N(1_{E_N})\Pi_I(Q)\|_{op}
 \le\operatorname{Tr}(\Pi_I(Q)\mathcal A_N(1_{E_N})\Pi_I(Q))
 \le C B_N(|I|+L^{-1}).\quad}                                      \tag{3}$$
The entire actual spectral packet subspace, including arbitrary superpositions and degeneracies, satisfies this bound, simultaneously with arbitrary detector masks (fractional positive masks with sum $\le B_N N$ are also permitted). For $Q=U_N$, arbitrary moving balls of radius $R_N/\sqrt N$ have $B_N=O(R_N^2)$ for $R_N\ge1$; they have vanishing Husimi mass on the entire shrinking spectral window whenever $R_N^2(|I_N|+1/\log N)\to0$. This strengthens the prior TRACE1388 fixed-periodic-point Planck core exclusion to all moving centers, every shrinking window, and a quantitative growing-radius allowance. There is no bound claimed for operators with mixed inverse/forward words outside the positive-cone dynamics.

For the actual spectral pair and factorial common-origin tests, these estimates strengthen the preceding *Deterministic all-order deletion of sparse physical Husimi incidence from the actual microscopic spectrum* (source SHA dcad2f1dd1379ed4e3b05c1adfb555e2d74ad0b782034a42ecf97581bbd34d2d). Retain exactly that paper's notation $h_{\boldsymbol j},c_{\boldsymbol j},B_{i,N}$, and its actual eigenbasis/coherent product tags. If **one** incidence budget $B_{i,N}\le B_N$ holds, irrespective of all other incidences, then for every fixed $k\ge2$,
$$ \boxed{\quad \sum_{\boldsymbol j\text{ distinct}}c_{\boldsymbol j} h_{\boldsymbol j}
                 \le C_{b,k} B_N/(\log N)^{k-1}.\quad}                 \tag{4}$$
The same bound for the full positive tuple sum holds. Consequently the entire physical graph tube where every other coordinate is within radius $R_N/\sqrt N$ of an arbitrary function of the distinguished one can now be deleted at **every fixed order** when $R_N=o(\sqrt{\log N})$, with no injectivity, continuity, Lipschitz or inverse hypotheses. Functions and masks may be adversarially chosen from the complete actual spectrum and eigenbasis but are common to the tuple sum. The exact canonical pair bound $O(B_N/\log N)$ with absolute values before summation is retained. The earlier finite non-Gaussian tight-frame countermodel for the all-incidence versus one-incidence distinction assumed only packet-*averaged* Fourier control and has bad packet centers; it does not meet (1) or (2) and is not contradicted by this uniform native improvement.

## 1. Uniform ordinary Weyl estimates at moving Planck cutoffs

Use established native sources: TRACE1388 `native_all_energy_critical_angular_husimi_blowup_spectral_arc_escape.md` SHA 46eede0ece1c13b51de1414313e4c16f3edcdb23a5eb3fed5b389db2f16b4b37, §§2–3 (fixed-clock scaled-symbol and torus Gaussian estimates); and TRACE2218 `native_deterministic_forward_word_weyl_delocalization_and_period_register.md` SHA 6eadee879a6d8694e857eea1db533ce7abba89076bed6e5730225c1f2dd83a88, §§1–3 (exact Gaussian/Weyl action, native ordinary-Egorov derivation, true forward derivative cone, arbitrary marks). The argument below proves uniform time growth for the scaled symbols rather than assuming a logarithmic-time bound from a fixed-symbol Egorov constant. TRACE2232's physical position/momentum kernel is a different endpoint estimate.

For a smooth symbol $b$ write $M_s(b)=\sum_{\ell\in\mathbb Z^2}(1+|\ell|)^s|\widehat b(\ell)|$. Fix a real smooth cutoff $0\le\chi\le1$ on $\mathbb R^2$, one on radius one and zero outside radius two. Let $a_{y,r}$ be the periodic localized function $\chi((z-y)/r)$, using the lifted ball, for $0<r<1/10$. The same notation can denote its square. Let $g$ be the true classical map of a word of at most $m$ actual dates including prescribed translations, or such a word with a fixed partial kick flow appended on either relevant end for Duhamel. All these maps preserve area. The fixed smooth Hamiltonian and metaplectic maps have uniform derivative bounds for the one-date family; translations have identity derivative. The chain rule gives fixed-order derivative bounds $C_j e^{C_jm}$ for the lifted $g$ (use induction on the derivative order, or the usual fixed-order Faà di Bruno norm bound). Hence $\partial^\alpha(a_{y,r}\circ g)$ is bounded by $C_\alpha e^{C_\alpha m}r^{-|\alpha|}$ and supported in a set of **area** $O(r^2)$, because the exact pullback is area-preserving. Integrating by parts, using the $L^1$ derivative norms, yields for every fixed $K$,
$$ |\widehat{a_{y,r}\circ g}(\ell)|\le C_K e^{C_Km}r^2(1+r|\ell|)^{-K}. $$
Splitting at $|\ell|=r^{-1}$ and summing lattice shells of dimension two, with $K>s+2$, proves
$$ M_s(a_{y,r}\circ g)\le C_s e^{C_s m}r^{-s}.                       \tag{5}$$
The constants are independent of centers, translations, radii, and the calendar. It is the preserved area factor $r^2$ in the $L^1$ calculation, not a crude $C^K$-to-Wiener estimate on the whole torus, that gives the correct Planck-scale power. Both periodic seams and fragmented pullback supports are handled by integration on the torus, with no bound on their number of fragments needed.

The elementary first Weyl product estimate, summed absolutely in ordinary integer labels, is $\|\operatorname{Op}_N(b)\operatorname{Op}_N(d)-\operatorname{Op}_N(bd)\|\le C N^{-1}M_1(b)M_1(d)$. With $C_{y,r}=\operatorname{Op}_N(a_{y,r})=C_{y,r}^*$ this gives
$$ \|C_{y,r}^2-\operatorname{Op}_N(a_{y,r}^2)\|\le C N^{-1}r^{-2}.       \tag{6}$$
For Egorov the exact cubic sine remainder of the ordinary Weyl commutator with the actual fixed generator gives a one-Hamiltonian-flow Duhamel error bounded by $C N^{-2}$ times $M_3$ of the symbols pulled back at the corresponding partial flows (the generator's $M_3$ is system-only). This is the TRACE1388 §2 estimate, proved via the elementary Weyl sine and unitary Duhamel, not an inverse symbol calculus. The bare matrix and finite Weyl translations implement their actual affine classical actions exactly. Successively conjugate through the word, telescoping unitary errors and applying (5) to every complete/partial pullback. Absorb the $m$ factor into an exponential constant to get the uniform scaled estimate
$$ \|Y_m^*\operatorname{Op}_N(a_{y,r}^2)Y_m
          -\operatorname{Op}_N(a_{y,r}^2\circ g)\|
                       \le C N^{-2}e^{Cm} r^{-3}.                    \tag{7}$$
All integer Weyl labels here are used **before** finite matrix aliasing: product and sine formulas involve their ordinary labels with the known native phase, followed by their exact finite Weyl operators of norm one. The absolutely summable remainder bounds are unchanged when labels alias. In particular (5)–(7) neither truncate high Fourier coefficients before propagation nor regard raw modular midpoint as the ordinary classical symbol.

## 2. Uniform Gaussian testing of these pulled-back symbols

For completeness extend the Gaussian formula of TRACE1388 to a larger set of unaliased labels; this step avoids assuming a low-label approximation outside its range. In one compatible ordinary convention the normalized packet at zero is
$$ G_0(j)=c_N\sum_{\ell\in\mathbb Z} e^{-\pi(j+\ell N)^2/N},\qquad
 [W_N(k)u](j)=e^{\pi i k_1 k_2/N}e^{2\pi i k_2j/N}u(j+k_1), $$
with $j$ taken modulo $N$. The possible fixed axis reflection or exchange only relabels centers. Multiply the two periodized Gaussians and lift the first summation to $j\in\mathbb Z$; write their displacement as $d_\ell=k_1+\ell N$. Completing the square gives an outside factor $e^{-\pi d_\ell^2/(2N)}$ and the inner sum of a shifted Gaussian with phase $e^{2\pi i k_2(j+d_\ell/2)/N}$, up to a unit phase $e^{-\pi i k_2\ell}$. Poisson summation in $j$ gives, up to unit phases for each deck term, the magnitudes
$$ c_N^2\sqrt{N/2}\exp\!\left[-\frac{\pi}{2N}
       \{(k_1+\ell N)^2+(k_2-rN)^2\}\right],
                              \qquad \ell,r\in\mathbb Z. $$
The $(\ell,r)=(0,0)$ term has phase one by ordinary midpoint cancellation. At $k=0$ normalization implies $c_N^2\sqrt{N/2}=1+O(e^{-cN})$. If $\max(|k_1|,|k_2|)\le N/4$, every other term has a displacement of modulus at least $3N/4$ in at least one coordinate and their sum is $O(e^{-cN})$, uniformly. Exact Weyl translation to $x$ supplies the phase $e^{2\pi i k\cdot x}$. Consequently
$$ \langle G_x,W_N(k)G_x\rangle
 =e^{2\pi i k\cdot x}e^{-\pi|k|^2/(2N)}+O(e^{-cN})
                     \qquad (|k|_\infty\le N/4).                    \tag{8}$$
Outside that range use the unit-norm bound, without any assertion about the aliased Gaussian profile. Let $\gamma(u)=2e^{-2\pi|u|^2}$ be the probability Gaussian on $\mathbb R^2$ with Fourier transform $e^{-\pi|k|^2/2}$. Fourier expansion of any smooth periodic symbol $b$ and use of (8) on the low box gives, for fixed $s>0$,
$$ \left|\langle G_x,\operatorname{Op}_N(b)G_x\rangle
          -\int_{\mathbb R^2} b(x+u/\sqrt N)\gamma(u)\,du\right|
               \le C e^{-cN}M_0(b)+C_s N^{-s}M_s(b).                 \tag{9}$$
Indeed on the omitted labels both the Weyl expectation and the Gaussian expectation of each character have modulus at most one, and their coefficient sum is bounded by $C_sN^{-s}M_s(b)$. In particular use (5) for $b=a_{y,r}^2\circ g$ to control (9) by $C e^{-cN}e^{Cm}+C_sN^{-s} e^{C_sm}r^{-s}$. This bound is uniform for all moving centers and all the scaled pullbacks in (7).

## 3. Actual uniform short-logarithmic hyperbolic overlap

In the fixed adapted eigenframe of the bare native hyperbolic matrix, every true positive marked date has the strict expanding cone of TRACE2218 §3, with longitudinal expansion at least 5 (the literal tiny fixed Hamiltonian kick lies well inside its verified $1/10$ derivative margin). Hence for every word as in (1), $\|Dg(x)\|_{op}\ge c_0 5^m$ in fixed ordinary Euclidean coordinates, uniformly in $x$ and all marks. This follows by applying the product derivative to a centered expanding-cone unit vector and comparing the fixed frame norms; no bounded-time Gaussian approximation is being assumed.

Put
$$ R=5^{m/3},\qquad r=R/\sqrt N . $$
Choose the system-only $a>0$ sufficiently small that for $1\le m\le a\log N$ all exponential constants in (5)–(9) at the finitely used orders and the $C^2$ word derivative bound satisfy the following inequalities for large $N$: $r<1/10$, $C e^{Cm}R/\sqrt N<1/8$, $C e^{Cm}R^2/\sqrt N\le R$, and the errors $N^{-1/2} e^{Cm}R^{-3}$ and $N^{-s/2}e^{C_s m}R^{-s}$ (take fixed $s=4$) are $O(R^{-2})$. This is possible since $R=e^{(\log5)m/3}$ and each constant is fixed independently of $N,m$. For the few bounded dimensions enlarge $C$ or restrict the asymptotic statements to large $N$.

By selfadjointness of the output-centered cutoff and Cauchy,
$$ |\langle G_y,Y_mG_x\rangle|\le\|(I-C_{y,r})G_y\|+\|C_{y,r}Y_mG_x\|. $$
By (6) and (9) with $g=\mathrm{id}$, the squared first norm is bounded by the Gaussian expectation of $(1-a_{y,r})^2$ plus $O(R^{-2})$. (Use the constant, $a_{y,r}$, and $a_{y,r}^2$ separately for this identity.) Its Gaussian expectation is at most the tail $\int_{|u|>R}\gamma(u)du\le C e^{-cR^2}$, because the cutoff is one in the radius-$r$ lifted ball. It follows that $\|(I-C_{y,r})G_y\|\le C/R$.

For the second squared norm, (6), (7) and (9) give the bound
$$ \|C_{y,r}Y_mG_x\|^2
 \le \int a_{y,r}^2(g(x+u/\sqrt N))\gamma(u)du+O(R^{-2}).             \tag{10}$$
Restrict first to $|u|\le R$, discarding a Gaussian tail. Use a lift of the actual smooth torus word near $x$ to $\mathbb R^2$. Its $C^2$ derivative bound is $Ce^{Cm}$, including all translations. The variation of its center over this ball is $\le Ce^{Cm}R/\sqrt N<1/8$. Thus only a bounded number of target deck centers $y+n$, $n\in\mathbb Z^2$, can give nonzero cutoff contributions (in fact at most one once the radius margin is strict). Each such lifted target condition implies
$$ |Dg(x)u-v_n|\le 3R,\qquad v_n=\sqrt N(y+n-g(x)), $$
because the actual scaled Taylor remainder has norm at most $Ce^{Cm}R^2/\sqrt N\le R$. Now project onto a maximally expanding left singular unit vector of $Dg(x)$. On the right singular direction this restricts the Gaussian $u$ to a one-dimensional interval of length $\le6R/(c_0 5^m)$, with arbitrary center $v_n$ projection. Every one-dimensional marginal of the ordinary isotropic Gaussian has bounded density independent of the direction. Each target deck consequently costs at most $CR5^{-m}$. Including the tails we obtain
$$ \int a_{y,r}^2(g(x+u/\sqrt N))\gamma(u)du
 \le CR5^{-m}+C e^{-cR^2}\le C R^{-2}, $$
since $R^3=5^m$. No stationarity, recurrence assumption, independence of centers, or equality of endpoint frames is used. Equation (10) shows $\|C_{y,r}Y_mG_x\|\le C/R$, and the preceding first norm bound proves (1), with $c=(\log5)/3$ after adjusting system constants. This proof uses finite Weyl symbol evolution only at controlled scales and a reference Gaussian expectation, not unproved propagation of a nonlinear Gaussian state through logarithmically many dates.

## 4. All-center spectral and marked consequences

For fixed $Q=Y_p$ repeated literally, $Q^h$ is a forward word of length $ph$ and satisfies (1). For the actual positive scalar spectral measure $\sigma_z^Q$ of any packet, $\widehat\sigma_z^Q(h)=\langle G_z,Q^hG_z\rangle$ up to sign. Thus at $L=\lfloor a\log N/p\rfloor$,
$$ \sum_{1\le h<L}|\widehat\sigma_z^Q(h)|\le \sum_{h\ge1}C e^{-cph}\le C', $$
**uniformly in every packet center**. Its mean-one positive Fejér convolution of order $L$ is therefore bounded above everywhere by $1+2C'$. The Fejér kernel is at least $cL$ on the centered radius-$1/(2L)$ arc, so every arc of length $1/L$ has mass at most $C/L$, including endpoints. An arbitrary arc is covered by at most $C(1+L|I|)$ such arcs; this proves (2). The bound remains meaningful if $p$ grows with $N$ but $p=o(\log N)$; no additional period averaging is used. For (3), a positive compressed effect's operator norm is at most its trace, and the exact tight frame expression for the trace is $N^{-1}\sum_{z\in E_N}\sigma_z^Q(I)$. This proves the claimed all-center, all-vector spectral uncertainty and its fractional-mask version.

Now set $Q=U_N$, $p=1$. In the preceding graph-excision notation $M_z=\sup_{|I|\le1/N}\sigma_z(I)$, equation (2) gives $M_z\le C/\log N$ for **every** $z$. The exact positive product-factorial kernel is $T(z_1,\ldots,z_k)=N^{-1}\int_0^N\prod_i B_{z_i}(y)dy$ as in that proof, where $B_z(y)=\sum_j p_j(z)P_{b,N}(Nt_j-y)$; it satisfies $\int B_z=\|b\|_1$ and $\sup B_z\le C_b M_z$ by periodized Schwartz shell summation. Hence at every center tuple,
$$ T(z_1,\ldots,z_k)\le \frac{C_{b,k}}{N(\log N)^{k-1}}. $$
Expansion of the exact product-Husimi mark and positivity bound the full spectral tuple sum by $N^{-k}\sum_{\boldsymbol z}D_N(\boldsymbol z)T(\boldsymbol z)$. One incidence budget implies $\sum_{\boldsymbol z}D_N\le N^2 B_NN^{k-1}=B_NN^{k+1}$. Substitution proves (4), with no exceptional center coordinates and no further incidence assumptions. The Planck tube row bound and canonical sampled coefficient second-difference bound are exactly those of the preceding full proof. The distinct-period alias estimate for fixed Schwartz profiles is still arbitrarily fast. All of these statements concern spectral product eigenstates of the actual unmodified $U_N$, rather than coherent returns of single long powers or a comparison Haar ensemble.

**Boundary of the result.** Uniform coherent overlap on *short logarithmic* positive histories is distinct from the TRACE2218 uniform Weyl trace readout and TRACE2232 transverse polarization kernel bounds, and from long-time operator/coherent joining and FUP results with imposed apertures. It gives individual packet spectral uncertainty and full geometric one-sided signed excision at the microscopic eigenangle scale. The full unmarked mask still has incidence budget $N^{k-1}$, so this does not evaluate the actual pinned canonical plateau $8/3$, the signed complement $-4/3$, or Sine-two. No extrapolation of (1) to the Heisenberg clock is made.
