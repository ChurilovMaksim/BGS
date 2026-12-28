# A sharp actual one-step high deficit throughout the first 47 literal tower levels

**Registry:** BGS-TRACE-1611.


Let \(N=41^n\), \(\tau=10^{-80}\), \(\beta=N\tau\); use the hard aperture \(G=\{k:\max(|k_1-k_2/\sqrt2|,|k_1+k_2/\sqrt2|)\le2048\tau N\}\). Its projector is \(P\), \(P_0\) denotes the ordinary total-zero Weyl block, \(Q_\beta=e^{i\beta L}Q_0\) is the true balanced transport at zero twist, \(Q_0\) its bare metaplectic, \(L=[J_A,\cdot]\), and \(A=\sum_wg_wW_w\) is the precise centered native score. We use normalized HS. This result is an operator-norm estimate on the actual finite hard map, not an estimate for the pinned spectral statistics. It is finite in \(n\), and does not contradict lossless one-step multiplicity in the later growing aperture.

### Two-copy absolute constants, matching scale

At each \(1\le n\le47\), \(P=P_0\): the smallest nonzero value of \(\max(|u(k)|,|s(k)|)=|k_1|+|k_2|/\sqrt2\) is \(1/\sqrt2\) and at \(n=47\), \(\beta<6.322\cdot10^{-5}<1/(2048\sqrt2)\), whereas \(n=48\) is already outside this regime. On the nonpermutation part of that block (which is entirely high), \(D_\beta=P_0Q_\beta P_0\) satisfies
\[
 \frac{\tau^2}{64\,000\,000}\ \le\ 1-\|D_\beta\|_{\rm op}^2
 \ \le\ 16\pi^2\tau^2\sum_w |g_w|^2 w_1^2. \tag{1}
\]
More generally, for this same purely neutral aperture and an independent testing phase \(\beta\), the lower side is \((1-2.34|\beta|)^2\beta^2/(62\,160\,000\,N^2)\) when \(2.34|\beta|<1\), and the upper side is \(16\pi^2(\beta/N)^2\sum|g_w|^2 w_1^2\) for any real \(\beta\). The almost invisible constant deficit in (1) is nevertheless a two-sided one-step law for all these literal levels, independently of \(\beta N\).

Indeed if \(Y=Q_0X\in P_0\), the vectors \([J_w,Y]\), \(w\) in the score, land in different nonzero total blocks: the 32 ordinary frequencies are distinct modulo every \(N\ge41\). Hence \(P_0L Y=0\) and \(\|L Y\|^2=\sum_w|g_w|^2\|[J_w,Y]\|^2\). The self-adjoint operator \(L\) obeys \(\|L\|\le4\|g\|_1\le4.68\) in degree two. By elementary spectral calculus on the real axis,
\[
 \|(e^{i\beta L}-I-i\beta L)Y\|\le\tfrac12|\beta|^2\|L\|\,\|LY\|,\quad
 \|(e^{i\beta L}-I)Y\|\le|\beta|\|LY\| .
\]
Thus the outgoing norm \(\|(I-P_0)Q_\beta X\|\) is bounded between \(|\beta|(1-2.34|\beta|)\|LY\|\) and \(|\beta|\|LY\|\) at small phase. This remainder is *relative to the full input Lie defect*, not an operator-norm error divided by its smallest singular value.

In the neutral symmetric Weyl basis \(Y=\sum_a f(a)T_a\otimes T_a^*\), the nonpermutation conditions are \(f(0)=0\) and \(\sum_{a\ne0}f(a)=0\). Ordinary vs modular-half rephasing does not change any single defect norm. As in the exact neutral commutator identity the squared defects at \(e_1,e_2\) sum to
\[
 E(f)=4\sum_{x,y}\left[\sin^2(\pi y/N)|f(x+1,y)-f(x,y)|^2+
 \sin^2(\pi x/N)|f(x,y+1)-f(x,y)|^2\right].
\]
The two negative directions contribute the same energies by translation or normality. The smallest of the four physical seed weights is \(|g_{0,1}|^2=1/40000\). By [TRACE-541, sharp axis inequality (1)](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_fgr_sharp_axis_poincare.md) we have \(\|f\|^2\le3108N^2E(f)\). Thus \(\|L Y\|^2\ge\|Y\|^2/(62\,160\,000\,N^2)\). The sum of squared in- and out-norms is exactly \(\|X\|^2\), giving the lower side of (1). For the upper side take \(f(a)=\sin(2\pi a_1/N)\), normalize, and use \(X=Q_0^{-1}Y\). The defect in any \(w\)-direction is at most \(4\|f(\cdot+w)-f\|^2=16\sin^2(\pi w_1/N)\|f\|^2\). Neutral total is fixed by all collective Weyl conjugations and contains no adjoint copy's nonzero vector, so this test really is high once the permutations are removed. This proves matching scale on the claimed subspace.

### An all-degree explicit polynomial, when the aperture is neutral

For any odd \(N\ge41\), \(r\ge1\), and any \(X\) in the full \(r\)-copy operator Hilbert space, there is an absolute \(c>0\) such that
\[
 E_{\rm ax}(X):=\max_{w=\pm e_1,\pm e_2}\|[J_w,X]\|
 \ \ge\ \frac{c}{rN^5\log(2N)}\|X-P_{\rm inv}X\|. \tag{2}
\]
This deliberately nonsharp rank-uniform comparison uses just the four actual seed directions, not arbitrary additive panels. Consequently for a purely neutral aperture and \(r|\beta|\|g\|_1\le1/2\) the true one-step squared deficit on its nonpermutation complement is at least \(c'\beta^2/(r^2N^{10}\log^2(2N))\). For any tested degree \(r\ge2\) the two-copy sine test embeds by tensoring identities and gives the same upper bound as in (1), but (2) is not claimed sharp for \(r>2\).

Here is a self-contained proof of (2). In ordinary coordinates \(Z=W_{e_1}\) is the clock, \(V=W_{e_2}=\sum_jE_{j,j+1}\) the directed cyclic shift (indices are cyclic). Put \(D=(Z+Z^*)/2\), with entries \(d_j=\cos(2\pi j/N)\). The real frequencies \(\nu_j=d_j-d_{j+1}\) are pairwise separated by at least \(16/N^3\): their differences have absolute value \(4\sin(\pi/N)|\sin(\pi(j-k)/N)\cos(\pi(j+k+1)/N)|\), and oddness gives \(|\cos|\ge\sin(\pi/(2N))\). Denote this separation by \(\delta=16/N^3\), and \(T=8(1+\log N)/\delta\). For each \(j\) use the matrix carrier
\[
 \widetilde E_j=T^{-1}\int_0^T e^{-it\nu_j} e^{itD}V e^{-itD}\,dt
  =\sum_k G_{jk}E_{k,k+1}.
\]
The diagonal of \(G\) is one and \(|G_{jk}|\le2/(T|\nu_j-\nu_k|)\) off-diagonal. In the increasing order of frequencies their distances are at least the rank separation times \(\delta\). Thus \(\|G-I\|_\infty\le4(1+\log N)/(T\delta)\le1/2\) in maximum row-sum norm. Every \(E_{j,j+1}\) is therefore obtained with coefficient row sum at most two. The adjoints have the conjugate representation with \(V^*\).

Let \(\mathscr R_U X=U^{\otimes r}X(U^{\otimes r})^*\). Write \(\epsilon=E_{\rm ax}(X)\). Then \(\|[J_D,X]\|\le\epsilon\) and \(\|\mathscr R_{e^{-itD}}X-X\|\le |t|\epsilon\). Since \(\|[J_V,\cdot]\|\le2r\), exact conjugation gives
\[
 \|[J_{e^{itD}Ve^{-itD}},X]\|\le (1+2r|t|)\epsilon .
\]
The same holds for \(V^*\); all \(2N\) directed nearest-neighbor matrix units have Lie defects bounded by \(2(1+2rT)\epsilon\). On each adjacent coordinate pair, the two Hermitian Pauli axes \(E_{j,j+1}+E_{j+1,j}\) and \(i(E_{j,j+1}-E_{j+1,j})\) therefore have comparably bounded defects. An arbitrary embedded \(SU(2)\) transformation is a product of at most three rotations about these axes with absolute angles bounded by \(2\pi\) (ordinary two-axis Euler decomposition), and its displacement of \(X\) is at most \(C(1+rT)\epsilon\). Every \(SU(N)\) matrix is a product of at most \(N(N-1)/2+N-1\) such adjacent \(SU(2)\) transformations: zero each column below the diagonal bottom-up with adjacent Givens rotations, and then express the determinant-one diagonal as neighboring phase-pair rotations. Telescoping the product on \(X\) therefore costs at most \(CN^2(1+rT)\epsilon\); no intermediate adjoint orbit of \(X\) needs to satisfy the small-defect assumptions. The group-Haar mean square of its displacement is \(2\|X-P_{\rm inv}X\|^2\); the center does not act in this balanced representation. This proves (2). Finally on total zero the orthogonal native score decomposition again gives \(\|LQ_0X\|\ge(1/200)E_{\rm ax}(Q_0X)\), while the exact relative Taylor inequalities apply with \(\|L\|\le2r\|g\|_1\). This proves the claimed all-degree finite one-step bound, without a transcendence estimate.
