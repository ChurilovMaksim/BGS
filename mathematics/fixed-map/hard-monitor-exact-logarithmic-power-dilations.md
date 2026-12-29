# Exact simultaneous spatial compression of positive powers, with a sharp logarithmic radial boundary

**Registry:** BGS-TRACE-1856. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Let $D=PQP$ be the literal hard four-endpoint monitor on the fixed tower, $d=N^4$, $c=D_2\log(3+2\sqrt2)/2$. Use a common shortened logarithmic corridor $a>0$ for the colored subspace and even-time low-rank power approximation. Fix any $0<\alpha<a$, $m=\lfloor\alpha\log N\rfloor$, $\ell=\lfloor3m/4\rfloor$, $p=\lfloor m/8\rfloor$. For large levels write $M\gtrsim_\alpha N^{4-c\alpha}$ for the multiplicity in the simultaneous native shift model of the companion, on the retained space or after removing its reducing rank-two permutation block.

**Unfiltered exact theorem.** There is an absolute constant $A>0$ such that, for every $k\le M$ and every complex $k$-by-$k$ matrix $B$ with $\|B\|\le e^{-A/\ell}$, there exists one isometry $Z$ into the chosen native space for which
\[
                    Z^*D^s Z=B^s\qquad(0\le s\le p).                  \tag{1}
\]
All matrices, phases and multiplicities are permitted subject to the given norm bound. This is **exact at the given level** on an entire logarithmic time interval. No simultaneous isometry for different target matrices, invariance, mixed adjoint words, or native complex eigenvalue is asserted.

**Radial obstruction at the same capacity and clock scale.** There is an absolute $a_0>0$ such that, for any fixed $\alpha$ as above, one can take $\alpha<\alpha'<\min(a,3\alpha/2)$ and the following holds for all large levels. For $r\ge e^{-a_0/\ell}$, $r\le1$, and any phase $\zeta$, even the scalar target $B=r\zeta I_k$ in (1) forces $k\lesssim_\alpha N^{4-c\alpha'}=o(N^{4-c\alpha})$. Consequently the order $1/\log N$ of the radial margin in (1) cannot be improved at its stated multiplicity and time horizon. The two constants need not coincide; the statement is sharp in order, not in the constant. No obstruction is claimed here for a single target vector or a microscopic multiplicity.

**Exact calibrated version without any radial gap.** For all contractions $\|B\|\le1$ one still obtains (at the full $k\le M$) exact simultaneous compressions
\[
 Z^*D^s Z=(1-\tau_N)\gamma_{\ell,s}B^s\quad(1\le s\le p),\qquad Z^*Z=I,
 \quad \gamma_{\ell,s}={\sum_{j=0}^{\ell-1-s}u_ju_{j+s}\over\sum_{j=0}^{\ell-1}u_j^2},\quad u_j=\sin(\pi(j+1)/(\ell+1)),            \tag{2}
\]
where $\tau_N=N^{-\delta_1}$ for some fixed $\delta_1>0$. The deterministic scalar coefficients stay positive uniformly on the tested interval. Exact unfiltered equality is not asserted in (2). All positive results also hold in the optional deletion/finite-rank perturbation setting of the dynamic companion with $M$ replaced by its reduced budget $M-\ell g-m\operatorname{rank}R$, using one common isometry for $D$ and $D+R$. The upper obstruction here concerns the original $D$.

## 1. Operator-norm native input and an abstract robust moment theorem

The colored short-clock source and its simultaneous-power companion, at the historically reviewed SHA-256 digests `c309ddb4780d267cd5ab3770af613c68bde3f9319ba8ba8f960b7f8809a756fc` and `207ceed2d6206fb6f34d11c969532943920f674bb444311d904eb6db041673de`, provide a **single** isometry $W:\mathbb C^\ell\otimes\mathbb C^M\to\mathcal H$ with
\[
 \max_{0\le s\le p}\|W^*D^s W-J_\ell^s\otimes I_M\|\le\epsilon_N=O(N^{-\delta_0}),\qquad J e_j=e_{j+1},\ J e_{\ell-1}=0.    \tag{3}
\]
This is an estimate on the actual independent powers, not the powers of the one-step compression. The exponent and operator norm in (3) are independent of target dimension. Reverse the $\ell$ registers once to obtain a common isometry $W_-$ replacing the model by $(J_\ell^*)^s$. In the optional deleted/perturbed construction the actual compressed moments for $D$ and $D+R$ agree on this same isometry, in addition to (3).

Let $C_1,\ldots,C_p$ be $k$-by-$k$ matrices, $k\le M$. Suppose there are fixed completing coefficients $C_s$ for $p<s<\ell$ such that the Hermitian Laurent polynomial
\[
      F_C(e^{it})=I+\sum_{s=1}^{\ell-1}(C_s e^{ist}+C_s^*e^{-ist})\ \succeq\eta I\quad\text{for all }t,\qquad \eta>2p\epsilon_N.       \tag{4}
\]
Then the **exact** native moment tuple $(C_1,\ldots,C_p)$ is spatially realizable. Choose $\epsilon_N<R<\eta/(2p)$. In the compact convex closed ball $\max_{s\le p}\|Y_s-C_s\|\le R$ of the finite real vector space of complex matrix tuples, replace just these $p$ coefficients in $F_C$ by $Y_s$. The new $F_Y\succeq(\eta-2pR)I$ still has constant coefficient $I$.

For each $Y$, choose its canonical right matrix Fejér--Riesz factor
\[
       F_Y(e^{it})=P_Y(e^{it})^*P_Y(e^{it}),\qquad P_Y(z)=\sum_{j=0}^{\ell-1}G_j(Y)z^j,\qquad P_Y(0)\succ0,             \tag{5}
\]
with $\det P_Y$ nonvanishing in the open unit disk. The only imported factorization result is the finite square-matrix case of Rosenblum's theorem (see M. Rosenblum, *Vectorial Toeplitz operators and the Fejér–Riesz theorem*, J. Math. Anal. Appl. 23 (1968), 139–147; an explicit statement and proof in M. Dritschel and J. Rovnyak, [Theorem 2.1, pp. 4–7, normalization following the proof](https://uva.theopenscholar.com/files/james-rovnyak/files/p71.pdf)). The theorem gives an outer polynomial of degree at most $\ell-1$. In its operator-valued convention its Hardy-space range is dense in $H^2(\mathcal F)$ for some fixed output subspace $\mathcal F$. All coefficient ranges then lie in $\mathcal F$ (apply the multiplier to constants), while strict boundary positivity makes every square $P_Y(e^{it})$ invertible, so $\mathcal F=\mathbb C^k$. Outerness now forces full rank at every interior point: otherwise evaluation there on that dense range would lie in a proper subspace. There are also no boundary zeros. The constant term is invertible, so polar decomposition permits multiplication on the left by a constant unitary to make $P_Y(0)$ positive definite.

Here continuity, even as $k$ varies with $N$, needs no unproved uniform spectral factor condition number. At each fixed $N,k$, $\sum_jG_j^*G_j=I$, so every coefficient is bounded. For a convergent sequence of tuples, take any coefficient-convergent subsequence of factors. Its limit factors the limiting $F$ and has no determinant zero on the circle. Hurwitz's theorem on the disk gives no interior zeros either (the limiting determinant is not identically zero by boundary positivity). Thus its constant coefficient is still positive definite, by closed positivity and invertibility. Any two such factors differ on the left by an analytic matrix $U(z)$ whose inverse is analytic throughout the closed disk and whose boundary values are unitary. By the scalar maximum principle applied to matrix elements of $U$ and $U^{-1}$ both are contractive in the disk; $U(z)$ is then unitary there. An analytic unitary matrix on a connected open disk is constant, for instance by the constant norm of every analytic column and the Laplacian of its squared norm. Positivity at zero fixes this constant as the identity by polar decomposition. Therefore all convergent subsequences have the same limit and $Y\mapsto(G_j(Y))$ is continuous. The argument is finite dimensional at each level, with no derivative bound on this selection.

Fix an isometric inclusion $i:\mathbb C^k\to\mathbb C^M$ and define $V_Yx=\sum_{j<\ell}e_j\otimes iG_j(Y)x$. Its Gram equals $I$, and the $+s$ coefficient of $P_Y^*P_Y$ is
\[
 V_Y^*((J_\ell^*)^s\otimes I)V_Y=\sum_{j=0}^{\ell-1-s}G_j^*G_{j+s}=Y_s\quad(1\le s\le p).       \tag{6}
\]
Put $\Phi(Y)_s=(W_-V_Y)^*D^s(W_-V_Y)$; the same register-reversed $W_-$ is used for every tuple. This map is continuous, and (3) shows $\max_s\|\Phi(Y)_s-Y_s\|\le\epsilon_N$ **uniformly** on the full ball. The continuous self-map $Y\mapsto C+Y-\Phi(Y)$ sends the ball into its concentric radius-$\epsilon_N$ subball. By finite-dimensional Brouwer it has a fixed point, where $\Phi(Y)=C$ exactly. This proves the claimed robust moment theorem; no limit of different native dimensions or unique fixed point is required.

## 2. A positive trigonometric kernel with an exactly flat Poisson prefix

We construct a *scalar* trigonometric polynomial with constant coefficient $1$, Fourier coefficients precisely $r^s$ for $1\le s\le p$, degree $<\ell$, and pointwise floor at least $c_A/\ell$, for $r=e^{-A/\ell}$ with $A$ sufficiently large and fixed. Put $a_1=\lfloor\ell/4\rfloor$, $b_1=\lfloor3\ell/4\rfloor$. At all sufficiently large $m$, $p\le a_1<b_1<\ell$. Let $w_s=1$ for $0\le s\le a_1$, $w_s=0$ for $s\ge b_1$, linearly interpolated in between. Define
\[
 K(t)=1+2\sum_{s=1}^{\ell-1} w_s r^s\cos(st),\qquad P_r(t)=\sum_{s\in\mathbb Z}r^{|s|}e^{ist}={1-r^2\over(1-r)^2+r|1-e^{it}|^2}.
\]
Here is an exact three-term positivity certificate, valid at every angle with no quadrature. Multiplication by $L_r(t)=1-2r\cos t+r^2>0$ gives constant coefficient $1-r^2$ in $L_r K$. For positive index $s$ its coefficient is
\[
 d_s=r^s\big[(w_s-w_{s-1})+r^2(w_s-w_{s+1})\big].                  \tag{7}
\]
Writing $a=a_1$, $b=b_1$ temporarily, all $d_s$ vanish except
\[
 d_a=r^{a+2}/(b-a),\qquad d_s=-(1-r^2)r^s/(b-a)\ (a<s<b),\qquad d_b=-r^b/(b-a).
\]
The sum of their absolute values is at most $4r^a/(b-a)$, since $(1-r^2)\sum_{s>a}r^s=(1+r)r^{a+1}$. Thus $|L_rK-(1-r^2)|\le8r^a/(b-a)$. For $\ell\ge\max(20,2A)$ one has $a\ge\ell/5$, $b-a\ge\ell/4$ and $1-r\ge A/(2\ell)$. Take the **explicit absolute constant $A=20$**. Then $8r^a/(b-a)\le 32e^{-A/5}/\ell<A/(4\ell)\le (1-r^2)/2$, so the error is at most half the constant term. Hence
\[
       K(t)\ge P_r(t)/2\ge (1-r)/(2(1+r))\ge A/(8\ell)
\]
for every angle. A sharp cutoff without the taper need not retain such positive support.

For a target $\|B\|\le r$, let $B_0=B/r$. A finite unitary delay dilation $U$ on $\ell$ copies of the $k$-space has $I_0^*U^sI_0=B_0^s$ for $0\le s\le\ell-1$: use the two-defect block and shifting registers in the dynamic companion, or use its displayed finite formula (4) with horizon $\ell-1$. Write $U=\sum_j e^{i\phi_j}E_j$, $A_j=I_0^*E_j I_0\succeq0$, $\sum_jA_j=I$. Then $F(t)=\sum_j K(t+\phi_j)A_j$ has constant coefficient $I$, degree $<\ell$, and $+s$ coefficient $w_s r^s B_0^s$, exactly $B^s$ through the target horizon. Its floor is at least $A/(8\ell)$ independent of $k$ or normality. The dilation may have dimension $\ell k$ but is used **only to construct the coefficients**; (5)–(6) need multiplicity $k$, not $\ell k$. Since $p\epsilon_N=o(1/\ell)$, (4) proves (1).

For (2), perform the same finite dilation directly on any contraction $B$. Use the scalar nonnegative polynomial $K_u(t)=|\sum_{j<\ell}u_j e^{ijt}|^2/\sum_{j<\ell}u_j^2$, whose $+s$ coefficient is $\gamma_{\ell,s}$. Its matrix average as above has constant $I$ and is positive semidefinite. Mix it with the constant $I$ by weight $\tau_N=N^{-\delta_1}$ for $0<\delta_1<\delta_0$. The resulting matrix polynomial has floor $\tau_N>2p\epsilon_N$ eventually and its nonconstant coefficients are $(1-\tau_N)\gamma_{\ell,s}B^s$. Apply (4). The positivity of $\gamma_{\ell,s}$ is quantitative: by the bilateral zero-extension sine identity, $1-\gamma_{\ell,s}\le s^2(1-\cos(\pi/(\ell+1)))$, and $p/(\ell+1)\le1/4$ eventually. Thus (2) is exact with no high-dimensional dilation overhead on the native side.

## 3. Native obstruction; distinguishing radial scale, invariance and spectrum

Take $q=16$, an $\alpha'$ in the interval in the theorem, and $s=2\lfloor\alpha'\log N/(2q)\rfloor$. Then $1\le s\le p$, $qs=\alpha'\log N+O(1)$ is even and lies in the native approximation corridor. The upper endpoint $\alpha'<3\alpha/2$ ensures $s\le p$ for all sufficiently large $N$ since $s/(\alpha\log N)<3/32<1/8$. The known even-clock upper gives $D^{qs}$ within $O(N^{-1})$ in operator norm of rank $R\le Cde^{-cqs}$. For the contraction $A_s=D^s$, the finite defect-observation inequality for $A_s^q$ gives in every direction $\xi$,
\[
 \lambda_{R+1}(\operatorname{Re}(\bar\xi D^s))\le h_q+O(N^{-1}),\qquad h_q=\cos(\pi/(q+1))<1.
\]
Indeed $O_q x=(F A_s^j x)_{0\le j<q}$ for $F=(I-A_s^*A_s)^{1/2}$ has norm square $\|x\|^2-\|A_s^q x\|^2$; on the kernel of the rank-$R$ approximation its missing terminal and trace-form terms have modulus $O(N^{-1})$. The compressed date shift has Hermitian numerical radius $h_q$ (directional companion, finite (3)). If a spatial isometry realizes the scalar powers, the real expectation of this Hermitian part is constantly $r^s$ on its $k$-dimensional image on taking $\xi=\zeta^s$. With $a_0=-\tfrac12\log h_q>0$, $s\le p\le\ell$ and $r\ge e^{-a_0/\ell}$ imply $r^s\ge e^{-a_0}=\sqrt{h_q}>h_q$. Hermitian min--max forces $k\le R\lesssim_\alpha N^{4-c\alpha'}$, as claimed. This is a genuine multiplicity obstruction on the *same* native matrix, not a phase-averaged or model-shift lower bound.

The established matrix Fejér–Riesz and finite dilation principles are not asserted new. The statement transfers a robust interior of an entire tuple of matrix moments to a single deterministic native operator at coupled dimension and growing horizon, with exact finite-level equality and sharp radial order at the indicated capacity. It neither recovers powers on an invariant subspace nor resolves the unmonitored pinned form factor.
