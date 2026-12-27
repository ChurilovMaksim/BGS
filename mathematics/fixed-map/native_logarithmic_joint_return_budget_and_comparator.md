# Native logarithmic joint-return budget and a sharp nonnative logical obstruction

**Registry:** BGS-TRACE-1560 (Part I), BGS-TRACE-1561 (Part II). Two distinct results: (i) an unconditional logarithmic improvement of the actual weighted coupling-angle level-set budget of the preceding positive-pin criterion; (ii) a synthetic logarithmic-clock family showing sharpness of the scale given these particular static and spectral-flow inputs. The latter is not the metaplectic middle matrix and is not a counterexample to the literal BGS map. The target order-one joint budget and actual microscopic tightness remain unresolved. No external novelty claim.

## Part I. Native weighted level sets

### 1. Conventions and result

Use the notation of the deterministic positive-pin criterion TRACE-1556 and TRACE-1549. Thus \(U=U_N\) is the literal Floquet unitary in the exact kick eigenbasis, \(A=A_N\) is its bounded real diagonal kick generator, \(U_s=e^{isA}U\), \(|s|\le b/N\) with fixed \(a,b>0\), \(r=e^{-a/N}\), \(z=re^{i\theta}\), and \(d\nu=(N/2b)\,ds\,d\theta/(2\pi)\). Write \(R=(I-zU_s)^{-1}\), \(H=R+R^*-I\). For each ordered port pair \(J=(i,j)\), \(i<j\), put
\[
 T=I-(R_{JJ})^{-1}
   =\begin{pmatrix}\alpha&\beta\\\gamma&d\end{pmatrix},\quad
 p=\det T,\quad \Delta=\det(I-TT^*),
\]
\[
 A_0=1+|d|^2-|\alpha|^2-|p|^2,\quad B_0=d-\bar\alpha p,\quad
 L=\frac{\Delta}{\sqrt{A_0^2-4|B_0|^2}},\quad
 h_\star=\frac{2B_0}{A_0+\sqrt{A_0^2-4|B_0|^2}},\quad
 f=\frac{\alpha-p}{1-d}.
\]
The exact TRACE-1549 identity is
\[
 \det H_{JJ}=L P_f(1)P_{h_\star}(1),\qquad 0<L\le1,
 \qquad P_w(v)=\frac{1-|w|^2}{|1-vw|^2}.
\]
All phases of the actual \(U_s\) are included. In particular \(f=1-1/R_{ii}\) is its actual scalar return. The two angular marginal bounds, at every \(s\), are
\[
 \int P_f(1)\,\frac{d\theta}{2\pi}=1,\qquad
 \int L P_{h_\star}(1)\,\frac{d\theta}{2\pi}\le1.                    \tag{I.1}
\]
The second is the pointwise first-port Haar pivot majorant by \(P_d(1)\), followed by the angular mean-value property; it does not randomize the actual pin.

For \(\epsilon_p=2^{-p}\), \(p,q\ge1\), let \(E_{J,pq}\) be the joint loss cell where \(|f|,|h_\star|>1/2\), \(1-|f|\in(\epsilon_p/2,\epsilon_p]\) and \(1-|h_\star|\in(\epsilon_q/2,\epsilon_q]\). Write \(\mu_{J,pq}(B)=\int_{B\cap E_{J,pq}}L\,d\nu\). Define its **actual** level-set cost, with no hypothesis, by
\[
 c_{J,pq}=\sup_{\ell,k\ge0}
 \frac{\mu_{J,pq}\{|\arg f|_{\mathbb T}\le 2^\ell\epsilon_p,\
                      |\arg h_\star|_{\mathbb T}\le 2^k\epsilon_q\}}
      {2^{\ell+k}\epsilon_p\epsilon_q}.                             \tag{I.2}
\]
A circular radius at least \(\pi\) denotes the entire circle, and empty cells have cost zero.

**Theorem I.** Both port losses satisfy \(1-|f|,1-|h_\star|\ge1-r\). On the literal native map, using the short-clock diagonal return estimate of TRACE-1380, one has
\[
 \frac1{N^2}\sum_{i<j}\sum_{p,q\ge1}c_{\{i,j\},pq}
             \le C_{a,b}\frac N{\log N}                               \tag{I.3}
\]
for all sufficiently large \(N\). This estimate uses no assumed positive tightness or weighted coarea budget. The sufficient target of the preceding criterion is \(O(1)\), not (I.3). The improvement is a logarithmic gain over the universal \(O(N)\) cost estimate, including a concrete exclusion of deepest simultaneous near-return cells. It does not improve the order \(O(N^3/\log N)\) full positive trace bound already obtainable from coarse native arc escape alone.

### 2. Sharp common loss floor

In TRACE-1549, \(\|T\|\le r\). Write \(T=r S\), \(\|S\|\le1\). If \(|v|<1/r\), the scalar feedback return
\[
 f(v)=\frac{\alpha-pv}{1-dv}
 =r\left(S_{11}+S_{12}(rv)(1-S_{22}rv)^{-1}S_{21}\right)
\]
has modulus at most \(r\). Indeed for any input \(x\), solve \(y=(rv)(S_{21}x+S_{22}y)\). Contractivity of \(S\) gives the squared norm of its first output at most \(|x|^2\), since the second output has norm \(|y|/|rv|\ge |y|\); when \(v=0\) the assertion is direct. In particular \(|f|=|f(1)|\le r\).

The Laurent polynomial
\[
 D(v)=A_0-B_0v-\bar B_0/v
 =(1-dv)(1-\bar d/v)\bigl(1-f(v)\overline{f(1/\bar v)}\bigr)
\]
does not vanish on \(r<|v|<1/r\): both feedback values there have modulus at most \(r<1\), and the other factors are nonzero. If \(B_0\ne0\), its smaller-modulus root is \(2\bar B_0/(A_0+\sqrt{A_0^2-4|B_0|^2})=\overline{h_\star}\), strictly inside the unit disk by TRACE-1549. Thus \(|h_\star|\le r\); the case \(B_0=0\) is immediate. In particular both nonempty cell indices in (I.2) range over at most \(O_a(\log N)\) consecutive values and the sum of \(\epsilon_p^{-1/2}\) in that range is \(O_a(\sqrt N)\).

### 3. Native uniform rank-one-refreshed spectral arc caps

From TRACE-1380 there are fixed constants \(c_0,c,\eta>0\) such that, with \(\ell=\lfloor c_0\log N\rfloor\),
\[
 \frac1N\sum_j|(U^h)_{jj}|^2\le C(e^{-ch}+N^{-\eta}),
 \qquad 1\le h\le\ell .
\]
Choose \(\omega=1/(10\ell)\). Denote by \(\sigma_j^{s}\) the spectral probability of the coordinate \(e_j\) for \(U_s\). Denote by \(\sigma_j^{i,v,s}\) that for \(D_i(v)U_s\), where \(D_i(v)\) multiplies the output coordinate \(i\) by the unit phase \(v\), leaving all others fixed. Define
\[
 u_i=\sup_{\substack{|s|\le b/N\\|I|\le2\omega}}\sigma_i^s(I),
 \qquad
 u_{ij}=\sup_{\substack{|s|\le b/N,\ |v|=1\\|I|\le2\omega}}
                     \sigma_j^{i,v,s}(I).
\]
The arc suprema include arbitrary centers. Uniformly in \(i\),
\[
 \sum_i u_i\le CN/\ell,\qquad \sum_j u_{ij}\le CN/\ell.              \tag{I.4}
\]
The supremum over \(v\) is *inside* the sum over \(j\).

Here are the additional details that justify this placement. At \(s=0\), \(B(v)=D_i(v)U\) is unitary and \(B(v)-U\) has trace norm at most two. The power telescope gives \(\|B(v)^h-U^h\|_1\le2h\). Its diagonal difference is a vector-valued polynomial in \(v\) of degree at most \(h\) (no negative powers). Each Fourier coefficient of its diagonal vector has \(\ell^1\) norm at most \(2h\), since a matrix diagonal's \(\ell^1\) norm is at most its trace norm. Summing the coefficient bounds gives
\[
 \sum_j\sup_{|v|=1}|(B(v)^h-U^h)_{jj}|\le2h(h+1).
\]
Uniformly in \(v,s\) the additional operator power difference
\(\|(D_i(v)U_s)^h-(D_i(v)U)^h\|\le C_bh/N\), so its diagonal absolute sum even with per-coordinate suprema is at most \(C_b h\). By Cauchy–Schwarz and the short-return theorem, \(\sum_j |(U^h)_{jj}|\le C N(e^{-ch/2}+N^{-\eta/2})\). The positive Fejér kernel of order \(\ell\), bounded below by \(c\ell\) on a translated arc of radius \(\omega\), bounds each spectral arc mass by
\[
 \frac C\ell\left(1+2\sum_{h<\ell}|\langle e_j,V^h e_j\rangle|\right)
\]
for the corresponding unitary \(V\). Apply this uniformly, sum over \(j\), and sum the exponential tail, polynomial errors, and \(O(h^2)\) rank-one errors. The result is \(CN/\ell+O(\ell^2)\le CN/\ell\), proving (I.4). The unrefreshed statement is the same proof without the rank-one term. This is a marginal extension of the native arc bound to a single auxiliary port phase, not a Haar estimate of the target pair statistic.

### 4. Native loss inequalities and effective second port

Let a scalar spectral probability \(\sigma\) have arc cap \(u=\sup_{|I|\le 2\omega}\sigma(I)\), let \(G=\int(1-z\lambda)^{-1}d\sigma(\lambda)\), \(J_0=\int|1-z\lambda|^{-2}d\sigma(\lambda)\), and let \(g=1-G^{-1}\). Split the resolvent integral into the arc of radius \(\omega\) about the inverse spectral center, and its exterior. Cauchy–Schwarz on the first piece gives modulus at most \(\sqrt{uJ_0}\). For \(r\ge1/2\), the far denominator is at least \(\sqrt{2}\omega/\pi\); the exterior integral has modulus at most \(\pi/(\sqrt2\omega)\). Therefore
\[
 |G|^2\le2uJ_0+\pi^2\omega^{-2},\qquad
 1-|g|^2=(1-r^2)J_0/|G|^2,
\]
\[
 1\le 2u\,\frac{1-|g|^2}{1-r^2}+\pi^2\omega^{-2}|1-g|^2.            \tag{I.5}
\]
The scalar spectral identity is the usual Poisson resolvent calculation. \(G\ne0\) follows from \(\operatorname{Re}G\ge1/2\).

Apply (I.5) to \(f\) with cap \(u_i\). For the second effective factor, reverse the two independent phase pivots in the exact pointwise two-port formula (only for this algebraic identity). With first-port phase \(v\) and second-port phase \(w\), one has
\[
 F_T(v,w)=A(v)P_{g(v)}(w),\quad g(v)=\frac{d-pv}{1-\alpha v},\qquad
 A(v)=\frac{\Delta}{|1-\alpha v|^2(1-|g(v)|^2)}.
\]
The effective \(g(v)\) is precisely the scalar return of coordinate \(j\) in the unitary \(D_i(v)U_s\). Haar integration of \(v\) gives \(L P_{h_\star}(w)\); comparing the zeroth and first Fourier coefficients in \(w\), which is legitimate by strict contractivity, gives
\[
 \int A(v)\,dv=L,\qquad h_\star=L^{-1}\int A(v)g(v)\,dv.
\]
Average (I.5) for \(g(v)\) against \(A(v)dv/L\), using the uniform-in-\(v\) cap \(u_{ij}\). Jensen gives \(1-\int |g|^2\le1-|h_\star|^2\) and \(\int |1-g|^2\le2(1-\operatorname{Re}h_\star)\), where integrals in these two inequalities are under that probability. Hence
\[
 1\le 2u_{ij}\frac{1-|h_\star|^2}{1-r^2}
                   +2\pi^2\omega^{-2}(1-\operatorname{Re}h_\star).   \tag{I.6}
\]
This is a deterministic constraint on the actual effective second-port phase, not an independence claim. It is the reason the rank-one suprema in (I.4) are necessary.

Choose fixed positive \(c_1,c_2\) sufficiently small, for example \(c_1+c_2^2/2<1/(8\pi^2)\). On a loss cell with \(\epsilon_p\le c_1\omega^2\) and \(|\arg f|_{\mathbb T}\le c_2\omega\), one has \(1-\operatorname{Re}f\le \epsilon_p+c_2^2\omega^2/2\), and \(|1-f|^2\le2(1-\operatorname{Re}f)\). The last term in (I.5) is less than \(1/2\). The same holds for (I.6) with \(h_\star,q\). Consequently such a deep joint rectangle can be nonempty only if
\[
 \epsilon_p\ge \frac{c'(1-r)}{u_i},\qquad
 \epsilon_q\ge \frac{c'(1-r)}{u_{ij}}.                                \tag{I.7}
\]
Here \(c'>0\) is absolute, since \(1-|w|^2\le2(1-|w|)\) in the disk. In particular for the many native ports with small cap, the deepest actual phase resonances are excluded.

### 5. The complete cost bound

Write \(x=2^\ell\epsilon_p\), \(y=2^k\epsilon_q\) for an arbitrary rectangle in (I.2). On that rectangle \(P_f(1)\ge c\epsilon_p/x^2\) and \(P_{h_\star}(1)\ge c\epsilon_q/y^2\), by their exact denominators and \(x\ge\epsilon_p,\ y\ge\epsilon_q\), also for large saturated radii. From (I.1), \(L\le1\), and total measure one,
\[
 \mu_{J,pq}(\mathrm{rect})\le C\min(1,x^2/\epsilon_p,y^2/\epsilon_q).
\]
In particular division by \(xy\) gives the universal cost \(C/\sqrt{\epsilon_p\epsilon_q}\), because
\(\min(x/(\epsilon_p y),y/(\epsilon_q x))\le1/\sqrt{\epsilon_p\epsilon_q}\).
The following decomposition gives a better native budget over all rectangles.

* If \(x\ge c_2\omega\), use \(\min(1,y^2/\epsilon_q)/(xy)\le C/(\omega\sqrt{\epsilon_q})\) (the maximum in \(y\) occurs at \(\sqrt{\epsilon_q}\)); if \(y\ge c_2\omega\), use the symmetric bound.
* If either \(\epsilon_p\) or \(\epsilon_q\) is greater than \(c_1\omega^2\), the universal cost suffices. Summing that bound over these moderate loss indices gives \(O(\sqrt N/\omega)\), because the corresponding geometric sum is \(O(1/\omega)\).
* Otherwise both angle radii are small and both losses deep, so (I.7) applies. The universal cost need be summed only over indices satisfying those loss floors, giving \(C\sqrt{u_i u_{ij}}/(1-r)\).

There are \(O(\log N)\) possible nonempty indices in each variable, and their full geometric sums of \(\epsilon^{-1/2}\) are \(O_a(\sqrt N)\) by Section 2. Taking the sum of the above casewise upper bounds is a valid bound for the supremum in (I.2). Thus per pair
\[
 \sum_{p,q} c_{J,pq}
 \le C\left(\frac{\sqrt N\log N}{\omega}
            +\frac{\sqrt N}{\omega}
            +\frac{\sqrt{u_i u_{ij}}}{1-r}\right).
\]
Cauchy–Schwarz and (I.4) give
\(\sum_{i<j}\sqrt{u_i u_{ij}}\le
 (\sum_{i<j}u_i)^{1/2}(\sum_{i<j}u_{ij})^{1/2}\le CN^2/\ell\).
Because \(1-r\asymp_a 1/N\) and \(\omega\asymp1/\log N\), summing and dividing by \(N^2\) proves
\[
 \frac1{N^2}\sum_{J,p,q}c_{J,pq}
 \le C\left(\frac N{\log N}+\sqrt N\log^2N\right)
 =O(N/\log N).
\]
In addition, a local per-pair averaged bound follows directly. Outside the region where both \(P_f,P_{h_\star}>C\omega^{-2}\), the two marginal bounds (I.1) give \(O(\omega^{-2})\). Inside that region, taking the constant sufficiently large forces the deep loss and small phase conditions in (I.7) from the elementary Poisson denominators; then \(P_f\le C u_i/(1-r)\), \(P_{h_\star}\le C u_{ij}/(1-r)\). Consequently
\[
 \int\det H_{JJ}\,d\nu
       \le C\left(\omega^{-2}+\frac{\min(u_i,u_{ij})}{1-r}\right).
\]
The actual gain concerns coupled level-set geometry and its loss exclusion; it does not supply the additional polynomial improvement required for the positive tightness criterion.

## Part II. A nonnative sharp-scale comparator even with exact kick energies and all fixed finite velocity directions

### 6. Statement and separation of hypotheses

Let \(N=41^n\), and retain the exact native simple real diagonal \(A_N\) in its kick eigenbasis and the literal algebraic \(\tau=10^{-80}\). Fix any finite family of uniformly bounded centered Hermitian matrices \(B_{1,N},\ldots,B_{D,N}\), including, if desired, the native fixed smooth-symbol coefficient directions of TRACE-1477. Centered means normalized matrix trace zero; an immaterial scalar part can be removed without changing phase gaps (for fixed smooth centered symbols the trace alias error can likewise be separated). The synthetic middle matrix below may depend on this given finite family.

**Theorem II.** There exist nonnative algebraic unitary middle matrices \(M'_N\), with all principal minors nonzero in the exact kick basis, such that \(U'_N=e^{iN\tau A_N}M'_N\) has the following properties:

1. One-step unistochastic maximum is \(O(\log N/N)\), its centered singular norm is bounded by a fixed \(\rho<1\) for large \(N\), and the short-clock diagonal-return hypothesis of TRACE-1380 holds on any prescribed logarithmic window \(1\le h\le c_0\log N\). In fact the reference base-clock matrix returns there are zero before the tiny algebraic perturbation. Thus all its stated coarse spectral-arc consequences and the Part I level-set estimate apply.
2. The exact literal algebraic common-coupling pin is simple and its instantaneous common-direction velocities are pairwise distinct, by the same algebraic eliminant argument as TRACE-1056. No lower quantitative separation of those velocities is asserted.
3. For the genuine Hamiltonian coefficient family
\[
 U'_N(\lambda)=e^{iN(\tau A_N+\sum_{j=1}^D\lambda_j B_{j,N})}M'_N,
 \qquad |\lambda|\le S_N/N^2,\quad S_N=o(\sqrt{\log N}),
\]
the normalized instantaneous directional velocities have the sub-Gaussian empirical upper tail and all fixed moment bounds of TRACE-1477, uniformly in the corridor and every unit direction \(v\in\mathbb R^D\). The associated straight-segment spectral flow consequently has the same high-moment and sub-Gaussian matching bounds. The common \(A_N\) direction can always be included in the family.
4. Nevertheless the raw ordered distinct microscopic phase-pair count is of order \(N^2/\log N\) at the pin on every fixed positive \(1/N\)-arc scale, and \(\operatorname{Tr}K_{\operatorname{Ad} U'_N}(e^{-2a/N})\gtrsim_a N^3/\log N\). On the fixed common-coupling corridor of Part I the averaged positive statistic has the same lower order. Its complete actual level-set cost (I.2), summed over cells and port pairs and normalized by \(N^2\), is at least \(cN/\log N-C\), hence of order \(N/\log N\) by Theorem I applied to this family.

The statement matches the listed marginal outputs of native analysis, not the underlying metaplectic Egorov dynamics, native Hamiltonian transport or all possible structural estimates. It is not a counterexample to those deeper inputs or to the physical BGS problem.

### 7. A logarithmic uniform clock with a singular gap

Fix a sufficiently large constant \(C_0>c_0+1\), choose
\[
 m=41^{\lceil\log_{41}(C_0\log N)\rceil},\qquad q=N/m
\]
for large \(n\), so \(m\asymp\log N\), \(q\) is also a power of 41, and \(m>c_0\log N\). On \(\mathbb Z/m\mathbb Z\) let \(F_m\) be the unitary Fourier matrix and choose a permutation \(\pi\) of the \(m\) residues. Set
\[
 V_m=F_m^*\operatorname{diag}(e_m(\pi(j)))F_m.
\]
Its eigenbasis is flat, its eigenvalues are exactly all \(m\)-th roots of unity, and \((V_m^h)_{xx}=m^{-1}\sum_j e_m(h\pi(j))=0\) for \(1\le h<m\).

The unistochastic matrix of \(V_m\) is circulant. Its eigenvalues are the discrete Fourier coefficients of the squared modulus of its first circulant column, so the nonzero centered eigenvalues (up to a consistent reflection of the frequency label) are
\[
 \rho_k=m^{-1}\sum_j e_m(\pi(j)-\pi(j-k)),\quad k\not\equiv0.
\]
For uniformly random \(\pi\), each ordered pair of distinct values is uniform, giving \(\mathbb E\rho_k=-1/(m-1)\). Swapping two values affects at most four summands, each of difference at most \(2/m\). Reveal the permutation successively: changing one revealed value couples the remaining completions by a single swap, so the real and imaginary conditional expectation increments have ranges of length at most \(8/m\). The elementary bounded-difference martingale exponential inequality (conditional Hoeffding, then exponential Markov in both signs) therefore gives
\[
 \Pr\{|\rho_k+1/(m-1)|>t\}\le 4e^{-cmt^2}.
\]
A union bound over nonzero \(k\) yields a choice of \(\pi\) with \(\max_{k\ne0}|\rho_k|\le C\sqrt{\log m/m}\). A circulant matrix is unitarily diagonalizable, so this is also its centered singular norm. Fix such a permutation.

Use the Paley involution \(W_q\) of TRACE-1549 on \(\mathbb F_q\): \(W_q=K/\sqrt q+J_0/q\), \(K_{xy}=\chi(x-y)\), \(\chi(0)=0\), \(K^2=qI-J_0\), \(KJ_0=0\). Its eigenvalues are \(+1,-1\) of ranks \((q+1)/2,(q-1)/2\), its entry squares are \(O(1/q)\), and its centered unistochastic singular norm is \(3/q\). Put \(U_0=W_q\otimes V_m\). The squared transition matrix is the tensor product of the two squared transition matrices; each preserves constants and their centered complement. Thus its maximum entry is \(O(1/q)=O(\log N/N)\), its centered singular norm at most \(\max(3/q,C\sqrt{\log m/m})\). Every diagonal entry of \(U_0^h\) is zero for \(1\le h<m\). Since \(m\) is odd, the two phase sets of \(U_0\) are disjoint, the \(2m\)-th roots of unity, separated by chord at least \(c/m\). Their exact multiplicities \(k_\alpha\) satisfy
\[
 \sum_\alpha k_\alpha^2
   =m\left[((q+1)/2)^2+((q-1)/2)^2\right]
   =m(q^2+1)/2\asymp N^2/\log N.                                  \tag{II.1}
\]

### 8. Uniform matrix moment lemma for arbitrary bounded centered directions

We need more than small diagonal expectations of one artificial generator. The following lemma applies to any fixed finite family of bounded centered matrices, including the derivative matrices of the actual kick. Let \(P\) be a uniform permutation matrix of the \(N\) coordinates and \(D\) an independent diagonal matrix of independent unit Steinhaus phases. For any centered Hermitian \(B\) with \(\|B\|\le M\), let \(E_\alpha\) be the orthogonal spectral projections of \(P D U_0 D^*P^*\). We prove, for every integer \(1\le p\le m\),
\[
 \mathbb E_{P,D}\frac1N\sum_\alpha
       \operatorname{Tr}_{E_\alpha}|E_\alpha B E_\alpha|^{2p}
       \le \left(\frac{C p M^2}{m}\right)^p.                       \tag{II.2}
\]
All constants here are dimension-independent. Traces of compressions are on their ranges. No random-matrix universality is used.

**Flat cyclic isometry and diagonal part.** Each clock eigenvector \(f_k\in\mathbb C^m\) is a Fourier column with every coordinate of modulus \(m^{-1/2}\). The isometry \(W_k=I_q\otimes f_k:\mathbb C^q\to\mathbb C^N\) has \(q\) disjoint columns of size \(m\). Temporarily write the permuted matrix as \(B^P=P^*BP\), and \(C_k=W_k^*D^*B^P D W_k\). The contribution of the diagonal of \(B^P\) to \(C_k\) is the diagonal matrix of the block means \(\bar a_x=m^{-1}\sum_{y=1}^m(B^P)_{(x,y),(x,y)}\). These are samples without replacement from centered bounded real numbers in \([-M,M]\). Reveal the \(m\) chosen indices successively; changing one revealed value changes the conditional expectation of the block mean by at most \(2M/m\), as is seen by replacing that value and its future occurrence in a completion (or directly by the formula for the mean of the remaining population). Conditional Hoeffding gives \(\mathbb E e^{t\bar a_x}\le e^{Ct^2M^2/m}\). Exponential Markov and tail integration give \(\mathbb E|\bar a_x|^{2p}\le(CpM^2/m)^p\) for all integers \(p\ge1\). Summing over \(x\) gives the required moment estimate for the diagonal contribution.

**Two elementary Gaussian comparisons.** We give details to ensure the dimension-uniform constants and growing moment range. A standard complex Gaussian may be written \(\gamma=\varrho d\) with unit Steinhaus \(d\) independent of the radius \(\varrho\), \(\mathbb E\varrho=c_*>0\) and \(\mathbb E|\gamma|^2=1\). For a homogeneous convex \(2p\)-th power of any norm on a linear sum, Jensen in the independent radii replaces a Steinhaus sum by a complex Gaussian sum at factor \(c_*^{-2p}\le C^p\).

For a real Gaussian Hermitian series \(Z=\sum_j g_j H_j\), \(V_0=\sum_j H_j^2\), Gaussian integration by parts and the matrix product rule give
\[
 \mathbb E\operatorname{Tr}Z^{2p}
 =\sum_j\sum_{l=0}^{2p-2}
       \mathbb E\operatorname{Tr}(H_j Z^l H_j Z^{2p-2-l}).
\]
For \(p=1\) this equals \(\operatorname{Tr}V_0\). For \(p\ge2\), diagonalize \(Z\) in each realization; the absolute value of each trace summand is bounded by \(\operatorname{Tr}(H_j^2 |Z|^{2p-2})\). Indeed its eigenbasis sum has factors \(|(H_j)_{ab}|^2|z_a|^l|z_b|^{2p-2-l}\), bounded by the weighted arithmetic-geometric mean of \(|z_a|^{2p-2}\) and \(|z_b|^{2p-2}\); symmetry in \(a,b\) gives the assertion. Trace Hölder, followed by scalar Hölder for the expectation, gives
\[
 \mathbb E\operatorname{Tr}|Z|^{2p}
 \le(2p-1)(\operatorname{Tr}V_0^p)^{1/p}
             (\mathbb E\operatorname{Tr}|Z|^{2p})^{(p-1)/p},
\]
hence the upper moment \((2p-1)^p\operatorname{Tr}V_0^p\); the zero case is immediate. For rectangular coefficient matrices \(A_j\), apply this to the selfadjoint dilation of \(\sum_j \gamma_j A_j\), splitting each complex Gaussian into independent real and imaginary parts with variance \(1/2\). The sum of squares of the dilation coefficients is block diagonal, with entries \(\sum_jA_jA_j^*\) and \(\sum_j A_j^*A_j\). Trace of its even power is twice the original Schatten even power. Combining with radial Jensen gives the conditional Steinhaus inequality
\[
 \mathbb E_d\left\|\sum_j d_jA_j\right\|_{S_{2p}}^{2p}
 \le (Cp)^p\left[
 \operatorname{Tr}\left(\sum_j A_jA_j^*\right)^p+
 \operatorname{Tr}\left(\sum_j A_j^*A_j\right)^p\right].              \tag{II.3}
\]

A second vector consequence of radial Jensen is useful. If \(C\) is any matrix with \(\|C\|\le M\), \(\|C\|_{\rm HS}^2\le mM^2\), then
\[
 \mathbb E_d\|Cd\|^{2p}\le[C M^2(m+p)]^p.                           \tag{II.4}
\]
Indeed \(\|C\gamma\|^2\) has the law of \(\sum_j \sigma_j^2|\gamma_j|^2\) with singular values \(\sigma_j\). For \(0<t\le1/(2M^2)\) its generating function \(\prod_j(1-t\sigma_j^2)^{-1}\le\exp(2t\sum_j\sigma_j^2)\). Markov gives exponential tails past \(2\sum_j\sigma_j^2\) at scale \(2M^2\); the \(L^p\) triangle inequality and integration give \( (\mathbb E\|C\gamma\|^{2p})^{1/p}\le C M^2(m+p)\). Radial Jensen gives (II.4). Zero matrices cause no difficulty.

**Off-diagonal part by partition and conditioning.** Fix the permutation \(P\) and let \(X=W_k^*D^*(B^P-\operatorname{diag}B^P)D W_k\). Choose an independent random subset \(\Lambda\) by fair independent coin tosses at each coordinate. Every ordered pair of distinct indices belongs to \(\Lambda\times\Lambda^c\) with probability \(1/4\); therefore, pointwise in \(D\),
\[
 X=4\mathbb E_\Lambda Y,\quad
 Y=W_k^*D^*P_\Lambda B^P P_{\Lambda^c}D W_k.
\]
Convexity of the Schatten \(2p\)-power reduces the moment of \(X\) to \(4^{2p}\mathbb E_\Lambda\) of the moment of \(Y\). Conditional on \(\Lambda\) and on the phases in \(\Lambda^c\), expand
\[
 Y=\sum_{\alpha\in\Lambda}\bar d_\alpha A_\alpha,\quad
 A_\alpha=(W_k^*e_\alpha)b_\alpha,\quad
 b_\alpha=e_\alpha^*B^P P_{\Lambda^c}D W_k .
\]
The left vector has norm \(m^{-1/2}\) and is supported at its unique block coordinate \(x\). The two variance matrices in (II.3) have
\[
 \sum_\alpha A_\alpha^*A_\alpha
 =m^{-1}(P_\Lambda B^P P_{\Lambda^c}DW_k)^*
                  (P_\Lambda B^P P_{\Lambda^c}DW_k)\le M^2 I_q/m,
\]
\[
 \sum_\alpha A_\alpha A_\alpha^*
 =\operatorname{diag}_{x} V_x,\qquad
 V_x=m^{-1}\sum_{\alpha\in\Lambda\cap x}\|b_\alpha\|^2.
\]
Here \(\Lambda\cap x\) means its indices in the block of length \(m\). The factors of \(m\) are essential. In fact
\[
 V_x=m^{-2}\|\mathcal C_x d_{\Lambda^c}\|^2
\]
where \(\mathcal C_x\) is the block-diagonal matrix of the blocks \(P_{\Lambda\cap x}B^P P_{\Lambda^c\cap y}\) over all \(y\), with right Fourier-column phase factors of unit modulus absorbed in the matrix. Each block has operator norm at most \(M\), and the total squared Hilbert–Schmidt norm is at most \(mM^2\) since all blocks are disjoint columns of the same \(m\)-row compression. This identity follows by writing each \(b_\alpha(y)\) as the sum over the \(m\) points of block \(y\), with normalization \(m^{-1/2}\). Apply (II.4) in the right phases: for \(1\le p\le m\),
\[
 \mathbb E_{\Lambda^c} V_x^p\le(C M^2/m)^p.
\]
Thus both variance trace \(p\)-powers in (II.3), after averaging the right phases, are bounded by \(q(CM^2/m)^p\). It follows that
\(\mathbb E_D\operatorname{Tr}|X|^{2p}\le q(CpM^2/m)^p\) for \(1\le p\le m\), uniformly in \(P,k\). In particular there is no extra factor \(p\) from separately bounding each individual row norm; the block variance argument is what gives the sub-Gaussian moment scale.

**Combine and compress.** Adding the diagonal part using the Schatten triangle inequality and \((u+v)^{2p}\le2^{2p-1}(u^{2p}+v^{2p})\) proves \(\mathbb E_{P,D}\operatorname{Tr}|C_k|^{2p}\le q(CpM^2/m)^p\). The actual cluster projections within each clock mode split according to the two orthogonal Paley eigenspaces. For any Hermitian \(C_k\) and projection \(P_*\), scalar Jensen in an eigenbasis of the compressed operator gives
\[
 \operatorname{Tr}_{P_*}|P_*C_kP_*|^{2p}
       \le\operatorname{Tr}(P_*|C_k|^{2p}P_*).
\]
Sum the two sign projections (which add to \(I_q\)), then all \(m\) clock modes. This proves (II.2).

### 9. Deterministic simultaneous choice and sub-Gaussian velocities

From (II.2) and the deterministic compression norm at most \(M\), for sufficiently small absolute \(c_*>0\),
\[
 \mathbb E_{P,D}\frac1N\sum_\alpha
       \operatorname{Tr}_{E_\alpha}\exp(c_*m(E_\alpha B E_\alpha)^2/M^2)
       \le C.                                                      \tag{II.5}
\]
Indeed expand the exponential. The zeroth term is one. For \(1\le p\le m\), the expected term is at most \((C c_* p)^p/p!\le(C e c_*)^p\). For \(p>m\), instead use the deterministic norm bound to bound the term by \((c_*m)^p/p!\le(e c_*)^p\). Choose \(c_*\) small and sum. The zero matrix is handled separately. There is no growing-order hypothesis beyond the proved range \(p\le m\).

The exact selfadjoint logarithmic derivative matrices of the physical coefficient family at \(\lambda=0\) are
\[
 D_{j,N}(0)=\int_0^1 e^{irN\tau A_N}B_{j,N}e^{-irN\tau A_N}\,dr .
\]
They are centered, bounded and Hermitian, as is \(A_N\) after removing any scalar. Apply (II.5) to this given finite family and choose a single deterministic \(P,D\) for which the sum of the normalized exponential traces over this family is bounded by its expectation up to a fixed factor. This is possible by positivity and averaging; the family size is fixed independently of \(N\). Put \(U_*=P D U_0 D^*P^*\). Monomial conjugation preserves the full temporal transition matrices up to permutation, so Section 7 remains valid.

For any orthonormal basis of any base eigenspace \(E_\alpha\), scalar spectral Jensen for the convex real function \(\exp(c_*m x^2/M^2)\) bounds the sum of exponential squared expectations by the trace in (II.5). For a linear combination in a real unit direction \(v\), Cauchy–Schwarz gives \(|\sum v_j a_j|^2\le\sum_j |a_j|^2\); Jensen for the exponential, reducing \(c_*\) by the fixed family size, bounds the exponential of this sum by the arithmetic mean of the individual exponentials with scaled exponent. Therefore the empirical exponential bound is uniform over all unit directions and arbitrary base cluster orthonormal bases.

### 10. Exact algebraic pin and uniform corridor transfer

In the exact kick eigenbasis choose an algebraic unitary \(M'_N\) with \(\|M'_N-e^{-iN\tau A_N}U_*\|\le N^{-6}\) and with all principal minors nonzero. Such a choice exists: the Cayley transform of skew-Hermitian matrices gives a dense open chart of unitary matrices, rational complex skew-Hermitian matrices are dense on that chart, and each principal minor is a real-analytic function on the connected unitary group nonzero at the identity. The finite union of their zero sets has empty interior; choose the rational Cayley image in the remaining open set arbitrarily close to the target, whose neighborhood is nonempty even if its center has eigenvalue \(-1\). Its entries are algebraic. The actual \(A_N\) has algebraic simple eigenvalues, and the same earlier exact simplicity and velocity-transversality eliminant proofs apply here: sorted simple energies and nonzero principal middle-matrix minors give distinct exponential modulus scales at large imaginary coupling, hence nonidentically-zero spectral and velocity discriminants. Their coefficients are algebraic exponentials of algebraic frequencies, so at the nonzero algebraic parameter \(N\tau\), collecting equal frequencies and applying Lindemann–Weierstrass excludes vanishing. This is precisely the algebraic input of FM-008/TRACE-1056; those proofs do not need the matrix to be metaplectic beyond their stated nonzero-minor and algebraicity hypotheses. We claim simple eigenvalues and pairwise distinct instantaneous common-coupling velocities, not any quantitative velocity or gap separation.

For the synthetic actual-pin unitary \(U'_N=e^{iN\tau A_N}M'_N\), the norm distance from \(U_*\) is at most \(N^{-6}\). Thus one-step transition maximum and centered singular norm are changed by \(o(1)\) with inverse-power entry error (entrywise square difference at most \(2N^{-6}\) and operator norm difference of transition matrices at most \(2N^{-5}\)); the transition maximum remains \(O(\log N/N)\). The short-power telescope gives norm difference at most \(hN^{-6}\) in every power, hence the formerly zero diagonal returns have squared cap \(h^2N^{-12}\) for \(h<m\). This verifies the actual hypotheses of Part I for this family.

For the multidirection corridor \(H_N(\lambda)=\tau A_N+\sum_j\lambda_j B_{j,N}\), define
\(D_{j,N}(\lambda)=\int_0^1 e^{irNH_N(\lambda)}B_{j,N}e^{-irNH_N(\lambda)}dr\).
Duhamel with unitary factors gives, uniformly in \(|\lambda|\le S_N/N^2\),
\[
 \|U'_N(\lambda)-U_*\|\le N^{-6}+CS_N/N=:\delta_N,\qquad
 \|D_{j,N}(\lambda)-D_{j,N}(0)\|\le CS_N/N.
\]
The base cluster phases of \(U_*\) are separated by \(c/m\). Choose disjoint circle contours of radius a fixed small multiple of \(1/m\) around each distinct base eigenvalue. The resolvent on their boundaries has norm \(O(m)\); since \(m\delta_N=o(1)\), the perturbed resolvent has the same bound by the Neumann identity, and the difference has norm \(O(m^2\delta_N)\). Integrating around each contour, of length \(O(1/m)\), gives orthogonal spectral projections \(E'_\alpha(\lambda)\) of the same ranks, satisfying
\[
 \|E'_\alpha(\lambda)-E_\alpha\|\le C m\delta_N .
\]
Equal ranks follow also by continuity along the straight unitary coefficient path and the initial small perturbation (or from closeness of orthogonal projections below one). The standard normalized isometry
\(E'_\alpha E_\alpha(E_\alpha E'_\alpha E_\alpha)^{-1/2}\)
from the base range to the perturbed range differs from the base inclusion by \(O(m\delta_N)\) in operator norm; the inverse square root is bounded and differs from identity by \(O(m\delta_N)\) by scalar spectral calculus on the base range. Hence every instantaneous eigenbasis is matched to a base orthonormal basis in these ranges, and the corresponding normalized directional expectations differ by \(O(m\delta_N+S_N/N)=o(m^{-1/2})\), uniformly in the direction. Since \(m\asymp\log N\), applying \((x+y)^2\le2x^2+2y^2\) to the base exponential bound from Section 9 (with reduced exponent) proves
\[
 \frac1N\sum_a \exp\!\left(c\,(\log N)
       |\langle\phi_a(\lambda),D_N(\lambda,v)\phi_a(\lambda)\rangle|^2\right)
 \le C,\qquad D_N(\lambda,v)=\sum_jv_j D_{j,N}(\lambda),
\]
uniformly in every unit real \(v\), every orthonormal instantaneous eigenbasis and the entire stated corridor. Exponential Markov gives the sub-Gaussian empirical velocity tail in TRACE-1477's normalization; tail integration gives all fixed moment bounds. For the spectral-flow matching along a straight segment, integrate the exact instantaneous eigenphase velocity \(N\langle \phi_a,D_N(\lambda,v)\phi_a\rangle\) times segment length (use local analytic Hermitian logs through multiplicities). Jensen applied to the convex exponential of the squared absolute integrated normalized velocity gives the same sub-Gaussian bound on displacement divided by the segment scale, with fixed bound on the maximal displacement from the generator norm. This is exactly the upper transport input, despite the poor microscopic spectrum. The finite family is given first; no assertion of a single middle matrix working simultaneously for every possible smooth coefficient direction is required.

### 11. Sharp failure of native-target tightness and budget

At the pin, every base cluster remains in angular radius \(O(N^{-6})\) of its own base phase; different base phases remain separated by \(\gtrsim 1/m\), much larger than \(1/N\). Thus every prescribed fixed positive microscopic radius contains all same-base ordered pairs and no other pairs for sufficiently large \(N\). Equation (II.1), subtracting same-label \(N\) if desired, gives the announced \(\asymp N^2/\log N\) population.

For the common physical corridor \(|s|\le b/N\), the unitary changes by at most \(Cb/N\) in norm (or use monotone eigenangle transport with generator norm bound), so each base cluster is within \(C_b/N\) of its base center. Same-base gap Poisson weights at \(r^2=e^{-2a/N}\) are at least \(c_{a,b}N\). Hence for every \(s\) in that corridor the full positive trace is \(\gtrsim N^3/m\). The exact principal-minor identity (5) of the preceding positive-pin criterion subtracts only a self term \(O(N^2)\), so its coupling-angle average of the minor sum is \(\gtrsim N^3/m-O(N^2)\). The dyadic majorant proof of that criterion bounds this minor sum by \(C N^2+C\sum_{J,p,q}c_{J,pq}\) for the actual costs (I.2). Necessarily
\[
 \frac1{N^2}\sum_{J,p,q}c_{J,pq}\ge c\,N/m-C .
\]
Theorem I applies because the short-clock and unitary assumptions have been verified, so it also gives the matching upper \(O(N/\log N)\). This proves sharpness of *this budget scale under the stated collection of outputs*, not sharpness for the metaplectic matrix. In particular, even exact native kick energies, upper high-moment/sub-Gaussian spectral-flow control for every prescribed fixed finite family of directions, and exact common-velocity distinctness do not by themselves improve Part I to the desired order-one target. The remaining information must genuinely constrain joint resonances of the native dynamics, rather than only these marginal estimates.

## 12. Independent finite replay guard and formalization boundary

The following read-only independent calculations check algebraic signs, normalizations and finite matrix identities; they do not prove the missing native joint-resonance estimate, nor establish qualitative BGS.

* **Exact partition/matrix-moment sublemmas:** a rational Hermitian \(6\times6\) matrix (entries \(((i+1)(j+1)\bmod7-3)/9\)), \(q=3,m=2\), flat block isometry and phases \(1,i,-1,-i,1,-1\). Enumerated all \(2^6=64\) subsets in exact Sympy arithmetic. Verified \(X=4\operatorname{mean}_\Lambda Y\), both exact variance block formulas (including \(m^{-1}\)), and scalar diagonal-block expression. For the noncommuting Pauli Gaussian fixture \(Z=g_1\sigma_x+g_2\sigma_z\), checked the exact moments \(2\cdot2^p p!\) against the (II.3) Hermitian Gaussian bound for \(1\le p\le10\).
* **Clock and tower:** seed 20261227, \(q=m=41\), \(N=1681\), one chosen random permutation. Fourier coefficients of the squared circular column agree with the signed autocorrelation formula to \(1.54\cdot10^{-16}\); clock centered norm \(0.2486419110\), Paley centered norm \(3/41=0.0731707317\), maximum tensor transition entry \(0.0031073489\). The maximum numerical modulus of the early diagonal clock powers \(1\le h<41\) was \(2.51\cdot10^{-15}\). Exact integer \(K^2=41I-J\) also passed. Cluster squared population \(34481\), ordered distinct \(32800\), full normalized Poisson statistic at \(r^2=e^{-2/1681}\) equals \(20.52844787\), versus same-cluster lower bound \(20.51219754\).
* **General Hermitian compression check:** \(q=13,m=11\), \(N=143\), seed 20261227, arbitrary centered Hermitian matrix of op norm one, 128 independent permutation/Steinhaus draws and all clock/sign cluster compressions. The empirical normalized \(m^p\)-scaled \(2p\) moments for \(p=1,2,3,4\) were \(0.13520370,0.03712106,0.01312382,0.00540083\); exponential moment at \(c=.05\) was \(1.00680686\). The example checks the flat-isometry and sign-compression implementation; dimension-uniform bounds are established analytically in Section 8, not inferred from these numbers.
* **Second-port loss and mixture:** 500 seeded random strict \(2\times2\) contractions with \(r\in[.25,.999]\) and 8192 phase samples checked \(h_\star=\int A(v)g(v)\,dv/L\), maximum residual \(2.21\cdot10^{-14}\), Haar normalization \(\int A=L\) error \(3.34\cdot10^{-15}\), minimum observed \(r-|h_\star|=0.003915\). The exact inequality \(|h_\star|\le r\) is proved in Section 2.
* **Actual-format spectral cap:** bare \(N=41\) matrix in the exact-format kick eigenbasis (literal \(10^{-80}\) is unresolved in double precision), 12 seeded port/angle/coupling tests and 128 first-port phases each. The effective reverse scalar return computed by spectral Schur decomposition agrees with its rational formula within \(7.96\cdot10^{-14}\). Inequality (I.5) using each exact spectral near-arc mass had minimum numerical slack \(6.27\); the discrete-averaged analogue of (I.6) with the maximum sampled cap had minimum slack \(38.50\). This checks the algebraic inequalities, not a continuous supremum certification.

The finite guard scripts were read-only ad hoc replays. No Lean compilation or full proof formalization is claimed here. The exact annulus/loss identity, dyadic estimates, rank-one polynomial coefficient bounds, finite partition and variance identities are elementary potential Lean kernels. The Gaussian integration-by-parts, matrix functional calculus and analytic eigenprojection tools require explicit interfaces or separate formal proof; an algebra-only kernel cannot certify those analytic statements. Independent review should explicitly check the growing \(p\le m\) range and the \(m^{-2}\) block variance factor that permits the sub-Gaussian bound. The two results are logically separate: Part I is on the literal native map (and any family satisfying its explicit inputs), Part II is a synthetic algebraic middle-matrix obstruction, and neither proves an actual-map tightness cap or a signed BGS limit.
