# A hidden area-tilted interval: sector phases independent of the full dense comparison array

12 December 2026. **BGS-TRACE-626**, independently reviewed, after [physical_native_actual_phase_encounter_array.md](physical_native_actual_phase_encounter_array.md) (A), [physical_native_transverse_pair_zoom_weibull.md](physical_native_transverse_pair_zoom_weibull.md) (T), and global assignment I, IV. This proof is independent of the sparse Poisson and Bonferroni arguments. It treats the actual complex fixed-map coefficients. The cancellation is relative to the full absolute mass, not an estimate of size \(o(N)\). Conditional convergence is averaged in \(L^1\) over the data; it is not asserted separately at every rare matrix.

## 1. Statement

Use the physical \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), literal \(\tau=10^{-80}\), odd \(N\to\infty\), \(m\asymp N\), rooted weights \(w(x)=|\beta(x)|/Z_m\), phases \(\zeta(x)=\beta(x)/|\beta(x)|\) and independent lists \(x_i=F^i x,\ y_j=F^j y\), cyclic dates. Use the fixed eigenbasis quotient sup norm. Put \(P=p(1/2),\ \chi_1=-p'(1),\ D_1=1+2P/\chi_1\) at the **area** tilt. Then \(D_1>2\) by strict curvature as in IV. For
\[
  \delta=m^{-\alpha+o(1)},\qquad \alpha>1/D_1,
  \qquad \mathcal E=(1_{\{d(x_i,y_j)\le\delta\}})_{i,j\bmod m},
\]
and every fixed integer \(k\ne0\),
\[
 \boxed{
 \sup_{|G|\le1}
 \left|\mathbb E_{w\otimes w}\{\zeta(x)^k G(\mathcal E,y)\}\right|
       \longrightarrow0 .
 }
 \tag{D1}
\]
Here \(G\) may depend on \(m,N\), and on the **entire labelled matrix and the full independent target root**. The reverse statement holds by symmetry. Thus the two phases converge conditionally to independent Haar variables in the sense (A2), uniformly against all bounded array tests. In particular at the original quantum radius \(C/\sqrt N\), or even with fixed logarithmic factors, one has
\[
 \sup_{|G|\le1}
 \left|\sum_{x,y}\beta(x)\overline{\beta(y)}G(\mathcal E)\right|=o(Z_m^2).
 \tag{D2}
\]
This covers arbitrary functions of matching feasibility, assignment choices, run or excess costs, and the full positions of the observed admissible comparisons. There is no assumption that the array itself is sparse: at the quantum radius the admissible dates have asymptotically full fraction. The conclusions persist under restriction to distinct primitive orbits. In the estimates for smaller radii one may replace the exponent by \(\alpha'=\min(\alpha,2)\); the shell count retains \(1+\delta/\eta\), so the power-saving statement also holds for \(\alpha>2\). The observation is the binary matrix, not the numerical distances or the orbit coordinates.

The key is not to postulate a long invisible interval in every pair. Instead reweight the source by an **average** of local changes to the area potential. This average tends to 1 after normalization by its stationary mean. Under each individual summand, a specified logarithmic interval has no admissible comparison with high probability. Its still-free middle carries an independent signed-sum estimate by reclosing it to a shorter plane orbit. No artificial phase randomization enters.

## 2. A local change of potential with a concentrated average

Write \(L=\log m,\ H=\log(3+2\sqrt2)\), \(L_0=S^{-1}\) for the integral bare map. Use the small mixing connected Markov rectangles of T §2 transported by the structural conjugacy \(\mathscr H\) to \(F\), and the half-tilt symbolic law \(\nu\). All original boundary-root effects, including roots without a period-preserving lift, are exponentially small by I §1. The chosen lengths are
\[
 n=\lceil1024L\rceil,\qquad d_0=\lceil20L\rceil,\qquad B=n+2d_0 .
\]
For each starting date \(a\), let \(I=[a,a+n)\) be the free interval, \(B_a=[a-d_0,a+n+d_0)\) its padded interval, and \(J=B_a\setminus I\) its two guards. All indices are cyclic. For a clock set \(C\) write \(\Phi_C(x)=\sum_{j\in C}\phi(x_j)\). Set
\[
 W_a(x)=\exp\{BP-\Phi_{B_a}(x)/2\},\quad
 \bar W=m^{-1}\sum_a W_a,\qquad c_m=\int W_0\,d\mu_{1/2}.
 \tag{D3}
\]
By the Gibbs bounds on the **same** \(B\)-word, \(\nu\) times \(W_0\) on it is comparable to the symbolic area law \(\nu_1\), since \(p(1)=0\), with bounded distortion independent of \(B\). Thus \(0<c\le c_m\le C\). By I §1, \(|P-H/2|,\|\phi-H\|_\infty<10^{-59}\), whence \(0<W_a\le m^{.001}\) for all large \(m\).

We claim
\[
 \mathbb E_w|\bar W-c_m|^2=O(m^{-.9}).
 \tag{D4}
\]
Work first under the actual symbolic periodic law for \(-\phi/2-P\). Approximate each \(W_a\) by a positive function of its \(B\)-word padded by another \(d_0\) symbols on each side, taking any representing extension. The relative error is \(O(B5^{-d_0})=O(m^{-20})\) by I §1 and the Lipschitz regularity of \(\phi\) from T §2. For all pairs of positions whose resulting two windows have complementary cyclic gaps \(\ge C_g L\) for sufficiently large fixed \(C_g\), the relative real block lemma, [physical_native_two_short_links_absolute_bound.md](physical_native_two_short_links_absolute_bound.md) §3 (6)–(9) at the half potential, gives
\[
 \mathbb E(W_a W_b)=c_m^2(1+O(m^{-10})),\qquad
 \mathbb E W_a=c_m(1+O(m^{-10})).
\]
Indeed the estimates transfer nonnegative functions by atom summation. There are only \(O(mL)\) other ordered pairs, costing at most \(m^{.002}\) each. This proves the claimed bound on the symbolic law. The nonnegative squared deviation transfers to \(w\) by the pointwise relative upper and exponentially small boundary corrections in I §1. In particular, replacing any uniformly bounded test by its product with \(\bar W/c_m\) changes its expectation by \(o(1)\), uniformly over all such tests.

## 3. No observed row inside the chosen interval, and frozen exterior rows

Fix \(a\) for now. Bounds here are under the finite positive measure \(W_a(x)w(x)w(y)\), of bounded mass uniformly in \(a\). Choose \(u>0\) and \(0<\epsilon<\alpha/\chi_1\) so small that
\[
 (\alpha/\chi_1-\epsilon)(\chi_1+u)<\alpha,\qquad
 2(\alpha/\chi_1-\epsilon)(P+(\chi_1-u)/2)>1+\epsilon_1
 \tag{D5}
\]
for some \(\epsilon_1>0\). This is possible because \(\alpha D_1>1\). Let \(l=\lfloor(\alpha/\chi_1-\epsilon)L\rfloor<d_0\), using \(\alpha\le2\). For each \(i\in I\) require both centered sums \(S_l^\pm\phi(x_i)\) to lie within \(u l\) of \(l\chi_1\). The union of failures has weighted mass \(o(1)\). Indeed the symmetric windows lie entirely in \(B_a\); take the union of \(B\)-words with some failing extension. Common-word distortion on the tested subintervals is bounded, so the area law of this union is \(O(n e^{-c l})\) by the real tilted exponential deviation argument I §4 at \(t=1\) with tolerance \(u/2\). The \(W_a\)-weighted actual mass is at most a constant times that same probability plus an exponentially small correction, by the word comparison of §2 on each \(B\)-word, the periodic one-block comparison, and I (1).

At a good date the small ball around \(x_i\) is contained in the coarse tube through dates \([-l,l]\) by (D5) and the first-exit proof II §3. Hence the probability for an independent target at any one specified date to be in this \(\delta\)-ball is
\[
 \le C\exp[-2l(P+(\chi_1-u)/2)]\le C m^{-1-\epsilon_1}
\]
by I (4). The target has **not** been tilted or conditioned on a source-dependent event. Summing over \(m n\) comparisons shows that with weighted exception \(o(1)\), all rows in \(I\) are identically zero. The exponent in (D5) can be extremely small, but is strictly positive and fixed.

Now fix the complementary code word \(V\) on the other \(m-n\) dates, and the first and last \(d_0\) symbols of the free word \(U\) on \(I\); call the latter two seam words together \(e\). Take any period-\(m\) code realization as representative for each nonempty group \((V,e)\), without imposing any tilt-typicality requirement. Every other realization has positions within \(C5^{-d_0}\) at **every** exterior date by the cone bound. Thus the array can be replaced by the one computed from this representative at exterior dates and set to zero on \(I\), with a further weighted exception \(o(1)\). Indeed an exterior disagreement forces an independent target point into the shell of width \(C5^{-d_0}\) about the true radius-\(\delta\) ball. Cover that shell by \(O(1+\delta 5^{d_0})\) balls of radius \(C'5^{-d_0}\). Each has actual probability \(O(5^{-d_0 d_-})\) by IV (25),(28), because all scales here are fixed polynomial and \(d_->1.999\). A union over \(m^2\) comparisons and integration of \(W_a\) cost \(o(1)\). This holds for a target-dependent bounded \(G\), not just for entrywise smooth tests.

Denote the replacement test by \(G_{V,e}(y)\), \(|G_{V,e}|\le1\). It is constant as the remaining interior symbols vary. We can sum over **all** admissible periodic code words for \(x\) in place of its original root set, because the total extra or missing positive weight, even multiplied by the bound on \(W_a\), is exponentially small. In particular one must **not** delete atypical free words from the signed sum after the test has been replaced.

## 4. Exact local action and comparison after reclosing

For clarity here are the phase and amplitude inputs. Use [physical_dense_guarded_core_20261202.md](physical_dense_guarded_core_20261202.md), “Physical inputs and uniformity”, [exact_homoclinic_potential.md](exact_homoclinic_potential.md) (H1)–(H2), and [physical_primitive_diagonal_phase_modulus_joint_20261208.md](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §1. The bare signed action including the winding sign is an additive local symbolic phase **modulo one**. To verify this choose small fixed lifts \(z_j\) of the bare Markov rectangles in standard torus coordinates. For the inverse cat put \(L_0 z_j=z_{j+1}+v_j\), \(v_j\in\mathbb Z^2\), using the chosen representatives along the orbit, with the same lift after a period. After refining the rectangles, \(v_j\) is fixed on each open transition and on its closure with the indicated coding. With \(\omega(z,v)=z_q v_p-z_p v_q\), put
\[
 a(z,v)=-\omega(z,v)/2+v_qv_p/2 .
\]
For integer \(v,w\), \(a(z,v)+a(z+v,w)=a(z,v+w)\bmod1\), because the discrepancy is integral. Also \(a(L_0 z,L_0 v)=a(z,v)\bmod1\) since \(L_0\equiv I\bmod2\). Summing \(a(z_{j+1},v_j)\) therefore gives \(a(z_0,(L_0^m-I)z_0)\bmod1\), exactly the inverse bare action with its comb parity sign in the cited proof. The actual action adds the sum of \(V_\tau\) from (H1)–(H2), which has Hölder exponent \(\log(5.8)/\log(3+2\sqrt2)>1/2\) on the bare torus. Its closed sum can be read in either direction. Thus write
\[
 A_m=\sum_{j=0}^{m-1}\mathfrak a(\sigma^j\omega_{\rm code})\pmod1
 \tag{D6}
\]
with a fixed local observable whose variation on a common symbolic radius \(q\ge2\) is at most \(C5^{-q/2}\). The same bound holds for \(\phi\) pulled to this code. In particular no equality of real phase lifts across different choices of winding is required.

For every fixed \(k>0\), the original phase obeys
\[
 \zeta(x)^k=c_{N,m,k}\,e(kN A_m)
                 \exp\big(i k\sum_{j=0}^{m-1}\theta_{h_N}(x_j)\big)
                   (1+O_k(e^{-c m})),\qquad h_N=(2\pi N)^{-1},
 \tag{D7}
\]
where \(e(t)=e^{2\pi i t}\), \(|c_{N,m,k}|=1\), and the subprincipal scalar argument has \(\|\theta_{h_N}\|_\infty\le C/N\), uniformly bounded \(C^{1/2}\) norm in physical coordinates. This is the real-\(h\) Gaussian input in the cited guarded-core proof. Alternatively the fixed continuous \(b\) and \(O_k(m/N^2)\) comparison of A §4 suffice with a mere \(o(1)\) error. On \(I\) the sum of arguments in (D7) is \(O_k(n/N)\); on its complement it differs between realizations with fixed \((V,e)\) by \(O_k(m5^{-d_0/2})\). The whole factor may therefore be frozen up to uniform \(o(1)\) on that group, but is **not** globally set to 1.

Choose by primitivity a bridge of a fixed number \(b_0\) of extra symbols from the last state of \(U\) back to its first, depending only on those endpoint states. Close \(U\) with it to an auxiliary periodic word of length \(\ell=n+b_0\). Denote its bare and physical roots by \(z\) and \(z'=\mathscr H z\), and its action with comb sign by \(A_\ell\). The difference \(A_m-A_\ell\pmod1\) has variation at most \(C m5^{-d_0/4}\) over all free words with fixed \((V,e)\). In fact outside \(I\) and on the auxiliary bridge all corresponding words agree to radius \(d_0-O(1)\). On the first and last halves of the fixed seams, near each join, the same statement with radius \(d_0/2-O(1)\) holds **within each system** as the middle varies. At every remaining free date the original and the reclosed word agree **with each other** to radius \(d_0/2-O(1)\), so their two local contributions already cancel up to this precision by (D6). The same argument applies to
\(\Phi_I(x)-S_\ell^+\phi(z')\), which is bounded by a fixed constant in absolute value by common-word distortion on \(I\) and the bounded bridge. In particular \(Nm 5^{-d_0/4}=o(1)\). Outside sums of \(\phi\) have vanishing variation as in §3. These estimates are uniform over all words including auxiliary seam choices.

For the auxiliary period and integer dimension \(kN\) let \(b_{kN,\ell}(z)\) denote the exact **plane** coefficient of A §3, and \(r_\ell(z)=\exp(-S_\ell^+\phi(z')/2)\). By the same per-step real Gaussian expansion, now at \(\ell=O(\log m)\to\infty\),
\[
 b_{kN,\ell}(z)\,r_\ell(z)
 =c_{kN,\ell}\,e(kN A_\ell)\, e^{-S_\ell^+\phi(z')}
       (1+O_k(\ell/N+e^{-c\ell})).
 \tag{D8}
\]
The bound follows by summing \(O(1/(kN))\) per-step phases and \(O(1/(kN)^2)\) real log errors and keeping the transverse relative error \(O(e^{-c\ell})\). It does not require the auxiliary period itself to be proportional to the auxiliary dimension. For an even \(kN\) the coefficient remains the plane one, not an identification with an odd-\(N\) quantum matrix. Its comb action still has the factor \(e(kN v_qv_p/2)\) by A §3. For negative \(k\) conjugate the comparisons.

Combining (D3), I (1), and (D6)–(D8) gives one scalar \(C_{V,e}\) per fixed group, independent of the free middle, such that
\[
  W_a(x)w(x)\zeta(x)^k
       =C_{V,e}\, b_{kN,\ell}(z)r_\ell(z)(1+o(1)),
 \qquad |C_{V,e}|\le C D_V ,
 \tag{D9}
\]
uniformly, where the \(o(1)\) is a complex relative error. Here
\[
 D_V=\sup_{x\,:\,V}
       \exp\!\left[-(m-B)P-\frac12\Phi_{V\setminus J}(x)
                                    -\Phi_J(x)\right],
 \qquad \sum_V D_V\le C.
 \tag{D10}
\]
The symbol \(V\) in the sums denotes its interval of dates. Indeed the positive part after weighting is precisely the displayed exterior exponential times \(e^{-\Phi_I(x)}(1+O(N^{-1}))\). Its ratio to \(e^{-S_\ell^+\phi(z')}\) has the bounded seam factor just estimated. Take the residual ratio at any one representative to define \(C_{V,e}\). To check the last inequality, split \(V\) into the two guards and the middle \(m-B\) dates, bounding each exponential by the corresponding Gibbs cylinder probability up to a constant: use the **area** law at each guard and the **half** law at the middle. Sum over all three words, dropping compatibility for this upper bound. The total weighted cost of the relative errors in (D9) is \(o(1)\) directly by §2 and positive summation, not an error per free word multiplied by a word count.

## 5. A short-period plane cap with two fixed seams

For each compatible \((V,e)\), as \(U\) varies with these fixed seams the resulting auxiliary periodic code words range over exactly the period-\(\ell\) words satisfying one **cyclic contiguous cylinder condition**. Read the word starting at offset \(n-d_0\) in the auxiliary system: its first \(2d_0+b_0\) symbols must be the last seam of \(U\), the chosen bridge, then the first seam of \(U\). This imposes all transitions needed to reattach \(V\), since the symbolic shift is one-step and the transition endpoints are fixed. The rest is unconstrained. This statement concerns labelled words, not bracelets or orbits modulo rotation.

In the bare torus, at that offset the cylinder is a single closed axis-parallel rectangle \(R_e\) in short eigenbasis lifts with uniformly bounded perimeter. This follows by the full-strip and unique translated transition construction of T §2. Away from the Markov boundaries, membership is equivalent to the cylinder condition; boundary terms can be ignored below at exponential cost. To see the latter explicitly, every bare periodic root is rational and a finite fixed set of irrational-slope boundary segments contains only finitely many rational points in all. Hence periodic roots having **some** iterate on those boundaries belong to the finite union of the orbits of those among the finitely many points which are periodic. A point admits at most four codes: at each finite symmetric refinement the closed rectangles meeting that point have disjoint interiors and each occupies at least one of the four adjacent open quadrants arbitrarily near it. The number of distinct centered words mapping the point is thus uniformly at most four, also in the limit. The resulting auxiliary weighted error is \(O(e^{-(H-10^{-59})\ell})\) per seam by (D8). This argument does not require the auxiliary period to preserve every boundary code.

Mollify the rectangle indicator on the bare torus at scale \(\rho=e^{-.1\ell}\), using a fixed compactly supported nonnegative smooth probability kernel in the standard coordinates, rescaled and periodized. The resulting \(g_e\) takes values in \([0,1]\), has Wiener norm \(O(\rho^{-2})\) by summing Fourier bounds for the mollifier, and differs from the original indicator only within distance \(O(\rho)\) of the edges. Precomposition with \(L_0^{n-d_0}\) preserves this Wiener norm. The bare group \(\mathcal F_\ell=\operatorname{Fix} L_0^\ell\) has separation \(\gtrsim e^{-H\ell/2}\): a smaller separation with sufficiently small constant would keep the two points within the expansivity threshold for every \(|j|\le\lceil\ell/2\rceil\), hence for all times. Packing disjoint balls at this scale bounds the number of roots near the edges by
\[
 C e^{H\ell}(\rho+e^{-H\ell/2}).
\]
The offset map permutes the group. By (D8) the corresponding smoothing error in the whole sum for a fixed seam is \(O(e^{-.099\ell})\).

By [physical_primitive_diagonal_phase_modulus_joint_20261208.md](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §2, (1),(5), \(r_\ell\) on this group extends to the bare torus as
\[
  \exp(-\ell H/2+S_\ell v),\qquad \|v\|_{\mathcal A}<10^{-3}.
\]
It is only the values on the group that matter; forward and backward sums agree there. Its ordinary Wiener norm is thus at most \(e^{-(H/2-.001)\ell}\). By the all-character plane cap (A5) for \(K=kN\) applied to its product with \(g_e\circ L_0^{n-d_0}\),
\[
 \left|\sum_{U\,:\,(V,e)}
          b_{kN,\ell}(z)r_\ell(z)\right|
 \le C_k\left[N e^{-(H/2-.001-.2)\ell}+e^{-.099\ell}\right].
 \tag{D11}
\]
Neither a positive Gibbs comparison of complex phases nor a sharp discontinuous Wiener bound was used. The auxiliary sum includes all free words, with no deletion or selection by a physical comparison test.

## 6. Summation and scope

The number of possible seam pairs \(e\) for any \(V\) is at most \(C e^{2H d_0}\), by the zero-potential Gibbs word estimate or the primitive transition matrix. Since \(2H\cdot20<71\), \(.099\cdot1024>101\), and \((H/2-.201)\cdot1024>690\), the right side of (D11) remains \(o(1)\) after multiplying by this seam count. Summing (D9) with the tests \(G_{V,e}(y)\), bounding by (D10)–(D11), and integrating the target proves uniformly for every \(a\)
\[
 \sup_{|G|\le1}
 \left|\mathbb E\{W_a(x)\zeta(x)^k G(\mathcal E,y)\}\right|=o(1).
\]
Average over \(a\) and apply (D4) and the uniform positive lower bound for \(c_m\) to obtain (D1). For a nontrivial joint harmonic use the coefficient in the first variable whenever it is nonzero, absorbing the second in \(G\); otherwise reverse the roles. Trigonometric approximation of the continuous phase test gives the assertion corresponding to (A2), and direct substitution gives (D2). Removal of imprimitive or identical-orbit roots costs exponentially little in the original positive normalized law as in I §1.

All estimates above use fixed positive gaps, albeit possibly extremely small at the literal coupling. With the uniform Hölder version of (D7) the error in (D1) is \(O_{\alpha,k}(m^{-\eta})\) for some \(\eta>0\) with the exponent chosen independently of a fixed \(k\). The properties of the tilt are crucial: replacing it by a post-selection on a rare visible event would not give (D4), and forgetting the leading action or its comb parity when reclosing would not give (D9). This theorem neither evaluates the trace-scale signed sum nor asserts the BGS eigenphase law.
