# The common diagonal at \(N=41^{33}\): phase counting, signed Born corrections, and four cosine floors

This annex supplies the onsite estimate and the short quadratic-source comparison used in [TRACE-834](physical_native_41_n33_full_four_clock_form_factor.md). Both estimates concern the original fixed zero-character map at \(N=41^{33}\), \(\tau=10^{-80}\). In particular, the onsite traces below are reference traces, **not** traces of the full physical return. All dimensions, modes, shells, cutoffs, and normalizations are specified here. The computation consists of residue counts, directed scalar arithmetic, and analytic inequalities; it does not construct the native matrix.

## A. Statement and conventions

Take the Weyl and fixed-map conventions of [Fixed model and normalization](fixed_map_path_model.md). Put
\[
 p=41,\quad N=p^{33},\quad T=5p^{32},\quad D_0=N/T=p/5,\quad
 s=N10^{-80},\quad\kappa=s^2T,\quad
 \Gamma=2^{80},\quad H=200,\quad K_*=2^{40}.
\]
Here \(D_0\) is a scalar ratio, not the unwrapped bare energy operator \(D\). All trace and Schatten norms are normalized by \(N\). Let \(\Pi_h\) denote the bare phase-difference mode, with \(V_h=sT\Pi_h(A_N)\). The exact bare phase grid and its rank formula are in [TRACE-786](physical_native_41power_two_clock_weights.md) and [TRACE-807](physical_native_41_cayley_spectral_barriers.md): each of the 33 coordinate shells has eight cycles, and the origin is fixed.

The common Born zero coefficient, including the eventually short part, is
\[
 Q_{\rm all}= -\frac1{4\pi}\sum_{0<|h|\le\Gamma}\frac{[V_{-h},V_h]}h.       \tag{A.1}
\]
Equivalently a range with both signs included contributes \(-\sum V_h^*V_h/(2\pi h)\). For each additional width cutoff the correction for an ordered pair with output \(\nu\) changes by a multiple of \(\nu\); hence the zero output (A.1) is independent of the path through intermediate widths. The flat term \(F_0\) inherited before \(\Gamma\) is separate. This identity does not give the same off-diagonal correction at different widths.

The first assertion of this annex is
\[
 \Re\operatorname{tr}_N e^{ik(V_0+F_0+Q_{\rm all})}>
 (.4748,\ .4747,\ .4862,\ .5079)_k,\quad k=11,12,13,14.                  \tag{A.2}
\]
For the second assertion use the actual final width \(J=100\). Precisely the Caustic and quadratic-source terms specified in §G cost less than
\[
 (.008853,\ .009869,\ .010885,\ .012066)_k.                              \tag{A.3}
\]
They are a transfer from (A.2) to the regular short interpolation, not a charge for every offsite term. No physical width estimate is used in either assertion.

## B. Raw labels, stationary ports, and exact coarea mass

The full mode list can be regenerated without reading a native matrix. Let
\[
 R_0=4,\quad R_{\pm1}=2,\quad R_{\pm6}=R_{\pm8}=-1,\quad R_{\pm7}=-2
\]
and \(R_b=0\) otherwise. For \(\ell=-1,0,1\), \(-9\le b\le9\), the coefficient of the modular Weyl carrier \(T_N(\ell,b)\), times \(4000\), is
\[
 \begin{cases}
 2000\mathbf1_{|b|=7}+100R_b-400\mathbf1_{b=0}+5i(R_{b+1}-R_{b-1}),
 &\ell=0,\\
 -3R_b-4i\ell R_b,&\ell\ne0 .
 \end{cases}                                                          \tag{B.1}
\]
Drop the zero entries; there are 32. The ordinary Fourier convention has the compensating \((-1)^{\ell b}\), as in the definition of \(W_N\). In (B.1) the two dominant carriers \((0,\pm7)\) have coefficient \(.45\); the remaining absolute coefficient sum is \(<.251\). All 32 together have absolute sum \(<1.151\).

Fix the split root \(\rho=\sqrt2\equiv17\pmod{41}\), \(\lambda=3+2\rho\), \(\eta=p^{-1}\log(\lambda^5)\). For the raw carrier \((\ell,b)\), use coordinates
\[
 u=-\ell-\rho b,\qquad v=(\ell-\rho b)/(-2\rho),\qquad
 C=uv,\qquad K_a=\eta C.
\]
The 32 pairs have unit \(u,v\). Use \(A_a\) to denote their individual coefficients. The Cartan subgroup modulo \(p\) is \(\mathcal H=\{1,37,16,18,10\}\). Put \(K_a=(\eta/(2\rho))(\ell^2-2b^2)\), where \(\eta/(2\rho)\equiv29\pmod{p^2}\), as obtained by lifting \(\rho\equiv17\).

For a raw mode of energy hop \(h\), and phase source \(r\pmod p\), solve
\[
 K_a y^2+(h+K_a)y-r=0,\qquad y=x/u.                                    \tag{B.2}
\]
A simple root \(y\) labels one stationary branch. Its primitive source/target orbit ports are \(uy\mathcal H\) and \(u(y+1)\mathcal H\) when the indicated argument is nonzero. At \(y=0\) the simple root has an old source port \(u/(h+K_a)\mathcal H\); at \(y=-1\) the target old port is \(u/(h-K_a)\mathcal H\). These are normalized old ports, using the shell unit divided by the unit part of its old phase. They are disjoint from primitive ports. To see the active shell assertion, write an old source as \(x=p^a u y_0\) with \(y_0\) a unit. Its stationary numerator after dividing by \(p^a\) is
\[
 K_a p^a y_0^2+(h+K_a)y_0-r/p^a.                                     \tag{B.3}
\]
The phase exists on an old shell only if \(p^a\mid r\). When \(h+K_a\) is a unit, (B.3) allows a unit root only at \(a=v_p(r)\); substituting gives the above source port. If \(h+K_a\) is nonunit, the active shell \(a=v_p(r)\) is impossible and any surviving old source is shallower. The target statement follows by adjoint. Thus a singular old target cannot be paired with an active regular old target, nor with a primitive target. Two singular old targets can overlap in shallower shells, and the finite counts conservatively allow the entire overlap under a wildcard indexed by \(K_a\bmod p\).

For a simple branch the ordinary matrix coefficient, before its raw \(A_a\), has modulus \(s\sqrt N=\sqrt{D_0\kappa}\). In the dilation eigenbasis the primitive angular Fourier sum is a Gauss sum of modulus \(p^{33/2}\), with two orbit normalizers \(T^{-1/2}\). For the regular old source the conductor is \(p^{33-a}\), and its orbit normalization is \((T/p^a)^{-1/2}\), giving the same modulus after multiplying by \(sT\). These Gauss evaluations follow by expanding the principal action about the simple Hensel root; all terms past quadratic vanish at the stationary half-digit split. A full old target is handled by adjoint. In particular the simple Gaussian bound is **not** assigned to a degenerate branch.

The exact modal mass, which does cover such branches and the fixed coordinate, is as follows. For \(q=p^d\), \(1\le d\le16\), let \(P_R^{(q)}\) select source phases \(r\equiv R\pmod q\). For one unweighted raw carrier \(\mathcal V_h=sT\Pi_h W\),
\[
 \|\mathcal V_hP_R^{(q)}\|_2^2
 =\frac{\kappa}{q}\#\{x\bmod q:\eta v x^2+(h+\eta C)x-Ru\equiv0\pmod q\}.  \tag{B.4}
\]
Indeed expand both the phase selector and the adjoint-mode projector in the dilation group. With the phase-demodulated \(\widehat M\) the trace is a sum of Weyl products \(W^*\widehat M^\nu W\widehat M^{-\nu}\) multiplied by \(\widehat M^{aT/q}\), and phases \(e_q(-Ra)e_T(-h\nu)\). The unit shift \(u\) forces \(\nu=bT/q\) by the fixed-site equation. Since
\(\lambda^{aT/q}=1+p^{33-d}\eta a\bmod p^{33}\), the remaining site condition is \(ax+bu=0\bmod q\). Substitution \(b=-ax/u\) and character orthogonality in \(a\) give (B.4), with one full-lattice normalization \(1/q\). A commuting coordinate-annulus mask simply restricts the site variable; (B.4) is not a primitive-only formula.

The discriminant in (B.4) is the square \((2\eta vx+h+\eta C)^2\) on the counted roots. Its square base is affine bijective in \(x\), and each \(x\) fixes exactly one \(R\). Thus, for \(j\le d\), total squared mass on \(v_p(\Delta)\ge j\) is exactly \(\kappa p^{-\lceil j/2\rceil}\). In particular the singular coarse \(p\)-class, including every old rank, is supported on one class \(R_a(h)=-(h+K_a)^2/(4K_a)\bmod p^2\), with normalized squared mass \(\kappa/p\). The same class has at most one primitive fold port pair or the singular old source/target wildcard just described. Use this **mean** bound whenever a degenerate branch appears.

For later exception handling put \(F=\{r:r+d\equiv0\pmod{p^{32}}\text{ for some }|d|\le H\}\). Its rank is at most \(5(2H+1)\cdot265=531325\). In a global HS estimate it is preferable to bound its modal mass from (B.4) at \(q=p^{16}\). Indeed a unit-leading quadratic has at most \(2p^8\) roots there and \(F\) meets at most \(2H+1\) residues. This also covers the union of fixed source/target exceptional classes at a given \(h\), without a pointwise bound on the exceptional matrix entry.

## C. Leading nonlinear onsite term and its first variation

Let \(B\) be the contribution of the two dominant rails to \(V_0\), \(E_0=V_0-B\), and \(w_0=.45\sqrt{D_0\kappa}\). Here the scaled phase residue is \(\widetilde r=r/(\eta/(2\rho))\pmod p\). For a primitive regular onsite branch, \(z=(x+u)/x\) has to satisfy \(\widetilde r=-98z/(z-1)^2\). An inverse pair \(z,z^{-1}\) supplies, together with the opposite raw rail, the following exact blocks.
 
* If \(z\notin\mathcal H\cup(-\mathcal H)\): two disjoint ordinary off-diagonal pairs of amplitude \(w_0\), with real trace contribution \(4+4\cos(kw_0)\) on the eight basis states.
* If \(z\in\mathcal H\setminus\{1\}\): the two affected diagonal coefficients have size \(2w_0\cos\theta\).
* If \(z\in-\mathcal H\setminus\{-1\}\): there is a single opposite-port off-diagonal pair of size \(2w_0|\cos\theta|\). In both of the last two cases the real trace average is \(6+2J_0(2kw_0)\), apart from the explicitly bounded finite grid error.
* The singular center is \(\widetilde r=4\); it is supported on the two opposite cosets and its contribution is bounded by rank. The old center is \(\widetilde r=0\); outside the five deepest phases its two old/primitive pairs have amplitude \(w_0\) by (B.3) and the ordinary Gaussian normalization.

The finite residue count is 15 ordinary four-port primitive classes, two diagonal Bessel classes \(\{37,20\}\), two off-diagonal Bessel classes \(\{2,5\}\), 20 empty classes, and the singular and old classes just described. On a high strip \(r=r_0+5p^{19}t\), \(t\bmod p^{13}\), the primitive high frequency is proportional to \(\log\langle z\rangle/p\); \(\langle\cdot\rangle\) is the principal unit part. A nonzero frequency fills a coset of a grid of order at least \(41\). The angular mean of the degree-40 Taylor polynomial of the exponential is the same on it as on the circle. Alternatively the Bessel tail begins at order 41. Zero high frequency selects at most one residue mod \(p^{14}\) in the given first class, by the stationary equation; its conditional frequency is \(\le p^{-13}\). The combined error is \(<10^{-10}\) for \(k\le14\); no independence of angles is assumed. The five deepest phases have a \(2650/N\) real-trace rank charge. Therefore a valid dominant lower is
\[
 b_k=1-\frac{64(1-\cos kw_0)+8(1-J_0(2kw_0))+4}{D_0p}
          -\text{directed grid and deepest charges}.                  \tag{C.1}
\]
Similarly the normalized squared sine norm is bounded by
\[
 \|\sin(kB)\|_2^2
 \le \frac{64(1-\cos^2(kw_0))+4(1-J_0(4kw_0))+2}{D_0p}
        +\text{grid and deepest charges}=:s_k^2.                      \tag{C.2}
\]
The exact zero-mode mass is \(\|E_0\|_2^2=\kappa(6603188/4000^2-.405)\). This uses Weyl-orbit orthogonality and the disjoint opposite dominant orbits. Also \(\operatorname{tr}_N E_0=0\).

Here are the directional derivative bounds, against the **actual** \(\sin(kB)\). They will enter the cosine tangent bound in §F, not be applied to the full physical return.

1. **Linear remainder.** In the four Bessel classes a finite source/target overlap census in the two supported cosets gives regular total absolute raw branch coefficient \(<.4020\), plus the two residual \((0,\pm2)\) folds in class \(2\), whose combined coefficient \(.005\) is paid using (B.4). For transparency the regular nonempty rows in classes \(37,20,2\) come from \((0,\pm8),(0,\pm1),(0,\pm6)\), respectively, with the singular \((0,\pm2)\) added only at class \(2\). At the top singular class \(4\) only the dominant norm can join its two supported ports. In the old class, a residual carrier can join only if both split ratios to the dominant carrier are in \(\pm\mathcal H\); the six eligible marks \((\pm1,0),(\pm1,\pm1)\) have total raw amplitude \(.020\). Their exact old mass in (B.4) is \(2\kappa/p\) before coefficients. In the other 15 active classes the dominant unitary difference has only the zero and two fundamental frequencies. A residual residue frequency can match one of two nonzero frequencies only on a degree-two alias set of fraction \(\le p^{-14}+76p^{-7}\); zero frequency has fraction \(\le40p^{-14}\). To obtain the former, write the two stationary identities \(r z+(r+h)/z=2r+h+K_a\) with \(h=0\) in this application, write the ratio of the frequency-matched \(z\)'s as a Teichmüller unit modulo \(p^{14}\), and eliminate the two linear equations for \(rz\) and \(r/z\). Apart from ratio \(-1\), which gives a linear equation, the resulting quadratic has unit leading term. Ratio \(1\) is excluded by distinct coarse norms. Count the remaining possible ratios by the two-root radius \(p^{-7}\). Modal Cauchy on these fractions and the explicit port ranks give
\[
 k|\operatorname{tr}_N(\sin(kB)E_0)|<.030768\,k/12.                     \tag{C.3}
\]

2. **Short dominant regular Born derivative.** A primitive regular product is tested only against the three actual branch frequencies (or higher odd harmonics in the Bessel sectors). In scaled coordinates the stationary polynomial for raw norm \(C_0=\ell^2-2b^2\) may be written
\((R+H')z^2-(2R+H'+C_0)z+R=0\), where \(R=r/(\eta/(2\rho))\), \(H'=h/(\eta/(2\rho))\), and reciprocating \(z\) reverses all signs together. Let \(z_0\) be a top onsite root and \(z_1,z_2\) the two participating regular edge roots. The only possible low-harmonic overlap is
\[
 \log\langle z_1\rangle-\log\langle z_2\rangle+m\log\langle z_0\rangle
 \equiv0\pmod{p^{13}},
 \qquad m\in\{\pm1,\pm3,\ldots,\pm17\}.
\]
Implicit differentiation gives \(z'/z\) by dividing \(-(z-1)^2\) by \(z[2(R+H')z-(2R+H'+C_0)]\). For the literal 12 raw norm classes a finite jet census gives the first nonzero derivative coefficient by degree three except for 940 coarse patterns. Their next-digit lifts for the actual \(h=\pm1,\ldots,\pm200\) give derivative valuations one or two (3,640 and 5,760 cases). On each coarse disc the resulting logarithm, after dividing its minimum coefficient valuation \(v\le4\), is a unit times a monic factor of degree at most four: the low-degree jet proves this, while in \(R=R_0+px\) every degree \(d\ge5\) has coefficient valuation at least \(d-v_p(d)\). Any matching root is therefore in one of at most four balls of radius \(p^{-(13-v)/4}\) and the fraction is at most \(4/p^3\). The high odd harmonics have two-sided tails \(b_{\rm hi}=(10^{-6},10^{-6},5\cdot10^{-6},19\cdot10^{-6})_k\), by the Bessel series with half-argument at most \(4.29\). The ordinary old/primitive incidence is empty for this sine contraction away from the charged deepest strips. With \(H_H=\sum_{h=1}^{200}h^{-1}<5.879\), a valid charge is
\[
 d_{\mathrm{dom,S},k}
   =4k(.9)^2\kappa \frac{H_H}{\pi}\bigl(72/p^3+b_{{\rm hi},k}\bigr).       \tag{C.4}
\]

3. **Short mixed regular Born derivative.** In the ordered Gram product two simple branches must have the same target port. Take only distinct branches: the matched source diagonal contracts to zero against off-diagonal sines on ordinary, old, and singular top blocks, and the two diagonal Bessel classes have only the negligible mean sine of a high character grid when this matched modulus is fixed. Use the exact sine port support above; on the four-port classes its entry modulus is bounded by \((.226,.510,.745,.913)_k\), and on the remaining support by one. Enumerate all signed \(h\) with \(|h|\le200\), all source residues, and all pairs other than the four dominant-dominant raw pairs, summing \(|A_a A_b|/|h|\) on the matching target and retained sine entry. The mass of a simple pair per source residue is \(\kappa/p\). Multiplication by \(k/(2\pi)\), including the negligible deepest/diagonal-grid correction, gives
\[
 d_{\mathrm{mix,S}}=(.003799,\ .006962,\ .010069,\ .012789).             \tag{C.5}
\]
This is a direct port census, not a norm estimate of the full mixed operator.

## D. Signed long continuation

Put \(L=-(4\pi)^{-1}\sum_{H<|h|\le K_*}[V_{-h},V_h]/h\). The remaining \(K_*\)-to-\(\Gamma\) part and \(F_0\) cost \(<.000002\) at every clock considered: the signed modal bound is \(\kappa c_0(K_*)/(2\sqrt{K_*})\), \(c_0(K_*)<5\), and the flat zero norm is \(<4.52\cdot10^{-12}\).

For an ordered raw pair substitute its signed adjoint label, then write the true Cartan lag \(z=\lambda^d\). A resulting Weyl orbit has coordinates \((X_a z+X_b,Y_a/z+Y_b)\) and split norm \(C_a+C_b+Az+B/z\), \(A=X_aY_b,\ B=Y_aX_b\). Its Weyl phase contains \((Az-B/z)/2\) in the modulus-\(N\) Weyl convention. After summing signed reciprocal harmonics, the regular per-pair squared cap, before the \(\kappa/2\) and raw weights, is
\[
 8S+\frac{4p}{5}\sum_{j=1}^8\sum_{\pm}
       \sum_{\substack{H<|h|\le K_*\\h\equiv\pm\rho_j\ (\mathrm{mod}\ p^j)}}
                      (2\pi h)^{-2},
 \qquad S=\sum_{H<|h|\le K_*}(2\pi h)^{-2}.                              \tag{D.1}
\]
In the regular fibers the equation for the norm is quadratic; simple fibers have at most two reflected branches, and tangent branches are exact progression sums obtained by lifting \(z^2=B/A\) in the Cartan subgroup. The slope at depth \(j\) is \(\beta_jAz\), where
\(\beta_j=(\lambda^{5p^{32-j}}-1)/p^{33-j}\). Counting both signs in this upper bound is legitimate after the signed progression filter. The raw catalog has 316 regular tangent and 36 inverse ordered pairs; the minimum centered regular tangent slope modulo \(p^9\) is \(2092077489946>K_*\), so all deeper regular terms vanish. On each signed progression use exact small denominators then \(a^{-2}+1/(p^j a)\) from its next positive magnitude \(a\). Neither the sign nor the filter is removed before the squared sum. For \(H>0\), \(S\le1/(2\pi^2 H)\).

For an inverse pair, the primitive energy cap is \(4S\). At exact divided coordinate depth \(e\), the two coordinates have that same depth, and the normalized orbit weight gives \(D_0\) times the squared reciprocal progression charge. Reflection of inverse roots gives the negative Cartan ratio; since the subgroup is odd, reciprocal nonzero outputs are in distinct divided orbits. For \(q_e=p^{33-e}\), signed terms in each aliased residue interlace, and their reciprocal sum is bounded by the first reciprocal. Thus the charge is bounded by
\[
 I_e\le4\min\{S,\ q_e/(4\pi^2(H+1)^2)\}.
\]
An alignment variation where \(q_e\le2K_*\) costs at most \(4K_*/T\) in that alias norm before the final normalization; a \(10^{-25}\) slack on each quoted norm covers it. For \(5\le e\le24\), the cosine part vanishes exactly after a progression shift by \(T/p^9\): the actual minimum displaced inverse slope is \(27642624661659>2K_*\), and the relevant \(z+z^{-1}\) is fixed mod \(p^9\). In this interval use \(I_e=2S\). These primitive and divided orthogonal spaces yield the following strict normalized HS caps:
\[
\begin{array}{c|ccc}
 &\mathrm{primitive}&\mathrm{divided}&e=32\ (\mathrm{subset})\\\hline
 \mathrm{dominant\ long}\ L_{\mathrm d}&.000928&.004788&.000333\\
 \mathrm{all\ long}\ L&.001635&.004880&.000339
\end{array}
\]
The full mixed long norm is \(<.000713\). The corresponding exact inherited zero at \(J=100\) uses the same calculation with lower cutoff \(100\) instead of \(H=200\): through \(K_*\) the total norm is \(<.007292\), and including its far tail and the first flat term it is \(<.007293\).

Against the nonlinear dominant sine, \(L_{\mathrm d,\mathrm{div}}\) can touch only the two diagonal Bessel classes: a divided Weyl output preserves primitive cosets and cannot connect old and primitive ports. On the high strip its frequency is a unit times \(p^{e-1}\), from \(\log\langle1+\Delta x/x\rangle\). At depth \(e\) the low strips of the dominant root with matching small odd frequency have fraction \(p^{-\min(e-1,13)}\), by the same root Hensel map. The remaining odd Bessel tail is bounded by its factorial series. Thus Cauchy with each depth gives
\[
 \frac{2}{\sqrt{D_0p}}\sum_e p^{-\min(e-1,13)/2}\|L_{\mathrm d,e}\|_2
  <.0001351.
\]
Together with (C.2) this contributes at most \(k(.000928s_k+.0001351)\) to the dominant long derivative; the mixed long derivative adds at most \(k\cdot.000713s_k\).

## E. One weighted Hessian for all short and long onsite terms

Let \(Q_{\rm RR}\) be the full short \(0<|h|\le H\) regular-regular diagonal, with all raw carriers, and remove the very rare centers \(F\) of §B from it for the short uniform estimates. Write \(Q_{\rm RR}=M+X\), where \(M\) is the signed matched self product and \(X\) consists of all other regular pairs with a common target port. In each row indexed by \(r\bmod p\), signed self terms are accumulated **before** absolute value. For a distinct admissible pair bound the entry by the product of its two simple amplitudes divided by \(2\pi|h|\). Square each bounded entry (not the absolute row sum) and average with \(T/(Np)\). The full and masked bounds are
\[
 \|Q_{\rm RR}\|_2<.018997,\quad \|M\|_2<.013253,\quad
 \|X\|_2<.012906,\quad \|X_{\rm div}\|_2<.003774.
\]
Here \(X_{\rm div}\) retains only primitive diagonal entries and old-to-old entries; other port types cannot pair with a divided label. The old normalization in (B.3) is used in this entrywise census.

In the 14 clean constant-pair classes of the dominant model, let \(P_{\rm act}\) project onto its four touched primitive ports. Specifically use the classes \(z\notin\pm\mathcal H\) for which no residual rail is singular, and both root cosets with their opposites. Its centers in the scaled residue \(\widetilde r\) are \(3,6,8,9,12,13,22,24,25,27,29,35,36,40\). In these classes no unmatched dominant regular Gram pair has both the same active input coset and the same target coset. The finite check uses both dominant signs, every coarse \(h\), the regular roots of (B.2), and the normalized old target labelling of §B. It applies to all \(h\) in the harmonic range, because this check only depends on their residues. The exact active mass of the short dominant regular hybrid \(E_0+Q_{\mathrm d,RR}\) is \(>.000058\). The matched residual mass comes from grouping the simple onsite amplitudes by norm, root and port (sum of squared Gaussian-integer coefficients \(457228\)); the matched dominant Gram contribution comes from the signed harmonic counts on these same two antipodal groups, giving its squared count \(>14.5\). The interfering channels either have different ports or satisfy the root/frequency alias condition. The short-census guard retains the subtraction \(2.25\cdot10^{-7}\) for the latter. The mixed regular part has \(\|Q_{\rm mix,RR}P_{\rm act}\|_2<.001961\), and the rare projection has effect \(<10^{-6}\) in this norm. Hence
\[
 \|(E_0+Q_{\rm RR})P_{\rm act}\|_2^2>.0000319.                           \tag{E.1}
\]

Here are the cross estimates needed before computing the weighted variance.
 
* For \(E_0\) against the short dominant regular Gram, use the old intermediate overlap, the residual singular bound, the three-frequency primitive alias, and the rare intermediate contribution, respectively bounded by \(.00002260,.00001090,.000000126,.00000000002\). The old overlap has support \( -h/K_a\in\pm\mathcal H\) and residual primitive ratios \(u/u_{\rm d},v/v_{\rm d}\in\pm((h+K_a)/K_a)\mathcal H\); this follows from the pairs of actual normalized ports in (B.3). Its signed-harmonic \(\ell^1\) count is \(<.1865\); combine (B.4) at the old phase with the regular HS Gram bound. The primitive alias is the same logarithmic test as in §C, now with a residual onsite norm and only \(m=\pm1\). Its first nonzero jets occur at degree one or two after constant cancellation (708 and 24 cases), giving matching fraction \(\le3/p^4\). For the singular residual piece one can also use the direct small census: an onsite singular residual rail \(a\) has center \(-K_a/4\bmod p^2\) and connects the \(-u_a/2\) and \(u_a/2\) ports. At its coarse center match the two **regular** dominant input ports to that ordered pair, and require their common output port, admitting an old regular output only with the same normalized coset. With upward raw amplitudes the \(|h|^{-1}\)-weighted sum is \(<.105743\) for \(|h|\le200\). Its prefactor from (B.4) and the two ordinary Gaussian legs is \(.45^2\kappa\,s\sqrt N/(2\pi p^{3/2})\), giving \(<4.99\cdot10^{-7}\), in particular below the conservative \(.00001090\) used here. For the negligible old-intermediate matched pairing, the regular old endpoint forces the other branch into a distinct shell; the matched diagonal needs zero residual high frequency, of fraction \(\le40p^{-14}\), so modal Cauchy gives the stated \(2\cdot10^{-11}\) allowance. No simple Gaussian amplitude is assigned to a singular residual leg. Write the sum of the four conservative budgets as \(d_\times\).
* For the **complete** mixed coefficient, both the ordinary and active-weighted crossing with \(E_0\) are negligible by the native norm-fiber gate. The coordinate mask and coarse phase selector in \(P_{\rm act}\) commute with Weyl shifts of both labels in \(p\mathbb Z/N\mathbb Z\). Therefore its Weyl support is in labels divisible by \(p^{32}\) in both coordinates. In particular \(E_0W\), \(W=I-\gamma P_{\rm act}\), can see only primitive outputs with norm matching an actual residual raw norm modulo \(p^{32}\). For the quadratic \(Az^2-(C_c-C_a-C_b)z+B=0\) the 12³ discriminant census comprises \(1632\) unit, \(51\) valuation-one, and \(45\) exactly zero cases. A unit gives at most \(2p\) full lags per target norm, valuation one gives none; a double root is divided into \(p\) classes at depth 17, each canceled by the same deep tangent slope already excluded in (D.1). Inverse double roots at zero norm or the negative Cartan root cannot contribute to the primitive pairing. With the actual residual coefficient sum and primitive orbit normalization this is \(<10^{-22}\) for the mixed term; it applies separately to the short and long ranges. For the **regular-only** short mixed term, restore the crossings with the deleted caustic and the rare set. The regular onsite remainder has \(\|E_{0,\rm reg}\|_\infty<.102750\), while the singular part is supported by \(R_a(0)\bmod p^2\). Its pairing with the singular mixed part is \(<.000000322\) by summing only matching \(R\) classes with the mass (B.4). Total extra short crossing is \(<.00000626\). The same norm gate gives negligible \(E_0W\)-long pairing for all pairs, including the two dominant rails, with the corresponding root counts.
* Extend the matched mean \(M\) across \(F\) with its coarse formula (zero on the exceptional old shell where no extension is needed); the resulting HS correction costs \(<10^{-23}\). On shell \(a\) it depends only on \(r/p^a\bmod p\), and is a polynomial in powers of dilation of that shell. Its coordinate shifts, also after weighting by \(P_{\rm act}\), are divisible by \(p^{32}\). It therefore pairs exactly zero with divided outputs of depth \(e\le31\); charge \(.013253\cdot.000339\) for \(e=32\). A primitive match selects at most \(p\) lags per pair and has the primitive orbit normalization, costing \(<10^{-19}\) along with other tiny crossings. For \(X\) use its unrestricted bound against the primitive long term and the masked bound against the divided term. The two cost \(.012906\cdot.001635\) and \(.003774\cdot.004880\), respectively.

For \(c=(.040,.100,.165,.232)_k\), let \(W_k=I-(1-2c_k)P_{\rm act}\) and \(\|Y\|_{W_k}^2=\operatorname{tr}_N(W_kY^*Y)\). The exact bound just proved for the Hessian input \(Y=E_0+Q_{\rm RR}+L\) is
\[
\begin{split}
 \|Y\|_{W_k}^2\ \le\ 
 &\|E_0\|_2^2+.018997^2+2(d_\times+.00000626) -(1-2c_k)\,.0000319\\
 &+.001635^2+.004880^2
   +2\bigl(.012906\cdot.001635+.003774\cdot.004880
               +.013253\cdot.000339+10^{-19}\bigr).                      \tag{E.2}
\end{split}
\]
In (E.2) the \(e=32\) norm is already part of the total divided norm entering its square; it is separated only in the crossing with \(M\). No part of \(L\) is deleted.

## F. Caustic deletion, tangent inequality and four exact floors

At each \(h\) the two dominant rails are singular in the **same source phase class**. Regular and singular source classes are disjoint, so neither cross appears in the dominant Gram. From (B.4) the singular squared mass is \(\le.81\kappa/p\). Therefore its nuclear trace removal at width \(H\) costs \(k .81\kappa H_H/(\pi p)\) unless sharpened as follows. At \(h=\pm1\) and \(\pm2\) both ends of the singular dominant edge are primitive, because \(h\not\equiv\pm K_a\pmod p\) there. The supported mod-\(p^2\) center has exactly eight bare states per phase, so changing the whole onsite block costs at most \(2\cdot8/(D_0p^2)\) per signed \(h\). Use this replacement at \(\pm1\) for clocks 11–13 and at \(\pm1,\pm2\) for clock 14. The deletion charge becomes
\[
 d_{C,k}=\frac{k\, .81\kappa}{\pi p}(H_H-a_k)+\frac{r_k}{D_0p^2},
 \qquad
 (a_{11},a_{12},a_{13},a_{14})=(1,1,1,3/2),\quad r_k=(32,32,32,64)_k.      \tag{F.1}
\]
It is a rank charge on a block-diagonal reference, **not** on a coupled physical unitary.

For a mixed product with exactly one singular leg, require the common codomain, restrict its simple partner to the singular center \(R_a(h)\bmod p^2\), and use Cauchy with the masses \(\kappa/p\) (singular) and \(\kappa/p^2\) (simple single branch); its nuclear constant is \(\kappa/p^{3/2}\) times the raw product weight. For two singular legs require the same codomain and \(R_a(h)=R_b(h)\). At unequal coarse norms the latter is equivalent to \(h^2=K_aK_b\bmod p^2\), not merely equality modulo \(p\). Then the nuclear constant is \(\kappa/p\). The old wildcard of §B is included in these sums. They give \(<.0000575\) through \(H\), and \(<.0000500\) through \(J=100\). For the HS weighting of the crossing with singular \(E_0\) in §E, the singular-simple product instead has constant \(\kappa\sqrt{D_0/p}\); the singular-singular product is bounded by \(\kappa\sqrt{257.8}\). The latter uses the exact single-rail fourth moment: in \(U_h^*U_h\) the lag \(z\) labels the orbit of \(a-\Lambda^d a\). For \(e=v_p(z-1)\ge1\) both coordinate valuations equal \(e\), the reduced norm fibers have at most the reciprocal pair of simple roots, and their first-coordinate ratio \(-1/z\) precludes a common odd Cartan orbit. For \(e=0\) the same follows from the primitive norm \(C_a(2-z-z^{-1})\) with unit derivative. The identity has weight one, the \(e=0\) term contributes \(4/5\), and each of the 32 divided depths contributes \((p-1)/5\) after normalization by \(\kappa^2\). Thus \(1+4/5+32(p-1)/5=257.8\). No singular Gaussian amplitude is used.

On the actual four-port \(P_{\rm act}\) the spectrum of \(B\) is \(\pm w_0\). For the four values of \(kw_0\), the scalar inequality
\(\cos(x+u)\ge\cos x-\sin x\,u-c_k u^2\) holds at \(x=\pm kw_0\) for **every real \(u\)**. Here is an exact check independent of any matrix. Enclose \(kw_0\) within \(2\cdot10^{-6}\) of the stated directed \(10^{-7}\)-precision centers. For \(|u|\le1/8\) the whole segment is in the convex cosine arc \((\pi/2,3\pi/2)\) after the even symmetry. For \(|u|\ge32\), \(c_k u^2-2-|u|>0\). On the middle range use rational cells of mesh \(1/200\) on both signs. If \(F(x,u)=\cos(x+u)-\cos x+\sin x\,u+c_k u^2\), then \(|\partial_uF|\le(1+2c_k)|u|\) and \(|\partial_xF|\le2+|u|\). At cell endpoints use the rational Machin enclosure of \(\pi\), period reduction, and Taylor sums with directed truncations for sine and cosine. Subtract both derivative variations. The independent replay checks 12,752 cells at each clock, with minimum directed margins at least \(.007448176,.007333319,.006680237,.005593336\). Everywhere else use the universal \(c=1/2\). To transfer this scalar bound to the matrix trace, diagonalize \(B\) and \(B+Y\) separately, with overlap weights \(|\langle e_i,f_j\rangle|^2\). At a \(B\)-eigenvector with eigenvalue \(b_i\), the second moment of \((B+Y)-b_i\) is exactly \(\langle e_i,Y^2e_i\rangle\). Thus no alignment of eigenvectors is assumed and the quadratic term is precisely \((k^2/2)\|Y\|_{W_k}^2\).

Subtract from (C.1) the linear derivative budgets (C.3)–(C.5), both long derivative budgets in §D, the quadratic budget from (E.2), \(d_{C,k}\), \(k\cdot.0000575\), and the common far, flat, and rare charges. The finite rational replay enclosed the scalar cosine and Bessel values by 61 Taylor terms with rigorous tails, and yields downward displays
\[
 .474897155434,\ .474754830650,\ .486224185817,\ .507957951306.
\]
The rare onsite rank, including \(F\), is covered wherever the regular reference or the matched-mean extension is changed. Since the omitted singular and far pieces have been charged **back** to the reference at this step, (A.2) bounds the full common diagonal, not just \(V_0+Q_{\rm RR}+L\).

## G. Refund and entire quadratic-source cost at width \(100\)

After removing the inherited \(B_{\rm off}\), take the short interpolation of TRACE-834,
\[
 H_t=D+P_t,\qquad P_t=A+tO+(1-t^2)Q,\qquad A=V_0+B_0,
\]
where \(Q\) is only the fully regular short Born zero, \(O=V_{\rm off}\), \(K=\mathcal IO\), and \(S_2=\mathcal I K\). The strip of exceptional nearby deepest phases is set to zero in \(Q\), not partially deleted by individual \(h\). Additional centers within the short seam boundary, if removed, are charged by the same coarse mass method, not treated as affecting the signed Schur sum. The derivative term \(2tQ_c\) contains the omitted exact short diagonal \(Q_c=\Pi_0[O,K]/2-Q\). For the dominant short caustic \(h\le100\) simply replace the earlier onsite deletion charge by the whole global nuclear charge against this new derivative; (F.1)'s earlier small-clock savings are lost. The net losses at clocks \(11,\ldots,14\) are bounded by
\[
 (.001587,.001942,.002298,.002818).
\]
Nothing for \(101\le|h|\le200\) is refunded: those modes are inherited in \(B_0\) for this width. For the short mixed caustic charge it is conservative to pay both the alteration from (A.2) to the regular endpoint and the dynamic \(2tQ_c\) contribution, a total at most \(2k\cdot.0000500\). The rare global addition for (B.4)'s depth-16 strips is below \(6\cdot10^{-10}\) at all the clocks and is included in the slack.

For the **entire** \((1-t^2)[Q,K]\) source, \(Q\) commutes with \(D\) and \(\mathcal I[Q,K]=[Q,S_2]\). The exact tested derivative is therefore
\((1-t^2)\operatorname{tr}_N e^{ikH_t}[P_t,[Q,S_2]]\) times \(ik\). This identity includes its diagonal and off-output; do not charge a second diagonal commutator. The coarse signed Schur bound for \(Q\), together with the grouped stationary-root modal mass, gives
\[
 \|Q\|_2<.018131,\quad \|A\|_2<.160,\quad \|O\|_2<2.159,\quad
 \|Q S_2\|_2<.000213568.
\]
For the latter, let \(b_R\) be the maximum absolute Schur row from the exact regular port census at center \(R\pmod p\); preserve its signed matched diagonal before taking that row bound. Group raw rails by their split norm and primitive Cartan coset modulo \(p\) and sum their absolute coefficients inside each group \(c\), giving \(a_c\). Different groups remain orthogonal under the source projection onto a coarse \(R\), because its Weyl support lies in \(p^{32}\)-multiples of both labels. With \(\nu_c(R,h)\) the root count in (B.2), including singular and old roots, the exact cap is
\[
 \|Q S_2\|_2^2\le\frac{\kappa}{p}
  \sum_{0<|h|\le100}\sum_{R\bmod p}
  \frac{b_{R+h}^2\sum_c a_c^2\nu_c(R,h)}{(2\pi h)^4}.
\]
The target index really is \(R+h\). Apply normalized Schatten Cauchy to the commutators; \(\|[Q,S_2]\|_2\le2\|QS_2\|_2\), since \(S_2\) is Hermitian up to sign. Integrating gives the complete source cost at most
\[
 4k\|Q S_2\|_2
  \left(\tfrac23\|A\|_2+\tfrac14\|O\|_2+\tfrac8{15}\|Q\|_2\right).
\]
Combining it with the exact refund and mixed/rare costs above proves (A.3). The negligible deepest-coordinate projection effects used in the parent theorem are covered by its separate \(10^{-6}\) cushion per clock; they are not an assumed improvement of the present diagonal floors.

## Replays and reproducibility

All paths below are relative to this annex. The analytic ancestry of (A.1), (D.1) and the uniform mode bounds is [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md), [TRACE-815](physical_native_41_n33_two_energy_signed_cutoff.md), and [TRACE-825](physical_native_41_n33_full_first_period_two_energy_gauges.md). The phase/stationary derivations and the coarea identity needed on top of these earlier results are given explicitly in §§B–D.

| Role | Exact replay under computations/verification |
|---|---|
| Joint regular entrywise Gram, active mask, short mixed singular coarea and cross | [replay_native_joint_common_diagonal_regular_Gram_and_cross_20261218.js](../../computations/verification/replay_native_joint_common_diagonal_regular_Gram_and_cross_20261218.js) |
| Short mixed derivative, port and sine census | [replay_native_joint_common_diagonal_regular_derivative_20261218.js](../../computations/verification/replay_native_joint_common_diagonal_regular_derivative_20261218.js) |
| Long norms, tangent slopes and inverse divided tails | [replay_native_joint_common_diagonal_inherited_long_norms_20261218.js](../../computations/verification/replay_native_joint_common_diagonal_inherited_long_norms_20261218.js) |
| Weighted norm fibers, exact discriminant gate | [replay_native_full_common_Born_weighted_mixed_fibers_20261218.js](../../computations/verification/replay_native_full_common_Born_weighted_mixed_fibers_20261218.js) |
| Three-frequency derivative and primitive crossing | [replay_bgs_native_three_frequency_Born_onsite_J200_20261218.js](../../computations/verification/replay_bgs_native_three_frequency_Born_onsite_J200_20261218.js), [replay_bgs_native_regular_primitive_E_Qdom0_cross_20261218.js](../../computations/verification/replay_bgs_native_regular_primitive_E_Qdom0_cross_20261218.js) |
| Clean active cosine-Hessian energy and old/cross guards | [replay_native_active_Born_Hessian_J200_improvement_20261218.js](../../computations/verification/replay_native_active_Born_Hessian_J200_improvement_20261218.js), [replay_native_four_clock_J200_weighted_onsite_rank_refinement_20261218.js](../../computations/verification/replay_native_four_clock_J200_weighted_onsite_rank_refinement_20261218.js) |
| Residual singular crossing and exact active port guard | [replay_native_41_n33_residual_singular_dominant_cross_20261218.js](../../computations/verification/replay_native_41_n33_residual_singular_dominant_cross_20261218.js) |
| Global scalar cosine tangent for \(c_k\) | [replay_native_41_n33_common_diagonal_cosine_tangent_20261218.js](../../computations/verification/replay_native_41_n33_common_diagonal_cosine_tangent_20261218.js) |
| Actual inherited diagonal at width 100 and short quadratic-source refund | [replay_native_J100_inherited_common_Born_signed_tail_20261218.js](../../computations/verification/replay_native_J100_inherited_common_Born_signed_tail_20261218.js), [replay_native_J100_mixed_Born_p2_offsite_interaction_20261218.js](../../computations/verification/replay_native_J100_mixed_Born_p2_offsite_interaction_20261218.js), [replay_native_J100_whole_Q_source_homological_cost_20261218.js](../../computations/verification/replay_native_J100_whole_Q_source_homological_cost_20261218.js) |
| Independent rational cosine floor combination (only the onsite assertion) | [replay_native_41_n33_common_diagonal_floors_only_20261218.js](../../computations/verification/replay_native_41_n33_common_diagonal_floors_only_20261218.js) |

The floor-only, cosine-tangent, and residual-singular files are standalone Node.js. For older scalar JS replays using the host's logging alias, a standalone invocation is \(\verb|node -e 'global.text=console.log; require("./FILE.js")'|\) when run from their directory. A successful run certifies its specified finite arithmetic, not the return spectrum. The actual four-clock conclusion and the union of all separately charged interactions are in the parent theorem.
