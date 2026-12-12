# Arbitrary polynomial angular resolution at the sharp information exponent

**BGS-TRACE-629**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_dense_phase_sharp_information_exponent.md](physical_native_dense_phase_sharp_information_exponent.md) (F), [physical_native_dense_phase_certified_amplification.md](physical_native_dense_phase_certified_amplification.md) (E), **bgs_20261212_dense_phase_sharp_superlinear.md**, and [physical_native_exact_wiener_sector_harmonics.md](physical_native_exact_wiener_sector_harmonics.md) (W §§2–3). The proof concerns harmonics of the actual geometric sector argument. It does not concern the spacing of the eigenphases of the quantum map.

## 1. Statement

The sharp estimates (F2), including the typical-target bounds, hold uniformly on
\[
                        1\le |k|\le N^A
 \tag{G1}
\]
for **each fixed** \(A>0\). Constants, including all thresholds, may depend on \(A\). In particular the conditional arc and rectangle discrepancy corollary of the superlinear supplement holds with \(O_A(N^{-A})\) in place of \(O(N^{-2.9})\). The statement is not uniform over all polynomials at once, and does not imply total variation convergence to a continuous angle law.

The ingredient is stronger than an estimate on the original pointwise \(\arg\gamma_h\). For any \(\eta\in(0,1)\) there is a real physical function \(b_h\), for all sufficiently small real \(h>0\), such that
\[
 \|b_h\|_{C^{1,1-\eta}}\le C_\eta h,\qquad
 S_m b_h(x)=S_m\theta_h(x)\quad\text{for every } F^m x=x .
 \tag{G2}
\]
Here \(\theta_h=\arg(\gamma_h/\gamma_0)\) is the small branch in E (E4), in radians. We prove (G2) by centering finite-history increments at the **Lyapunov midpoint**, not necessarily the chronological midpoint. No smooth conjugacy or higher differentiability of the full cocycle in Planck's parameter is assumed.

Use the real-base Gaussian cocycle **gaussian_cocycle_and_modulus.md** (GC) of the physical map \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), with \(\tau=10^{-80}\). The parameter \(s=\sqrt h\) is used for kernels \(K_s\) in GC (4.1),(7.1); write \(K_0\) at zero. We use W (W3) and its proof for the operator-valued fixed complex **base** strip, always with real \(s\). The notation in GC after (4.8) instead sometimes indexes kernels and scalars by \(h\).

## 2. A sharp projective cocycle bound at the Gaussian reference

Denote by \(e_0,e_1,\ldots\) the orthonormal Hermite eigenvectors of the fixed \(K_G\) in GC (4.4)–(4.5), with eigenvalues \(1,\rho,\rho^2,\ldots\), \(\rho=3-2\sqrt2\). On real physical \(x\), \(K_0(x)\) is real and preserves parity by GC (4.3); \(\|K_0-K_G\|_{\mathcal S_1}<10^{-60}\) by GC (4.6). In the even space take the normalized right and dual graphs of GC §5 with leading scalars \(\gamma_0(x)\) and vectors \(v_0,\ell_0\). Their extensions by zero in the dual odd variables are exactly the original principal graphs by parity and uniqueness. In the odd space do the same with \(K_0/\rho\) and \(e_1\) as ground state. The reference complement has operator norm \(\rho^2\) there, and the trace-norm perturbation is below \(10^{-58}\), so all the small graph bounds of GC apply verbatim. Call the resulting right and dual vectors \(v_1,\ell_1\) and the original **unscaled** positive scalar \(\gamma_1^{\rm odd}(x)\). Both graph pairs and scalars are Hölder in the physical base by the uniform kernel derivative and graph contraction of **physical_dense_guarded_core_20261202.md**, “Physical inputs and uniformity”; the same proof at exponent \(1/2\) applies on the odd space.

There is an exact splitting
\[
 K_0(x)=\gamma_0(x)v_0(Fx)\ell_0(x)
    +\gamma_1^{\rm odd}(x)v_1(Fx)\ell_1(x)+\mathcal R(x),
 \qquad \|\mathcal R(x)\|_{\mathcal S_1}<.05.
 \tag{G3}
\]
All mixed adjacent products vanish, by GC (5.8)–(5.9) on both parity spaces and orthogonality. For the numerical residual, discard the first two reference lines: their complement trace norm is \(\rho^2/(1-\rho)<.036\). Each rank-one change costs \(<.001\) by GC §5, including rescaling of the second, so the stated bound has slack.

For **every** periodic orbit, with \(\Lambda=\exp S_m\phi(x)\),
\[
 \prod_{j<m}\frac{\gamma_1^{\rm odd}(F^jx)}{\gamma_0(F^jx)}
                           =\Lambda^{-1}.
 \tag{G4}
\]
Indeed repeat the orbit \(b\) times and write \(\Gamma_0,\Gamma_1\) for the corresponding length-\(m\) positive scalar products. By GC (9.3),(9.5) the exact Gaussian trace over the repetition is \(\Gamma_0^b/(1-\Lambda^{-b})\). Subtracting \(\Gamma_0^b\) and using (G3) gives
\[
   \Gamma_1^b+O(.05^{bm})
       =\frac{(\Gamma_0/\Lambda)^b}{1-\Lambda^{-b}}.
\]
Both bases are \(>.16^m\) by the graph scalar bounds and \(\phi\le\log 6\). Taking positive \(b\)-th roots proves (G4). Closing an arbitrary length-\(n\) code word with bounded additional length and using Hölder distortion on the common segment now yields, uniformly on all real trajectories,
\[
 \prod_{j<n}\frac{\gamma_1^{\rm odd}(F^jx)}{\gamma_0(F^jx)}
                               \asymp e^{-S_n\phi(x)}.
\]

For a kernel \(K\), let
\[
  \mathcal G_K(w)
    =\frac{(I-e_0e_0^*)K(e_0+w)}{e_0^*K(e_0+w)}
\]
on the complex complement ball \(\|w\|\le r_0=2.5\cdot10^{-4}\), as in GC (5.1). On a length-\(n\) real orbit segment at zero parameter the composition of these maps has derivative in \(w\) bounded by
\[
                        C e^{-S_n\phi(x)} .
 \tag{G5}
\]
To see this divide the full operator product by its product of principal \(\gamma_0\)'s. By (G3)–(G4) and \(.05/(1-.0002)<1/6\) the result is \(v_0(F^n x)\ell_0(x)+O_{\rm op}(e^{-S_n\phi(x)})\). Projectivizing that product is the composition in question. The rank-one part has denominator \(\ell_0(x)(e_0+w)\) bounded away from zero by the graph bounds, and its projectivization is independent of \(w\). For large \(n\), the quotient rule thus gives (G5); finitely many smaller \(n\) are covered by the one-step contraction. This proof works for arbitrary starting sections in the stated complex ball.

## 3. Uniform finite-history estimates with independent spatial slots

Fix a small \(\epsilon>0\). The zero-parameter estimate (G5) has a robust consequence. For some \(\delta_\epsilon>0\), replacing each kernel \(K_0(F^j x)\) by an arbitrary complex operator within \(\delta_\epsilon\) in operator norm preserves the ball and gives the composition derivative bound
\[
                      C_\epsilon e^{-S_n\phi(x)+\epsilon n}.
 \tag{G6}
\]
Indeed take a **fixed** segment length \(b\) with \(2C\le e^{\epsilon b}\), increasing \(C\) in (G5) if necessary. The rational graph maps and their derivatives on the ball change uniformly continuously under operator perturbations because the scalar denominators are uniformly separated from zero. For the fixed length \(b\) composition the same uniform continuity follows by the chain rule, since the maps preserve the ball and their first two derivatives are bounded there. Take the perturbation small enough that the added derivative error is at most \(C6^{-b}\le C e^{-S_b\phi}\). Concatenate the fixed blocks and bound the leftover by a length-dependent constant. This proves (G6) with no assertion of a quantitative threshold as \(\epsilon\downarrow0\).

For each fixed small real \(s>0\), W (W3) gives holomorphic operator fields on a fixed complex physical strip,
\[
 K_s(X)=K_0(X)+sK^{[1]}(X)+s^2 R_s(X),
\]
with \(K^{[1]},R_s\) uniformly bounded there. Use the auxiliary polynomial
\[
 \mathcal K(z,X)=K_0(X)+z K^{[1]}(X)+z^2 R_s(X)
\]
for complex \(z\) in a sufficiently small fixed disk depending on \(\epsilon\). This polynomial interpolates the actual kernel at \(z=s\); it does **not** assume an analytic continuation in \(s\). If the slots \(X_j\) are chosen independently in small complex balls about the real \(F^j x\), the perturbation in each slot is within \(\delta_\epsilon\), by the uniform strip and Cauchy bounds. Both the slot radius and the \(z\)-radius are independent of \(n\) and sufficiently small \(s\).

Start the graph at \(w=0\) and use the first \(n\) operators \(\mathcal K(z,X_0),\ldots,\mathcal K(z,X_{n-1})\) to produce \(w_n\). Write
\[
 D_n(z;X_0,\ldots,X_n)
                  =\log\big(e_0^*\mathcal K(z,X_n)(e_0+w_n)\big),
\quad
 \Delta_n=D_n(z;X_0,\ldots,X_n)-D_{n-1}(z;X_1,\ldots,X_n)
\]
with the second term omitted at \(n=0\). All logarithms are on the fixed small disk about 1. By (G6) on the shared graph segment of length \(n-1\), and the last scalar's uniform Lipschitz bound in its graph input,
\[
                  |\Delta_n|\le C_\epsilon e^{-S_n\phi(x)+\epsilon n}.
\]
Absorb the first omitted edge in the constant. Furthermore \(\partial_z\Delta_n(0)=0\), because \(K_0\) preserves parity and \(K^{[1]}\) reverses it by GC (8.1), also for complex \(X\) by holomorphy. Indeed each zeroth graph starting at zero is even and its first variation is odd, so each scalar has zero first variation. Cauchy in \(z\) now gives the bound
\[
 |\Delta_n(s;X)-\Delta_n(0;X)|
                    \le C_\epsilon h\, e^{-S_n\phi(x)+\epsilon n}.
\]
For real slots put \(d_{n,h}(X)=\operatorname{Im}\Delta_n(s;X)\); the subtracted value at zero is real. Applying Cauchy in the independent slots **before** taking the imaginary part yields the same bound, up to \(C_\epsilon\), for \(d_{n,h}\) and each first and second slot partial derivative at the true orbit. These constants do not grow with \(n\), since a coordinate partial involves at most two complex disks at a time. On the true orbit, the finite logarithms telescope to give
\[
 \theta_h(x)=\sum_{n\ge0}d_{n,h}(F^{-n}x,\ldots,x)
 \tag{G7}
\]
by graph convergence. The estimates ensure uniform absolute convergence.

## 4. Centering in expansion time

Approximate \(\phi\) uniformly within \(\epsilon\) by a fixed smooth \(\widehat\phi\) taking values in \([\log5,\log6]\), possible since \(\phi\) is uniformly close to \(H\) by I §1. For a history of \(n\ge1\) edges put \(U_j=\sum_{\ell=0}^{j-1}\widehat\phi(X_\ell)\) for \(0\le j\le n\). With a smooth nondecreasing \(\psi\) equal to 0 on \((-\infty,-1/2]\) and 1 on \([1/2,\infty)\), define
\[
 a_{n,j}(X)=\psi(U_j-U_n/2)-\psi(U_{j-1}-U_n/2),\qquad 1\le j\le n .
\]
They are nonnegative, sum to 1, and all their individual coordinate partials through order two are uniformly bounded by constants depending on \(\epsilon\). On the support of a weight or its derivatives \(|U_j-U_n/2|\le3\). Consequently at a true orbit the two partial sums of \(\phi\) on either side of slot \(j\) are at most \(T/2+2\epsilon n+3\), where \(T=S_n\phi(X_0)\).

Put
\[
 A_{n,j,h}(x)
   =(a_{n,j}d_{n,h})(F^{-j}x,F^{-j+1}x,\ldots,F^{n-j}x),\qquad
 b_h(x)=d_{0,h}(x)+\sum_{n\ge1}\sum_{j=1}^n A_{n,j,h}(x).
 \tag{G8}
\]
Every such term has been shifted to have the weighted midpoint as its base date. Since periodic sums are invariant under integer shifts, the partition identity and (G7) give the periodic-sum identity of (G2).

For completeness the regularity of (G8) uses the **segment-specific** derivative bound in I §1, not a worst-case bound \(6^n\). On the support of the term or its first two derivatives, every map \(x\mapsto F^{i-j}x\) in its slots has first derivative at most \(C e^{T/2+2\epsilon n}\) and second derivative at most \(C e^{T+4\epsilon n}\). For the second bound iterate the chain rule: on a length-\(l\) forward segment the term with \(D^2F\) at edge \(b\) has norm at most
\[
 C e^{S_l^+\phi-S_{b+1}^+\phi+2 S_b^+\phi}
 \le C e^{2S_l^+\phi}5^{-(l-b)} .
\]
Summation and the same proof with \(F^{-1},S_l^-\phi\) give the claim. As \(T\ge n\log5\), (G6)–(G8) and the slot derivative estimates give
\[
 \begin{split}
 \|A_{n,j,h}\|_\infty &\le C_\epsilon h\,e^{-(\log5-\epsilon)n},\\
 \|DA_{n,j,h}\|_\infty &\le C_\epsilon h(n+1)e^{-(\frac12\log5-3\epsilon)n},\\
 \|D^2 A_{n,j,h}\|_\infty &\le C_\epsilon h(n+1)^2 e^{5\epsilon n}.
 \end{split}
\]
Interpolation of the first derivative, by bounding differences with the smaller of twice the sup and the Lipschitz bound times distance, gives
\[
 [DA_{n,j,h}]_{1-\eta}
     \le C_\epsilon h(n+1)^2 e^{(-\eta\log5/2+5\epsilon)n}.
\]
Choose \(\epsilon<\eta\log5/20\); the series converges even after the \(n\) possible centers. This proves (G2). One cannot simply replace this centering by a fixed time midpoint and use independent global extremal bounds on growth and decay when \(\eta\) is arbitrarily small.

## 5. Derivative control along the physical homoclinic translate

Use the physical \(C^1\) map \(\Psi_d=\mathscr H R_{d_\infty}\mathscr H^{-1}\) in **physical_homoclinic_weights.md** (W8). It maps both foliations into themselves as leaf families, since the conjugacy transports the linear foliations and translation preserves them. For \(j\ge0\), \(x_j=F^j x,\ x'_j=F^j\Psi_d x\), the separation is at most \(C5.8^{-j}\) by A (A4), and in fact
\[
 d(x_j,x'_j)\le C e^{-S_j^+\phi(x)},\qquad
 \|D(F^j\Psi_d)(x)-D F^j(x)\|\le C .
 \tag{G9}
\]
The same bounds hold for negative time with \(S_j^-\phi\). For the first bound, after a fixed number of steps the two trajectories are within the small coarse tolerance for all later times. Apply III (17) with arbitrarily long future and backward endpoint that fixed number of initial steps after time zero; then use boundedness for the omitted initial steps.

Here is the derivative detail. The stable and unstable line fields have \(C^1\) unit vectors in this model by T §2, equivalently the graph argument of the physical homoclinic source. For each large \(j\), the \(C^1\) map \(H_j=F^j\Psi_d F^{-j}\) sends every point to its own local stable plaque, by the uniform small separation for all future times. This local statement can also be checked by pulling back under \(\mathscr H^{-1}\): the bare points are joined by the small stable translation \(L_0^j P_u k_0\), whose whole segment has uniformly small physical image. If \(\mathcal Q^v\) denotes the time-\(v\) flow of the unit stable field, locally
\[
 H_j(z)=\mathcal Q^{v(z)}z,\qquad
 |v(z)|\le C d(H_jz,z).
\]
Here \(v\) is \(C^1\) locally by a nonzero component of the stable vector, and the graph slope bounds give the uniform length comparison. For a unit unstable tangent \(w\),
\[
 D H_j(z)w=D_z\mathcal Q^{v(z)}w+
                       e_s(H_jz)\,D v(z)w .
\]
The first term differs from \(w\) by \(O(|v|)\) by the stable-flow variational equation. The left side is tangent to the unstable line at \(H_jz\), differing in direction from that at \(z\) by \(O(|v|)\). Uniform transversality forces \(|Dv(z)w|\le C|v|\). Thus on unstable tangents \(D H_j-I\) is \(O(d(H_jz,z))\). Composing at \(z=x_j\) with \(DF^j(x)\) costs at most \(C e^{S_j^+\phi(x)}\), cancelled by the first bound of (G9). On a stable tangent both \(D(F^j\Psi_d)\) and \(D F^j\) are individually bounded, because \(D\Psi_d\) maps stable lines to stable lines. Decompose an arbitrary vector using uniform transversality. This proves (G9), including the negative case by reversing the roles. The derivative difference is in the global torus tangent trivialization.

For any fixed \(0<\sigma<1\), choose in (G2) a sufficiently small \(\eta>0\). Then
\[
 \Theta_h(x)=\sum_{j\in\mathbb Z}
       [b_h(F^j\Psi_d x)-b_h(F^j x)],\qquad
           \|\Theta_h\|_{C^{1-\sigma}}\le C_\sigma h.
 \tag{G10}
\]
Indeed each summand has sup \(\le C_\eta h\,5^{-|j|}\). Its derivative is bounded by \(C_\eta h\,6^{\eta|j|}\): the term from the derivative difference uses (G9), and the other term is bounded by \(C_\eta h\,d(x_j,x'_j)^{1-\eta}e^{S_j^+\phi(x)}\) in positive time, with the corresponding estimate in negative time. Interpolate using \(\eta\log6<\sigma\log5/2\) and sum. This argues by cancellation of derivatives along nearby unstable plaques, not by differentiating an arbitrary structural conjugacy.

## 6. Transferring the phase comparison

Apply (G2) on each of the two periodic roots in the fixed symbolic substitution of F §3. Since \(b_h\) is uniformly Lipschitz, the same periodic-to-bilateral replacement as in the superlinear supplement gives
\[
 \frac{\zeta(x')^k}{\zeta(x)^k}
   =e\!\left(kN[B_0(x)+c_m]\right)
                \exp(i k\Theta_{h_N}(x))(1+O(e^{-c m})).
 \tag{G11}
\]
In fact the bare displacement at \(|j|\le m/3\) differs from its bilateral value by \(O(\lambda^{-2m/3})\) before the Hölder conjugacy; the tails of the actual substitution decay exponentially by the common symbolic exterior, and the infinite tails by (G9). The angle scalar is evaluated through an exact periodic identity, not replaced by a jet with a polynomial absolute error. All errors including the transverse remainder remain exponential after the fixed polynomial factors.

For \(1\le |k|\le N^A\), the variation of \(k\Theta_{h_N}\) on a packing ball of radius \(C/(|k|N)\) in F (F15) is bounded by
\[
 C_\sigma\frac{|k|}{N}(|k|N)^{-(1-\sigma)}
              \le C_\sigma N^{-2+(A+1)\sigma}=o(1)
\]
by taking \(\sigma<1/(A+1)\). Freeze the extra angle locally as in the superlinear proof. For the representative and tail estimates simply enlarge the full free length and cell lengths in E–F to
\(B=\lceil 2000(A+1)\log m\rceil,\ r=\lceil 10^5(A+1)\log m\rceil\),
and the regular-target centered word radius to \(\lceil10^6(A+1)\log m\rceil\). The representative displacement at the center after the bounded end bridges is then \(O(5^{-900(A+1)\log m})\), negligible even multiplied by the enlarged leading frequency. The \(5^{-r/10}\) smooth variation margins in E (E4)–(E5) likewise absorb the polynomial factors. All lengths are still \(O_A(\log m)\); the tilted interval \(T\) in F, and therefore the pressure cost and exponent, remain unchanged. No source event is required on a positive fraction of the enlarged guards. This proves (G1), with the conditional rectangle statement obtained by the same finite harmonic duality and squared Fejér argument in global assignment XIII §4.
