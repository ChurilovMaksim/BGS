# Level 30: a negative projected hard response for the native causal inverse

**Claim:** BGS-TRACE-1006. See the [reproduction guide and dependency map](../../evidence/research/native_hard_fejer_n30/README.md).

**Theorem.** Fix the original zero-character map at \(\tau=10^{-80}\), and put \(p=41\), \(N=p^{30}\), \(T=5N/p\) and \(h=8T\). With the maximal common-position conductor \(F\), the actual central chord tube \(E\), the original signed stencil \(X\) and the phase-adapted causal inverse defined below, the unpunctured response satisfies
\[
Y<-\frac{N^2}{40}.
\]
Thus the inverse includes every return order and the physical terminal is evaluated at its own actual phase. The claim is only about this projected response at this particular dimension. It is not a sign assertion for the complete unprojected statistic \(V_N\), nor a statement about a tower limit. The calculation uses the uniform positive-prefix bound \(B_{P,j}^2<3.519\cdot 10^{-8}N\), with no sharper prefix bound. The companion integer guard checks the numerical implications of the inequalities in the proof.

## 1. Operator conventions and the bare comparison

Write \(e_m(u)=\exp(2\pi i u/m)\). On \(\mathbb C^{\mathbb Z_N}\) the raw modular Weyl convention is \(L_{\ell,b}f(x)=e_N(b(x+\ell/2))f(x+\ell)\). We use \(U=\exp(isA)M\), \(s=N\tau\), with the standard metaplectic \(M\) of \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), up to a common unit scalar. In position coordinates its kernel is \(N^{-1/2}e_N((-3x^2+2xy-3y^2)/8)\) up to that scalar. To specify \(A\) explicitly, set
\[
 R(0)=4,\quad R(\pm1)=2,\quad R(\pm6)=R(\pm8)=-1,\quad R(\pm7)=-2,
\]
and \(R=0\) elsewhere. Then \(A=\sum_{\ell,b} a_{\ell,b}L_{\ell,b}\). The numerators \(4000a_{\ell,b}\), in coordinates \((\ell,b)\), are
\[
\begin{array}{ll}
\ell=0:&2000{\bf1}_{|b|=7}+100R(b)-400{\bf1}_{b=0}
             +5i(R(b+1)-R(b-1)),\\
\ell=\pm1:&-3R(b)-4i\ell R(b).
\end{array}
\]
Other coefficients are zero. This is the native centered symbol, in the raw modular Weyl convention, not the ordinary midpoint symbol; the signs of both shift and half-shift above are part of the convention. With it, \(M L_{\ell,b} M^*=L_{3\ell+4b,\,2\ell+3b}\), obtained by comparing the two kernel phases of \(M L_{\ell,b}\) and \(L_{3\ell+4b,\,2\ell+3b}M\). All Schatten norms are unnormalized.

Order the four coordinates by signs \((+,-,+,-)\). Put \(W_1=\operatorname{Ad}_U\otimes I\), \(W_2=I\otimes\operatorname{Ad}_U\) and \(W=W_1W_2\), with \(\operatorname{Ad}_U=U\otimes\bar U\) in these coordinates. Subscript \(0\) means use \(M\) instead. The coordinate projections \(D_1,D_2\) are the matchings \(i=j,\ k=l\) and \(i=l,\ k=j\), and \(D=D_1\vee D_2\). If \(T_d\) translates all four coordinates by \(d\), set \(F=D(I-\Pi)\), where \(\Pi=p^{-1}\sum_{d\in(N/p)\mathbb Z_N}T_d\). The two original invariant lines of \(W\) in \(D\) are the vectorizations of the identity and the interchange of its two Hilbert-space factors. Let \(Q\) be their orthogonal complement in \(D\). In particular \(F\le Q\) and
\[
 \operatorname{rank}F=(1-p^{-1})(2N^2-N),\qquad \operatorname{rank}(Q-F)\le (2N^2-N)/p .
\]
Indeed the common-position subgroup acts freely on positional matching tuples and fixes both invariant vectors.

Set \(b_1=(5N-1)/4\), \(b_2=(7N+1)/4\), \(q=b_2-b_1=(N+1)/2\);
\[
 B(z)=\sum_{|k|\le8}\frac{k(9-|k|)}{240}z^k,\qquad
 X=W_1^{b_1}B(W_1) W_2^{b_2}B(W_2)(I-W_1^q)(I-W_2^q).
\]
Here \(\|B\|_{\ell^1}=1\), \(\|X\|\le4\), and \(\sum_k (k(9-|k|)/240)^2=c_B=41/600\). Define the exact external cut \(E={\bf1}_{|\lambda-1|\le(2T)^{-1}}(W)\). On \(\operatorname{ran}Q\) set
\[
 C_Q(z)=Q(I-zW)^{-1}Q,\quad G_Q(z)=C_Q(z)^{-1}=\sum_{m\ge0}G_m z^m,\quad
 G_h(\lambda)=\sum_{m<h}(1-m/h)\bar\lambda^m G_m .
\]
For an orthonormal joint eigenbasis of \(W_1,W_2\), write \(W\psi=\lambda_\psi\psi\) and \(X\psi=x_\psi\psi\). Then
\[
 Y=h\,\Re\sum_{\psi\in E} x_\psi
          \langle F\psi,G_h(\lambda_\psi)F\psi\rangle .
\]
We use the exact symmetry that exchanges the *whole* two arms; \(F,Q,W\) are invariant under this exchange. Hence the unpunctured \(Y\) is unchanged by replacing \(X\) with \(X_{\rm s}\), the arithmetic mean of \(X\) and its whole-arm exchange. This is not a right multiplication by interchange of tensor factors.

Let \(S^r=\left(\begin{smallmatrix}a_r&b_r\\b_r/2&a_r\end{smallmatrix}\right)\) in this paragraph, and \(g_r=\gcd(b_r,N)\). With the split multiplier \(\ell=3+2\sqrt2\), the square root \(58\bmod p^2\) gives \(\ell\bmod p\) of exact order 5 and \(\ell^5\equiv1+2p\bmod p^2\). Binomial lifting gives order \(T_j=5p^{j-1}\bmod p^j\); thus \(g_r\ge p^j\) exactly on multiples of \(T_j\). The scalar times are \(0\bmod T\), and \(\overline{g}=8n+1=241\), \(\overline{g^{3/2}}<10\sqrt N\), where the bar denotes one whole period and \(n=30\). The latter follows from \(\overline{g^{3/2}}/\sqrt N< p/5+8/(\sqrt p-1)<10\). The split dilation also shows that each bare eigenphase has multiplicity at most \(8n+1\): there are eight orbits at each nonzero valuation depth and one fixed point.

For nonscalar \(r\), the bare kernel is supported on \(x=y\bmod g_r\), with modulus \(\sqrt{g_r/N}\) and chirp
\[
 e_N\!\left(\frac{-a_r(x^2+y^2)+2xy}{2b_r}\right)
\]
up to a common phase. The division is performed after admissibility, equivalently by completing the mixed generating Gauss sum over \(\mathbb Z/(N/g_r)\). On either matched endpoint the pure square terms cancel, so translating only that endpoint simultaneously by \(d\in(N/p)\mathbb Z_N\) leaves each fourfold matrix entry of \(DW_0^rD\) unchanged: its remaining cross term changes by the signed sum of the positions of the other endpoint, divided by \(b_r\), times \(d\), which is precisely zero. Thus both left and right compression by \(F\) annihilate nonscalar compressed clocks. At scalar times the compressed clock is the identity. In particular, if \(P_{0,j}\) denotes the bare projection at the total phase \(e_T(j)\), then for every \(j\)
\[
 FP_{0,j}F=F/T,\qquad \|P_{0,j}F\|_2^2=16N-8,\qquad
 F(I-zW_0)^{-1}F=F/(1-z^T).
\]
The mixed generating sum and the one-scalar-arm trace formula used below are also given in TRACE-995 (see dependency map).

## 2. A single physical comparison and directed constants

The input normal form is the two dynamical skew conjugations and midpoint bridge of TRACE-813, with the *level-uniform* mode bounds of TRACE-980, followed by the direct Schatten-\(2\) static multicut and same-seam bounds of the level-29 chronological proof (TRACE-1002, §§1–3). We apply those algebraic steps at \(n=30\), not their numerical conclusions at levels 29 or 33. For transparency, the literal data, the new directed substitutions and the precise parts of the gauge used here are as follows.

Let \(L=10^{18}\), \(\kappa=s^2T\), \(\sigma=66037/160000\), \(a=1.151\), \(b=150s\), and
\[
\begin{split}
 h_1&=s\sqrt{\sigma T/(8L)},& h_2&=180\kappa/(2.8L),&
 d_2&=2bh_1+bs,\\
 \gamma&=\sqrt{\sigma\kappa}+180\kappa/\sqrt L,&
 \Gamma&=\sqrt N\gamma,& \xi&=180\sqrt N\kappa/\sqrt L .
\end{split}
\]
The \(32\) literal coefficients, their Gaussian square sum \(6603300\), the bound \(\sum|a_{\ell,b}|<a\), their two coincident primitive rails and their one-step numerator \(-56\) are verified from the integer support above. The finite-field mode cap uses \(H=9/8+128(n-1)\) and \(J=9/8+32(n-1)\), and \(a^2(\sqrt{2H}+\sqrt{2J}(1+6L/T))<180\); also \(4 L p^{15}<T\). Consequently the same two dynamic conjugations apply to the actual \(U\) with the full low quadratic correction retained. All norms in the formulas below are physical, with no arbitrary spectral conjugator used in any power or coordinate estimate.

The weighted split-orbit fourth moment at the even exponent \(n=30\) uses \(E_4=2(1+8\lfloor n/2\rfloor)=242\). In fact a pair of unit first coordinates \(x,y\) on a split rail has unit sum (the residue subgroup has odd order). Fixing the two Weyl coordinates of the sum then fixes the product, and there are at most \(2p^{\min(v_p(x-y),15)}\) ordered roots. At depth \(j\le15\) pairs on one rail differ in clock by \(0\bmod T_j\). For a multiplier of Fourier support \([-S',S']\) the restricted Parseval sum of such pairs is bounded by the unrestricted sum times \((1+2S'T_j/T)/T_j\), by Cauchy over each alias class. Summing valuation layers gives the energy multiplier \(242+4 S'(p^{15}-1)/T\); in the alias-free case use \(242\). This is the same proof at both even and odd levels, with the displayed exponent cap. Weyl trace orthogonality turns this energy bound into the Schatten-four estimate. The raw per-mode bound for \(sTA_j\) is \(C_4=a s N^{1/4}\sqrt T\,242^{1/4}\). Applying the chord divisor on dyadic far annuli gives
\[
 H_4=\frac{a s N^{1/4}\sqrt T}{\sqrt{8L}}
 \left\{\frac{242^{1/4}}{1-2^{-1/2}}+
              \frac{(8Lp^{15}/T)^{1/4}}{1-2^{-1/4}}\right\}.
\]
Here \(H_4\) bounds the first far dynamical skew in Schatten-four norm. Put \(R_4=C_4\sqrt{2L+1}/T,\ Y_4=2bH_4+bR_4,\ Y_{l,4}=\xi\sqrt{2L+1}/T,\ Y_{h,4}=\sqrt N d_2+Y_{l,4}\). The two dynamic errors in units of \(T\|\cdot\|_2\) are bounded by
\[
 T(2\sqrt N b^3+4bH_4^2+8b^2\sqrt N h_1)
 +T\{\sqrt N h_2(2R_4+Y_4+Y_{l,4})+(R_4+Y_{l,4})Y_{h,4}\}.
\]
For the first error use the two exact Magnus terms, the product of two skews in Schatten-four norm in the double commutator, and the Schatten-two cost for the higher remainder. For the second error the second Lie-product commutator is \([R+Y_l,H_2-Y_h]\), not a direct product with the large first skew. This is the estimate of TRACE-1002 §2 with the new \(n=30\) substitutions.

Run the static cuts from \(S'=L\) down to one by \(S'\mapsto C=\lceil S'/16\rceil\), then from one to zero. Set \(f_C=(2C)^{-1/2}/\pi\) for \(C>0\), \(f_0=1/\pi\), \(k_4=2C_4+\xi\). The sums of the opened gauge norms are bounded by \(K_2=\sum\Gamma f_C,\ K_4=\sum k_4 f_C\). The static Schatten-two error in units of \(T\) is at most \(\sum k_4^2 f_C(2\sqrt{2C+1}+\sqrt{2(S'-C)})\), by the exact commutator \([D,K]\) canceling the removed static band and the ensuing integrated commutator error. The opening and midpoint cost is at most
\[
 2\Gamma\sqrt{L(L+1)/T}+
 \frac{\pi\Gamma L\sqrt{2L+1}}{2T}.
\]
The same seam is used throughout. On averaging seams, the opening nuclear norm, squared Hilbert-Schmidt norm, and summed squared cyclic-versus-open skews each fail their factor-four mean bound on at most one quarter of the seams. Thus there is a simultaneous choice, with skew sum error at most
\(S_{\rm err}=(4m\Gamma^2(1+\log L)/(2\pi^2T))^{1/2}\), where \(m\) counts static cuts. The midpoint diagonal commutes with the bare and final onsite spectra; put it at the end of the gauge, where it only changes homogeneous Fourier phases. There is no charge for a large noncommuting midpoint rotation in the physical comparison.

The result is a unitary \(Z\) and an onsite comparator \(\Omega=M e^{iV_0/T}\) with \([V_0,M]=0\). The directed bounds are
\[
 E_{\rm HS}=T\|Z^*UZ-\Omega\|_2<7.32\cdot10^{11},\quad
 d_Z=\|Z-I\|_2<8.2\cdot10^{15},\quad
 \|V_0\|_2\le\Gamma<1.313\cdot10^{16},\quad
 \|V_0\|_4\le C_4+\xi<74400.
\]
Use the preceding dynamic, opening, and static errors for \(E_{\rm HS}\) and \(\sqrt N(h_1+h_2)+K_2\) for \(d_Z\). In particular
\[
 \|U^m-M^m\|_2\le 2d_Z+(|m|/T)(E_{\rm HS}+\Gamma)
\]
by unitary telescoping in the actual basis. Write \(A_1=2.954\cdot10^{16}\) and \(A_{19}=2.66\cdot10^{17}\) as upper bounds for \(|m|\le T\) and \(|m|\le19T\), respectively.

## 3. Actual shifted spectral bins, including the moved physical probes

Let \(\mu_j\) and \(E_j^M\) be the one-body bare roots and their projections, with the common scalar included in \(\mu_j\). With a shift \(|\beta|\le .1\), let \(Q_j^U\) be the true spectral projections of \(U\) for the circular bins of width \(2\pi/T\) centered at \(\mu_j e^{i\beta/T}\). We will use one and the same shift for all probes.

For an eigenpoint of \(\Omega\), with parent bin \(j\) and onsite displacement \(v/T\), call it good if its distance from both edges of its parent shifted bin is at least \(2.7/T\). A good point and a point of \(Z^*UZ\) in any other bin have chord separation at least \(2(2.7)/(\pi T)\). The exact product-eigenbasis expression for the squared Hilbert-Schmidt distance of two normals gives
\[
 {\cal D}'=\sum_j\|Z^*Q_j^UZ-E_j^M\|_2^2
       \le 2\{(\pi E_{\rm HS}/5.4)^2+K_\beta\},
\]
where \(K_\beta\) is the bad eigenpoint count, with multiplicity. For uniform \(\beta\in[-.1,.1]\) the bad probability is no more than \(\min(1,(|v|-\alpha)_+/.2)\), where \(\alpha=\pi-.1-2.7\). Indeed the shifted boundary nearer the signed displacement is the only one that can exclude the point when \(|v|\) is small; for higher \(|v|\) the clipped bound is one. Maximizing \((t-\alpha)/t^4\) for \(t\ge\alpha\) gives a choice of shift with
\[
 K_\beta\le \frac{27}{512\cdot .1\cdot\alpha^3}(C_4+\xi)^4 .
\]
This choice depends only on the comparison spectra, not on the probe.

Let \(S\) be any unitary commuting with \(M\), and use probes \(S\delta_x\). Each actual or bare coordinate bin mass is at most \(M_q=3/\sqrt N\), by a broad Poisson estimate independent of this choice of shift. More explicitly take \(\delta=1/(10\sqrt N)\), \(r=1-\delta\); the resolvent identity gives a vector-norm factor \((1-a s/\delta)^{-1}\) comparing the actual and bare Poisson resolvents. The bare \(\delta\sum_{m\ge1}r^m|(M^m)_{xx}|\) is bounded by \((1+\sqrt p/5)/\sqrt N\) using the preceding Pell layers, the exact diagonal modulus, and \(\delta\sum_{k\ge1}r^{kT_j}\le T_j^{-1}\). The Poisson denominator on a selected bin pays only \(1+(\pi/(T\delta))^2\); the kernel numerator is \(1-r^2\). These inequalities give \(M_q\) with the directed constants in the integer guard. The bare weights are unchanged in the probes \(S\delta_x\) because \(S\) commutes with \(M\).

One needs more than the maximum bin mass. In fact the square cluster mass satisfies
\[
 I(S):=\sum_{x,j}\|Q_j^U S\delta_x\|^4<82400 .
\]
Here is the gauge step in that estimate. Write \(Z^*=I+L_{\rm raw}+R_{\rm g}\), keeping in \(L_{\rm raw}\) only the first raw dynamical far skew and the raw cyclic static skews. They have homogeneous nonzero \(M\)-adjoint modes. Moving the commuting midpoint only rotates their homogeneous phases. Twice differentiating the product of exponentials along a real parameter bounds the quadratic remainder in \(\|\cdot\|_2\) by half the square of the sum of the \(\|\cdot\|_4\) norms of the skew factors. Removing the second dynamical skew costs at most \(\sqrt N h_2\), the common-seam difference costs \(S_{\rm err}\), and removing the cyclic \(TY_l\) terms costs at most \(\xi/\pi\) by orthogonality of modes with divisors \(2\pi |j|\), \(\sum_{j\ne0}j^{-2}<4\). Altogether
\[
 \|R_{\rm g}\|_2\le
 \tfrac12(K_4+H_4+\sqrt N h_2)^2+\sqrt N h_2+S_{\rm err}+\xi/\pi .
\]
The remaining linear modes have raw order-four cap \(C_4\) times the divisors \(1/(2\pi|j|)\) in the static bands, and \(1/[T|1-e_T(j)|]\) in the dynamic band. Their supports are disjoint between the static and dynamic parts. Apply \(|1-e_T(j)|\ge .99\,2\pi|j|/T\) for \(|j|\le T/16\) and \(|1-e_T(j)|\ge4|j|/T\) otherwise. The harmonic tail from \(T/16\) to \(T/2\) is less than \(\log9<7/3\), giving
\[
 \sum_j\|L_{{\rm raw},j}\|_4\le C_4
        \left\{\frac{100(1+\log T)}{99\pi}+\frac76\right\}.
\]
The exact bare square mass is \(I_0=241\), by discrete Parseval on \(M^r(x,x)\). Each bare root has rank \(\le241\), so its coordinate fourth sum is \(\le J_*=241 M_q\). For any homogeneous mode \(L_j\), \(E_l^M L_j=E_l^M L_jE_{l-j}^M\). Orthogonal blocks and \(\|B\|^4\le\|B\|_4^4\) show that the fourth sum of \(E_l^M L_j S\delta_x\) over \(x,l\) is at most \(J_*\|L_j\|_4^4\). Hence the corresponding \(\ell^4\) norm for the full kept linear part is bounded by \(L_{\rm probe}=J_*^{1/4}\sum_j\|L_{{\rm raw},j}\|_4\).

Finally compare \(u=\|Q_j^U S\delta_x\|\) to \(v=\|E_j^M(I+L_{\rm raw})S\delta_x\|\). Use \((u^2-v^2)_+\le2u|u-v|\), and take the \(\ell^2\) norm over the two indices, with the squared difference of the projections measured by \({\cal D}'\). This gives
\[
 \sqrt{I(S)}\le (I_0^{1/4}+L_{\rm probe})^2+
       2\sqrt{M_q}\{\sqrt{{\cal D}'}+\|R_{\rm g}\|_2\}.
\]
The guard verifies \(I(S)<82400\) with a single choice of \(\beta\), uniformly in \(S\). In particular all \(M^k\)-moved bases are included, independently on left and right.

For later use the mean squared shifted diagonal of \(U^m\) in any \(T\) consecutive clocks, in any two such probe bases, is at most \(8I_*\) with \(I_*=82400\). For fixed \(x\) and shift \(d\), the absolute sum of the two eigenvector amplitudes over a common bin, denoted \(H_j(x,d)\), has square at most the product of the two coordinate bin masses. Thus \(\sum_{x,j}H_j(x,d)^2\le I_*\) by Cauchy. Center a triangular time majorant at the midpoint of the \(T\) clocks, with weights \((1-|m|/T)_+\) after translating the midpoint; these are at least \(1/2\) on the required window. Its normalized angular kernel is bounded by \(1\), and between bins \(k\ge2\) apart in circular bin distance it is bounded by \(1/[4(k-1)^2]\). The row sum of this numerical envelope is at most \(3+\pi^2/12<4\). The bound follows from the Schur test, regardless of the initial clock. It holds for bare powers as well.

## 4. Prefix bound in every color and the exact hard mask

Write \(\mu_j^{(4)}=e_T(j)\), distinct from the scalar-included one-body \(\mu_j\). Set
\[
 P_j=\frac1T\sum_{r=0}^{T-1}(\mu_j^{(4)})^{-r}W^r,\qquad
 B_{P,j}=\|(P_j-P_{0,j})F\|_2 .
\]
To bound the square uniformly in \(j\), expand it as a double average in \(r,s\). At each fixed pair the summand is \((\mu_j^{(4)})^{s-r}\) times a signed combination with signs \(+,-,-,+\) of the physical four-copy traces for the one-body arms
\[
 U^{-s}U^r,\quad U^{-s}M^r,\quad M^{-s}U^r,\quad M^{r-s}.
\]
Let \(b\) denote any of their shifted diagonals, in the physical coordinates. The exact trace of the shifted union matching of two identical arms is \(\phi(b)=2\|b\|_2^4-\sum_x|b_x|^4\). The common-position subtraction for \(F\) costs at most twice a bound valid for each shift. Expand each arm about the same bare fourth arm. The three first-order directions combine exactly into the shifted diagonal of
\((U^{-s}-M^{-s})(U^r-M^r)\), whose nuclear norm is at most \(A_1^2\). A shifted diagonal has absolute entry sum no larger than the nuclear norm, by testing against a phase-weighted shift. Writing \(g=g_{r-s}\), the derivative of \(\phi\) is consequently bounded in this combined direction by \(12 A_1^2 g^{3/2}/\sqrt N\). This follows by differentiating \(2\|b\|_2^4-\sum |b_x|^4\) and using \(\|b_0\|_2^2\le g,\ \max |b_{0,x}|\le\sqrt{g/N}\) for the bare arm. With the factor two and the exact period moment this contributes at most \(240 A_1^2\).

For each nonlinear remainder let \(D\) denote the shifted-diagonal error norm. Each one of the three arm matrices has \(\|{\rm error}\|_2\le A_1\) by §2. For the actual first arm, \(r-s\) ranges over fewer than \(2T\) clocks with each weight at most \(1/T\); for each mixed arm hold one clock fixed and use the moved probe basis on the other. The preceding time bound yields \(\overline{D^2}\le64 I_*\) in all cases. Terms of degrees two, three, four in one shifted trace are bounded by \(3(6gD^2+4\sqrt gD^3+D^4)\). By Cauchy and \(D\le A_1\) their means, summed over three perturbed arms and with the \(F\) factor two, give
\[
 B_{P,j}^2\le A_1^2\!\left\{240+
    18[\,6\cdot241+4\sqrt{241\cdot64 I_*}+64 I_*\,]\right\}
     < 3.519\cdot10^{-8}N .
\]
The unit color factor is removed *after* the signed first-order cancellation at a fixed pair \((r,s)\). No estimate here uses cancellation of different pairs, positivity when \(j=0\), or equality of actual and bare eigenspaces.

For an actual one-body eigenlabel \(a\), let \(d_a\) be its scaled angle measured from the unshifted root of its **assigned** bin. Relative to the nearest unshifted root, any change of assignment can take place only if the magnitude of the original displacement is at least \(\pi-.1\); the final magnitude is at most \(\pi+.1\). Hoffman–Wielandt for \(Z^*UZ\) and \(\Omega\), then the onsite cap and nearest-root minimization, give
\[
 D_{\rm ang}:=\sum_a d_a^2
 \le \left[\frac{\pi+.1}{\pi-.1}\big(\Gamma+(\pi/2)E_{\rm HS}\big)\right]^2.
\]
For a quartet the nominal color is the alternating sum \(c\) of its four bin labels. Its true phase is \(\mu_c^{(4)}e^{ix/T}\), with \(x=d_a-d_b+d_c-d_d\) in label notation and \(|x|<13\); the common bin shift cancels. Denote the actual nominal-color projection by \(\Pi_c^{(4)}\). For each fixed label in any slot and fixed \(c\), the sum of \(\|F\psi\|^2\) over the other three labels is at most \(2I_*\): in the direct matching, for fixed partner in the first pair, the remaining pair has a prescribed bin difference, and its summed coordinate overlap is at most \(\sum_{j,x}q_j(x)q_{j+k}(x)\le I_*\). The first-pair overlaps sum to one by completeness. The switched matching gives the same bound. Therefore
\[
 \sum_{\psi\ {\rm nominal}\ c} x^2\|F\psi\|^2\le 32 I_*D_{\rm ang}.
\]
Let \(P=P_0\) denote the actual polynomial of color zero (distinct from the bare projection \(P_{0,0}\)). Define
\[
 B_H=\operatorname{Tr}F|E-P^*P|F,\qquad
 B_\theta=\sum_{\psi\in E}(T\arg\lambda_\psi)^2\|F\psi\|^2.
\]
Write \(k\) for the shortest nominal residue relative to zero. On \(E\), \(T|\arg\lambda|\le 2T\arcsin(1/(4T))\le [2\sqrt{1-(4T)^{-2}}]^{-1}<.51\). Since \(4(\pi+.1)+.51<6\pi\), only \(k=0,\pm1,\pm2\) can occur. For \(k=0\), the hard-versus-polynomial error is at most \(4x^2\): within \(|x|\le1/2\) the hard mask is one and the deficit of the uniform-exponential square is at most \(x^2/12\); outside that interval the trivial unit bound suffices. For \(|k|=1,2\), the polynomial bound by telescoping is \(|P|\le |x|/2\). If the hard mask is one in either case then \(|x|\ge2\pi-.51>2\), so the same \(x^2/4\) upper bound covers its discrepancy. For \(|k|\ge3\), the nearest circular angle is bounded below using \(|x|<13\), and the sine formula gives \(|P|^2\le x^2/[4(|k|-2)^2]\). The sum of these numerical coefficients is less than six. The sum for the squared hard angle is bounded by
\[
 1+2\left(\frac{.51}{2\pi-.51}\right)^2+
         2\left(\frac{.51}{4\pi-.51}\right)^2<26/25
\]
using \(|x|\ge2\pi |k|-.51\) on the nonzero hard residues. The resulting directed bounds are \(B_H/N<1.3\cdot10^{-9}\) and \(B_\theta/N<2.3\cdot10^{-10}\). The mask has not been changed in the response.

## 5. Whole signed terminal in trace norm

First consider the bare terminal on \(P_{0,0}\). If its second-arm phase is \(v\), the first-arm phase is \(\bar v\) and \(X_{0,{\rm s}}\) equals
\[
 |B(v)|^2(2\cos(q\arg v)-1-\cos(2q\arg v)).
\]
Its Laurent coefficient absolute sum is at most four. The only scalar mark among \(s'=j q+k\), \(|j|\le2,\ |k|\le16\), is \(j=k=0\), with coefficient \(-c_B\); for every other mark \(g_{s'}\le41\). Both facts are checked by the small integer enumeration in the guard, with no phase approximation.

For a nonzero mark estimate \(FP_{0,0}W_{2,0}^{s'}F\) in the physical splitting \(F=(FD_1)\oplus(F(D_2-D_1D_2))\). In the \(t\)-th summand of the bare average let \(r=t+s'\). The direct–direct block is the tensor product of the congruence projections from the squared moduli of \(M^t,M^r\). If both powers are nonscalar, independent output translation by \(N/p\) in their two positions annihilates that block after \(F\) compression. At the two possible scalar clocks its nuclear norm is at most \(Ng_{s'}\) each. A direct–switched block has matrix entries
\[
 M^t_{xu}\overline{M^t_{xv}}\,M^r_{yv}\overline{M^r_{yu}} .
\]
At either scalar clock the switched complement gives zero. Otherwise fix \(u-v\), a multiple of \(G=\max(g_t,g_r)\), and \(u\bmod G\). This factors each of the \(N\) resulting pieces as a rank-one matrix: the \(x,y\) chirp only depends on the fixed difference and \(u,v\) contribute a scalar. Counting allowed entries gives unsqueezed Hilbert–Schmidt norm squared \(\min(g_t,g_r)\le g_{s'}\), so the nuclear norm is at most \(\sqrt{N g_{s'}}\). Apply adjointness with mark \(-s'\) to the opposite orientation.

For the switched–switched block before subtracting the shared diagonal, write \(B_{t,r}=M^t\circ\overline{M^r}\) with \(\circ\) denoting entrywise multiplication. The block is \(B_{t,r}\otimes\bar B_{t,r}\). Therefore the square of the norm \(\|\cdot\|_2\) of its time average is exactly the average over \(t,t'\) of \(|\langle B_{t,t+s'},B_{t',t'+s'}\rangle_2|^2\). Use coordinates \(u=x+y,\ v=x-y\); \(v\) must be divisible by the largest of the four conductors. The \(u\) chirp, apart from a unit factor, has coefficient given by the difference of the following function at \(z=\ell^t,z'=\ell^{t'}\), with \(\rho=\ell^{s'}\):
\[
 f(z)=\frac{2(\rho-1)z}{\sqrt2(z+1)(\rho z+1)},\qquad
 f(z)-f(z')={\rm unit}\cdot(\rho-1)(z-z')(1-\rho zz').
\]
This follows from \((1-a_t)/b_t=-(z-1)/[\sqrt2(z+1)]\), also with value zero at a scalar time. All denominators are units modulo \(p\); the residue subgroup has odd order. The \(u\) Gauss sum is exact in magnitude and the \(v\) sum is bounded by the size of its support. The prefactor of the four chirps divided by their largest conductor is at most \(g_{s'}\) when the conductor factors are written without the four powers of \(N^{-1/2}\). Consequently
\[
 |\langle B_{t,t+s'},B_{t',t'+s'}\rangle_2|^2
   \le g_{s'}^2\,\gcd(f(z)-f(z'),N)/N .
\]
For \(i,j\ge1\), imposing \(z\equiv z'\bmod p^i\) and \(\rho zz'\equiv1\bmod p^j\) fixes \(z\) to at most one class of the odd subgroup modulo \(p^{\min(i,j)}\), since it must solve \(\rho z^2=1\); it fixes \(z'\) to at most one class modulo \(p^{\max(i,j)}\). Thus the fraction of clock pairs is at most \((p/5)^2p^{-i-j}\), also a valid majorant if either exponent is zero and their sum is positive. Since \(v_p(\rho-1)\le1\), summing the \(p\)-adic layers gives the upper bound \(p[1+(1-1/p)(p/5)^2\sum_{j=1}^{30}(j+1)]\) for the mean gcd. Multiplication by the rank-to-Hilbert–Schmidt conversion for this block, of rank at most \(N^2\), gives its nuclear norm at most \(g_{s'}\sqrt{1{,}331{,}393\,N}\). Compression cannot increase this bound. Hence, summing the four blocks and using the coefficient absolute sum,
\[
 M_0:=FP_{0,0}X_{0,{\rm s}}F=-\frac{c_B}{T}F+R_0,\qquad
 \|R_0\|_1/N<1.3\cdot10^{-19}.
\]

Here is a physical bound for transferring the marked powers: every one-body slot marginal of \(P_{0,0}FP_{0,0}\) is bounded by \(964I\). Insert a positive \(A\) in one slot and dephase it first under bare \(M\), preserving its trace; \(P_{0,0}FP_{0,0}\) commutes with the four-copy \(W_0\). The dephased \(A\) commutes with \(W_0\) in that slot, so the trace is the bare time average of \(\operatorname{Tr}(F A W_0^r)\). In each shifted matching trace, inserting \(A\) in place of one factor gives
\[
 (2g_r-g_r/N)\sum_x (AM^r)_{x,x+d}\overline{M^r_{x,x+d}}
\]
when that bare shifted diagonal is admissible, and zero otherwise. The matrix contracting \(A\) in this sum has absolute row and column sums at most one: its admissible entries have modulus \(g_r/N\) and there are at most \(N/g_r\) per row or column. The \(F\) shift difference costs a factor two. Averaging the resulting \(4g_r\operatorname{Tr}A\), using \(\bar g_r=241\), proves the claimed marginal bound. It applies to all four slots, including the conjugate slots by conjugation.

The exponents in \(X_{\rm s}\) are less than \(19T\), and the absolute sum of coefficients is at most four. Telescope the four individual physical legs in each monomial. The squared Hilbert–Schmidt cost for a single leg on \(P_{0,0}F\) is at most \(964 A_{19}^2\) by the marginal; the other bare or actual tensor legs are unitary and can be dropped from that cost. It follows that
\[
 \|(X_{\rm s}-X_{0,{\rm s}})P_{0,0}F\|_2\le16\sqrt{964}\,A_{19}.
\]
Using §4, first replace \(E\) by \(P^*P\) in the compressed terminal (trace norm cost \(\le4 B_H\)); then factor the two endpoint polynomials and compare them to \(P_{0,0}\). The nuclear cost for the latter replacement is at most \(4 B_{P,0}(8\sqrt N+B_{P,0})\), since \(\|P_{0,0}F\|_2\le4\sqrt N\). For the replacement of the stencil at bare endpoints, multiply the last display by \(4\sqrt N\). In particular the *unpunctured* terminal obeys
\[
 \|F E X_{\rm s}F-M_0\|_1/N< .0064 .
\]

Some additional angular moments control the actual phase of the inverse. The bare scalar-arm trace in TRACE-995 gives
\(\|B(W_{2,0})P_{0,0}F\|_2^2\le 16 c_B N+657\): the zero mark of \(|B|^2\) contributes \(c_B(16N-8)\), and each of its nonzero dephased traces is at most \( (1-1/p)2(Np+p^2-p)/T<657\). Since \(\|U-M\|\le a s\) in the physical basis, the short stencil \(B(W_2)\) incurs a norm charge at most \(16 a s\). In the corresponding endpoint norm on \(P_{0,0}F\) this costs at most \(64 a s\sqrt N\). Comparing endpoints with \(P\) and then using \(B_H\) gives the true hard-tube bounds
\[
 \nu_B=\frac1N\sum_{\psi\in E}|B(v_\psi)|^2\|F\psi\|^2<1.094,\qquad
 \frac1N\operatorname{Tr}(FEF)<17 ,
\]
where \(v_\psi\) is the second-arm phase. To see the first cap directly, bound it by
\((\sqrt{16c_B+657/N}+64 a s+B_{P,0}/\sqrt N)^2+B_H/N\).
For a quartet \(u_\psi v_\psi=e^{i\theta}\), the exact symmetric stencil is \(e^{i b_2\theta}\) times a real scalar: \(B\) on the circle is purely imaginary, and \(1-u^q,1-v^q\) and the symmetric anchor factor have the common phase \(e^{ib_2\theta}\) after their real factors are pulled out. The simple bounds \(\max|B|\le1\), \(\max|\partial_\theta B|\le8\), \(|T\theta|\le .51\), and \(b_2/T<14.5\) give
\[
 |X_{{\rm s},\psi}|\le4|B(v_\psi)|^2+17/T,\qquad
 |\Im X_{{\rm s},\psi}|\le58|T\theta|\,|B(v_\psi)|.
\]
Consequently the weighted hard-tube sums
\[
 \nu_X=N^{-1}\sum_{\psi\in E}|X_{{\rm s},\psi}|\|F\psi\|^2<4.377,\qquad
 \nu_{\rm Im}=N^{-1}\sum_{\psi\in E}|\Im X_{{\rm s},\psi}|\|F\psi\|^2<.000921
\]
follow from the preceding hard mass and from \(B_\theta\) by Cauchy. These bounds use only the conservative prefix estimate of §4.

## 6. Radial inverse comparison on \(F\), followed by the true full \(Q\) lift

We first obtain an actual lower bound for
\(\mu=N^{-2}\operatorname{Tr}(F\Re G_h(1)F)\), not a bare inverse evaluated on a perturbed terminal. The extremal \(\|(G_Q)(z)\|\le2\) by accretivity does not by itself give this lower bound.

Write \(k=c-j\) as a shortest nominal cyclic residue. For \(|k|\le4\), the scalar polynomial \(P_j\) differs from its bare-grid value \({\bf1}_{k=0}\) by at most \(|x|/2\). For \(|k|\ge5\), the actual circular angle times \(T\) is at least \(2\pi|k|-13\ge\pi|k|\), so the sine formula gives \(|P_j|\le |x|/(2|k|)\). The sum of the squares of these numerical coefficients per \(x^2\) is at most \(9/4+\frac12\sum_{k\ge5}k^{-2}\le19/8\). The conditional angular estimate in §4 therefore gives
\[
 \|(\Pi_j^{(4)}-P_j)F\|_2^2\le76 I_*D_{\rm ang}.
\]
By the uniform \(B_{P,j}\) estimate, \(\|(\Pi_j^{(4)}-P_{0,j})F\|_2\le e_{\rm b}\sqrt N\) with
\[
 e_{\rm b}=\sqrt{3.519\cdot10^{-8}}+\sqrt{76 I_*D_{\rm ang}/N}.
\]
Here and below the explicit upper cap for \(D_{\rm ang}\) in §4 is used in directed arithmetic. Factoring the two endpoint projections in Hilbert–Schmidt norm yields
\(\|F\Pi_j^{(4)}F-F/T\|_1/N\le d_{\rm b}:=(8+e_{\rm b})e_{\rm b}\).
This is a trace-ideal estimate uniform in all \(T\) nominal colors.

Use \(r=e^{-1/h}\), \(z=re^{it}\), \(\varsigma=1-z^T\), and define \(Z_z(v)=(1-zv)^{-1}\). The primitive \(C_F(z)=F(I-zW)^{-1}F\) is compared first with its rounded nominal expansion \(\sum_c Z_z(\mu_c^{(4)})F\Pi_c^{(4)}F\). The rounded comparison to \(F/\varsigma\) costs at most \(d_{\rm b}N\sum_c|Z_z(\mu_c^{(4)})|\), since \(T^{-1}\sum_c Z_z(\mu_c^{(4)})=1/\varsigma\). Uniformly in the radial angle,
\(\sum_c|Z_z(\mu_c^{(4)})|<45T\).
In fact take the root closest to \(-t\) and pay at most \(h+1\) for it. For distance \(k\ge1\) from this root in circular bin order, the bare circular angle is at least \((2k-1)\pi/T\). On \(0<|u|\le\pi\),
\[
 \frac1{2\sin(|u|/2)}\le\frac1{|u|}+\frac{\pi}{24-\pi^2}.
\]
Use \(r^{-1/2}<1.001\) and \(\sum_{k\le(T-1)/2}(2k-1)^{-1}\le1+\frac12\log(T-2)\), with \(\log T<112\). This gives the announced strict directed bound.

For the other comparison, from an actual eigenvalue to its nominal root, the resolvent difference is bounded by
\[
 \frac{r |x|/T}
 {|1-z\mu_c^{(4)}e^{ix/T}|\,|1-z\mu_c^{(4)}|}.
\]
Dividing by \(|x|\), the bound in the closest color is \((h+1)^2/T\), for \(1\le |k|\le4\) it is \((h+1)/(2(2|k|-1))\), and for \(|k|\ge5\) it is \(T/[4(2|k|-1)(|k|-1)]\). For the last estimate the true circular angle times \(T\) is at least \((2|k|-1)\pi-13\ge (|k|-1)\pi\). For the first two estimates use \(1-r\ge1/(h+1)\), and a bare chord lower bound for the second. The sum of these numerical coefficients divided by \(T\) is at most
\[
 J_h=(8+1/T)^2+(8+1/T)(1+1/3+1/5+1/7)+1/6 .
\]
In each color separately, \(\sum |x|\,\|F\psi\|^2\le\sqrt{32 I_*D_{\rm ang}N(16+d_{\rm b})}\), by the conditional angular moment and the rounded mass. Thus the **complete** radial comparison is
\[
 \sup_{|z|=r}\|C_F(z)-F/\varsigma\|_1/N^2
 \le \frac{T}{N}\left(45d_{\rm b}+J_h
      \sqrt{(32 I_*D_{\rm ang}/N)(16+d_{\rm b})}\right)=:\Delta .
\]
The guard evaluates the right side below .009778. The comparison uses the true \(C_F\) on the left. It uses no bare inverse assumption in any of the true \(Q-F\) directions.

Let \(G_F=C_F^{-1}\). In the disk \(\Re C_F\ge F/2\), so \(\|G_F\|\le2\) and
\[
 \|G_F(z)-\varsigma F\|_1\le
  2|\varsigma|\|C_F(z)-F/\varsigma\|_1.
\]
To recover the exact finite Fejér inverse value from the radius \(r\), use the compensated kernel
\(K(t)=\sum_{|m|<h}(1-|m|/h)e^{|m|/h}e^{imt}\),
with measure \(dt/(2\pi)\). It need not be positive. The coefficients \(a_m=(1-m/h)e^{m/h}\), \(0\le m\le h\), are concave until \(a_h=0\). Expanding in ordinary positive Fejér kernels assigns coefficients \(j(a_{j-1}-2a_j+a_{j+1})\); the only positive such coefficient is \(h a_{h-1}<e\) and their sum is one. Hence \(\int|K|\le2e-1<9/2\). The sum of absolute second differences of the two-sided sequence is \(4a_{h-1}\), giving \(|K(t)|\le \min(2h,e\pi^2/(h t^2))\) for \(|t|\le\pi\). Since \(|\varsigma|\le(1-e^{-1/8})+\min(2,T|t|)\), split the integral at \(4/h\) and \(16/h\):
\[
 \int |K(t)|\,|\varsigma|\,\frac{dt}{2\pi}
 \le 9/16+2/\pi+(e\pi/8)(\log4+1)<3.8 .
\]
On \(F\) the bare Fejér value at one is exactly \(F/8\). The signed radial correction in its trace is bounded in absolute value by the displayed kernel integral times \(2\Delta N^2\).

It remains to lift this estimate to the **original** inverse on \(Q\). Put \(L_F=Q-F\). Schur complementation for \(C_Q\) on \(F\oplus L_F\) gives
\[
 FG_Q(z)F-G_F(z)=FG_Q(z)F\ C_{F L_F}(z)
       C_{L_F L_F}(z)^{-1}C_{L_F F}(z)G_F(z).
\]
Its complex rank is at most \(\operatorname{rank} L_F\). Take an orthonormal basis of the kernel of this complex difference and complete it to one of \(F\). On the kernel the two quadratic forms agree. On each remaining vector the real part of each original quadratic form lies in \([0,2]\), by accretivity. Thus the real trace loss is at most \(2\operatorname{rank} L_F\); no Hermitian-rank bound for the real part of a complex matrix is assumed. Integrate this pointwise inequality against the ordinary **positive** Fejér kernel on a radius tending to one. The limit uses only finitely many Taylor coefficients and hence gives precisely the true \(G_h(1)\). This yields
\[
 \mu\ge \frac{(1-1/p)(2-1/N)}8
    -2\Delta[9/16+2/\pi+(e\pi/8)(\log4+1)]-4/p >.07217 .
\]
In the numeric guard the directed constants are applied before subtracting the errors.

## 7. Restoring the physical phase and concluding the sign

The compression of a unitary resolvent has \(\Re C_Q(z)\ge Q/2\); \(C_Q+C_Q^*\ge Q\) implies \(\|I-G_Q(z)\|\le1\) as well as \(\|G_Q(z)\|\le2\). Ordinary positive Fejér averaging, with limiting radius, preserves these bounds: in particular \(\|\Im G_h(1)\|\le1\). Translating this kernel by \(\theta\) changes it in \(L^1\) norm by at most \(h|\theta|/\sqrt3\). To see the derivative estimate, write the normalized kernel as the squared modulus of a centered Dirichlet polynomial with \(h\) terms. The centered exponents have second moment \((h^2-1)/12\); applying Cauchy to the derivative of the squared modulus gives \(L^1\le\sqrt{(h^2-1)/3}\). Thus
\(\|G_h(e^{i\theta})-G_h(1)\|\le 2h|\theta|/\sqrt3\), uniformly.

Using \(|X_{\rm s}|\le4\) and Cauchy with the actual hard-tube \(\nu_X\) and \(B_\theta\), the total cost of freezing the inverse angle at one, divided by \(N^2\), is at most
\[
 \frac{h}{N}\frac{16}{\sqrt3}\,2\sqrt{(B_\theta/N)\nu_X}.
\]
The imaginary part of the unpunctured physical stencil against the frozen inverse costs at most \((h/N)\nu_{\rm Im}\). For the real frozen part, \(\|\Re G_h(1)\|\le2\) and the whole nuclear comparison in §5 allow replacement by \(-c_B F/T\), with normalized cost at most
\[
 \frac{2h}{N}\left\{\|F E X_{\rm s} F-M_0\|_1/N+\|R_0\|_1/N\right\}.
\]
The leading term is exactly \(-8c_B\mu\). Combining the directed values of these three error bounds and §6 gives
\[
  Y/N^2< -0.025 .
\]
The proof does not remove any stationary atoms, and it does not replace the nominal color by a spectral cut at the actual terminal. All comparisons are of the named projected finite observable, on the stated fixed map and at the stated dimension.
