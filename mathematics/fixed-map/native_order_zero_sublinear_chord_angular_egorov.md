# Uniform order-zero angular Egorov on growing sublinear native Weyl chords

**Technical companion candidate to TRACE-2049.** Work in the one-pair Hilbert--Schmidt Weyl coefficient space $\ell^2((\mathbb Z/N)^2)$, with true centered representatives and ordinary integer-lift Weyl signs as in TRACE-1262 §1. The passive operator is the actual adjoint action of the unchanged $U_N=e^{iN\tau A_N}M_N$. This is an all-state, operator-norm angular transport estimate on growing sublinear chords, supplying a mixed-state version rather than assuming a pure state or a single rescaled annulus. It does not assert a tensor spectral gap by itself.

Let $R_N\to\infty$, $S_N/N\to0$, $R_N\le S_N$. Pick
$$
 \eta_N^{-1}=t_N=\tfrac13\min\{\log R_N,\log(N/S_N)\}\longrightarrow\infty
$$
and let $\psi_0$ be a fixed smooth function in $[0,1]$ which is zero for arguments $\le-1$ and one for arguments $\ge0$. Define
$$
 b_N(w)=\psi_0((\log|w|-\log R_N)/t_N)
          \psi_0((\log S_N-\log|w|)/t_N),\qquad \chi_N=b_N^2,
$$
extended by zero at the chord origin. The support is in the annulus $R'_N\le |w|\le S'_N$ with $R'_N=R_Ne^{-t_N}\to\infty$, $S'_N=S_Ne^{t_N}=o(N)$ and $\chi_N=1$ throughout $R_N\le|w|\le S_N$. Derivatives with respect to $\log |w|$ of $b_N,\chi_N$ are $O(\eta_N)$ at first order and $O(\eta_N^2)$ at second order. For a smooth angular symbol $a(\theta,u)$ on the torus times unit circle, write $a_\ell(u)$ for its Fourier coefficients in $\theta$, and define a left-quantized order-zero observable by
$$
 A_N(\chi_N a)=\sum_{\ell\in\mathbb Z^2}\chi_N(w)a_\ell(w/|w|)T_\ell,\qquad
             (T_\ell f)(w)=f(w-\ell\bmod N).                    \tag{1}
$$
This absolutely converges in operator norm by smoothness; $\|A_N(\chi_N a)\|\le\sum_\ell\|a_\ell\|_\infty$. One may use the simple cyclic shift convention in (1). For each fixed finite set of $\ell$, every nonzero term lies in a centered chart with no aliases for sufficiently large $N$; all omitted Fourier tails are uniformly small in operator norm. We will not multiply such untruncated tails by the potentially order-$N$ generator norm.

## 1. Exact commutator and all-state norm bound

Use the TRACE-1262 convention $[k,w]=k\cdot Jw$, $J(q,p)=(-p,q)$. The exact no-seam generator of the physical adjoint kick is $D_N=iN[A_N,\cdot]$ (here $A_N$ inside the bracket is the fixed physical kick Hamiltonian). Its Weyl coefficient action is the finite sum
$$
 D_N=\sum_{k\in\mathcal K} c_{k,N}(w)T_k,\qquad
 c_{k,N}(w)=-2N g_k\sin(\pi[k,w]/N),
 \quad C_k\cdot w=-2\pi g_k[k,w].
$$
The sign follows by multiplying equation (1) of TRACE-1262 by $i$; using the opposite adjoint convention reverses all generator signs and changes none of the estimates. There can be phase signs in integer aliases away from the central chart, but the commutator with each fixed finite shift observable in (1) meets the generator only within the central chart. Indeed if either ordered term is nonzero, its observable endpoint lies in the support of $\chi_N$ and all visited labels differ from it by at most a fixed finite sum of shifts. This includes terms whose endpoints are just outside the support.

For a trigonometric polynomial in $\theta$, put $h_{\ell,N}(w)=\chi_N(w)a_\ell(w/|w|)$. The exact coefficient of the $(k+\ell)$ shift in the commutator is
$$
 c_{k,N}(w)[h_{\ell,N}(w-k)-h_{\ell,N}(w)]
       +h_{\ell,N}(w)[c_{k,N}(w)-c_{k,N}(w-\ell)].            \tag{2}
$$
On a fixed bounded enlargement of the support,
$$
 \begin{split}
 |c_{k,N}(w)|&\le C|w|,\quad
 |c_{k,N}(w)-C_k\cdot w|\le C |w|^3/N^2,\\
 \|\nabla c_{k,N}(w)-C_k\|&\le C |w|^2/N^2,\\
 \|\nabla h_{\ell,N}(w)\|&\le C_a/|w|,\qquad
 \|D^2h_{\ell,N}(w)\|\le C_a/|w|^2 .
 \end{split}                                                    \tag{3}
$$
These are the elementary sine and cosine Taylor bounds and derivatives of the normalized direction with the logarithmic cutoff. They apply also along the fixed segments in (2), and when the support is entered or left smoothly. Outside the enlarged support the commutator terms vanish. Replacing the first difference by $-k\cdot\nabla h$ and the second by $C_k\cdot\ell$ gives, uniformly in all labels, an error bounded by
$$
 C_a\big((R'_N)^{-1}+(S'_N/N)^2\big).
$$
For the first part, the second-order Taylor remainder is multiplied by $O(|w|)$, and the cubic sine error is multiplied by the first derivative $O(|w|^{-1})$. For the second part use the derivative error in (3) along the fixed $\ell$ segment, not a separate bound at either endpoint. The leading expression is
$$
    -(C_k\cdot w)k\cdot\nabla h_{\ell,N}
                       +(C_k\cdot\ell)h_{\ell,N}.
$$
The derivative of the radial cutoff costs an additional $O_a(\eta_N)$, because $|w|\,|\nabla\chi_N|=O(\eta_N)$. Summing finitely many shift operator norms yields
$$
 \big\|[D_N,A_N(\chi_N a)]-A_N(\chi_N\mathcal L a)\big\|
 \le C_a\big((R'_N)^{-1}+(S'_N/N)^2+\eta_N\big).              \tag{4}
$$
Here $\mathcal L$ is the fixed order-zero angular vector field
$$
 \mathcal L a=X(\theta)\cdot\nabla_\theta a
   -((DX(\theta))^T w)\cdot\nabla_w a,\qquad
    X(\theta)=\sum_k(C_k/(2\pi i))e(k\cdot\theta),
$$
with $a$ extended homogeneously of degree zero in $w$. In the stated convention this is the classical Hamiltonian flow generator $X=-J\nabla g/(2\pi)$ and its normalized cotangent lift. This also follows from the actual physical pair-difference coordinates in TRACE-1262 §2. The conjugate-representation orientation, if chosen, uses the inverse flow consistently. In particular (4) is a global operator-norm comparison without any assumption on a tested vector's support. It is not the raw generator difference, which can grow like $(S'_N)^3/N^2$ and would incorrectly require $S'_N=o(N^{2/3})$.

## 2. Fixed-time transport, uniformly over mixed states

Write $\widetilde\Phi_t$ for the flow of $\mathcal L$ on the torus times unit directions, and $a_t=a\circ\widetilde\Phi_t$. On every fixed bounded time interval all derivatives of this smooth family are bounded, since the base flow is smooth and $D\Phi_t$ is invertible. Let $a_t^{(L)}$ retain the finitely many Fourier indices $|\ell|\le L$ of $a_t$. Since $\partial_t a_t=\mathcal L a_t$, the residual $\partial_t a_t^{(L)}-\mathcal L a_t^{(L)}$ tends to zero as $L\to\infty$ in the sum of uniform Fourier coefficient norms, uniformly in that time interval. Indeed Fourier truncation converges uniformly in every fixed smooth seminorm, and $\mathcal L$ is a fixed first-order smooth operator on the compact cosphere. Every such truncated family meets (4) with a constant depending on $L$ but not on $N,t$.

Apply exact unitarity and Duhamel to the differentiable operator $e^{-tD_N} A_N(\chi_N a_t^{(L)})e^{tD_N}$. Its derivative is the preceding residual plus the error in (4), conjugated by unitary factors. Integrating, first sending $N\to\infty$ at fixed $L$ and then $L\to\infty$, controls the omitted initial and final Fourier tails in norm and gives
$$
 \sup_{|t|\le T}\big\|e^{tD_N} A_N(\chi_N a)e^{-tD_N}
           - A_N(\chi_N(a\circ\widetilde\Phi_t))\big\|\to0        \tag{5}
$$
for each fixed $T$. In particular the untruncated symbol was never commuted with the large full generator; only its compact-manifold transport residual and its direct operator tail were needed.

A physical simultaneous Weyl translation on the torsion grid acts on single-pair coefficients by multiplication with the corresponding character of $w$ (possibly a fixed symplectic relabel of the translation parameter). Conjugating (1) multiplies the $\ell$ shift by precisely that $\ell$ character, giving the exact base translation action. Nearest-grid translations approximate every fixed continuous translation on every fixed finite Fourier set, hence on (1). The actual bare metaplectic acts by the exact linear label relabel as in TRACE-1262 §6. On the finite-shift terms with sublinear support no wrap occurs in either direction of the linear transform; it produces the corresponding linear cotangent lift of the base map. Replacing the cutoff with its linear transform costs $O(\eta_N)$ since the logarithmic norms of $w$ and its fixed invertible linear image differ by a uniformly bounded amount. Fourier tails remove the finite-shift restriction as before. Thus (5), bare covariance and nearest-grid translations imply the analogous angular transport for every fixed actual finite word in translations and their conjugates by the physical adjoint action. The cutoff on both sides is the same $\chi_N$, even though individual transported labels need not stay in a sharp annulus.

## 3. Positive angular subprobability and removal of all escaping sublinear chord mass

Let $\rho_N$ be any trace-one positive matrix in the one-pair Weyl space. Suppose it is approximately invariant in trace norm under the actual quantizations of each fixed word in the subgroup of commutators generated by translations and their $F^{-1}$ conjugates. This hypothesis holds, for example, for the reduced one-pair density of an almost-character tensor vector for which these exact words cancel their characters with a norm error tending to zero: conjugating its rank-one density costs at most twice the vector error in trace norm, partial trace is contractive, and the word acts diagonally on tensor factors. It is not an assumption that all tensor factors are independent.

Define the cutoff linear functional $\ell_N(a)=\operatorname{Tr}\rho_N A_N(\chi_N a)$. Its boundedness for smooth tests follows from (1). Positivity in the limit does not require the mixed state to be concentrated where $\chi_N=1$. For any real smooth $a\ge0$ and $\epsilon>0$, set $f=\sqrt{a+\epsilon}$ on the compact cosphere. For a finite Fourier truncation $f^{(L)}$ the shift product and adjoint of (1) give
$$
 \left\|A_N(b_Nf^{(L)})^*A_N(b_Nf^{(L)})
              -A_N\big(\chi_N |f^{(L)}|^2\big)\right\|
                                  \le C_{L,a,\epsilon}(R'_N)^{-1}.       \tag{6}
$$
Indeed moving a coefficient past a shift changes it by its first derivative times a fixed shift length. On the support enlarged by those shifts this is $O((R'_N)^{-1})$; all factors have bounded values and there are only finitely many terms. Their order-zero algebraic product equals $b_N^2|f^{(L)}|^2$ with Fourier multiplication. No global microlocal positivity theorem or Wigner probability assumption is needed. The norm discrepancy between $A_N(\chi_N|f^{(L)}|^2)$ and $A_N(\chi_N(a+\epsilon))$ tends to zero with $L$ by the Fourier sum bound. Since the operator on the left of (6) before subtraction is positive, $\liminf_N\Re \ell_N(a)\ge-\epsilon$ (the total mass is at most one). The same finite-shift adjoint calculation gives asymptotic conjugate symmetry of the functionals. Taking $\epsilon\downarrow0$ yields positivity.

Choose a subsequence on which the total masses $\ell_N(1)=\operatorname{Tr}\rho_N\chi_N$ converge, and use diagonal compactness on a countable dense family of smooth tests, dense also in the topology of summable uniform Fourier coefficient norms. The uniform such bound extends the convergence to all smooth tests. Positivity gives $|\ell(a)|\le \ell(1)\|a\|_\infty$ for real smooth $a$, so the limiting functional extends to a positive finite measure on the compact cosphere. From (5) and the analogous translation/bare word transport, approximate trace-norm invariance implies that this measure is invariant under the cotangent lifts of the actual commutator-word group. The trace error is bounded by the trace norm times the uniform observable norm, hence no high-frequency regularity of $\rho_N$ is assumed.

By TRACE-2047 §§2–3, the smooth closure of this classical derived group contains every Hamiltonian flow, and its cotangent lifts act continuously on the compact cosphere under smooth convergence. Invariance thus extends to all such flows. There is no nonzero finite positive invariant measure on this cosphere, by the local translation, rotation and reciprocal-stretch argument of TRACE-2047 §3 (a single block center and one angular direction suffice). Equivalently a symplectic quarter-turn identifies covector angles with tangent directions and yields exactly the same obstruction. Hence the mass $\ell(1)$ is zero. Because $\chi_N=1$ on the prescribed annulus, we conclude
$$
           \operatorname{Tr}\rho_N\,
                   {\bf1}_{\{R_N\le|w|\le S_N\}}\longrightarrow0.       \tag{7}
$$
Otherwise a subsequence would have positive mass and the above contradiction. Crucially this proof does not normalize or project a density state to a sharp annulus, which could destroy its commutator invariance; the slow cutoff transports in operator norm and yields the required positive subprobability directly.

**Scope.** This controls all growing sublinear scales simultaneously for approximately invariant one-pair reduced density states. It does not itself rule out mass on bounded nonzero Weyl chords or on macroscopic chords, nor classify which paired reduced densities arise for a given near-invariant high-degree tensor. The remaining arguments for those strata and the projection onto permutation invariant tensors must be supplied separately.
