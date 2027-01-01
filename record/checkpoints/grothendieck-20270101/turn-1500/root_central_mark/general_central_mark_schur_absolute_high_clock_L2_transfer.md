# Absolute microscopic-band signed transfer for complete centrally marked corrected determinants

Scope: companion to the actual TRACE765/766 fixed-vacuum Schur bridge (spectral_positive, source 2e2cc1c8934dcfc8fc038cf2c7807046a8b3cc5acba45141b4ecc78dc9cfeedc). This strengthens its bounded log error to an error tending to zero in the full signed coefficient Hilbert norm, uniformly over guiding contraction and every finite color polydisk. It neither equates translated-cut marks to hard base multiplication nor evaluates the original BGS remainder.

## 1. General dimension-sensitive comparison

Let $A$ be any $N\times N$ contraction, and $F(z)$ any analytic matrix on a neighborhood of the closed disk $|z|\le r=e^{-s/N}$, $s>0$ fixed. Assume $\sup_{|z|\le r}\|F(z)-A\|\le C N^{-2}$ with uniform $C$. Define $\delta(z)=\log\det(I-zF(z))-\log\det(I-zA)$, normalized at zero. Put $R=(I-zA)^{-1}$ and $K=-zR(F-A)$. Uniformly $\|K\|\le CN^{-2}(1-r)^{-1}=O_s(N^{-1})<1/2$ for large $N$, so the arguments are nonzero and the log is the absolutely convergent trace power series of $I+K$. The nuclear ideal estimate and the power series give pointwise
$$ |\delta(z)|\le 2\|K\|_1\le 2C N^{-2}\|R\|_1.$$
Crucially use the **angular** resolvent, rather than its worst-case operator bound. With normalized circle measure,
$$\int_0^{2\pi}\|R(re^{i\theta})\|_{HS}^2\frac{d\theta}{2\pi}
=\sum_{k\ge0} r^{2k}\|A^k\|_{HS}^2\le\frac{N}{1-r^2}.$$
The equality is ordinary matrix-entry Parseval and the inequality uses only contractivity, with no normality or randomness. By $\|R\|_1^2\le N\|R\|_{HS}^2$,
$$\boxed{\int|\delta(re^{i\theta})|^2\frac{d\theta}{2\pi}\le \frac{4C^2}{N^2(1-r^2)}=O_s(N^{-1}).}\tag{1}$$
In particular $\sum_{m\le bN}|[z^m]\delta|^2=O_{s,b}(N^{-1})$, even for fully $z$-dependent $F$. No uniform continuity of the individual orbit weights is invoked.

## 2. Application to the literal corrected lift with arbitrary central colors

Write $T_B=B^\sharp E_N$ for the original corrected lift and any guiding contraction $B$. The cited fixed-vacuum Schur bridge proves $F_B(z)=BU_N+O(N^{-2})$ uniformly for $|z|\le1$ and all $B$, and exact factorization
$$\log D_{T_B}(z)=\log D_{Q_0T_BQ_0}(z)+\log D_{BU_N}(z)+\delta_B(z),$$
where $Q_0$ is the fixed bare complementary block. Its contraction norm is at most $.4$ in the fixed adapted norm; its trace norm is $O(N)$ by the TRACE765 two packet radius gaps. Hence
$$|[z^m]\log D_{Q_0T_BQ_0}|=|\operatorname{Tr}(Q_0T_BQ_0)^m|/m\le C N(.4)^{m-1}/m.$$
For $0<a<b<\infty$ the complete high-clock coefficient squared sum of the inner block is exponentially small, uniformly in $B$. Equation (1) now gives
$$\sum_{aN\le m\le bN}m^{-2}|\operatorname{Tr}(T_B^m)-\operatorname{Tr}((BU_N)^m)|^2=O_{a,b}(N^{-1}).\tag{2}$$
In particular this holds for $B=I$, and subtracting the unmarked trace difference costs at most a fixed factor. For the actual soft POVM colors let $B(t)=I-\sum_c E_c+\sum_c t_c E_c$, $E_c\ge0$, $\sum E_c\le I$, $|t_c|\le1$. This is a contraction by compression of the diagonal multiplier on the frame analysis isometry. The log errors are holomorphic in $t$ on the color polydisk, continuous on its closed boundary (the gap for the determinant holds uniformly), and normalized at $z=0$. Integrate (2), after subtracting the $B=I$ counterpart, over all color angles. Parseval gives, for the log ratio difference $G$ (corrected minus physical),
$$\boxed{\sum_{\nu}\sum_{aN\le m\le bN}|[z^m t^\nu]G|^2=O_{a,b}(N^{-1}).}\tag{3}$$
The constant is uniform in the number, positions and shape of colors, and also covers any different holomorphic family of guiding contractions. This does not rely on multiplying the fixed-word errors by word or color multiplicity.

## 3. Absolute signed quadratic transfer

In the band let $x,y$ be the full corrected and physical log coefficient vectors of the aperture ratio, including all colors. The cited finite-rank/soft-Hardy cap gives $\|y\|_2=O((\log N)^C)$ for the sparse mesochart group. For clarity complex phases here use the arbitrary-contraction finite-rank cap, not the positive-attenuation-only estimate: write $B(t)-I=J^*(T-I)J$ with the common union-frame analysis $J$ and $\|T-I\|\le2$. Let $P$ be the Gaussian-tail spectral truncation of $J^*J$ of polylogarithmic rank, so $\|J(I-P)\|_{HS}\le N^{-A}$ for any fixed $A$ by increasing the cutoff. Then $I+P(B(t)-I)P$ is precisely a contraction, differs from $I$ by that rank and approximates $B(t)$ in trace norm $\le4\|J\|_{HS}N^{-A}$ uniformly in all colors. The microscopic resolvent gives negligible relative log for large $A$; the exact arbitrary finite-rank contraction Hardy bound and color Parseval yield the stated norm. For every bounded matrix $H$ on this coefficient space (arbitrary signed mask, projection or coupling, $\|H\|\le1$),
$$|\langle x,Hx\rangle-\langle y,Hy\rangle|\le\|x-y\|(2\|y\|+\|x-y\|)=O(N^{-1/2}(\log N)^C)=o(1).\tag{4}$$
The same conclusion holds for bilinear couplings of two differently colored apertures satisfying the same bound. In particular compact-band sign-changing weights in trace normalization $N^{-2}$ are permitted, by multiplying coordinates by the bounded factor $m/N$. No positivity of the selected coefficient weight is required. This is a true absolute, rather than relative-to-large-pressure, comparison for full summed marked generators. With no aperture $B=I$, the known actual TRACE115 positive Abel bound gives unmarked physical log energy $O(N/\log N)$ on $m\asymp N$; combining (2) with the same quadratic estimate yields $O((\log N)^{-1/2})=o(1)$ for bounded unmarked high-clock quadratic tests, even without an a priori $O(1)$ form factor bound. 

The limitation is exact: (3) and (4) control complete centrally marked determinants with translated periodic cuts and their exact phases. They do not control arbitrary masks inside a single coefficient's exponentially large individual geometric orbit expansion, or convert the original unmarked W6 base profile seam to the central color representation. That identification/cancellation and the actual weak Sine2 law remain open.

## 4. Sharp boundary warning: a complete color cap is not an unrestricted-mark cap

Even rank one can defeat this inference. Take any diagonal unitary with an eigenvalue $1$ and let $E$ be its corresponding rank-one projection. Then $B(t)=I-E+tE$, $|t|\le1$, is contractive and the exact physical color ratio log is
$$L(z,t)=\log(1-zt)-\log(1-z).$$
Its squared joint coefficient sum on the entire disk is $2\sum_{m\ge1}m^{-2}$, a universal constant, and on $m\asymp N$ it is $O(N^{-1})$. Yet the unrestricted-mark expansion around the boundary point $t=1$ has
$$[q^k]L(z,1+q)=-\frac1k\left(\frac z{1-z}\right)^k,
\qquad [z^m q^k]L(z,1+q)=-\frac1k\binom{m-1}{k-1}$$
for integers $m\ge k\ge1$. Already $k=1$ gives high-band squared mass $\asymp N$; each fixed higher $k$ grows like $N^{2k-1}$. This is an exact adverse model for deriving an unrestricted sparse-insertion coefficient bound from the complete polydisk cap, not an adverse claim about the literal BGS operator. The interior color series counts soft exterior returns, while the boundary Taylor series counts unchecked intermediate visits. A physical bridge must account for that distinction (including repeated/short visits), not apply Cauchy at a boundary point as if the entire unrestricted mark disk were contractive.
