# Exact unbiased two-coordinate-probe variance bounds for the native positive Abel and canonical pin

**Registry:** BGS-TRACE-1914. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** Keep the *same* literal fixed odd-dimensional \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), zero characteristic. Only the two prepared coordinate phase vectors are random. No control over the unweighted *mean* positive pair statistic or the canonical limit is claimed. This is a new evaluated variance bound on the actual unweighted observables. TRACE433 and TRACE435 already give calibrated single-preparation expectation and relative spatial pair concentration; their smooth-band bound scales with the full spatial pair mass. The independent two-preparation observable below has **exactly zero bias** and variance controlled by the signed Fourier band's *own nonnegative energy*, regardless of the total pair mass. In particular it yields an absolute vanishing mean-square error on any bounded actual canonical band even without the pair-count tightness hypothesis.

## 1. Exact covariance and finite two-probe identity

Use any unitary eigenbasis \(v_j\) of U, including any orthonormal choice within degeneracies, with eigenangles \(\theta_j\). Let \(\xi,\eta\in\mathbb C^N\) have independent uniform unit complex entries in the actual position coordinate basis, independent between the two vectors. These have squared norm N, corresponding physically to normalized states \(\xi/\sqrt N,\eta/\sqrt N\). Put
\[
 X_j=|\langle v_j,\xi\rangle|^2,\quad Y_j=|\langle v_j,\eta\rangle|^2,
 \quad B_{xj}=|v_j(x)|^2,\quad \mathbf 1=(1,\ldots,1)^{\mathsf T}.
\]
Both X,Y are nonnegative, have deterministic total mass N, and are independent. Unitarity gives both row and column sums of B equal to one. The exact two circular phase contractions give
\[
 \mathbb E X_j=1,\quad \mathbb E X_j X_k=1+\delta_{jk}-\sum_x B_{xj} B_{xk},\quad
 C:=\operatorname{Cov}X=\operatorname{Cov}Y=I-B^{\mathsf T}B.\tag{1}
\]
For (1), expand the four coordinate phase factors; the two pairings balance every exponent, and their overlap consists of the all-equal-coordinate terms, which must be subtracted once. The second pairing contracts the normalized eigenvector inner product and its conjugate, giving \(\delta_{jk}\). Since C is a covariance matrix and \(B^{\mathsf T}B\succeq0\), \(0\preceq C\preceq I\). These estimates do not require native eigenvector flatness or simple spectrum.

For *any* real symmetric N by N matrix F put
\[
 E_F=N^{-2}\mathbf 1^{\mathsf T}F\mathbf 1,\qquad
 \widehat E_F=N^{-2}X^{\mathsf T}F Y.
\]
Then \(\mathbb E\widehat E_F=E_F\) exactly. Expanding \(X=\mathbf1+x,Y=\mathbf1+y\), the three centered terms \(x^{\mathsf T}F\mathbf1,\mathbf1^{\mathsf T}Fy,x^{\mathsf T}Fy\) have pairwise zero covariance: each mixed expectation includes an independent centered vector linearly. Independence and (1) give the exact finite variance
\[
 \boxed{\operatorname{Var}\widehat E_F=N^{-4}
   \left(2(F\mathbf1)^{\mathsf T}C(F\mathbf1)+\operatorname{Tr}(FCFC)\right).}\tag{2}
\]
The second term is \(\|C^{1/2}FC^{1/2}\|_{\rm HS}^2\), bounded by \(\|F\|_{\rm HS}^2\) since both factors have norm at most one. Thus
\[
 \operatorname{Var}\widehat E_F\le N^{-4}
     \big(2\|F\mathbf1\|_2^2+\|F\|_{\rm HS}^2\big).\tag{3}
\]
If F is positive semidefinite (not necessarily entrywise nonnegative), then \(F^2\preceq\|F\|F\) by diagonalizing the real symmetric matrix, so
\[
 \operatorname{Var}\widehat E_F\le \frac{2\|F\|}{N^2} E_F+\frac{\|F\|_{\rm HS}^2}{N^4}.\tag{4}
\]
These identities concern real observables. In particular no unjustified substitution of the real part of a complex variance is necessary.

## 2. Positive Abel pair energy: relative variance uniformly small in every dimension

Fix \(a>0\), \(r=e^{-a/N}\), and use circular Poisson kernel
\[
 P_r(t)=\sum_{m\in\mathbb Z}r^{|m|}e^{imt}=\frac{1-r^2}{|1-re^{it}|^2}.
\]
Define the real symmetric matrix \(K_{jk}=P_r(\theta_j-\theta_k)\). It is entrywise positive and PSD by the Fourier expansion: each cosine matrix is the sum of two real rank-one PSD matrices. All diagonal entries equal \(d=P_r(0)=(1+r)/(1-r)\le C_a N\), and every entry is at most d by the scalar formula. With raw \(p_m=\operatorname{Tr}U^m\), the full normalized native positive pair energy is
\[
 S=S_N(a)=N^{-2}\mathbf1^{\mathsf T}K\mathbf1
          =N^{-2}\sum_{m\in\mathbb Z}r^{|m|}|p_m|^2\ge1.\tag{5}
\]
The m=0 summand is exactly one, independent of degeneracies. No diagonal or low-time removal is made. Equivalently S is the Poisson-smoothed all-pair measure at width a/N. In physical return notation \(b_m=\langle \xi/\sqrt N,U^m\xi/\sqrt N\rangle\), \(c_m\) defined analogously for \(\eta\), its exact unbiased, nonnegative estimate is
\[
  \widehat S=N^{-2}X^{\mathsf T}K Y
       =\sum_{m\in\mathbb Z}r^{|m|} b_m\overline{c_m}\ge0.\tag{6}
\]
The sum is real since the m and −m summands are conjugates, and absolutely convergent since \(|b_m|,|c_m|\le1\). The spatial expression proves its positivity. It is defined by the actual matrix powers or by grouped weighted spectral masses; it does not require resolving coincident eigenangles.

Write \(R_j=(K\mathbf1)_j\ge0\). Cauchy--Schwarz in the positive semidefinite K inner product gives
\[
 R_j^2\le K_{jj}\mathbf1^{\mathsf T}K\mathbf1=d N^2 S,
 \quad \sum_jR_j=N^2S,
 \quad \|K\mathbf1\|_2^2\le\sqrt{dN^2S}\;N^2 S.
\]
Entrywise positivity also gives \(\|K\|_{\rm HS}^2=\sum_{jk}K_{jk}^2\le d N^2 S\). These inequalities do not require any spectral counting bound. Insert them into (3):
\[
 \boxed{\operatorname{Var}\widehat S\le \frac{2\sqrt d}{N} S^{3/2}+\frac d{N^2}S
       \le C_a\left(\frac{S^{3/2}}{\sqrt N}+\frac SN\right).}\tag{7}
\]
Therefore \(\operatorname{Var}(\widehat S/S)\le C_a/\sqrt N\) for *all* U, since \(S\ge1\). In particular \(\widehat S/S\to1\) in L² independently of how rapidly the true positive pair mass diverges. Along \(N=41^n\) this ratio tends to one almost surely by Chebyshev and Borel--Cantelli, for each fixed a, and simultaneously for a countable family of fixed a. No independence across dimensions is required. This is a genuine relative readout theorem, not an upper bound on S itself.

## 3. Native deterministic short input, and sharper canonical variance

Let \(L=\lfloor c\log N\rfloor\) be small fixed logarithmic clock as in TRACE433, §1 equation (1): for all sufficiently large native odd N and \(1\le |m|\le L\), \(\max_{x,y}|(U^m)_{xy}|\le N^{-\eta}\). Thus \(|p_m|/N\le N^{-\eta}\). Use the normalized Fejér filter \(F_L(t)=L^{-2}|\sum_{h=0}^{L-1}e^{iht}|^2\). Every translated integral against \(\mu=N^{-1}\sum_j\delta_{\theta_j}\) is bounded by the sum of absolute Fourier coefficients:
\[
  \int F_L(t-\alpha)d\mu(t)\le L^{-1}+N^{-\eta}\le C/L.
\]
Since \(F_L\ge c_0>0\) for circular angular distance \(\le1/L\), using \(|\sin(Lt/2)|\ge c L|t|\) there and \(|\sin(t/2)|\le|t|/2\), every such arc contains at most CN/L labels. The actual scalar trace prefix TRACE651 (L1) provides the same estimate with its longer fixed logarithmic clock; alternatively its arbitrary-start bound (L2) summed in successive blocks gives directly \(S=O_a(N/\log N)\) with the normalization in (5), not O(1).

For the stronger row estimate, uniformly on the circle \(P_r(t)\le C_a N/(1+N^2|t|_{\mathbb T}^2)\), where \(|t|_{\mathbb T}\in[0,\pi]\) denotes circular distance in radians. A central arc of radius 1/L has at most CN/L labels. The two shell arcs at distances in \([h/L,(h+1)/L]\) each have at most CN/L labels and kernel at most \(C_a N/(1+(Nh/L)^2)\). Summing those positive bounds (and dropping the finite cutoff on h) yields
\[
 \max_j \sum_k K_{jk}\le C_a N^2/L,\quad S\le C_a N/L.\tag{8}
\]
This is the actual native short-input estimate; it is not itself microscopic pair tightness. Only the moving-origin relative cancellation of the exact native estimator below improves; no marked-history deletion is used as an unmarked estimate.

Use the canonical weight \(w(t)=16(1-4|t-3/2|)_+^2\), supported on [5/4,7/4], or any fixed nonnegative compactly supported Lipschitz weight whose weak first derivative has finite total variation, supported on the positive half-line. Put
\[
 F_{jk}=\sum_{m\in\mathbb Z} w(m/N)\cos(m(\theta_j-\theta_k)),\quad
 V=E_F=N^{-2}\sum_{m\ge1} w(m/N)|p_m|^2\ge0.
\]
F is a real PSD matrix, but need not be entrywise nonnegative. It is the exact canonical band for the prescribed w; \(\widehat V=\sum_{m\ge1}w(m/N)\operatorname{Re}(b_m\overline{c_m})\) is the exactly unbiased same-matrix two-preparation statistic. The canonical weight has piecewise affine derivative with finite variation including its central corner. To bound F without assuming a microscopic pair cap, set \(f_m=w(m/N)\). The elementary finite geometric identity and two discrete summations by parts give
\[
 \left|\sum_m f_m e^{imt}\right|\le C_w N,
 \qquad |1-e^{it}|^2\left|\sum_m f_m e^{imt}\right|
       \le \sum_m |f_{m+1}-2f_m+f_{m-1}|\le \frac{\operatorname{TV}(w')}{N}.\tag{9}
\]
For the last inequality, with \(h=1/N\), write the second difference as \(\int_0^h (w'((m+s/h)h)-w'((m-1+s/h)h))ds\) (equivalently at arguments \(mh+s\) and \((m-1)h+s\)). For almost every s the sampled successive increment sum is at most TV(w'); sum absolute integrals and integrate. Compact support gives the first bound. Comparing (9) with \(|1-e^{it}|\ge 2|t|_{\mathbb T}/\pi\) and the two-sided elementary Poisson bound \(P_{e^{-a/N}}(t)\asymp_a N/(1+N^2|t|_{\mathbb T}^2)\), we get
\[
 |F_{jk}|\le C_{a,w}K_{jk},\qquad
 \|F\|_{\rm HS}^2\le C_{a,w}N^3 S.\tag{10}
\]
The Poisson bound follows directly since \(1-r\asymp_a N^{-1},1-r^2\asymp_a N^{-1}\), and \(|1-re^{it}|^2=(1-r)^2+4r\sin^2(t/2)\). The matrix norm is bounded by its HS norm, and also by the maximum absolute row sum because F is real symmetric (apply weighted Cauchy/Schur or compare each row eigenvector at its largest component). Hence
\[
 \|F\|\le C_{a,w}\min(N^{3/2}\sqrt S,\;N^2/L),\tag{11}
\]
where the second alternative uses (8), and only that alternative requires the native short input. Inserting (10)--(11) into (4) proves the native bound
\[
 \boxed{\begin{aligned}
 \operatorname{Var}\widehat V &\le C_{a,w}\left[
       V\min\!\left(\sqrt{S/N},\frac1L\right)+\frac SN\right]\\
 &\le \frac{C_{a,w}}{L}(1+V).
 \end{aligned}}\tag{12}
\]
Without the native input one still has the first displayed inequality with just the \(\sqrt{S/N}\) alternative. The physical observable \(\widehat V\) need not itself be positive; it estimates the positive mean V, which is exactly unweighted. The sign of the kernel F causes no loss of V in its own linear variance term, because PSD, not entrywise sign, was used in (4).

Thus \(\mathbb E[(\widehat V-V)^2/(1+V)^2]\le C_{a,w}/(L(1+V))\), uniformly for the actual native sequence. More strongly the absolute mean squared error tends to zero whenever \(V=o(L)\), in particular when V is bounded, **without** assuming that S or the spatial factorial count is bounded. An unbounded V along a subsequence forces its two-preparation estimators to be unbounded in probability along that same subsequence. Conversely convergence in probability to any finite constant forces deterministic V bounded and convergent to the same constant. This follows by the relative bound for the divergent case and absolute bound for the bounded case. Compare TRACE435, §Central Heisenberg form factors: that one-state comparison is calibrated in mean by a contact subtraction and its signed band concentration used \(P_1=O(1)\). Here independence eliminates the contact bias even at repeated eigenangles and (2) moves the canonical-band's own energy inside the variance bound. The exact target \(8/3\) for this weight is not established by either estimate.

## 4. Positive truncation and operational timing

In (6) truncating all clocks to \(|m|\le H\) has an absolute error at most \(2r^{H+1}/(1-r)\le C_a N e^{-aH/N}\), using unit-normalized state returns. Choosing \(H=\lceil c_a N\log N\rceil\) for sufficiently large fixed \(c_a\) gives deterministic o(1) error uniformly over the actual two preparations, independent of the spectral pair mass. No truncation is needed for the canonical weight, supported on a fixed O(N) range. These are exact physical matrix-return estimates, not evaluations of the matrix powers through Heisenberg by short-time propagation. All statements apply with a single common spectral phase origin; the row kernels use only differences and are unchanged by simultaneous rotation of both measured spectra. Independent states are required, not independent origin shifts.

**Limitations.** The unknown scalar (S) may still grow as O(N/log N), and the native signed canonical V may be unbounded. Formula (12) proves neither an O(1) mean bound nor the Sine₂ limit. It does not import an external theorem beyond maintained native short-time (TRACE433; optional stronger TRACE651). It avoids transferring a bound on a marked equality history sector to the unweighted pair law. The evaluated variance makes the complete native positivity and canonical-band readout quantitatively reliable despite the missing mean; the actual mean remains the breakthrough target.
