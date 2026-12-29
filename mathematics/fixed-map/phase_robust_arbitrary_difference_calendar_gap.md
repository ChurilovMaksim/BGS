# Phase-robust Heisenberg gap on arbitrary relative-offset calendars and signed all-distinct marked histories

**Registry:** BGS-TRACE-1912. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Phase-robust native norm-gap theorem.** This strengthens the equal-offset monitor of TRACE1909 and its critical-cutoff companion to arbitrary independently prescribed relative-offset eigenspaces at every time. Consequently exponentially many possible individual entire block records can be coherently summed when their relative record is prescribed, including genuinely unequal (and all-distinct) blocks, rather than only when their two records coincide. No full unmarked pin, arbitrary relative-record union or BGS conclusion is asserted.

Use the unchanged literal odd-dimensional native operator \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), on \(\mathcal K=\{X:\operatorname{Tr}X=0\}\) in ordinary or normalized Hilbert--Schmidt norm (all operator estimates are homogeneous). Let \(Q=\operatorname{Ad}U_N\), \(V=Q\otimes Q\), and let \(P_c\) be the actual offset projections on \(\mathcal K\) used in TRACE483/1893/1909. For relative offset \(a\in\mathbb Z/N\), put
\[
 P^{(a)}=\sum_{c\in\mathbb Z/N} P_c\otimes P_{c+a},\qquad
 D_0=Z\otimes Z^{-1},\quad D_{-j}=(U_N\otimes U_N)^{-j}D_0(U_N\otimes U_N)^j.
\]
Thus \(P^{(a)}\) is the eigenspace projector for \(\operatorname{Ad}D_0\) of eigenvalue \(e_N(a)\): on the matrix unit \(E_{x,x+c}\), \(\operatorname{Ad} Z\) has eigenvalue \(e_N(-c)\). All projectors here preserve the two one-copy traceless spaces. There is a fixed map-dependent constant \(c_0>0\) such that, uniformly for **every** \(a,b,c\in\mathbb Z/N\) and all sufficiently large odd N,
\[
 \boxed{\|P^{(c)} V P^{(b)} V P^{(a)}\|_{\mathcal K\otimes\mathcal K}
                       \le 1-c_0N^{-2/3}.} \tag{1}
\]
This is a norm estimate for the actual two transitions, with no stationarity assumption on the chosen observation phases. The proof retains the semiclassical comparison of TRACE1909, while replacing its classical Poincaré and primitive quantum-defect reconstruction by phase-insensitive versions. Both replacements are necessary: merely commuting exactly with \(D_0\) was not true in a general translated offset sector.

## 1. Quantum phase-insensitive reconstruction

For a matrix \(X\) with \(\operatorname{Ad}D_0 X=z_0 X\), \(|z_0|=1\), and arbitrary \(|z_1|=|z_2|=1\), set
\[
 e_X=\max_{j=1,2}\|\operatorname{Ad}D_{-j}X-z_j X\|_{\rm HS}.
\]
We prove, with an absolute constant for the literal map,
\[
 M_X:=\max_{\text{four primitive one-shore Weyls }W_i}\|[X,W_i]\|_{\rm HS}
                         \le 10^{90}e_X. \tag{2}
\]
The numerical constant is deliberately generous and not optimized. The previous direct backward stripe proof TRACE1907, §§1–2, supplies the literal two stripped matrices, exact first jets, and the weighted algebra bounds. We explain exactly how to change the anchor operations, since the phase problem would otherwise invalidate the earlier formula.

Take \(w=S^{-1}v_0=(-4,3),\ w_2=S^{-2}v_0=(-24,17),\ v_0=(0,1),\ C_u=W_u\otimes W_{-u}\) and the existing stripe projection \(\mathcal P_s\) on labels \(a_1-a_2=s\), given by the unitary Fourier average of \(\operatorname{Ad}D_0\). With analytic kick variable t, write \(D_{-j}(t)=B_j(t)C_{w_j}\), \(w_1=w,w_2=w_2\). The earlier exact Weyl-series proof gives, at radius .05, \(\|B_j(t)-I\|_{.05}\le2C|t|\), \(C=10^{17}\), on \(|t|\le R=10^{-24}\), uniformly in N. Define **separate own anchors**
\[
 E_j(t)=\mathcal P_{2(w_j)_a}D_{-j}(t)=L_j(t) C_{w_j},\qquad L_j=\mathcal P_0 B_j. 
\]
Both are invertible, since \(\|L_j-I\|\le2C|t|<1/2\), and their evaluated inverse norms are at most 2. At every nonzero stripe \(s\) use the actual operators
\[
 T_{j,s}(t)=t^{-1}(\mathcal P_{2(w_j)_a+s}D_{-j}(t)) E_j(t)^{-1}
           =t^{-1}(\mathcal P_s B_j(t))L_j(t)^{-1}. \tag{3}
\]
These are holomorphic at t=0, with \(T_{j,s}(0)=\mathcal P_s B'_j(0)\) and uniform radius-.05 norm \(\le4C\) on the disk. Thus the same first-jet selectors of TRACE1907 §2 hold, without any D0/D−1/D−2 combined phase relation: Cauchy's bound from the disk gives \(\|T_{j,s}(\tau)-T_{j,s}(0)\|_{.05}\le 8C\tau/R<10^{-37}\). There is no need for the first derivative of \(L_2\) to vanish; a nonzero stripe starts with zero at t=0, so its inverse correction contributes no first jet. The finite-N first-jet error \(<10^{12}/N\) and normalized mode/separation costs \(<10^3\) in the earlier source show, for sufficiently large N, that the five extracted actual operators approximate at radius .05 within \(10^{-33}\) the same five ideals
\[
 H_1=x+r y,\quad H_2=x^2-y^2,\quad H_7=x^7+y^7,
 \quad x=W_w\otimes I,\quad y=I\otimes W_{-w},\quad r=(99+20i)/101,
\]
\[
 W_{k_*}\otimes I,\quad I\otimes W_{-k_*},\qquad k_*=(7,-5). \tag{4}
\]
For specificity the position modes arise from \(T_{2,-4b}, b=1,2,7\); the two mixed modes from \(T_{1,7},T_{2,7}\) by the same two independent linear equations as TRACE1907 §2 (ratio separation 8/5). The original backward first-jet computation of the signed coefficients and distinct transformed supports is unchanged because (3)'s first jet equals precisely the same nonzero stripe of \(B'_j\).

**Removal of twist phases in every generator defect.** Write \(\theta_j=z_j^{-1}\), so \(\|XD_{-j}-\theta_j D_{-j}X\|_{\rm HS}\le e_X\). If \(A=\operatorname{Ad}D_0^t O\), direct use of \(\operatorname{Ad}D_0 X=z_0 X\) gives
\[
 XA-\theta_j AX=z_0^{-t}\operatorname{Ad}D_0^t(XO-\theta_j OX).
\]
Therefore every stripe projection of \(D_{-j}\) has its own \(\theta_j\)-twisted defect at most \(e_X\), independent of z0 and stripe. If E is its invertible anchor, \(XE^{-1}-\theta_j^{-1}E^{-1}X=-\theta_j^{-1}E^{-1}(XE-\theta_j EX)E^{-1}\), giving inverse twisted defect at most \(4e_X\). Multiplying these two equations, the phases cancel: for a stripe numerator B, \([X,BE^{-1}]=(XB-\theta_j BX)E^{-1}+\theta_j B(XE^{-1}-\theta_j^{-1}E^{-1}X)\). Evaluated \(\|B\|\le1\). Thus every ratio in (3) at literal τ has **ordinary** commutator defect at most \(6e_X/\tau\), and each of the five normalized/separated actual operators at most \(10^{85}e_X\). In passing to (4), a tensor Weyl of integral label k is a scalar times a word of length \(|k|_1\) in four primitive Weyls and inverses, and \(\|[X,W_k]\|\le |k|_1M_X\). The radius-.05 approximation thus gives all five ordinary ideal defects at most
\[
                  B_X=10^{85}e_X+10^{-31}M_X . \tag{5}
\]
No approximate ordinary commutation with \(D_0\) or bare \(C_w\) has been inferred from its projective observation.

**Uniform joint-position separation without the product anchor.** For unit-circle numbers \(x,y,x',y'\), put \(X_1=x,X_2=x',Y_1=r y,Y_2=r y'\). Let \(d=|X_1-X_2|\), \(\varepsilon=|(X_1+Y_1)-(X_2+Y_2)|\), and write \(\Delta_j=H_j(x,y)-H_j(x',y')\). We show
\[
 \max(|x-x'|,|y-y'|)\le1001\max_{j=1,2,7}|\Delta_j|. \tag{6}
\]
If d=0 this follows from \(\Delta_1\). Otherwise set \(u=(X_1-X_2)/d\) and \(\rho=.001\), and suppose \(|\Delta_j|<\rho d\) for all three j. Then \(\varepsilon<\rho d\). Write \(X_1+X_2=i u A\), A real (unit-circle endpoints imply perpendicular sum and difference). Write \(Y_1+Y_2=u(a+iB)\) with a,B real. Since \(Y_1-Y_2=-du+\varepsilon'\), \(|\varepsilon'|=\varepsilon\), orthogonality also gives \(|a|\le 2\varepsilon/d<2\rho\). The second difference factors as
\[
 \Delta_2=(X_1-X_2)[(X_1+X_2)+r^{-2}(Y_1+Y_2)]-r^{-2}\varepsilon'(Y_1+Y_2).
\]
Hence \(|A+r^{-2}B|<5\rho\). Because \(|\Im r^{-2}|=3960/10201>.38\), \(|B|<14\rho\), \(|A|<19\rho\), so \(|X_1+X_2|<19\rho\), \(|Y_1+Y_2|<16\rho\) and \(|X_1+Y_1|<18.5\rho\) using \(2(X_1+Y_1)=\varepsilon'+(X_1+X_2)+(Y_1+Y_2)\). Compare
\[
 \Delta_7=X_1^7-X_2^7+r^{-7}(Y_1^7-Y_2^7)
\]
to \(2(1-r^{-7})X_1^7\). The difference is bounded by \(7(19+16)\rho+14(18.5)\rho=504\rho\), by telescoping the seventh powers against the antipodes. The exact native phase \(r^{-7}=(18712692999099-105567879836140i)/107213535210701\) has \(|1-r^{-7}|>1\). Thus \(|\Delta_7|>2-.504>1\), contradicting \(\rho d\le .002\). This proves \(d\le1000\max_j|\Delta_j|\), and \(|y-y'|=|Y_1-Y_2|\le d+\varepsilon\) proves (6). In particular no condition on \(xy\) or \(x'y'\) was used.

The commuting unitaries x,y in (4) have a common orthonormal eigenbasis; apply (6) to every matrix entry of X in that basis. Taking Hilbert--Schmidt norms gives \(\max(\|[X,x]\|,\|[X,y]\|)\le1001(\sum_{j=1,2,7}\|[X,H_j]\|^2)^{1/2}<2000 B_X\). Together with the isolated mixed Weyls and the exact fixed integral reconstruction \(5w+3k_*=(1,0)\), \(7w+4k_*=(0,1)\) (TRACE1907 §4), the telescoping word norms give \(M_X\le 20000 B_X\). Absorb the \(10^{-31}\) term in (5), proving the conservative (2). The proof works for arbitrary complex X, including taking adjoints of Weyl powers: inverse defects have equal norm by unitary multiplication. It does not need X Hermitian.

## 2. Classical phase-insensitive all-power coercivity

Use exactly the three classical period-one observation groups \(G_0^s,G_1^s,G_2^s\) and their Hamiltonian fields \(Z_{\theta_j}\) from TRACE1909 §§1–2, on \(\mathbb T^4\). Define for any \(F\in L^2\)
\[
 \delta_{\rm pr}(F)=\max_{j=0,1,2}\sup_{s\in[0,1]}\inf_{|\zeta|=1}\|G_j^sF-\zeta F\|_2 .
\]
There is a fixed \(c_{\rm pr}>0\) with
\[
        \delta_{\rm pr}(F)\ge c_{\rm pr}\|F-\textstyle\int F\|_2 . \tag{7}
\]
This holds without any continuity or character condition on the minimizing scalar phases. Indeed for each \(i=1,2\), \(t\in[0,1]\), use the actual volume-preserving group commutator family
\[
 C_{i,t}(s)=G_0^t G_i^s G_0^{-t}G_i^{-s}.
\]
Each displaces F by at most \(4\delta_{\rm pr}(F)\): pick approximate minimizing unit scalars for the two forward powers, use their conjugate phases for the inverses by unitarity, telescope the four products, whose scalar product is exactly one. This remains true for negative s by period one. These commutator families need not themselves be one-parameter groups; they are smooth in s near zero, their derivative there is the transported vector field minus the original field (up to the harmless pullback order convention),
\[
                   Y_{i,t}=G_0^t Z_{\theta_i}G_0^{-t}-Z_{\theta_i}.
\]
We now show their real pointwise span is all tangent space. In every nonzero stripe s, averaging against \(e^{2\pi i s t}\) eliminates the subtracted constant-in-t field, producing exactly the stripe Hamiltonian derivatives of TRACE1909 §2. Hence their complex linear combinations include approximations, with uniform field error \(<10^{-44}\) and exactly the same normalization as that source, to the two isolated mixed characters of (4) and the two position characters \(H_1,H_2\) in their classical forms (using \(x=e^{2\pi i w\cdot z_1},y=e^{-2\pi i w\cdot z_2}\)). This step was precisely why we used only nonzero stripes as in (3); no bare anchor field is needed now.

If a real unit covector ξ annihilates all these transported-minus-original real fields at a point, the two mixed modes give \(|\xi_1(Jk_*)|, |\xi_2(-Jk_*)|<\epsilon\), with \(\epsilon=10^{-40}\) as in TRACE1909. Put real \(a=\xi_1(Jw),b=\xi_2(-Jw)\). Then \(|a x+b r y|<\epsilon\), \(|a x^2-b y^2|<\epsilon\) (the second gradient's extra factor of two only improves this generous bound). If \(|a|>100\epsilon\), set \(v=b/a\in\mathbb R, p=y/x\), and \(\eta=\epsilon/|a|<.01\). The first inequality implies \(\big||v|-1\big|<\eta\), and \(|p+\operatorname{sgn}(v)r^{-1}|<2\eta/(1-\eta)<.021\). The second implies \(|1-vp^2|<\eta\). It follows by two-power telescoping that \(|1-\operatorname{sgn}(v)r^{-2}|<.01+.01+.042=.062\). But for either sign this modulus is at least \(|\Im r^{-2}|>.38\), a contradiction. Thus \(|a|\le100\epsilon, |b|\le101\epsilon\). Together with the mixed estimates and fixed integral reconstruction of the primitive labels, every Euclidean covector coordinate is \(<1500\epsilon\), impossible for norm one. The pointwise real span is full. As in TRACE1909 compactness selects finitely many of the fields \(Y_{i,t}\) that span everywhere.

Reuse the local covering/Poincaré argument of TRACE1909 §3 with the smooth commutator families \(C_{i,t}(s)\) in place of the old field flows. For precision, products of four such families (four independent durations) have derivative in their duration vector at zero given by the four selected fields. Compactness gives a finite list of four-tuples, one good tuple at every point with smallest singular value uniformly positive. Uniform derivative continuity on a small parameter ball around zero gives injectivity and image containing a fixed-radius ball around the initial point by the same contraction mapping argument already proved there. The change-of-variable Jacobian is uniformly bounded above. Hence averaging the parameter balls and all tuples gives a kernel dominating a fixed positive multiple of Lebesgue measure on this neighborhood. Each composition is volume-preserving, and displaces F by at most \(16\delta_{\rm pr}(F)\). Integrating the squared displacement controls the centered L2 norm by the same uniform translation-box Parseval multiplier from TRACE1909 §3. Only smooth parameter families with the stated derivative and volume preservation were required for that argument, not their group law. This proves (7) for arbitrary L2 F and arbitrary independent phases.

## 3. Uniform arbitrary-calendar gap at critical cutoff

For a unit X in the range of \(P^{(a)}\), let \(Y_1=P^{(b)}VX\), \(Y_2=P^{(c)} VY_1\), and \(\ell_1=\|VX-Y_1\|\), \(\ell_2=\|VY_1-Y_2\|\). Orthogonal-projection Pythagoras gives squared loss \(L=1-\|Y_2\|^2=\ell_1^2+\ell_2^2\), and \(\|V^2X-Y_2\|\le\ell_1+\ell_2\). Set \(a_0=a,a_1=b,a_2=c\) just in this paragraph. Because \(Y_1,Y_2\) are exact eigenspace observations, for every integer power n we have
\[
 \|\operatorname{Ad}(D_{-j}^n)X-e_N(n a_j)X\|
         \le 2(\ell_1+\ell_2)\le2\sqrt{2L},\qquad j=0,1,2. \tag{8}
\]
For j=0 the defect is exactly zero; for j=1,2 compare \(V^jX\) to \(Y_j\) and then conjugate back. This is uniform in n and does **not** telescope a one-generator phase error n times. In particular (2) applies with phase eigenvalues of (8) at n=1, giving \(M_X\le C\sqrt L\).

Expand in the actual orthonormal centered tensor Weyl basis, let \(X_{>K}\) denote the tail \(|k|_\infty>K\). The primitive multiplier argument of TRACE1909 (12) then gives
\[
                  \|X_{>K}\|\le C_* (N/K)\sqrt L. \tag{9}
\]
For the centered low-frequency polynomial F, \(Q_NF=X-X_{>K}\), mean zero since X is orthogonal to the scalar, \(\|F\|_2=(1-\|X_{>K}\|^2)^{1/2}\). The existing exact low-frequency Egorov estimate (TRACE1909 (6),(9),(10)) carries over to arbitrary scalar phases, since all errors and Sobolev/alias bounds use a triangle inequality and a unit scalar leaves a norm unchanged. Explicitly at time n/N compare \(G_j^{n/N}F- e_N(n a_j)F\) instead of \(G_j^{n/N}F-F\), apply alias comparison to that difference (its \(H^3\) bound unchanged), and use the same time-grid continuity of \(G_j^s F\) choosing the nearest grid time, retaining that grid time's scalar as the candidate phase. No continuity of phases as a function of s is required. Thus (8) and the tail triangle inequality give
\[
 \delta_{\rm pr}(F)\le 2\sqrt{2L}+2\|X_{>K}\|
          +C\big(N^{-2}K^3+(K/N)^3+K/N\big)\|F\|_2. \tag{10}
\]
Choose critical cutoff \(K=\lfloor\epsilon_0 N^{2/3}\rfloor\), fixed \(\epsilon_0>0\) sufficiently small that \(C\epsilon_0^3<c_{\rm pr}/16\). If \(L<\lambda_0 N^{-2/3}\), fixed \(\lambda_0>0\) sufficiently small that \((2C_*/\epsilon_0)\sqrt{\lambda_0}<c_{\rm pr}/64\), then (9) makes the tail at most \(c_{\rm pr}/64\) (replace \(c_{\rm pr}\) by its minimum with 1). The centered F has norm at least 1/2. For all sufficiently large N, (10) gives \(\delta_{\rm pr}(F)<c_{\rm pr}/2\), contradicting (7). Thus \(L\ge\lambda_0 N^{-2/3}\) uniformly in all choices of a,b,c and X. Taking square roots proves (1). This endpoint uses exactly the established low-frequency Egorov estimates, not an operator-norm semiclassical approximation on all high-frequency matrices.

## 4. Actual signed macroblock consequences, including all-distinct selected histories

For a length-d coordinate-offset history \(w=(c_0,\ldots,c_{d-1})\), define its chronological instrument operator \(A_w=P_{c_{d-1}}Q\cdots P_{c_0}Q\) on \(\mathcal K\) as TRACE1893. For an **arbitrary deterministic difference record** \(a=(a_0,\ldots,a_{d-1})\in(\mathbb Z/N)^d\), let \(w+a\) be componentwise addition. Exact tensor expansion gives
\[
 K_a=\sum_w A_w\otimes A_{w+a}
         =P^{(a_{d-1})}V\cdots P^{(a_0)}V .
\]
Group two successive transitions after the earliest projection and use (1) at each pair, obtaining
\[
              \|K_a\|\le \exp[-c_0N^{-2/3}\lfloor(d-1)/2\rfloor]. \tag{11}
\]
This is uniform in **all** prescribed varying a, not merely constant a or allzero. It is an exact coherent signed sum over the exponentially many free first records w. For any two marked disjoint chronological macroscopic blocks of length d separated by unmarked seams with free histories (sum to norm-one powers of Q), use the cyclic tensor trace identity, absorbing intervening seam unitaries into the two tensor factors. It gives absolute signed subtotal \(\le D^2 \exp[-c_0N^{-2/3}\lfloor(d-1)/2\rfloor]\), \(D=N^2-1\). For \(d\asymp N\) this is stretched exponential despite the independent choice of the common record w and absence of any restriction on its entropy. If a has even one nonzero entry the two entire block words are necessarily different. The full scalar line contributes only when a is the allzero difference; if the full allzero history is excluded, its traceless contribution is separately bounded by TRACE483. No scalar contributes to any nonzero difference mask.

This also controls the genuine **all-distinct** selected sector in any fixed number k≥2 of prescribed disjoint equal-length macroscopic blocks, conditional on one specified relative difference calendar for one specified ordered pair of blocks. Indeed expand the all-distinct block indicator by partition-lattice Möbius inversion of equalities, as TRACE1893. For each equality partition \(\pi\), impose also \(w_v=w_u+a\) for the chosen pair. If both lie in the same equality class, the event is impossible for nonzero a (for zero a the distinct selection is empty). Otherwise merge these two classes with the fixed relabeling \(w\mapsto w+a\) on every occurrence of the second, retaining arbitrary independent assignments on the other classes. If the merged class has size at least three, its middle-occurrence contraction in the ordered Kraus-wire theorem costs \(\kappa^{d-1}\), with the uniform native \(\kappa<1\) of TRACE483; arbitrary interlacing and the prescribed per-class relabelings are allowed there. If instead the merged class has size exactly two, use (11) for this class in the chronological tensor trace. For every other class of size s the operator \(\sum_w A_w^{\otimes s}=(\sum_c P_c^{\otimes s} Q^{\otimes s})^d\) has norm at most one, since the offset sum is a projection. The cyclic permutation trace as in the eighth-wave macroblock theorem incurs only a dimension factor \(D^k\) (free seams may harmlessly increase this to \(D^{2k}\), with k fixed). Summing the finitely many Möbius terms gives the full selected all-distinct bound \(C_kD^{2k}e^{-c_k N^{1/3}}\) uniformly in every nonzero a, even if the score has many other free independent words. No positivity or inequality about absolute root sums was used. This expansion is disjoint from the previously deleted repeated-block sector: in the marked all-distinct selected score there are no repeated entire block words at all.

For any deterministic list of difference calendars (each with ordered marked block pair) of size \(K_N\), a sum over disjoint alternatives, for example disjoint calendars for a fixed pair, has the same bound times \(K_N\). In particular any \(K_N\le e^{c_k N^{1/3}/2}\) is still negligible (decrease the fixed c_k if needed). The same statement holds for fixed finite weighted sums with bounded absolute coefficients; a general overlapping union needs its actual inclusion-exclusion cost. This includes all piecewise constant difference calendars with O(1) changes (polynomial choices for positions and values), or any other predetermined low-complexity relative-record family meeting the explicit list bound. The enormous complement of arbitrary calendars (as many as \(N^d\)) remains unresolved. The theorem is not a bound for unrestricted all-distinct histories: the prescribed relative record and the fixed macroscopic marked-block lengths remain necessary. It does not turn a sum of signed bounds into an estimate on arbitrary unidentified unions.

**Dependency/scope.** The genuine literal physical inputs are TRACE483 (one-copy block gap), TRACE1893 (ordered wire and partition), TRACE1907 §§1–2,4 (exact Weyl strip series and native first jets), TRACE1909 §§1–4 (classical observation groups, actual Fourier stripe jets, uniform spanning-to-translation argument, and low-frequency full-power Egorov), and its critical cutoff companion. The phase-insensitive ratio reconstruction, global joint-position inequality (6), projective commutator-flow coercivity (7), uniform arbitrary eigenspace losses (8), and their actual signed all-distinct marked application are supplied above. The full unmarked BGS problem remains open.
