# Actual two-copy curvature-current cells: uniform anti-concentration and a matching native Bell law

Use the two-copy commutant, conditional expectation $E$, signs and actual signed one-slot currents $J_i$ from `native_two_copy_transverse_structural_current.md` (SHA-256 `9e76da262c7926bd2827cb5d31e759b3cbe163f84e01b34b9d84723f2a9d2279`). Put $M=\lfloor N^{.0001}/4\rfloor$, $\eta=10^{-8}$ and $\Gamma_M=\{0,1/M,\ldots,(M-1)/M\}^2$, the equally spaced torus grid. Define the peak-one Fejér cells

$$h_M(t)=M^{-2}\Big|\sum_{j=0}^{M-1}e(jt)\Big|^2,\quad p_a(y)=h_M(y_1-a_1)h_M(y_2-a_2),\quad P_a=\operatorname{AW}_N(p_a\circ Y),\qquad a\in\Gamma_M.$$

They are actual positive contractions, $\sum_a P_a=I$. They are not sharp projections and do not require spatial joint measurability. On the two signed slots use $P_{a,b}=S_1(P_a)\otimes S_2(P_b)$. For any state $\omega$ of the full collective commutant set $w_{a,b}^{(i)}=(\omega\circ E)(J_iP_{a,b})$. These are signed, possibly complex curvature currents attached to positive cells. They are **not** ordinary cell probabilities.

**All-state bound.** Uniformly in cells and states,

$$|w_{a,b}^{(i)}|\le C\{N^\eta M^{-2}\log(2M)+N^{-.0095}\}.$$

Let $\rho$ be the ordinary trace-one density of $\omega\circ E$, and let $\delta_i=\|\rho_i-I/N\|_1$ be its $i$-th one-copy marginal trace distance without the half factor. More sharply,

$$|w_{a,b}^{(i)}|\le C\{(\log(2+N)+\delta_i N^\eta)M^{-2}\log(2M)+N^{-.0095}\}.\tag{1}$$

Thus any collection of cells carrying a signed subtotal of modulus bounded below needs at least $c M^2/[N^\eta\log(2M)]$ cells in general and $M^{2-o(1)}$ for flat marginals. The grid partitions unity, so in any state with order-one total current there really is a nontrivial support requirement; normalized full trace is one such state. The estimate does not disallow strong cancellation between different cells.

**Actual sharpness with flat marginals.** In the opposite channel $U\otimes\bar U$, the native maximally entangled vector $\Omega=N^{-1/2}\sum_j e_j\otimes\bar e_j$ is fixed by all collective unitary gates, not just the two basic winds. For $i=1$ the entire $M^4$-entry Bell current array obeys

$$\sum_{a,b\in\Gamma_M}\left|w^{(1)}_{a,b}-\int_{\mathbb T^2}p_a(y)p_b(y)\,dy\right|=o(1),\tag{2}$$

and each diagonal entry is $((2M^2+1)/(3M^3))^2+O(N^{-.0095})=(4/9+o(1))M^{-2}$ uniformly. The $M^2$ diagonal cells alone carry $4/9+o(1)$ signed mass; the same number is a lower power threshold in the flat-marginal class by (1). Thus the dimension-two exponent in this **weighted, positive-cell experiment** is attained by an actual state of the actual representation. No model Haar law or physical weak Sine₂ hypothesis was invoked.

**Proof of (1).** Fourier coefficients of $h_M$ are $(M-|r|)_+/M^2$. The coefficients of $p_a$ have absolute sum 1, each at most $M^{-2}$. The pair cell consequently has coefficient absolute sum 1, each at most $M^{-4}$. The transverse coefficients of the actual coherent-current test are $O(N^{-.0095})$ by the companion. On the remaining collinear pairs use the trivial $\|J_i\|_{op}\le CN^\eta$, or the stronger state bound below. Only $O(M^2\log(2M))$ such pairs occur. This proves the first inequality and, by summing absolute values, its stated support consequence.

For the improved bound on a collinear Fourier character, the coherent factors $A,B$ are contractions. For the Hermitian one-slot $J_i$, polar-decomposition Cauchy–Schwarz gives

$$|\operatorname{Tr}\rho J_i(A\otimes B)|\le[\operatorname{Tr}\rho|J_i|\,\operatorname{Tr}\rho(A\otimes B)^*|J_i|(A\otimes B)]^{1/2}.$$

If $i=1$, the second factor is bounded by $\operatorname{Tr}\rho_1 A^*|J_1^{\rm loc}|A$ because $B^*B\le I$; the exact same argument interchanges the slots. Each factor is at most $\|D_R+I\|_{1,N}+\delta_i\|D_R+I\|_{op}$ by comparison to $I/N$, even for nonnormal coherent Fourier factors. The [actual graph-coarea trace-norm theorem](https://github.com/ChurilovMaksim/BGS/blob/2f75b7c365d3c2fd36a2d8a795d09d2444f25262/record/checkpoints/grothendieck-20270101/turn-0150/native_logarithmic_trace_norm_actual_rectangle_graph_coarea.md) bounds this by $C(\log(2+N)+\delta_iN^\eta)$. Summing gives (1).

**Proof of (2).** With $J=D_R+I$ in the ordinary first slot, Bell invariance and vectorization give the exact identity $w_{a,b}^{(1)}=\operatorname{tr}_N(JP_a P_b)$. We can replace $P_aP_b$ by $\operatorname{AW}_N((p_a p_b)\circ Y)$ in this *normalized trace* to much better than the needed accuracy, without assuming that two positive coherent cells commute. Indeed write the normalized coherent analysis operator $T$ as an isometry, $\operatorname{AW}(f)=T^* M_f T$, $\Pi=TT^*$. For real $f,g$ the product defect is $T^*M_f(I-\Pi)M_g T$. Trace-norm Cauchy–Schwarz bounds its normalized nuclear norm by the geometric mean of the two normalized traces of $\operatorname{AW}(f^2)-\operatorname{AW}(f)^2$ and the analogous $g$ defect. For $f=p_a\circ Y$ the latter equals one half of the usual double coherent-kernel integral of $|f(z)-f(z')|^2$. The [same physical continuous Gaussian-frame estimate](https://github.com/ChurilovMaksim/BGS/blob/0ce7ea87/record/checkpoints/grothendieck-20270101/turn-0110/native_individual_real_rectangle_curvature_rare_positive_spectral_mass.md) gives $O(M^2 N^{-\alpha})$ for any fixed $\alpha<.99$: $p_a$ has Lipschitz bound $CM$ by its Fourier absolute sum, and $Y$ is $\alpha$-Hölder. This is uniform in $a,b$. Multiplying its nuclear error by $\|J\|_{op}\le C N^\eta$ is negligible.

The structural function $p_a p_b$ has Fourier support at most $2M\le N^{.0001}$ and absolute sum at most 1. The actual scalar zero-base curvature calibration (or the trace of the one-copy operator-valued formula with its quantified word errors) gives

$$\operatorname{tr}_N(J\operatorname{AW}_N((p_ap_b)\circ Y))=\int p_a(y)p_b(y)dy+O(N^{-.0095}).$$

The fourth power $M^4$ times this error still tends to zero, proving the full array estimate. Finally Parseval gives $\int h_M^2=(M^2+2\sum_{j=1}^{M-1}j^2)/M^4=(2M^2+1)/(3M^3)$. Squaring for the two coordinates proves the diagonal value. The comparison array itself is a probability array, by the partition of unity; the original weighted array need not be nonnegative and total variation here means its finite-array absolute difference, not positivity assumed in advance.

**Explicit offset profile.** Let $r=(r_1,r_2)$ denote the signed minimal grid difference, and sum the native current over all first centers with this offset. The resulting signed offset array on $\mathbb Z^2$ converges in $\ell^1$ to $c(r_1)c(r_2)$ with

$$c(0)=2/3,\qquad c(j)=1/(\pi^2j^2)\quad(j\ne0).$$

Indeed the one-coordinate overlap $B_M(j)=\int h_M(y)h_M(y-j/M)dy$ equals $(2M^2+1)/(3M^3)$ at zero and $1/(M^3\sin^2(\pi j/M))$ at nonzero residues. To see the latter, combine the square Fourier coefficients modulo $M$: their cyclic array is $a_h=((M-h)^2+h^2)/M^4$ for $0\le h<M$. Its discrete Laplacian $2a_h-a_{h-1}-a_{h+1}$ equals $-4/M^4+4\mathbf1_{h=0}/M^3$. For nonzero Fourier index $j$ this yields $4\sin^2(\pi j/M)B_M(j)=4/M^3$. The reference offset array is exactly the product of $M B_M$ in both coordinates, and $M B_M(j)\le1/(4j^2)$ for signed $0<|j|\le M/2$. Dominated convergence on signed representatives, zero extended outside the grid, gives $\ell^1$ convergence of the reference array. Summation over first centers contracts the $\ell^1$ error in (2). The offset law describes the selected coherent resolution and the native signed Bell current; it is not an eigenphase-spacing law.
