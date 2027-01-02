# Near-common categorical scalar contour: conditioned physical band and finite correction jet

**Native scope.** The literal actual fixed U_N, TRACE765 real corrected prequantum transfer E_N, ordinary Weyl convention, actual near-common unit categorical phases of 6a97ed5f/a832d294 at trivial deck character. This gives a faithful finite-dimensional band representation of the signed q contour, with actual trace error O(1) after a bounded correction jet. It does not evaluate the resulting weakly perturbed physical trace or infer Gaussian normalized signed p_m behavior. The exact zero-twist target is unaltered.

## 1. Scalar multiplier near a constant and central repeated comparator

Write $h=1/N$, $\epsilon=\sqrt h$ in the TRACE765 formal expansion (its physical $2\pi$ constants are retained in the ordinary multiplier and coefficient operators). Remove the common unit phase z1, so $g=1+\eta$ with small weighted finite Fourier norm
$$t=\sum_d(1+|d|)^D e^{C_*\sqrt h|d|}|\widehat\eta(d)|,$$
where D,C_* are fixed sufficiently large for all the finitely many packet radius estimates below. On the near-common categorical tube, $t=O(N^{-1/2}\log^C N)=o(1)$ by 6a97ed5f (6). The same holds for any fixed finite increase of D,C_*. Let $A=\operatorname{Op}_N(g)$ be the real ordinary (complex scalar if g complex) Weyl matrix. The exact composed scalar multiplier and central comparison are
$$T_g=M_gE_N,\quad T_A=(A\otimes I)E_N,\quad M_g=\sum_d\widehat g(d) W_d\otimes e^{\epsilon S_d},$$
as in TRACE1521 §3. These are bounded composed operators on the fixed packet norm, with $T_g,T_A$ at norm distance O(t) from E_N. The full scalar mark is not being replaced by a bare Weyl translation. The exact expansion of the composed difference across the positive bare radius gain gives
$$T_g-T_A=\epsilon L_\eta E_0+O(h t),\qquad L_\eta=\sum_d\widehat\eta(d)W_d\otimes S_d.\tag{1}$$
Here $L_\eta E_0$ is bounded with size O(t) after the gain: the first two displacement Taylor remainders across a fixed radius loss cost a fixed polynomial in |d| times $e^{C\epsilon|d|}$, and only the nonconstant η contributes. Replacing $E_N$ by E0 in the first correction costs O(h t) by the same radius gains. TRACE1521 §1 explicitly records that E0 is even under transverse parity and E1 odd; $S_d$ and hence $L_\eta$ are odd, while central A and vacuum C,J preserve parity. No uncomposed multiplier norm Taylor on a single radius is asserted.

Let $E_N=E_0+\epsilon E_1+\epsilon^2E_2+\epsilon^3 E_3+O(h^2)$ as in TRACE765. For the central comparator $T_A$ its formal coefficients through degree3 are $A E_j$. For every fixed finite power n the central-insertion vacuum identities of TRACE766 §1 apply to these n copies of A and E, giving coefficient-zero $(AU_N)^n$ and zero higher coefficients through degree3 after compression by C,J. This uses the finite-word polarization at each n, not uniform bounds on its Dyson expansion as n grows. Apply exactly the TRACE765 annular extraction: resolvent coefficient equality for large w follows by the convergent resolvent series, continues through the common discrete-spectrum complement, and both circles $|w|=1/2,2$ have uniform resolvents because $T_A$ is O(t) from E_N and $AU_N$ is O(t) from the unitary U_N. The Taylor coefficients are bounded uniformly for A near I and the formal remainder is O(h²). Therefore, for the actual annular Riesz projection $\Pi_A$ of $T_A$,
$$C\Pi_A J=I+O(h^2),\qquad C T_A\Pi_A J=AU_N+O(h^2).\tag{2}$$
The rank remains N and the identification by C has uniformly bounded inverse, as in TRACE765.

## 2. Transfer the scalar mark by parity-cancelled resolvent difference

Let $T_0=(A\otimes I)E_0$, parity even. Its resolvents on the same circles are uniformly bounded, since $T_0$ is O(ε+t) from E_N. Write $R_g(w),R_A(w),R_0(w)$ for the respective resolvents. By the exact resolvent identity, (1), and $R_g-R_0=O(\epsilon)$, $R_A-R_0=O(\epsilon)$ uniformly on these circles (their common central part is $T_0$), we have
$$R_g-R_A=\epsilon R_0 L_\eta E_0 R_0+O(h t).\tag{3}$$
The compressed first term $C R_0 L_\eta E_0 R_0 J$ vanishes by parity: both resolvents, E0, and the guiding vacuum endpoints are even; the single transverse insertion is odd. Integrating with the exact annular contour and weights 1 and w then gives
$$C\Pi_gJ-C\Pi_AJ=O(h t),\qquad C T_g\Pi_gJ-C T_A\Pi_AJ=O(h t).$$
The annular scalar band also has rank N, and C restricted to it is uniformly invertible by (2). Its genuine finite-dimensional conditioned identification is
$$B_N(g)=(C T_g\Pi_gJ)(C\Pi_gJ)^{-1}=AU_N+O(h^2+h t).\tag{4}$$
This avoids a growing number of raw mark insertions or any ad hoc scalar stationary phase approximation. It is an actual nonnormal-band comparison at the near-constant scalar mark.

## 3. Finite correction jet yielding O(1) trace approximation on the microscopic categorical contour

Fix once a sufficiently small radius r in the same weighted Fourier Banach norm, uniformly in N. The preceding estimates hold for complex g=1+η with $t\le r$, without requiring |g|≤1 for the resolvent circles (small operator distance is enough there). All composed operators, Riesz moments and their finite-dimensional inverses depend analytically on η on that ball, and uniformly
$$F_N(\eta):=B_N(1+\eta)-\operatorname{Op}_N(1+\eta)U_N,\quad
\|F_N(0)\|\le Ch^2,\quad \|F_N(\eta)\|\le C(h^2+h\|\eta\|).$$
Use Cauchy's exact Taylor bound along the complex line $\zeta\eta/\|\eta\|$ on a fixed-radius circle inside this ball. For each fixed K, the homogeneous derivative forms $\mathcal L_{N,j}(\eta)=(1/j!)D^jF_N(0)[\eta,\ldots,\eta]$ satisfy $\|\mathcal L_{N,j}(\eta)\|\le C_j h t^j$ for j≥1, and
$$B_N(g)=\operatorname{Op}_N(g)U_N+\sum_{j=1}^K\mathcal L_{N,j}(\eta)+O(h^2+h t^{K+1}).\tag{5}$$
These are explicit resolvent-defined finite-dimensional correction forms at the unchanged transfer; they are not claimed unitary or independent of N. One may retain the known $F_N(0)$ term too, leaving the smaller remainder $O(h t^{K+1})$ if desired.

On the actual unit categorical contour, |g|≤1 on the real slice, so the exact AW compression is a contraction. The ordinary Weyl-to-AW Gaussian multiplier comparison with uniform fixed moments gives $\|\operatorname{Op}_N(g)-AW(g)\|\le C h t$ (the constant term cancels, just use $|1-e^{-c h|d|^2}|\le C h|d|^2$ in the same ordinary convention). Thus both B_N(g) and the finite jet comparator
$$B_N^{[K]}(g)=\operatorname{Op}_N(g)U_N+\sum_{j=1}^K\mathcal L_{N,j}(\eta)$$
have norm $\le1+C(h^2+h t)$, hence uniformly bounded powers over $m\le BN$. At near-common t=O(N^-1/2 polylog), take K=2 (or larger fixed K), so $h t^{K+1}=o(h^2)$. The exact finite-matrix trace telescope then gives
$$|\operatorname{Tr}B_N(g)^m-\operatorname{Tr}B_N^{[K]}(g)^m|\le C N m h^2=O(1).$$

The literal signed histogram polynomial at trivial character is the exact scalar graph trace of $T_g^m$ up to O(1): use the new actual small ratio $\|D-1\|_{A(G_m)}=O(N^{-1})$ from e237bacb, and the uniform O(N) character-marked trace bound inside the near-common tube from 6a97ed5f §4. The chronological scalar product is cyclically invariant, so no reroot issue arises; one simply expands the ratio in its actual deck characters and uses those bounds. The single corrected vertical determinant has exponentially small removal error on the graph as usual (|g|≤1). The complementary band trace is O(N 2^-m) by the actual resolvent inner contour and one nuclear step, since $T_g$ stays uniformly close to E_N. Restoring common phase z1 only multiplies by $z_1^m$. Thus the exact original zero-character categorical q contour obeys
$$\boxed{\quad P(z)=z_1^m\operatorname{Tr}B_N^{[2]}(g_z/z_1)^m+O(1),\qquad \Delta(z)\le\epsilon_*.\quad}\tag{6}$$
In contrast, dropping the correction jet and using only $\operatorname{Op}_N(g)U_N$ has the present direct trace error $O(1+Nt)=O(\sqrt N\log^C N)$, too large for arbitrary signed cancellation at the natural $\sqrt N$ trace scale. This is why the parity-compressed band plus correction jet is necessary in this formulation. The genuinely uncomputed piece is now the trace of the explicit finite-dimensional weakly perturbed band family, not a categorical coefficient norm or an unspecified orbit multiplier.
