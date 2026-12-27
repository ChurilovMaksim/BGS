### Explicit zero-free classical Schur limit for this detector

Here is the proof of the classical estimate needed in the subsequent logarithmic collar and angular-pole estimates (the previously named separate companion is not present in the consolidated source tree).

Use the literal map (F=\Phi_\tau L), (G=L\Phi_\tau=LFL^{-1}), (A=L^T), and (T f=f\circ G). Write (u=(1,-2)), (v=A^{-1}u=(-1,-2)); thus after the change of variables (y=Lx), the correlations (c_m=\langle e(u\cdot x), e(u\cdot F^{-m}x)\rangle) are the complex conjugates of the (v)-th Fourier coefficients of (T^m e(v\cdot y)). Area preservation justifies this conjugation and change of variables. The anisotropic weighted Fourier norm and quantified expansion in **native_translated_outer_total_band_uniform_escape.md, Part II §1** (TRACE1287) give the exact remainder
\[
 R_m=T^m-T_0^m-\tau\sum_{j=0}^{m-1}T_0^j T_1T_0^{m-1-j},
 \qquad
 \sum_{m\ge0}\lambda^m\|R_m\|<10^{55}\tau^2 .
\]
Here (T_0 f=f\circ L), and (T_1 e(n\cdot y)=e(An\cdot y)2\pi i n\cdot L B_0(y)) with the literal (B_0=-J\nabla g/(2\pi)). The Fourier support of (B_0) is contained in the exact rectangle (|l_q|\le9, |l_p|\le1). The weights for input and extracted output label both equal (w(v)), so extracting this single Fourier coefficient from (R_m e(v\cdot y)) costs at most (|R_m|), with no exponential loss.

For (m\ge1), (A^mv\ne v), because the hyperbolic integral (A) has no nonzero fixed vector of any positive iterate. Hence the bare term does not contribute. At first order the (j)-th term has possible frequencies (A^m v+A^j l); its (v)-coefficient can be nonzero only for (l=A^{-j}v-A^{m-j}v). Put (k=m-j\ge1). Now (A^{-1}=\begin{pmatrix}3&2\\4&3\end{pmatrix}) is strictly positive. The two vectors (-A^{-j}v) and the coordinate-sign reflection of (A^kv) each have positive components and advance under this same positive matrix; specifically
\[
 A^{-j}v=(-1,-2),(-7,-10),(-41,-58),\ldots,qquad
 A^kv=(1,-2),(7,-10),(41,-58),\ldots
\]
for (j=0,1,2,\ldots), (k=1,2,3,\ldots) respectively. The absolute first component increases strictly and is already at least 41 for (j\ge2) or (k\ge3). Consequently (|l_q|>9) there. For (m\ge2) the remaining pairs are ((j,k)=(0,2),(1,1),(1,2)), giving (l=(-8,8),(-8,-8),(-14,0)), all outside the literal support. Thus the entire first-order contribution vanishes for every (m\ge2), with no growing-clock approximation. The stated weighted remainder therefore yields the all-clock estimate
\[
 \sum_{m\ge2}\lambda^m |c_m|<10^{55}\tau^2 .
\]
The first coefficient is nonzero: the finite literal fixed-clock bound (1) and fixed-clock Egorov convergence give (.03\tau\le |c_1|\le .1\tau) (a non-strict limit bound is sufficient). Alternatively the first-order coefficient is obtained from (l=(-2,0)) and is nonzero with magnitude (8\pi |g_{(2,0)}|=\pi/50>.06), while the all-order remainder above is negligible relative to (	au=10^{-80}).

Since (1.5<\lambda), the analytic function (g_\infty(z)=1+c_1z+E(z)) extends past (|z|\le1.5), where (|E(z)|,|E(z)/z|\le 10^{55}\tau^2) (interpreting (E/z) at zero by continuation). There (|g_\infty|\ge 1-.15\tau-10^{55}\tau^2>1/2). Therefore
\[
 f_\infty(z)=\frac{c_1+E(z)/z}{g_\infty(z)},\qquad
 |f_\infty(z)-c_1|
 \le 2\big(10^{55}\tau^2+.1\tau(.15\tau+10^{55}\tau^2)\big)
 <3\cdot10^{55}\tau^2.
\]
In particular it is zero-free on this disk and (|f_\infty/c_1-1|\le10^{57}\tau<10^{-22}). Its boundary negative-log modulus differs from (-\log|c_1|) uniformly by at most (2\cdot10^{-23}<10^{-20}) (the bound (10^{57}\tau=10^{-23}) is sufficient). It is real analytic on the circle, since (f_\infty) is analytic and nonvanishing on a neighborhood. The radial measure is consequently supported on the boundary. The remaining logarithmic collar argument uses only this zero-free bound, the fixed-clock (H^3) Egorov estimate, and Schur boundedness as in §7; it follows unchanged. **No unweighted angle law or full BGS limit follows.**

The precise all-clock bound also supplies directly the classical correlation premise imported in TRACE1292, and the uniform disk Schur upper bound used in TRACE1316. TRACE1322 imports the determinant-delay/angular interface, which in turn now has the justified stronger collar estimates wherever invoked. All three direct registered dependencies were inspected; no numerical evidence or a missing companion is being treated as proof.
