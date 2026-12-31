# The full signed synchronous Planck contact selects the actual periodic-root diagonal through logarithmic clocks

Let \(Q=\mathrm{Ad}\,U_N=U_N\otimes\bar U_N\) in the original odd zero-characteristic source, \(\tau=10^{-80}\). Use the genuine Gaussian Gram label relation \(b(x,y)=|\langle g_x,g_y\rangle|^2\), physical \(B=\sum b(x,y)E_x\otimes\bar E_y\), and \(T=(I-B)Q\), as in b74c239b. Let \(g\) be the actual ordinary pullback for \(Q\); its inverse or a fixed coordinate conjugacy gives the same real periodic-root weight
\[
 G_m=\sum_{g^m x=x}|\det(I-Dg^m(x))|^{-1}.
\]
All traces in this theorem are **ordinary unnormalized complex traces**. There are system-only constants \(C,c>0\) such that at \(1\le m\le c\log N\),
\[
 \operatorname{Tr}T^m-|\operatorname{Tr}U_N^m|^2
       =(2^{-m}-1)G_m+O(e^{Cm}N^{-1/2}).                             \tag{1}
\]
The same leading formula and error hold for the label-scalar-centered \(T_c=(I-B+I/N)Q\). Thus the *entire* two-shore complex Gabor path sum with the product of all synchronous no-contact factors is evaluated relative to the original pair at these clocks; no absolute word amplitudes or artificial decorrelation replace it. The error is absolute \(o(1)\) on reducing \(c\) if needed. The previously established classical weighted periodic theorem (T) gives \(G_m=1+O(e^{-c_0m})\) for the actual map. In particular along **every** \(m\to\infty\) in this small logarithmic corridor the full signed trace response tends to \(-1\). On the orthogonal complement of the physical Bell line the response instead equals
\[
 (2^{-m}-1)(G_m-1)+O(e^{Cm}N^{-1/2}),                               \tag{2}
\]
for either physical mark; it tends to zero on all these diverging clocks. The label covariance floor \(1/N\) and this one spectral Bell line are two distinct subtractions.

The finite-clock centered residue need not vanish: at clock \(1\), even after **both** subtractions, the native limiting open-minus-closed trace is strictly between \(-16\tau\) and \(-15\tau\). More precisely it is \(-5\pi\tau+O(10^{13}\tau^2)\), with a literal error bound in §4. The comparison is an actual infinite-dimension limit at the fixed physical kick; it is not a double-precision resolution of \(10^{-80}\). Neither divergence of \(m\) up to \(c\log N\) nor a nonzero fixed-clock response determines the unmarked signed Heisenberg band, Sine2, or a full BGS result.

## 1. High-order genuine Egorov at the Planck contact, in unscaled trace norm

Embed the physical unit HS Weyls \(W_d/\sqrt N\) as centered torus Fourier modes \(e_d\) in \(L^2(\mathbb T^2)\) and extend \(Q\) as identity outside its finite cell, as in b74c239b. Write \(C f(x)=f(g(x))\), \(V_R(v)e_d=v(d/R)e_d,\ R=\sqrt N\), for smooth Schwartz \(v\). By b74c239b §1 the native \(B\) differs in trace norm by \(O(N^2e^{-cN})\) from the physical centered-cell multiplier of \(v=b_0,\ b_0(\zeta)=\frac12e^{-\pi|\zeta|^2/2}\). Replacing its extension by the full \(V_R(b_0)\) also costs exponentially little. All subsequent marked traces contain at least one such multiplier; the empty word always stays \(\operatorname{Tr}Q^m=|\operatorname{Tr}U_N^m|^2\) in the *finite physical space*.

We require absolute \(o(1)\) in trace, not just \(o(N)\) as in the marked resonance law. For fixed truncation order \(H=3\) and each \(a\ge1\) there exist ordinary finite-order differential operators \(P_{a,h}\), \(0\le h\le H\), with \(P_{a,0}=I,\ \mathrm{ord}\,P_{a,h}\le3h\), fixed coefficients and derivatives of every prescribed fixed order bounded by \(C e^{Ca}\) (constants can depend on that order), such that
\[
 \left\|\left[\widetilde Q^{\,a}-
 \sum_{h=0}^H N^{-2h}P_{a,h} C^a\right]V_R(v)\right\|_1
    \le C_v e^{Ca}N^{-1}.                                           \tag{3}
\]
The differential expressions are applied to the smoothing multiplier on their right. There is no global trace-norm Egorov for the unmarked \(Q^a\).

Here are details. In the exact ordinary torus Weyl calculus the conjugation kick generator on symbols is the finite sum over physical Fourier labels \(u\) of shifts \(d\mapsto d+u\), times constants and \(N\sin(\pi\omega(u,d)/N)\); its matching first term is the actual Hamiltonian transport generator \({\cal L}_0\) of TRACE2218/2484. The physical coefficient and sign are kept in every Taylor term. Expanding the sine yields differential operators \({\cal L}_{2h}\) of order \(2h+1\), with smooth finite-frequency coefficients: the polynomial in \(d\) times the label shift is precisely a derivative of the Fourier mode followed by the character \(e_u\). The remainder after \(h=h_0\) is bounded in normalized physical HS by
\[
 C N^{-2h_0-2}\big(\|f\|_{H^{2h_0+3}}
          +N^{-\ell}\|f\|_{H^{2h_0+3+\ell}}\big)
\]
for a fixed large integer \(\ell\), say \(10\). Indeed \(|\sin z-\sum_{h\le h_0}(-1)^h z^{2h+1}/(2h+1)!|\le C_{h_0}|z|^{2h_0+3}\) for all real \(z\), the actual symbol has finite support, and alias classes are summed by Cauchy with inverse weights as in TRACE2484 §1. The computation is on ordinary integer labels *before* folding at the physical boundary.

During each kick solve the triangular hierarchy
\(\dot f_h={\cal L}_0 f_h+\sum_{j=1}^h{\cal L}_{2j} f_{h-j}\), starting initially from \(f_0=f,\ f_{h>0}=0\); at the bare factor apply its exact linear pullback to all \(f_h\). Characteristics and integration show that after \(a\) full dates, or any intermediate kick prefix, \(f_h=P_{a,h} C^a f\) with the corresponding prefix in place of \(C^a\). Indeed there are at most \(h\) derivative insertions of total order \(\sum(2j+1)\le3h\). Conjugating fixed derivatives by the smooth prefix gives smooth coefficients. Every fixed \(C^s\) norm of forward and inverse prefixes is \(O_s(e^{C_s a})\); at most \(H\) insertions and \(O_H((1+a)^H)\) choices of dates give the indicated exponential coefficient bounds, not a differentiation order increasing with \(a\). On input \(e_d\) this gives \(\|f_h\|_{H^s}\le C e^{Ca}(1+|d|)^{s+3h}\). Substituting the finite sum \(\sum_{h\le H}N^{-2h}f_h\) in the genuine finite generator, take the sine remainder for each individual \(h\) only beyond order \(H-h\). The uncancelled HS cost is then
\[
 C e^{Ca} N^{-2H-2}(1+|d|)^{3H+3}
       [1+((1+|d|)/N)^\ell].
\]
The exact finite kick evolution is unitary in HS. Duhamel and exact bare covariance telescope this error over all dates (a multiplicative \(a\) is absorbed). Finally replacing every quantized \(f_h\) by its embedded continuum vector costs \(C e^{Ca}((1+|d|)/N)^\ell\sum_{h\le H}N^{-2h}(1+|d|)^{3h}\), by the same weighted inside-residue Cauchy bound for its Fourier tail above \(N/3\), since retained lower modes have no alias. These estimates apply on the centered finite cell. Outside it the rapidly decreasing weights \(v(d/R)\) cover even the fixed polynomial growth of the differential approximant and the identity extension. Sum the resulting column errors times \(|v(d/R)|\) to obtain the trace-norm bound, since the trace norm of a single column operator is its Hilbert norm. At \(R=\sqrt N\), the main sum is \(O(e^{Ca} R^2 (R^3/N^2)^{H+1})=O(e^{Ca}/N)\); the alias terms with \(\ell=10\) are smaller. This proves (3). The proof also gives \(o(1)\) at any fixed polynomial scale \(1\ll R\le N^{2/3-\delta}\) by increasing the fixed truncation order and alias order in terms of \(\delta>0\). The marked formula below uses the genuine \(R=\sqrt N\).

## 2. A joint cyclic defect covering, with constants only exponential in elapsed time

For any prescribed \(p\ge1\), positive intervals \(a_i\), \(m=\sum a_i\), set \(x_{p+1}=x_1\) and
\[
 H_i(x_1,\ldots,x_p)=g^{a_i}(x_i)-x_{i+1}\quad\text{on }\mathbb T^2.
\]
At every point of the *whole product torus*, block elimination of the cyclic system \(Dg^{a_i}(x_i)v_i-v_{i+1}=w_i\) gives
\[
 |\det DH|=|\det(A_p\cdots A_1-I)|,\qquad A_i=Dg^{a_i}(x_i).
\]
For \(p=1\) this is immediate; for larger \(p\) successively eliminate \(v_2,\ldots,v_p\) with diagonal pivots \(-I_2\), all of determinant one in modulus. The matrices in this cyclic product need not come from one closed orbit. Nevertheless the actual common positive cone of TRACE2218 §3 applies to *arbitrary* one-date positions. Its expanding component gains at least five at each date, and \(A_p\cdots A_1\) has a positive eigenline in that cone (fixed slope by the interval intermediate-value theorem); its other eigenvalue is reciprocal by area preservation. Thus \(|\det DH|\ge(1-1/5)^2 5^m\) globally. The joint map is a smooth finite covering, with unsigned number of sheets \(|\det(S_0^m-I)|\le \Lambda^m\) from its linear block-cyclic homology (the native bare \(S_0\) has eigenvalues \(\Lambda=3+2\sqrt2,\Lambda^{-1}\)). This applies in the ordinary pullback gauge/homology to every positive elapsed date, not to an arbitrary net cancellation using forward/inverse intervals.

Let \({\cal J}(y)=\sum_{H(x)=y}|\det DH(x)|^{-1}\) be the density pushed forward from unit product area. It is smooth, \({\cal J}(0)=G_m\), and
\[
 \sup_y{\cal J}(y)\le e^{Cm},\qquad \sup_{i,y}|\partial_{y_i}{\cal J}(y)|\le C e^{Cm}.                 \tag{4}
\]
For the latter bound differentiate locally on each covering branch, using only two-dimensional factors even as \(p\) grows. Vary one \(y_i\) by a unit tangent; the cyclic solve above gives all \(v_j\) of norm \(O(e^{Cm})\), since products of consecutive \(A_i\)'s have norm \(O(e^{Cm})\) and \(\|(A_p\cdots A_1-I)^{-1}\|\le Ce^{Cm}\) by its two-dimensional adjugate and the determinant lower bound. Products remain exponential *in the sum of the durations*, since \(\|Dg^{a_i}\|+\|D^2g^{a_i}\|\le C e^{C a_i}\), and \(p\le m\). Differentiating the two-dimensional monodromy and its determinant therefore costs \(O(e^{Cm})\), including the sum of the \(p\) terms, and the same is true of its inverse determinant. Summing the at most \(\Lambda^m\) branches proves (4). In particular \(|{\cal J}(y)-{\cal J}(0)|\le Ce^{Cm}\sum_i{\rm dist}(y_i,0)\), by following consecutive geodesics in the product. This uniform bound on the joint cyclic geometry is essential for the log clock statement.

## 3. Absolute trace after inserting genuine Planck multipliers

Consider a cyclic word \(\operatorname{Tr}\prod_{i=1}^{p} Q^{a_i} V_N(v_i)\) for any uniformly bounded fixed set of Schwartz profiles (including all \(v_i=b_0\)). Here \(V_N(v)\) is the restricted original diagonal multiplier. By (3) and telescoping, all its factors may be replaced in the unscaled trace by the corrected classical ones at total error \(O(e^{Cm}/N)\). Indeed the exact marked factors have uniformly bounded norm and each corrected marked factor has norm \(O(e^{Ca_i})\) either by (3) or by its smooth kernels. All exponential costs multiply to at most \(e^{Cm}\). Unlike the original closed trace, the marked product is trace class in the infinite embedding.

The leading classical kernels \(C^{a_i} V_R(v_i)\) on the ring are \(R^2\sum_z\check v_i(R(H_i+z))\), using the Fourier convention of b74c239b. By (4) and the elementary change of variables for the covering, their product trace equals
\[
 {\cal J}(0)\prod_i v_i(0)+O(e^{Cm}/R).
\]
Indeed each kernel has integral \(v_i(0)\), absolute integral bounded by a fixed constant, and absolute first circular distance moment \(O(1/R)\). Insert the joint density, subtract its value at zero, and apply (4) and these moments. This argument requires no positivity of an individual Fourier inverse or of a signed path amplitude.

A correction of positive order \(h\) in one factor differentiates this graph kernel at the output point with a smooth coefficient. By the chain rule, the bounds on the coefficients and derivatives of \(g^{a_i}\), its absolute value is bounded by
\[
 e^{Ca_i}(R^3/N^2)^h R^2\sum_z (1+R|H_i+z|)^{-5}
\]
after fixing sufficiently many Schwartz seminorms, since at most \(3h\) derivatives hit the kernel. For \(h=0\) the same envelope without its small power is valid. For the trace product integrate these envelopes using the *same* joint covering and \(\sup{\cal J}\) from (4); the normalized periodic tails have bounded \(L^1\) norm per factor. There are at most \((H+1)^p\le e^{Cm}\) terms, so every term containing a correction contributes in aggregate \(O(e^{Cm} R^3/N^2)\). The infinity-space trace here is given by the diagonal integral of the product of smooth localized kernels, justified by their rapid Fourier summability. We have proved the absolute unnormalized marked-word law
\[
 \operatorname{Tr}\!\prod_i Q^{a_i}V_N(v_i)
    =G_m\prod_i v_i(0)+O(e^{Cm}/\sqrt N) .                            \tag{5}
\]
This holds for all positive clock calendars, not just consecutive marks. Neither an isolated marked-root stationary approximation nor cancellation of individual Gabor word amplitudes was assumed.

Now expand the \(2^m\) choices in \(\operatorname{Tr}[(I-B)Q]^m\) and combine all terms with at least one mark via (5). The original true Gram eigenvalue error and \(2^m\) terms are absorbed by the same exponential constant. Summing their scalar leading weights gives \([(1-b_0(0))^m-1]G_m\), proving (1). For \(T_c=(1+1/N)Q-BQ\) the new marked leading term is \([(1+1/N-b_0(0))^m-(1+1/N)^m]G_m\); it differs by \(O(e^{Cm}/N)\) from the one in (1). Its unmarked term changes by \([(1+1/N)^m-1]\operatorname{Tr}Q^m=O(e^{Cm}/N)\) using TRACE2218's genuine short-time \(O(e^{Cm})\) unnormalized physical trace. The Bell line reduces for both factors, \(b_N(0)=1/2+O(e^{-cN})\); its own exact scalar change is \((1-b_N(0))^m-1\) or \((1+1/N-b_N(0))^m-1\), proving (2). The area-weighted periodic theorem (T) in weighted_periodic_equidistribution.md, SHA fcd2a0e67ef02b74faf31d8712c89a81f13269eea6779c44ff06b7976475ed60 (also restated TRACE1249 §1), explicitly gives \(G_m=1+O(e^{-c_0m})\) for the actual fixed map in either inverse convention. Choose the coefficient in the quantum log corridor so the absolute quantum errors vanish. This proves both asserted diverging-clock limits. This is the identical **synchronously rooted** fixed-point contribution; it is not the whole multiplicity-matched primitive diagonal of a Heisenberg-time orbit-pair formula.

## 4. A nonzero unaveraged one-clock centered response at the literal kick

For this calculation use the equivalent physical map convention in TRACE765 §A: \(F_t=C_t L,\ L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(C_t\) the torus flow of \(X=-J\nabla g_0/(2\pi),\ J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\); here \(g_0\) is its exact physical Hamiltonian, not the pullback map denoted \(g\) above. Reflection/conjugacy does not change fixed-point determinants, and inversion at a fixed point preserves their absolute values since \(\det DF_t=1\). The four bare fixed points are the half-grid \(p\in\{0,1/2\}^2\), since \(L-I\) is twice an integer unimodular matrix. The exact finite coefficient list satisfies \(\sum|(g_0)_d|<2,\ |d|<10\), whence \(\|D^jX\|\le10^{2j+2}\) in Euclidean operator norm for \(0\le j\le2\). For \(0\le t\le10^{-40}\), the variational equation gives \(\|DC_t-I\|\le2\cdot10^4t,\ |C_t(y)-y|\le100t\) on lifts. For each bare lift \(p\), the strict contraction
\[
 x\mapsto p-(L-I)^{-1}(C_t(Lx)-Lx)
\]
produces its unique perturbed fixed root with the same winding and \(|x_t-p|\le300t\), since \(\|(L-I)^{-1}\|<3,\ \|L\|<7\). The lifted correction is periodic, and the four winding classes exhaust the fixed roots. For \(y=Lx_t\), the flow point \(C_s(y)\) remains within \(2200t\), modulo the appropriate lift, of \(p\) for \(0\le s\le t\). Integrate \(DX(C_s y) DC_s(y)\) in the variational equation and use \(\|D^2X\|\le10^6\) to get
\[
 \|DC_t(Lx_t)-I-tDX(p)\|\le5\cdot10^9 t^2,\quad
 |\operatorname{tr}DF_t(x_t)-6-t\,\operatorname{tr}(DX(p)L)|\le10^{11}t^2.
\]
Also \(|\operatorname{tr}DF_t-6|\le3\cdot10^5t\). Hence the denominator is \(\operatorname{tr}DF_t-2>0\) and \(1/(4+x)=1/4-x/16+x^2/[16(4+x)]\) bounds the sum of all four reciprocal remainders by \(10^{13}t^2\).

It remains to evaluate the first-order coefficient. The exact model is
\(g_0(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100+r(q+1/2)\cos(2\pi p-\alpha_0)/100-1/10\), \(r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q))\). Averaging the Hessian over the four half-grid points retains only even-even Fourier labels. The \(p\)-dependent terms vanish; the odd sine component in \(q\) cancels; the only nonconstant surviving real coefficients are \(-1/40\) at \(u=\pm6,\pm8\). Therefore the average Hessian is \({\rm diag}(20\pi^2,0)\); the average \(DX\) is \(\left(\begin{smallmatrix}0&0\\10\pi&0\end{smallmatrix}\right)\), and \(\mathrm{average}_p\,\mathrm{tr}(DX(p)L)=-40\pi\). Consequently
\[
 |G_1(t)-1-10\pi t|\le10^{13}t^2,\qquad 0\le t\le10^{-40}.
\]
In (2) at \(m=1\) the coefficient multiplying \(G_1-1\) is \(-1/2\). At the literal positive \(t=10^{-80}\), the indicated strict negative interval follows. An unperturbed or purely linear cat comparator would give zero instead.

**Direct sources.** TRACE765 §A exact physical symbol/flow; TRACE2218 §§2–3 signed ordinary quantization, time-uniform shared cone and actual trace; TRACE2484 §1 for the prior first cubic HS derivation (higher-order trace-ideal hierarchy proved here); b74c239b for exact actual Gram multiplier and the distinct floor/Bell operations; the repository's existing actual weighted-periodic theorem (T)/TRACE1249. No use of native BGS, pointwise Heisenberg trace control, or chaos assumptions not present for this map.
