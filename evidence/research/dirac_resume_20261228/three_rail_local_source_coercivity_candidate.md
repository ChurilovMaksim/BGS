# Candidate checkpoint: local three-rail coercivity of the actual mixed difference source at the bare endpoint

**Not yet proposed for registration.** This is a quantitative refinement of the *linearized* mixed source in TRACE-2041, not a quantitative transfer from the bare endpoint to the literal \(s=N10^{-80}\). All estimates below concern actual raw midpoint matrices and the arithmetic carrier data, but the explicit monitored-power rate is confined to a shrinking dimensionless coupling corridor. In particular it does not close the fixed-pinned signed complement.

## Exact isolated rails

Use the modulation-first Weyls and \(\omega\) of TRACE-2041. Set \(b=(0,1)\), \(c=(6,0)\), \(v=b+c=(6,1)\). Their actual raw coefficients multiplied by 4000 are, respectively,
\[
 (-12-16i),\quad(-100-10i),\quad(3+4i).
\]
The complete raw Fourier table of TRACE-939 verifies these numbers: \(R_0=4,\ R_{\pm6}=-1,\ R_{\pm7}=-2,\ R_{\pm5}=0\); the momentum-zero numerator at \(k=6\) is \(100R_6+5i(R_7-R_5)\). Their mod-41 \(T\)-orbits, listed in propagation order from the carrier, are
\[
\begin{array}{c|ccccc}
b&(0,1)&(2,3)&(12,17)&(29,17)&(39,3)\\
c&(6,0)&(18,24)&(20,21)&(20,20)&(18,17)\\
v&(6,1)&(20,27)&(32,38)&(8,37)&(16,20).
\end{array}
\]
Inspecting the 32-entry table shows each orbit meets the genuine support only at its own carrier; the negative orbits are disjoint and meet it only at the opposite carriers. The primitive-orbit period is \(5\,41^{n-1}\) as before. The determinant \(\omega(b,c)\) is a unit modulo \(41^n\). The three coefficient ratios satisfy
\[
 \xi_b=\xi_v=(-7+24i)/25,\quad
 \xi_c=(99+20i)/101,\quad |\Im\xi_c|=20/101.
\]
Thus unlike the single-rail long phase loop in TRACE-2041 there is an immediate incompatible phase around the triangle \(b+c=v\).

## Uniform inverse-power lower bound for the simultaneous local sources

On a base-zero difference fibre at arbitrary offset \(d\), denote the coefficients of \(D_\alpha\otimes D_{\alpha-d}\) by \(x_\alpha\). For \(u\in\{b,c,v\}\) put
\[
 J_u(\alpha)=c_u r_u(\alpha-d)x_\alpha-
                     \bar c_u r_u(\alpha)x_{\alpha+u},\qquad
 r_u(a)=2\sin(2\pi (2^{-1}\omega(u,a))/N).
\]
These are the actual mixed source rows from TRACE-2041 (4), up to a common unit scalar; each is indexed injectively by its output pair. Off the scalar at \(d=0,\alpha=0\), we have the quantitative coercivity
\[
          \sum_\alpha |x_\alpha|^2
             \le C N^{16}\sum_{u=b,c,v}\sum_\alpha |J_u(\alpha)|^2.       \tag{C1}
\]
For \(d=0\) here assume \(x_0=0\), or simply delete the term \(|x_0|^2\) on the left. Constants depend only on the chosen fixed native coefficients, not \(N,d\).

To prove (C1), each nonzero sine has magnitude between \(4/N\) and 2, since N is odd. It is constant along its own rail. If exactly one of \(r_u(\alpha-d),r_u(\alpha)\) is zero, the coefficient \(x_\alpha\) itself is bounded by \(C N\) times the absolute mixed source at \(\alpha\) or \(\alpha-u\), by using the row whose coefficient of \(x_\alpha\) is nonzero. If for both \(u=b,c\) the two sines are zero, both labels annihilate the unimodular carrier pair (unit determinant modulo N), so \(\alpha=\alpha-d=0\); this is precisely the scalar. Otherwise, unless a one-zero row already controls \(x_\alpha\), select an active rail \(u\in\{b,c\}\) with both sines nonzero, and write \(w\) for the other rail.

Work in the coordinate basis \(b,c\) of the modular label group. Write \(\alpha=Xc+Yb\), \(d=X_d c+Y_d b\). If the selected rail is b, then \(X,X-X_d\) are nonzero. Choose \(0\le j\le4\) and move along b to \(\beta=\alpha+jb\). The triangle \(\beta\to\beta+b\to\beta+b+c\) and the direct \(v\)-edge from \(\beta\) have every required paired sine nonzero if
\[
 Y+j+1,\quad Y+j+1-Y_d,\quad X-(Y+j),\quad
                    X-X_d-(Y+j-Y_d)
\]
are all nonzero modulo N. Each expression excludes at most one class of \(j\), so at least one of the five consecutive choices works since \(N\ge41\). If c is selected, interchange the coordinate roles and take the other triangle ordering \(\beta\to\beta+c\to\beta+b+c\) and its direct edge. The analogous four excluded residues again suffice. All sines along the short path from \(\alpha\) to \(\beta\) on the selected rail remain nonzero.

For each of the three triangle rows, solve the recurrence
\(x_{\gamma+u}=\xi_u R_u(\gamma)x_\gamma+\varepsilon_u(\gamma)\)
where \(R_u=r_u(\gamma-d)/r_u(\gamma)\) is real, \(2/N\le|R_u|\le N/2\), and \(|\varepsilon_u|\le C N|J_u|\). Composing the two legs and comparing with the direct edge gives
\[
 |\xi_b|\,|\xi_c R_u(\beta)R_w(\beta+u)-R_v(\beta)|\ |x_\beta|
 \le CN^2\big(|J_u(\beta)|+|J_w(\beta+u)|+|J_v(\beta)|\big).
\]
The coefficient on the left is at least \(|\Im\xi_c|\cdot4/N^2\) because all R's are real. Hence \(|x_\beta|\le C N^4\) times the indicated local residual sum. Solving each of at most four preceding active rows *backwards* costs at most \(CN\) on the next coefficient and \(CN\) on the residual (use the nonzero sine \(r_u(\gamma-d)\)). Therefore
\[
 |x_\alpha|\le C N^8\!\!\!\sum_{(u,\gamma)\ \text{in a fixed finite translate list near }\alpha}\!\!\! |J_u(\gamma)|.
\]
There are only boundedly many relative positions, independent of \(N,d\), even though the successful choice of j may vary with \(\alpha\). Cauchy--Schwarz and translation invariance of the finite sum over \(\alpha\) give (C1). The argument covers all offsets including those whose coordinates are zero divisors modulo \(41^n\).

## A possible explicit leakage rate in a very small bare corridor

This argument also gives an actual small-parameter estimate for the broad \(q=2H+1\) step leakage stack of TRACE-2041. Use the same extended space, assume \(q<T_N\), and take \(N\) large so that all three rails are in the aperture. For a unit vector \(f\in\operatorname{ran}P\ominus\Pi\), write \(f_j=\mathscr Q(s)^j f\) without intervening projections and
\[
     \ell^2=\sum_{j=1}^q\|(I-P) f_j\|^2 .
\]
Then there are fixed positive constants \(c_*,C\) such that at \(0<|s|\le c_* N^{-8}q^{-3}\),
\[
                  \ell\ge c_* |s| N^{-8}.                         \tag{C2}
\]
Indeed \(\|\mathscr A\|=O(1)\) since the native kick is uniformly bounded and there are two adjoint copies. The exact bare leakage bound (1) and telescoping unitaries give \(\|f^{(\ne0)}\|\le\ell+C |s|q^{3/2}\): the j-th unprojected power differs from its bare power by \(O(j|s|)\), and comparison of the H-output stacks costs the square root of the squared-sum of these errors. The non-base-zero parts at each date obey the analogous bound; each actual state differs from \(\mathscr D^j f\) by \(O(q|s|)\).

Expand one single step to first order \(f_{j+1}=\mathscr D f_j+is\mathscr A\mathscr D f_j+O_{\rm norm}(s^2)\), with uniform constant for bounded |s|. Replacing the derivative input by its bare base-zero part \(\mathscr D^{j+1} f^{(0)}\) costs \(C|s|\ell+Cs^2 q^{3/2}\) in norm, by the preceding bounds. Follow the isolated space-time characteristic of each of the three rails through date H between its two bare exits, as in TRACE-2041. The endpoint vectors on exterior bases have norm \(\le\ell\), including the exact zero at date0. All preceding and following bare transfers are unitary coordinate permutations. There is only one possible derivative source on that characteristic, hence for each rail
\[
  |s|\|\mathscr J_u\mathscr D^H f^{(0)}\|
     \le 2\ell+Cq|s|\ell+C s^2 q^{5/2}.
\]
Here \(\mathscr J_u\) denotes the complete source at base u in all offsets, exactly the mixed rows of (C1). This derivation is on the unprojected chronological states; it uses no approximation at large literal exponent. Since \(\mathscr D^H\) permutes offsets and preserves the scalar line, (C1) gives the combined lower bound \(c |s|N^{-8}\|f^{(0)}\|\). If \(\|f^{(0)}\|\ge1/2\), choose the fixed \(c_*\) small in the stated corridor and absorb \(Cs^2q^{5/2}\), yielding (C2). If \(\|f^{(0)}\|<1/2\), the bare leakage estimate already gives \(\ell\ge\sqrt3/2-C|s|q^{3/2}\), stronger in this corridor.

For the projected \(q\)-clock word with unit input f, let \(L_{\rm mon}\) be its squared norm loss. By telescoping each actual discarded norm into the difference of the uncompressed state and the projected chronology, \(\|(I-P)\mathscr Q(s)^j f\|\le\sqrt{jL_{\rm mon}}\). Thus \(\ell^2\le C q^2 L_{\rm mon}\); (C2) yields explicit coherent squared loss at least \(c s^2 N^{-16}/q^2\) throughout the stated tiny bare corridor. This is a lower bound (and only a very weak one) on the derivative-based quantitative leakage. It has no application at \(s=N\tau\), which eventually diverges, and cannot satisfy the \(N/\log^2N\) mixing budget of TRACE-2041. The exact algebraic rank proof there remains qualitative beyond the bare corridor.

**Why preserve this checkpoint.** The short three-rail circulation avoids long algebraic-power distance estimates, has genuine finite-volume quantitative coercivity uniform over arithmetic offsets, and identifies an elementary local source mechanism. It is not a solution to the native fixed-coupling rate, and should not be registered as a pinned signed cancellation theorem.
