# Macroscopic 41-primary commutant and transverse return cancellation

**BGS-TRACE-790.**

Use the original zero-character \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), on \(N=41^n\). All Hilbert–Schmidt scalar products and norms below use \(\operatorname{tr}_N=\operatorname{Tr}/N\). This is signed cancellation of **non-scalar** return components. It does not estimate \(\operatorname{tr}_N U_N^m\), evaluate the form factor, or give an asymptotic CUE comparison.

## 1. Statement

Write \(\Gamma_q=(N/q)(\mathbb Z_N)^2\) for \(q=41^a\), \(a\ge1\), and \(E_q\) for the Hilbert–Schmidt conditional expectation onto the modular Weyl algebra \(\mathcal A_q=\operatorname{span}\{D_v:v\in\Gamma_q\}\). For a sufficiently small fixed \(c>0\), set
\[
 J_*=\lfloor c\log\log\log N\rfloor,\qquad T_q=5q/41,\qquad
 r_q=1+\lfloor J_*/T_q\rfloor .
\]
For sufficiently large \(N\), uniformly over \(q\le J_*\), \(q\mid N\), one has
\[
 \sup_{\substack{[X,U_N]=0\\\|X\|_{2,\operatorname{tr}}\le1}}
     \|E_qX-\operatorname{tr}_N(X)I\|_{2,\operatorname{tr}}
 \le (1+o(1))r_q^{-1/2}\ll \sqrt{q/J_*}.
 \tag{Q1}
\]
The modes in question have size comparable to \(N/q\) even at their smallest nonzero representatives. This is not fixed-smooth-observable Egorov.

In particular, for \(d_m\ge N/q\) in the arithmetic of [TRACE-786](physical_native_41power_two_clock_weights.md), the actual normalized mixed coefficient vector is
\[
 E_q(U_N^m M_N^{-m})=z_m M_N^{-m}+R_{m,q},\qquad
 z_m=\operatorname{tr}_N U_N^m,\qquad
 R_{m,q}\perp M_N^{-m},\quad \|R_{m,q}\|_{2,\operatorname{tr}}\ll\sqrt{q/J_*}.
 \tag{Q2}
\]
The same estimate holds for the guarded vector of [TRACE-787](physical_native_uniform_mixed_trace_and_return_deletion.md), up to its \(O(J_{\log}q^2N^{-\gamma})\) endpoint error. Individual transverse errors vanish for \(q=o(J_*)\). The **sum of their squares** over the \(O(q)\) high-return clocks in a fixed band is \(O(q^2/J_*)\), hence vanishes for \(q=o(\sqrt{J_*})\). Neither statement estimates the scalar \(z_m\).

## 2. No order-41 translation symmetry at five steps

Use the physical coordinates and kick from [TRACE-765 A](physical_native_corrected_prequantum_bridge.md#a-precise-statement-and-conventions):
\[
 L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\qquad
 F_t=C_t L,\qquad X_g=-J\nabla g/(2\pi),\qquad J(x,p)=(p,-x).
\]
Here \(C_t\) is the flow of \(X_g\). Use the compatible lifts to \(\mathbb R^2\), and the maximum norm in these bounds. The Fourier support \(|d|_1\le10\) and coefficient mass \(<2\) imply \(\sup|X_g|\le20\), \(\operatorname{Lip}(X_g)\le2000\), and \(\|L\|_\infty=7\). Integrating the flow and its displacement gives
\[
 \|C_t-\mathrm{id}\|_\infty\le20|t|,\qquad
 \|C_t-\mathrm{id}-tX_g\|_\infty\le20000t^2.
\]
Thus \(\|F_t^j-L^j\|_\infty\le20|t|\sum_{i<j}7^i\). Set \(G=1+7+\cdots+7^4=2801\). Iterating the lift expansion gives
\[
 F_t^5-L^5=tB+O_\infty(C_{\rm Tay}t^2),\qquad
 B(z)=\sum_{j=1}^5L^{5-j}X_g(L^jz),\qquad
 C_{\rm Tay}=G(2000\cdot7\cdot20 G+20000)=2196824300000.
 \tag{Q3}
\]
Indeed each remainder step is bounded by \(2000|t|\cdot7\|F_t^j-L^j\|_\infty+20000t^2\), then propagated by \(L\).

The kick has \(\widehat g(7,0)=9/20\) and \(\widehat g(0,1)=(-3-4i)/1000\). The first follows by expanding \(r\): its seventh cosine changes \(\widehat g(7,0)\) by \(-1/20\), and the two seventh sine terms in \(r\sin(2\pi x)\) cancel. The second follows from \(\int r=1\) and the phase \(e^{-i\alpha_0}\). For either \(d=(7,0),(0,1)\), the frequency \((L^{\mathsf T})^5d\) in \(B\) has the single contribution \(-iJd\,\widehat g(d)\). For an earlier time \(j<5\) the required source is \((L^{\mathsf T})^{5-j}d\), whose second coordinate has modulus \(>1\), outside the full kick support. This follows directly from the two preserved sign quadrants of \(L^{\mathsf T}\) on the indicated forward paths. The exclusive frequencies are \((23541,-33292)\) and \((-2378,3363)\). They reduce to \(d\) modulo 41 and span that grid's dual. By (Q3) their displacement coefficient norms at \(t=\tau\) are at least \(\tau/400\).

Let \(T_bz=z+b\) on the torus. For a nonzero order-41 shift \(b\), \(L^5b=b\bmod\mathbb Z^2\). The difference between \(F_\tau^5T_b\) and \(T_bF_\tau^5\) is therefore the translation difference of the periodic displacement in (Q3). Its lift is below \(1/4\) in norm, so no wrap ambiguity occurs. At one exclusive frequency the translation multiplies the coefficient by \(e^{2\pi i d\cdot b}-1\) of modulus at least \(4/41\) (equivalently use the exclusive frequency in place of \(d\)). By bounding this Fourier coefficient by the supremum,
\[
 \sup_z d_{\mathbb T^2,\infty}(F_\tau^5 T_bz,T_bF_\tau^5z)\ge\tau/4100 .
 \tag{Q4}
\]

## 3. A uniform classical mismatch at the relevant short lags

Write \(F=F_\tau=HLH^{-1}\) by structural stability, choosing the conjugacy \(H\) isotopic to the identity. As usual for Anosov conjugacies, \(H,H^{-1}\) are Hölder, with some fixed exponents \(\beta,\alpha>0\), respectively. This bi-Hölder fact needs no transverse smoothness: forward and backward Lipschitz bounds keep two initially close points in the same small Bowen ball for a logarithmic number of steps; uniform continuity of the conjugacy maps that orbit segment to a local Bowen ball of the other map. The hyperbolic stable/unstable product bound makes the diameter of a two-sided Bowen ball exponentially small in that length. The estimates are for the fixed \(F\) only.

For a nonzero \(q\)-grid shift \(b\), let \(\delta=\sup_z d(F^jT_bz,T_bF^jz)\) for any \(j\ge1\). If \(\delta\) is sufficiently small, conjugation by \(H^{-1}\) gives a commutator with \(L^j\) of size \(O(\delta^\alpha)\). Use the lift \(\widetilde C=\widetilde H^{-1}T_b\widetilde H=\mathrm{id}+w\) with bounded periodic \(w\). Continuity and a unique deck choice give
\[
 w(L^jz)-L^jw(z)=n+O(\delta^\alpha)
\]
for one constant integer \(n\). Subtract \(w_0=(I-L^j)^{-1}n\). The stable backward and unstable forward geometric series bound \(\|w-w_0\|_\infty=O(\delta^\alpha)\), uniformly in \(j\ge1\). Also \(\widetilde C^k(z)=z+kb+O(1)\) by its lifted conjugacy to translation; iterating the last supremum estimate and dividing by \(k\) gives \(|w_0-b|=O(\delta^\alpha)\). Undoing \(H\) now shows \(\sup d(H T_b,T_b H)=O(\delta^{\alpha\beta})\).

If \(b\) has **exact** order \(41^\ell\), put \(b_0=41^{\ell-1}b\), of exact order 41. Using the translation isometry, telescope the commutator with its powers to bound \(\sup d(H T_{b_0},T_{b_0}H)\le Cq\delta^{\alpha\beta}\). Since \(L^5\) commutes with \(T_{b_0}\), undoing \(H\) in this comparison for \(F^5=HL^5H^{-1}\) gives a bound \(O((q\delta^{\alpha\beta})^{\alpha\beta})\) when \(q\delta^{\alpha\beta}\) is small. Otherwise a polynomial lower bound on \(\delta\) already holds. In view of (Q4) this proves \(\delta\ge c_\tau q^{-C}\), uniformly in \(j\). For distinct \(q\)-grid shifts \(b,b'\) and \(j\) a multiple of \(T_q\), the analogous mismatch \(F^jT_b\) versus \(T_{b'}F^j\) has supremum distance at least \(1/q\). Otherwise all lift differences are in a single lattice ball of radius \(<1/q\); their average is \(L^jb-b'\equiv b-b'\), whose torus distance is at least \(1/q\), a contradiction. Here \(L^j=I\bmod q\) by the order formula of TRACE-786.

## 4. Analytic sublevel and packet transfer

Let \(\Delta_j(z)=F^j(z+b)-F^j(z)-b'\) in the lift and \(f(z)=\sum_{i=1}^2[1-\cos(2\pi(\Delta_j)_i(z))]\). In the preceding two cases \(f\) is nonnegative on the real torus and has a real witness \(z_0\) with \(f(z_0)\ge c_\tau q^{-C}\). The periodic \(f\) is bounded by a fixed \(M\) on a complex strip of width \(\sigma_j=\sigma_0 C_F^{-j}\): a single analytic step multiplies imaginary displacement by at most \(C_F\) in a small common strip. Both final imaginary parts in the difference are therefore bounded uniformly there, which suffices for the cosine bound. There is no assumption that \(F^j\) itself is uniformly bounded as a lifted map.

Here is a quantitative sublevel argument with no regularity assertion for \(H\) on complex points. Restrict \(f\) to each real ray \(z_0+s\omega\), \(0\le s\le D\), with a fixed \(D>2\) covering a fundamental square. The function of \(s\) is bounded by \(M\) on \(|\Im s|<\sigma_j\). Map that strip to the disk by \(w=\tanh(\pi s/(4\sigma_j))\); write \(r_0=\tanh(\pi D/(4\sigma_j))\), \(d=1-r_0\), \(r_1=1-d/2\), \(r_2=1-d/4\), and \(B_0=1+\log(M/f(z_0))\). The disk function divided by \(M\) has modulus \(\le1\), and Jensen at \(r_2\) counts at most \(4B_0/d\) zeros in \(|w|\le r_1\), with multiplicities. Divide their finite Blaschke factors. The resulting function has modulus \(\le1\) in the disk and has no zeros in \(|w|<r_1\); the negative logarithm of its modulus is nonnegative harmonic there, with center value at most \(B_0\). Harnack bounds it by \(4B_0/d\) on \(|w|\le r_0\).

For a threshold \(\nu\), write \(A_0=\log(M/\nu)\). If \(A_0\ge 8B_0/d\), then at a sublevel point one factor in the product of distances \(\prod|w-a|/2\) to the counted zeros must be at most \(\exp(-A_0/(2k))\), where \(k\le4B_0/d\) is their number; if \(k=0\) there is no sublevel point. This follows from the preceding Harnack bound and \(|1-\bar a w|\le2\) in a Blaschke factor. The real \(w\)-length is consequently at most \(16(B_0/d)\exp(-d A_0/(8B_0))\). Pull back using \(ds/dw\ll\sigma_j/d\) on \([0,r_0]\) and integrate the rays with bounded polar Jacobian. This proves
\[
 |\{f\le\nu\}|\ll \sigma_j B_0 d^{-2}\exp(-d A_0/(8B_0)),\qquad
 d^{-1}\le \exp(C/\sigma_j).
 \tag{Q5}
\]

For \(1\le j\le J_*\), shrink \(c\) so that \(C_F^{J_*}\ll(\log\log N)^{1/2}\), and \(J_*\) is below the logarithmic packet horizon of [TRACE-787](physical_native_uniform_mixed_trace_and_return_deletion.md#exact-finite-frame-and-the-physical-packet-estimate). Thus \(d^{-1}=(\log N)^{o(1)}\) and \(B_0=O_\tau(1+\log q)\). A physical torus mismatch threshold \(\rho=N^{-1/4}\) gives \(f\ll\rho^2= N^{-1/2}\), also after the negligible mesh thickening. At this threshold (Q5) is \(O_A((\log N)^{-A})\) for every fixed \(A>0\), uniformly in the indicated \(q,j,b,b'\).

For \(v,w\in\Gamma_q\setminus\{0\}\), let \(b,b'\) be their exact grid shifts in the packet convention of [TRACE-747](physical_native_ordered_coarse_packets.md). The exact normalized frame for \(D_w^*U_N^jD_vU_N^{-j}\) compares the two packet centers \(F^j(z+b)-b'\) and \(F^j z\). Both are actual propagated centers. The localization error is \(O(8^j/\sqrt N)\) and the mesh thickening \(O(8^j/N)\), by the same exact Weyl and kick bounds used in TRACE-787. Moving a separating basic Weyl marker across the overlap gives \(O(8^j/(\sqrt N\rho))\) wherever the centers are farther than \(\rho\). Combining this with (Q5) proves, for \(0<j\le J_*\) a multiple of \(T_q\),
\[
 |\operatorname{tr}_N(D_w^* U_N^j D_v U_N^{-j})|
     =O_A((\log N)^{-A}).
 \tag{Q6}
\]
Negative lags follow by adjoints and interchanging the marks.

## 5. Commutant frame and actual high-return vector

Let \(P^\circ X=E_qX-\operatorname{tr}_N(X)I\) and \(\mathcal U=\operatorname{Ad}_{U_N}\) on normalized Hilbert–Schmidt space. Form the \(r_q\) isometric block columns \(\mathcal U^{hT_q}|_{\operatorname{ran}P^\circ}\), \(0\le h<r_q\). Their Gram has identity diagonal blocks. Each off-time block has operator norm at most \((q^2-1)O_A((\log N)^{-A})\) by (Q6) in the normalized Weyl basis; this dimension factor is retained. The row sum over \(r_q\le1+J_*\) such blocks is \(o(1)\) uniformly. Bessel now gives \(r_q\|P^\circ X\|_{2,\operatorname{tr}}^2\le(1+o(1))\|X\|_{2,\operatorname{tr}}^2\) whenever \(\mathcal U X=X\). This is (Q1).

For \(d_m\ge N/q\), \(M_N^{-m}\in\mathcal A_q\) by the exact annihilator arithmetic of TRACE-787. Its conditional expectation is bimodular. Apply (Q1) to \(X=U_N^m\), whose normalized HS norm is one, and multiply on the right by \(M_N^{-m}\). The off-scalar part was traceless before multiplication, so it is exactly orthogonal to \(M_N^{-m}\) afterwards. Hence \(\|E_q(U_N^mM_N^{-m})\|_{2,\operatorname{tr}}^2=|z_m|^2+\|R_{m,q}\|_{2,\operatorname{tr}}^2\). There are \(O(q)\) high-return clocks in a fixed Heisenberg band, by TRACE-786. Summing the squared transverse error proves the stated \(O(q^2/J_*)\) bound. The endpoint deletion of TRACE-787 works in duality against every terminal vector in \(\mathcal A_q\), with its existing \(O(J_{\log}q^2N^{-\gamma})\) error times the norm of the terminal vector. This gives the same conclusion for the real guarded readout.

When \(q^2\mid N\), a coarse Zak character projection \(\Pi_\chi\) has normalized rank \(q^{-2}\) and \(\|\Pi_\chi-q^{-2}I\|_{2,\operatorname{tr}}\le q^{-1}\). Testing (Q1) against every spectral indicator of \(U_N\) shows that the normalized sector law and the unmarked law differ in total variation by \(O(q^{3/2}/\sqrt{J_*})\). The same holds for any measurable fold, by pushforward. This is agreement **between the two physical readouts**, not agreement with a random-matrix measure. In particular applying (Q1) to all functions of \(U_N\) does not constrain the scalar direction, whose exact value in (Q2) remains \(z_m\).

[Finite verification and scope](../../evidence/research/20261216_macroscopic_coarse_commutant/README.md).
