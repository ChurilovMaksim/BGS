# Native multiport prefix returns: exact clock support and signed cancellation

**Registry anchor:** `BGS-TRACE-819`.

This companion to [the fine-prefix Bessel formula](physical_native_41_full_prefix_bessel.md) and [Gaussian prefix coarsening](physical_native_41_coarsened_prefix_signed_cancellation.md) uses actual \(p=41,N=p^{2h},h\ge1\), zero character \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(P=p^{h-1}\), \(Q=5p^h\), \(T=QP\). The rare clocks below are \(m=kT\) for fixed positive integer \(k\); the flat component formula also treats every integer clock. Work within fine phase prefixes \(r_t=r_0+Qt\) of each indicated residue; every component below is reducing within the compression to its specified phase prefix, not globally in the physical unitary. Insert bare resolutions after each original \(A_N\) inside the exponential, so compressing the generator and summing all support Möbius levels is exactly the original subset of words visiting only this component in that prefix, including all onsite terms. Phase-unwind the common \(\gamma_N^k\).

## Exact census and stationary Fourier defects

Use native marks \((l,b)\), split shift/modulation \((u,v)=(-l-\sqrt2\,b,(l-\sqrt2\,b)/(-2\sqrt2))\). For any pair in a common fine prefix the stationary polynomial on unit \(x\) is \(v x(x+u)+(j/\eta)x-ru/\eta\); its mod-\(p\) legal roots determine both ports by \(x\) and \(y=x+u\), where ports are indexed by least positive representatives of the eight unit dilation cycles. All considered levels are primitive and have no old annuli. Form the undirected incidence graph retaining *all* legal roots, including tangent roots in the census; for the chosen components none is tangent and no omitted edge touches them.

At even \(n=2h\), for each simple root the top digits give the exact amplitude \(\sqrt N/T\) by the existing root split at \(p^h\). As changes of \(r,j\) within this prefix are divisible by \(p^h\), all matrix entries for one directed branch share its lifted stationary anchor. The forward entry has scaled amplitude \((N\tau)\sqrt N\,c_0/T\) times a fixed unit phase and \(e_P(t_i\ell(y)-t_j\ell(x))\); its reverse is exact conjugate. In the Fourier basis \(\chi_j(t)=P^{-1/2}e_P(jt)\) on each spatial port, the bare diagonal is a directed shift, and the branch couples exactly one site \(\ell(x)\bmod P\) of its source port to one site \(\ell(y)\bmod P\) of its target. Its Hermitian generator offdiagonal amplitude is \(\alpha e^{i\theta}\), \(\alpha=(N\tau)\sqrt N |c_0|P/T=\tau N |c_0|/5\). No diagonal is dropped: offdiagonal *spatial-port* entries within the same bare phase are included.

## A. Eight exact two-port flat components

The exhaustive primitive, same-residue component census with exactly two ports and exactly one simple directed pair modulo antipode gives
\[
 (r;\text{ports})=(7;2,7),(7;5,6),(8;1,5),(8;4,7),
 (9;0,6),(9;2,3),(39;1,5),(39;4,7).
\]
The first four use native \((0,\pm1)\) with coefficient modulus \(\sqrt{40400}/4000\), the last four \((0,\pm8)\) with modulus \(\sqrt{10100}/4000\). There is one Fourier defect per spatial port. Both ports have exactly the same return length \(P\), regardless of their individual defect positions. After elimination of the free shifts the secular determinant is exactly \(\det(I_2-z^P R)\), where \(R\) is the determinant-one two-defect kick with eigenvalues \(e^{\pm i\alpha}\). Accordingly the physical return trace of the \(2P\)-dimensional component is \(2P\cos((m/P)\alpha)\). This depends neither on prefix anchor nor on a distribution of arc phases. It is an exact flat-band obstruction to extending single-port dispersive cancellation to every multi-port component.

Each residue has \(Q/p=5P\) prefixes; no extra digit is removed here. With \(\omega_h=k\tau (\sqrt{10100}/4000)p^{3h}\), the original signed normalized union (all supports, onsite retained, including zero-generator paths) is
\[
 S_A(N)=\frac{40}{p^2}(\cos\omega_h+\cos 2\omega_h).
\]
Its selected state mass is \(80/p^2\); the **nonempty-generator** contribution is \(S_A-80/p^2\), which is negative at every even exponent \(n=2h\) since nonzero algebraic \(\omega_h\) cannot be an integer multiple of \(2\pi\). It is bounded away from zero in the negative direction on an infinite subsequence. Separately, \(|S_A|\) is bounded away from zero on such a subsequence, not necessarily with negative sign. Indeed \(x_h=\omega_h/(2\pi)\) is irrational and \(x_{h+1}=p^3x_h\); infinitely many \(h\) have distance at least \(1/[12(p^3+1)]\) from \(\tfrac16\mathbb Z\), by taking bounded errors to nearest lattice points and noting that error differences under multiplication by \(p^3\) cannot be a nonzero lattice point. The zeros of \(\cos\omega+\cos2\omega=(2\cos\omega-1)(\cos\omega+1)\), and also the maxima at \(\omega/(2\pi)\in\mathbb Z\), lie on this excluded lattice. Thus the literal signed trace within these components does not generally disperse. No assertion about its sum with other components is implied.

Same structural obstruction at any fixed coarsening for these eight components: the sole forward branch remains a cross-port Gaussian chirp upon coarsening \(c\), by the same quadratic action calculation on each isolated simple branch. Each port then has one equally spaced layer of \(L=p^{2c}\) defect sites, with common gap \(a=p^{h-c-1}\) and no second defect layer on that port. The internal \(2L\times2L\) Gaussian cross-port beam splitter \(R\) has the same singular angle \(\alpha\) (both sides normalized alike); the scalar anchor can be gauged between the two spatial ports. Each free journey cyclically advances its own port index after exactly \(a\) steps. Therefore the exact determinant is \(\det(I_{2L}-z^a R(C\oplus C))\), \(C\) the cyclic shift, and the return trace at \(a\mid m\) equals \(a\operatorname{Tr}((R(C\oplus C))^{m/a})\). This has only the equal-delay finite internal phases, not the dispersive mesh of the single-port two-layer model. Only the fine \(c=0\) literal aggregate above has a particular nonvanishing bound here; the coarsened statement is an exact structural reduction.

## Exact support at all clocks and unconditional two-clock size

Let \(\mu_N\) be the common bare phase, so the bare eigenvalue at index \(r\) is \(\mu_N e_T(r)\) with \(e_T(r)=\exp(2\pi i r/T)\), and let \(Z_{\rm flat,N}(m)\) denote the **physical** trace with no phase unwinding for the entire eight-component selection A, divided by \(N\). At each fine prefix the determinant \(\det(I_2-z^P R)\) makes the trace zero unless \(m=LP\) for an integer \(L\). This follows by summing the \(P\)-th roots of either spin eigenvalue. At \(m=LP\) the trace of the compressed prefix is \(2P(\mu_N e_T(r_0))^m\cos(L\alpha)\). For fixed phase residue \(r_*\), its prefixes have representatives \(r_*+p b\), \(0\le b<Q/p\), and the bare phase sum is
\[
 \sum_{b=0}^{Q/p-1}e_Q\big((r_*+pb)L\big)
 =\mathbf 1_{Q/p\mid L}\frac Qp\,e_Q(r_*L).
\]
Thus the full eight-component selection is supported on multiples of \(T/p\). Define
\[
 \omega'_h=\frac{\tau p^{3h-1}\sqrt{10100}}{4000}.
\]
On \(m=(T/p)j\) the exact formula is
\[
 Z_{\rm flat,N}(m)=\frac{20}{p^2}\mu_N^m
 \left[(e_p(7j)+e_p(8j))\cos(2j\omega'_h)
       +(e_p(9j)+e_p(39j))\cos(j\omega'_h)\right].
\]
The coefficient counts two components per residue and \(2P\) states per prefix. At \(j=pk\), unwinding \(\mu_N^{kT}=\gamma_N^k\) gives \(S_A(kT)\) above with \(\omega_h=pk\omega'_h\).

At **every** even exponent \(n=2h\), \(h\ge1\), and any integer \(k>0\), this selected trace obeys
\[
 \max\big\{|Z_{\rm flat,N}(kT)|,\ |Z_{\rm flat,N}(2kT)|\big\}\ \ge\ 10/p^2 .
\]
Indeed writing \(x=\cos\omega_h\), the two real unwound traces divided by \(40/p^2\) are
\[
 f(x)=(2x-1)(x+1),\qquad g(x)=2x^2(4x^2-3).
\]
If \(|f|<1/4\) and \(x\ge0\), then \(1/3<x<2/3\), since \(f\) is increasing and its values at those breakpoints are outside \([-1/4,1/4]\). For \(y=x^2\in[1/9,4/9]\), the concave function \(2y(3-4y)\) is at least \(\min(46/81,88/81)>1/4\). If \(|f|<1/4\) and \(x<0\), then \((1-2x)(x+1)<1/4\), which first gives \(x<-3/4\) and then \(x+1<1/10\). Consequently \(g(x)\ge2(81/100)(24/100)>1/4\). This proves the claimed absolute bound, since scalar phase unwinding does not change magnitude. The bound is for the complete **selected** trace at one of two clocks and gives no fixed sign even for that trace. It does not imply a lower bound for the full physical trace at either clock, or an uncancelled contribution to the full form factor.

## B. Two genuinely coupled double-rail components with signed cancellation

Assume \(h\ge2\) in this section. For the common residue \(r_0\equiv4\bmod p\) there are two exact components on ports \((1,2)\) and \((4,6)\), with **two** antipodal pairs and no other incident raw branches. The forward branch data (mark, source-to-target unit root, discriminant) in that order are
\[
 ((0,-7),33\to29,21),\ ((0,-2),20\to13,23),
 \qquad
 ((0,7),8\to12,21),\ ((0,2),21\to28,23).
\]
The two coefficient moduli are \(1800/4000\) and \(10/4000\). Let \(a,b\) be the forward cyclic distances between the two Fourier defects on the respective two ports, with the stronger rail taken first. The exact Hensel/cycle replay gives for both components, if \(r_0\equiv4+pj\bmod p^2\),
\[
 (a,b,a-b)\equiv (2+30j,39+11j,4+19j)\pmod p.
\]
Only \(j=30\) is excluded, simultaneously all three coordinates being zero there. At all other prefixes both ports have two different sites and \(a-b\) is a unit modulo \(P\). The kick is two determinant-one beam splitters \(R_1,R_2\), independently acting on disjoint Fourier sites, but the free shifts couple them, so they are not two independent reducing components.

Order defects by the beam splitter number and ports within each beam, put \(D_{12}=\operatorname{diag}(z^a,z^b)\), \(D_{21}=\operatorname{diag}(z^{P-a},z^{P-b})\). The exact full determinant after eliminating the directed free arcs (interior determinant 1) is \(\det(I-R_1D_{21}R_2D_{12})\). Write \(c_j=\cos\alpha_j,\ s_j=\sin\alpha_j\) and use relative forward phase \(\Phi=\theta_2-\theta_1\); expansion gives
\[
 1-2c_1c_2 z^P+s_1s_2(e^{i\Phi}z^{P+(a-b)}+e^{-i\Phi}z^{P-(a-b)})+z^{2P}.
\]
Putting \(z=e^{-it}\) yields \(\cos(Pt)=A-B\cos(\Phi-(a-b)t)\) where \(A=c_1c_2,\ B=s_1s_2\).

On any compact regular set \(|A|+|B|\le1-\epsilon,\ |B|\ge\epsilon\) there is **uniform** normalized \(O_{\epsilon,k}(P^{-1/3})\) signed cancellation for every good prefix in these two native components. Set \(F(y)=\arccos(A-B\cos y)\). Since
\[
 1-(A-B\cos y)^2-B^2\sin^2 y
 =1-A^2-B^2+2AB\cos y\ge1-(|A|+|B|)^2,
\]
its derivative has absolute value uniformly less than one. Thus the two implicit root branches \(Pt=2\pi l\pm\delta_\pm(x_l)\), \(x_l=\Phi-2\pi (a-b)l/P\), defined by \(\delta_\pm=F(x_l\mp(a-b)\delta_\pm/P)\), contract and have \(\delta_\pm\in(0,\pi)\) strictly. They yield all \(2P\) roots in disjoint half-cells. The grid \(x_l\) is a full uniformly spaced mesh. Under the uniform coordinate change \(y=x\mp (a-b)\delta_\pm/P\), the curvature of the implicit branch is \(F''(y)\) divided by a bounded, bounded-away-from-zero Jacobian cubed. More explicitly, apart from the sign, the numerator of \(F''\) is \(B[AB+(1-A^2-B^2)\cos y+AB\cos^2y]\). The bracket as a function of \(\cos y\) has derivative uniformly positive, opposite endpoint signs uniformly away from zero, and hence just one uniformly interior simple root. Thus in \(y\bmod2\pi\) there are two simple curvature zeros with uniform sublevel length \(O_\epsilon(\eta)\). At the rare clock, the phase on either branch is \(e^{\pm i(m/P)\delta_\pm(x_l)}\), where \(m/P=5kpP\). Remove curvature \(<P^{-1/3}\), and dyadically apply the elementary second-derivative sum estimate on the bounded number of arcs per scale (exactly as in the one-port complete-prefix proof). This gives \(O_{\epsilon,k}(P^{-1/3})\) after normalization by \(2P\) as claimed, with no averaging of \(\Phi\).

There is an actual infinite subsequence in the compact regular set: \(\alpha_1=180\alpha_2\), \(x_h=\alpha_2/\pi\) is irrational and \(x_{h+1}=p^2x_h\). The zeros of \(B\) and the equality \(|A|+|B|=1\) only occur when \(x_h\) belongs to the rational lattice of denominator \(D=\operatorname{lcm}(179,180,181)\); equality follows from equality in Cauchy applied to \((|\cos\alpha_1|,|\sin\alpha_1|)\) and \((|\cos\alpha_2|,|\sin\alpha_2|)\). The nearest-lattice argument gives infinitely many \(h\) at distance \(\ge1/[2D(p^2+1)]\) from that lattice. Compactness then supplies fixed positive \(\epsilon\). The two good component families have state mass \(20(p-1)/p^3\), because \(5(p-1)p^{h-2}\) eligible prefixes per component and \(2P\) states per prefix. Their original selected signed trace is \(O_k(P^{-1/3})\) along this subsequence; equivalently, their nonempty-generator subtotal is \(-20(p-1)/p^3+O_k(P^{-1/3})\). No common subsequence with the flat family's particular lacunary estimates is asserted.

## Exact receipts and scope

[The exact standard-library replay](../../computations/verification/replay_native_41_multiport_two_rail_prefix.py) checks the full primitive within-residue mod-\(41\) incidence graphs for all 40 nonzero phase residues (including singular competitors), exact adjoints and coefficient norms, 82 lifted affine gap-law comparisons, 72 independent full two-port shift/kick matrices versus the four-defect sewn polynomial, 145 one-defect all-clock direct trace powers, 88 native geometric-prefix checks, and the exact rational two-clock thresholds. It does not classify the \(r=0\) graph or all multiport components beyond the cases stated. Ordinary Python and \(-OO\) both exited zero with identical stdout:

| Receipt | SHA-256 |
| --- | --- |
| Source | 5f5b026d9be17178468c10b8993be427c9c5ac16e2207b46b427dba4a7f6edc0 |
| stdout | d2958499ff465e062ab3e34d2fdeaaabc53f4f59b459aca8a562d6c0eec0ada2 |

The replay verifies the arithmetic and matrix identities, not an asymptotic inference. The two-rail signed estimate is on its own literal infinite regular subsequence only. All claims concern the selected original paths described above, not the full rare trace or the BGS limit.
