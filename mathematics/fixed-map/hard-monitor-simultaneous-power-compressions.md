# One spatial code for a logarithmic window of hard-monitor powers

**Registry:** BGS-TRACE-1855. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Simultaneous spatial moment compression.** Let \(D=PQP\) be the actual hard four-endpoint monitor on the fixed tower \(N=41^n\), \(\tau=10^{-80}\), with \(d=N^4\), and set \(c=(\log(3+2\sqrt2))D_2/2\). There is a native short-clock constant \(a>0\). For each fixed \(0<\alpha<a\) put
\[
 m=\lfloor\alpha\log N\rfloor,\qquad
 \ell=\lfloor3m/4\rfloor,\qquad p=\lfloor m/8\rfloor .
\]
At all sufficiently large tower levels there is a multiplicity \(M\gtrsim_\alpha N^{4-c\alpha}\) and a fixed \(\delta>0\) with the following conclusions on the retained space, also after removal of the reducing rank-two permutation block.

1. For **every** complex \(k\)-dimensional contraction \(B\), if \((p+1)k\le M\), a single isometry \(Z:\mathbb C^k\to\mathcal H\) satisfies simultaneously
\[
 \max_{0\le s\le p}\|Z^*D^sZ-\gamma_{\ell,s} B^s\|\le C N^{-\delta},
 \qquad \gamma_{\ell,s}=
 \frac{\sum_{j=0}^{\ell-1-s} u_j u_{j+s}}{\sum_{j=0}^{\ell-1}u_j^2},
 \quad u_j=\sin\frac{(j+1)\pi}{\ell+1}.                         \tag{1}
\]
Here \(\gamma_{\ell,0}=1\), and \(0\le 1-\gamma_{\ell,s}\le s^2(1-\cos(\pi/(\ell+1)))\). The weights are uniformly separated from zero on this window. Dividing each compressed moment by its known positive coefficient gives a polynomial-accuracy reconstruction of \(B^s\). The **unweighted physical** error is at most \(C N^{-\delta}+C(s/\ell)^2\): it vanishes for \(s=o(\log N)\), not in general uniformly to zero at a fixed positive fraction of the window.
2. For every fixed \(0<\rho<1\) and every \(\|B\|\le\rho\), the stronger capacity requirement is only \(k\le M\). A single isometry, in general a different one, gives **unfiltered** approximation
\[
          \max_{0\le s\le p}\|Z^* D^s Z-B^s\|
                    \le C_{\rho,\alpha} N^{-\delta_{\rho,\alpha}}   \tag{2}
\]
for some fixed \(\delta_{\rho,\alpha}>0\). Both bounds are operator norms independent of target dimension and of normality. The same code works on every tested date for its chosen target, not for all targets simultaneously. These are positive powers, not mixed words in \(D,D^*\); no invariant target dynamics, transfer of complex eigenvalues or unmonitored form-factor law follows.

## 1. An approximately isometric native shift with simultaneous powers

We use the colored short-clock result at its historically reviewed source SHA-256 `c309ddb4780d267cd5ab3770af613c68bde3f9319ba8ba8f960b7f8809a756fc`. For every integer \(m'\) in the shortened logarithmic corridor it supplies a subspace \(E_{m'}\) of dimension \(\ge c_0d e^{-c m'}\), a fixed \(\kappa>0\), and \(\eta=O(N^{-\kappa})\). For all vectors \(x\) of this subspace, each \(0\le j<m'\) diagonal \(\|D^jx\|^2\) differs from \(\|x\|^2\) by at most \(\eta\|x\|^2\); all distinct inner products \((D^p x)^*D^j x\) cost at most \(\eta\|x\|^2\) for \(0\le p<m'\), \(0\le j<m'+M_0\) and \(|j-p|\le m'+1\), with native fixed exit delay \(M_0\ge1\). We only use dates \(j\le m'\). This is a quadratic-form estimate on an entire linear subspace, not a purported product decomposition of a finite native operator.

To work on the literal retained space, take \(m'=m+1\) and first intersect \(E_{m+1}\) with the orthogonal complement of the reducing permutation block if that block is to be removed (cost at most two). Let \(X\) be the inclusion of that subspace and set \(L=X^*D^*DX=I+O(\eta)\), using the early diagonal at date one. Then \(S=DXL^{-1/2}\) is an isometry into the retained space and into the chosen complement. Its range \(E\) has the same dimension, which we denote \(M\). All the above estimates transfer to \(S\), for \(0\le q<m\), \(0\le j\le m\), with error \(C\eta\): the block \(S^*(D^q)^*D^j S\) is the corresponding block at original dates \(q+1,j+1\), conjugated by \(L^{-1/2}\). The new zero diagonal is exact. For distinct dates, polarization bounds the operator norm of the compressed block by twice its numerical radius: test \(v+i^t w\) for \(t=0,1,2,3\) and use that the four squared norms of two unit vectors sum to eight. This gives bounds in operator norm for *different* columns. For diagonal blocks the quadratic-form error already bounds their operator norm because those blocks are selfadjoint. We use \(E\) as the multiplicity space with inclusion \(S\), identifying isometric copies where convenient.

Define a raw synthesis map \(Y:\mathbb C^\ell\otimes E\to\mathcal H\) by \(Y(e_j\otimes x)=D^j Sx\) for \(0\le j<\ell\). For every \(0\le s\le p\), its block moments are
\[
        (Y^*D^sY)_{qj}=S^*(D^q)^*D^{j+s} S.
\]
Here \(j+s\le\ell-1+p\le m\) and \(q<\ell\). The whole block matrix differs from \(J_\ell^s\otimes I_E\) in operator norm by \(\Delta=C\ell\eta\): each block error is at most \(C\eta\), and row and column sums of these norms are at most \(C\ell\eta\). This estimate costs **no multiplicity factor**. When \(j+s\ge\ell\) the model entry is zero and the native entry is off-diagonal against every earlier tested \(q<\ell\); no terminal smallness or late/late orthogonality is needed. The case \(s=0\) gives the Gram matrix \(G=Y^*Y=I+O(\Delta)\). For \(\Delta\le1/2\), \(W=YG^{-1/2}\) is an isometry, \(\|G^{-1/2}\|\le\sqrt2\), \(\|G^{-1/2}-I\|\le2\Delta\). Applied to each actual block moment, not a product of compressed one-step matrices, this proves
\[
       \max_{0\le s\le p}\|W^*D^s W-J_\ell^s\otimes I_E\|
                             \le 8\Delta .                         \tag{3}
\]
The left side at zero is exactly zero. The same \(W\) and the same Gram correction serve every date. With fixed \(\alpha\) the error is \(O(N^{-\delta})\) for any sufficiently small \(0<\delta<\kappa\), and the native dimension lower follows from \(m+1=\alpha\log N+O(1)\). This is a simultaneous spatial model for true positive powers; it does not assert an almost-reducing block of \(D\).

## 2. Arbitrary contractions: an explicit delay dilation and a controlled scalar filter

On \(p+1\) copies of the target space write \(F_B=(I-B^*B)^{1/2}\), \(F_*=(I-BB^*)^{1/2}\), and define
\[
 U(x_0,x_1,\ldots,x_p)
   =(Bx_0+F_* x_p,\ F_B x_0-B^*x_p,\ x_1,\ldots,x_{p-1}).        \tag{4}
\]
We take \(N\) large enough for \(p\ge1\). This is unitary: the two coupled entries form a unitary defect block; \(BF_B=F_*B\) follows immediately in singular coordinates and gives zero cross terms and identity diagonals. The remaining entries are a permutation of registers. With \(I_0\) insertion into register zero, for \(0\le s\le p\) one has \(I_0^*U^s I_0=B^s\). Indeed, starting from register zero, no signal returns through the last register before step \(p+1\). This finite construction is only used for the **target**; \(U\) is not the native \(D\).

Embed the dilation space isometrically into \(E\) (dimension requirement \((p+1)k\le M\)). With \(C_\ell=\sum_j u_j^2=(\ell+1)/2\), define an isometry into \(\mathbb C^\ell\otimes E\) by
\[
          T x=C_\ell^{-1/2}\sum_{j=0}^{\ell-1}
                           e_j\otimes u_j U^{-j}I_0x .
\]
The spatial date registers are mutually orthogonal, and each map \(U^{-j}I_0\) is isometric; hence \(T^*T=C_\ell^{-1}\sum_j u_j^2 I=I\). Direct multiplication by the **forward** shift gives
\[
 T^*(J_\ell^s\otimes I)T=
 C_\ell^{-1}\sum_{j=0}^{\ell-1-s}u_ju_{j+s}I_0^*U^{j+s}U^{-j}I_0
                       =\gamma_{\ell,s} B^s .
\]
The negative exponent in \(T\) is essential. To control the coefficients, extend the real sine vector by zero to the integer line and let \(J\) there be the bilateral shift. Then \(1-\gamma_{\ell,s}=\|J^s u-u\|^2/(2C_\ell)\). Telescoping differences of the unitary shift gives \(1-\gamma_{\ell,s}\le s^2(1-\gamma_{\ell,1})\); the two-ended finite tridiagonal recurrence gives \(\gamma_{\ell,1}=\cos(\pi/(\ell+1))\). In our chosen corridor \(p/(\ell+1)\le1/4\) for large \(m\), so \(\gamma_{\ell,s}\ge1-\pi^2/32>0\). Setting \(Z=WT\) in (3) proves (1), including the explicit distinction between scalar-calibrated output and unweighted physical moments.

## 3. Strict contractions: defect encoding with no filter and no extra target dimensions

For \(\|B\|\le\rho<1\), embed just the target space into \(E\), and use
\[
        T_B x=\sum_{j=0}^{\ell-1}e_j\otimes F_B B^j x .
\]
On the finite register take its ordinary reversal to convert the forward model shift to its backward adjoint. For \(0\le s\le p\) telescoping gives the exact identities
\[
 \begin{split}
  T_B^*T_B &= I-(B^\ell)^*B^\ell=:G_B,\\
  T_B^*((J_\ell^*)^s\otimes I)T_B
     &=\sum_{j=0}^{\ell-1-s}(B^j)^* (I-B^*B) B^{j+s}
       =B^s-(B^{\ell-s})^*B^\ell .
 \end{split}
\]
The last product costs at most \(\rho^{2\ell-s}\). Since \(\|G_B-I\|\le\rho^{2\ell}\), the same elementary inverse square-root normalization used in (3) changes the normalized moment by at most \(C\rho^{2\ell-s}\) for all sufficiently large \(\ell\). Thus one common isometry \(Z=W(\mathrm{reverse}\otimes I)T_B G_B^{-1/2}\) satisfies
\[
 \max_{0\le s\le p}\|Z^*D^sZ-B^s\|
                       \le 8\Delta+C\rho^{2\ell-p}.
\]
Here \(2\ell-p=(11/8)\alpha\log N+O(1)\). This proves (2), for example with any sufficiently small \(\delta_{\rho,\alpha}<\min(\kappa,(11/8)\alpha|\log\rho|)\). There is no analogous uniform conclusion in this argument as \(\rho\uparrow1\); for \(B\) unitary the defect encoding would vanish identically. Nilpotent shifts also show that a demand for an *exact* unit-modulus one-step compression would force invariant unitary dynamics and cannot be inferred merely from their numerical-range disk.

## 4. Optional adversarial deletions and perturbations

Suppose a prescribed target-space host \(G_0\) in the native Hilbert space has codimension \(g\), and an arbitrary perturbation \(R\) has rank \(r\); no norm bound is imposed. Before building \(Y\), restrict the multiplicity space to all \(x\) with \(D^j Sx\in G_0\) for \(0\le j<\ell\) and \(R D^jSx=0\) for \(0\le j<m\). These are linear restrictions of total codimension at most \(\ell g+mr\). The retained multiplicity is at least \(M-\ell g-mr\). The above conclusions remain valid if their dimension conditions use this reduced budget. In fact \(\operatorname{ran}Y\subset G_0\), and for all \(0\le s\le p\), \((D+R)^s Y=D^sY\) by induction: at an intermediate date every required index is at most \(\ell-1+p-1<m\). Gram normalization and the target encoding therefore give **the same** \(Z\) working for both matrices, despite arbitrarily large \(\|R\|\). If working on a preselected reducing native summand, the perturbation is an endomorphism there or the comparison is taken in the common full ambient space. These sufficient codimension costs need not be optimal; if their reduced budget is nonpositive the assertion is vacuous.

**Dependencies and nonclaims.** Native inputs: the literal monitor of TRACE-1603 and the colored short-clock subspace with its above exact source digest. The single-step scalar/matricial compression results give perspective but are not used in (3). The finite delay dilation, sine taper and defect telescoping are derived explicitly. Neither individual complex eigenvalues of \(D\) nor the bare uncompressed quantum operator are reconstructed. No sharp lower bound for all possible multi-time embedding dimensions or maximal accuracy is asserted.
