# A Hardy-space uncertainty bound for actual survival and all coherent late returns; strong n=33 estimates

Let \(U\) be the actual \(N\times N\) unitary, \(P\) any specified aperture projection of rank \(r\), \(Q=I-P\), and define survival after \(M\ge1\) observations by \(\mathcal S_r(M)=N^{-1}\|(QU)^M\|_{\rm HS}^2\). Equivalently \(\mathcal S_r(M)=N^{-1}\|(QUQ|_{Q})^{M-1}\|_{\rm HS}^2\); the one-step difference matters. We prove bounds genuinely valid for **every** direction or aperture, including noncyclic ones. They apply, without an ensemble replacement, at all first 33 literal levels. The general mechanism is time--frequency uncertainty for a whole finite Hardy model space; it also controls the genuine matrix return amplitude of every coherent power.

## 1. Active return model space, Fourier tail and a general concentration theorem

Identify the range of \(P\) with \(\mathbb C^r\) using an isometry \(J\), \(JJ^*=P\). Put \(A=QU,\ C=J^*U,\ O(z)=C(I-zA)^{-1}\), \(S(z)=zO(z)J\). The display
\[
             \begin{pmatrix} A&J\\ C&0\end{pmatrix}
\]
is unitary on \(\mathbb C^N\oplus\mathbb C^r\) (use the mutually orthogonal outputs \(QUx,Ju\) in the first component). It gives the rational matrix inner function \(S\) with \(S(0)=0\), and
\[
   \frac{I-S(z)S(w)^*}{1-z\bar w}=O(z)O(w)^* .                     \tag{1}
\]
For example insert \(AA^*+JJ^*=I\), \(AC^*=0\), \(CC^*=I\) on the right, and use \(z(I-zA)^{-1}A=(I-zA)^{-1}-I\). On the unit circle the uncancelled dark eigenvalues are removable in \(O,S\). The dark subspace is the maximal \(U\)-invariant subspace in \(Q\), with dimension \(D_0\): unit-modulus eigenvectors of the contraction \(A\) are precisely eigenvectors of \(U\) orthogonal to the aperture, since equality of norms implies \(PUx=0\). They reduce the contraction; its remaining finite-dimensional complement is stable. From \(A^*A+C^*C=I\) the map \(x\mapsto O(\cdot)x\) into \(H^2(\mathbb T;\mathbb C^r)\) is isometric on that bright complement and zero on the dark subspace, by telescoping the norms of \(A^j x\). Its range is \(K_S=H^2_r\ominus S H^2_r\), since the latter's reproducing kernel is the left side of (1). Thus \(d:=\dim K_S=N-D_0\). The boundary trace of its orthogonal projection's density is \({\rm tr}(zS'(z)S(z)^*)=\partial_{\arg z}\arg\det S(z)\ge0\), by radial diagonal limit of (1). This density uses normalized angular measure. It is the true angular winding, not the naked number of eigenangles in a fixed arc.

For \(k\ge1\) put \(S(z)^k=\sum_m B_{k,m}z^m\) (matrix product before taking the coefficients). The model space \(K_{S^k}=\bigoplus_{j=0}^{k-1}S^j K_S\) has rank \(kd\). Its boundary trace density is \(k\) times that for \(K_S\), by unitarity at each angle. If \(Q_M\) projects onto the \(rM\) vector Hardy modes \(0,\ldots,M-1\), regarded inside full vector \(L^2(\mathbb T)\), then
\[
     {\rm tr}[(I-Q_M)P_{K_{S^k}}]
          =\sum_{m>M}(m-M)\|B_{k,m}\|_{\rm HS}^2 .
\]
Indeed the trace at a single Fourier mode \(j\ge0\) is \(r-\sum_{m\le j}\|B_{k,m}\|_{\rm HS}^2=\sum_{m>j}\|B_{k,m}\|_{\rm HS}^2\); boundary unitarity gives total \(r\). Summing over \(j\ge M\) proves the identity. Define the dark-completed stop-loss energy
\[
   \mathcal D_{r,k}(M)=\frac{D_0}{N}
                 +\frac1{kN}\sum_{m>M}(m-M)\|B_{k,m}\|_{\rm HS}^2 . \tag{2}
\]
At \(k=1\) this equals exactly \(\mathcal S_r(M)\), since the complementary modes of the observation map are \((CA^j x)_{j\ge M}\), whose squared norm is \(\|A^M x\|^2-\|P_{\rm dark}x\|^2\). No monotonicity of survival in the rank of the aperture is assumed. The uncompleted scalar coefficient sum in a noncyclic port need not have the same lower bound as (2).

Suppose all input inverse eigenangles lie in a union \(B\) of at most \(T\) closed arcs (point arcs allowed) of total normalized circular length \(w\). The complement has at most \(T\) arcs, on each of which \(1\notin{\rm spec}\,S(e^{i\theta})\): use
\(\det(I-zU)=\det(I-zQU)\det(I_r-S(z))\) by the matrix determinant lemma. Hence throughout each connected complement the sum of the principal eigenangles of \(S\) in \((0,2\pi)\) has a continuous choice in \((0,2\pi r)\). Its total endpoint change, which integrates the nonnegative determinant winding density, is at most \(2\pi r\). Thus at least a fraction
\[
        a=(1-rT/N)_+
\]
of full rank \(kN\) is carried on \(B\) after completing the dark subspace: explicitly replace \(P_{K_{S^k}}\) by \(\Pi=P_{K_{S^k}}\oplus I_{kD_0}\), \(E={\bf1}_B\oplus I_{kD_0}\), \(F=Q_M\oplus0\). Then \({\rm rank}\,\Pi=kN=:R,\ {\rm tr}(E\Pi)/R\ge a,\ {\rm tr}(F E F)=rMw\), and \({\rm tr}[(I-F)\Pi]/R=\mathcal D_{r,k}(M)\). Cauchy--Schwarz alone gives the useful elementary lower \((\sqrt a-\sqrt x)_+^2\), \(x=rMw/R\), by applying Hilbert--Schmidt triangle to \(E\Pi=E F\Pi+E(I-F)\Pi\).

The sharper two-projection inequality is
\[
 \boxed{\quad \mathcal D_{r,k}(M)\ \ge\
    \begin{cases}
     (\sqrt{a(1-x)}-\sqrt{x(1-a)})^2, &0\le x<a,\\
     0,&x\ge a .
    \end{cases}\quad}                                                \tag{3}
\]
Here is a finite-rank proof including the sharp square roots. The singular values \(\sigma_j\) of \(EF\) lie in \([0,1]\), with \(\sum_j\sigma_j^2=rMw\). For any \(\lambda>0\), the largest eigenvalues of \(E+\lambda F\) on the principal-angle blocks are
\[
       (1+\lambda+\sqrt{(1-\lambda)^2+4\lambda\sigma_j^2})/2.
\]
To see this diagonalize \(F E F\) inside the finite-dimensional range of \(F\); for each eigenvalue \(0<\sigma^2<1\), its eigenvector \(v\) and \((Ev-\sigma^2v)/(\sigma\sqrt{1-\sigma^2})\) form a two-dimensional reducing block with \(F={\rm diag}(1,0)\), \(E\) of rank one. On common and perpendicular subspaces the claimed upper value holds with \(\sigma=1,0\); pad with zeros as needed. Ky Fan's rank-\(R\) estimate and concavity in \(\sigma_j^2\) now bound \({\rm tr}[\Pi(E+\lambda F)]/R\) by the same upper formula with \(\sigma_j^2\) replaced by \(x\) when \(x\le1\). This is also the support function, in direction \((1,\lambda)\), of the pair of elementary rank-one projections with squared overlap \(x\). Explicitly, in a real two-space put \(e=(1,0), f=(\sqrt x,\sqrt{1-x})\). The unit vector \(v=(\sqrt a,\sqrt{1-a})\) gives \(|e\cdot v|^2=a\) and \(|f\cdot v|^2=(\sqrt{a x}+\sqrt{(1-a)(1-x)})^2\). For \(x<a<1,\ 0<x<1\), a positive linear combination of \(ee^t\) and \(ff^t\) has \(v\) as its top eigenvector: in angle coordinates \(v\) lies strictly between \(e,f\), and their two nonzero perpendicular derivative components at \(v\) have opposite signs. Equivalently choose \(\lambda=-\langle e,v\rangle\langle e,v^\perp\rangle/(\langle f,v\rangle\langle f,v^\perp\rangle)>0\); positivity of both coordinates gives the larger eigenvalue. Substituting this support direction bounds \({\rm tr}(F\Pi)/R\) by the stated \(|f\cdot v|^2\), since \({\rm tr}(E\Pi)/R\ge a\). Subtract from one for (3). Endpoints follow by continuity, or directly for \(x=0,\ a=1\). This argument uses a rank-\(R\) sum: the operator norm of \(EF\) alone can be close to one and is not replaced by \(x^{1/2}\).

An optional many-coherent-return bound, useful even with coarser displacement input, controls the boundary of the arc union. Put \(v_0=T/R\). For the vector Fourier cutoff its overlap leakage is
\[
 \Delta={\rm tr}[F E F-(F E F)^2]\le
       rT\left[\tfrac34+\tfrac12\log_+(2 M w/T)\right].             \tag{4}
\]
Indeed the scalar trace integrates the squared Dirichlet kernel over one point inside and one outside \(B\); angular displacement \(u\in[0,1/2]\) in turns crosses a normalized measure \(\le\min(w,Tu)\), and \(|D_M(2\pi u)|\le\min(M,1/(2u))\). Twice the integral of the product is at most \(T[3/4+\frac12\log_+(2Mw/T)]\) by splitting at \(1/(2M)\) and \(w/T\); if \(w/T<1/(2M)\), simply use \(\Delta\le Mw\). Multiply by \(r\). The same two-projection blocks at \(\lambda=1\) and \(\sum_{j\le R}\sigma_j\le\sum_j\sigma_j^2+\sqrt{R\Delta}\) give the complementary estimate
\(\mathcal D_{r,k}(M)\ge a-x-\sqrt{r v_0[3/4+\frac12\log_+(2Mw/T)]}\).
The primary finite bounds below need only (3).

## 2. Finite Haar control and original numerical consequences

For a single Haar-CUE reference channel there are a.s. no dark sites. With \(B_{l,k}^{(N)}=\binom{l}{k}/\binom{l+N-1}{k}\) for \(l\ge k\), zero otherwise, the exact finite common-rank-one formula (3) of 642bd09c yields, for \(M\ge kN\),
\[
 \mathbb E_{\rm CUE}\mathcal D_{1,k}(M)\le \frac{kN}{2M}.            \tag{5}
\]
This is a stop-loss bound, distinct from the first-moment tail without subtracting \(M\). Indeed let \(h(t)=(1-M/t)_+\), zero for \(t\le M\), and \(G_l=1-B_{l,k}^{(N)}\). Summation by parts gives \(\mathbb E\mathcal D=N^{-1}\sum_{l\ge0}G_l(h(l+N)-h(l))\): write \(B_m-B_{m-N}=G_{m-N}-G_m\) and the missing lower endpoint contributes zero since \(M\ge N\). For \(l<t\le l+N,\ t\ge M\ge kN\), finite products give \(G_l\le k(N-1)/(l+N-k)\le k(N-1)/(t-k)\le kN/t\). At the single endpoint if needed only null-set integrals change; on this range \(l\ge k\) except a null endpoint when \(k=1,\ M=N\), and in the remaining boundary cases the upper bound also covers the zero-binomial convention. Since \(dh(t)=M\,dt/t^2\) beyond \(M\), exactly \(N\) integers \(l\ge0\) cover each such \(t\) away from endpoints: integrate \(kN/t\) against \(dh(t)\) to obtain (5). For comparison, the full size-biased tail equals \(1-N^{-1}\sum_{l=M-N+1}^{M}B_{l,k}^{(N)}\le kN/M\) even without the stop-loss deduction. No such exact Haar formula at arbitrary aperture rank is presumed here.

For the literal original \(N=41^n,\ \tau=10^{-80}\), let \(d_*=T/N=5/41\). At \(n=1,\ldots,32\), the maintained aligned matching arcs give \(w<(41/5)/10000=.00082\) by 38730753. At \(n=33\) there is a materially stronger cover than the earlier full \(W_1<.355\) bound: TRACE1600 native_n33_cartan_transport_upper_palm_tails.md **§3 (5)**, tracing TRACE834's independent J100 common seam, supplies a SINGLE matching from bare teeth to regular onsite positions and onward to actual positions, with first-leg RMS \(<.233\), second-leg mean \(<.01614\), in unfolded turns. Join each first-leg position to its assigned tooth. At a given tooth its entire covered length is at most the furthest positive plus furthest negative displacement from that tooth (shortest oriented lifts; this upper bound remains valid with wrap). The sum of squares of these at most \(2T\) extremes is bounded by the sum of the squared first-leg displacements. By Cauchy--Schwarz, normalized total length is \(\le\sqrt{2d_*}\,.233\). Adding every second arc increases length by at most \(.01614\) and does not increase the component count, since its start already touches the appropriate first-leg interval. Consequently
\[
               w<.233\sqrt{10/41}+.01614<.131211,\qquad
               \#\pi_0(B)\le T.                                    \tag{6}
\]
No second moment of the *entire* physical displacement is asserted.

For every rank-one cyclic port at all these literal dimensions and **every integer \(k\ge1\)**, the isolated coherent channel (2) obeys the following. For arbitrary noncyclic ports the same entries hold for the dark-completed (2); in particular the \(k=1\) entries hold for \(\|(QU)^M\|_{\rm HS}^2/N\) for **every prescribed port**:
    
| actual levels | \(M/(kN)\) | strict original lower bound on \(\mathcal D_{1,k}(M)\) | same-dimensional expected CUE upper |
|---|---:|---:|---:|
| \(1\le n\le32\) | 100 | .636 | .005 |
| \(1\le n\le32\) | 500 | .245 | .001 |
| \(1\le n\le32\) | 1000 | .0065 | .0005 |
| \(n=33\) | 1 | .557 | .5 |
| \(n=33\) | 2 | .391 | .25 |
| \(n=33\) | 3 | .260 | \(1/6\) |
| \(n=33\) | 4 | .154 | .125 |

Simply put \(a=36/41,\ x=Mw/(kN)\) in (3). The last column is an upper bound on the EXPECTED reference, not a simultaneous sample-wise bound on all Haar matrices. On the first 32 levels the first row implies survival more than 127 times its mean Haar upper benchmark for every physical rank-one detector. For rank TWO in the first 32 levels \(M=100N\) gives \(\mathcal S_2(M)>.35\); at \(n=33,\ M=2N\) it gives \(\mathcal S_2(M)>.057\). In general rank \(r\) use \(a=(1-rd_*)_+\) and \(x=rMw/(kN)\), not the single-channel constants and not an unjustified Haar monotonicity across ranks. Prior TRACE1612/1613 already established native finite dark survival for rank one and two including \(n=31\), and known finite truncation comparators; these are all-port and deeper-time improvements, not a priority claim for the physical survival observable, Beurling model spaces, or classical concentration operators.

The same stronger native data sharpen the separate single ORIGINAL clock \(T=5N/41\) at level 33, averaged over its true independent Haar port, improving 38730753 (3). In that preserved proof, for \(x=P_{\max}w_l,\ s=\sin(\pi\delta/N)/\sinh(a/(2T))\) put \(F_x(s)=(1+s^2)/(1+x+s^2)\). Directly \(F_x(s)-F_x(0)\le s^2/4\) and \(\sup_{x\ge0,s\in\mathbb R}|F'_x(s)|\le1/4\): maximize \(2x|s|/(1+x+s^2)^2\) at \(s^2=(1+x)/3\), then at \(x=2\). If the two signed unfolded legs are \(u_i,v_i\), the sine argument's distance is bounded on leg 1 by \(c|u_i|\), and its change across leg 2 by \(c|v_i|\), \(c=2\pi/(aD)\), \(D=41/5\). For lifts use the signed sum of the two arc increments; changing by a full period can flip \(s\) but not \(F_x(s)\). Conditional Dirichlet shares have mean \(1/r_l\le1/8\); averaging the entire correction over teeth therefore costs at most \((D/32)(c^2(.233)^2+c(.01614))\). With \(L_0=607/525\) and \(a=3/4,\ \rho=e^{-a}\), the radial projection proof now gives
\[
 \Re\mathbb E(z_0^T b_{1,T})\ge\frac{m-\rho^2}{\rho(1-m)},\qquad
 m=1-2\left[\frac{aL_0}{2+aL_0}
     +\frac{D}{32}\left(c^2(.233)^2+c(.01614)\right)\right].
\]
Conservative cuts \(\pi<22/7,\ \rho<.4724\) already give a lower \(>.442\); hence true \(\mathbb E|b_{1,T}|^2>.195\) and \(\mathbb E\nu_N(\{5/41\})>.118\). This last finite first-line estimate requires the stated Haar share law; the deterministic survival table does not.

## 3. Complete frequency accounting in a genuinely physical infinite shrinking-coupling subfamily

For any stationary genuine marked subsequential field \(W\) in the previous papers, every limiting coherent-return probability \(\mu_k\) has EXACT first moment \(k\,\mathbb EV\), not merely an upper bound. Its Fourier support is nonnegative, and its moment is finite \(\le k\) by weak Kac. Thus the derivative at zero of its characteristic function is \(i\int u\,d\mu_k(u)\). The same derivative is \(ik\mathbb EV\): integrate the a.s. locally absolutely continuous boundary path derivative \((W^k)'=ikV W^k\) between two times, multiply by \(\overline{W(0)}^k\), and take means. The average of the integrand tends in \(L^1\) to \(ikV(0)\): \(V\) is finite with finite first moment, its stationary translates tend to it in \(L^1\) by strong continuity (or continuous almost-sure paths and uniform integrability of its common marginal); the additional phase factor tends to one by bounded convergence and truncation. Vacuum contributes zero. The same proof applies to any stationary component with finite density.

Consider specifically the actual nonzero real algebraic \(\tau_N\) arithmetic corridor of 0a9e74f7 §2, e.g. \(N^{-2}\). At a simple finite matrix the independent Haar port is cyclic. A single genuine frozen good port also has \(d/N\to1\) there: local count convergence to the unit-density limit together with exact prelimit unit count first moments gives local count UI, while local true marks converge to positive per-label Exp; hence expected-in-origin counts of exactly dark labels tend to zero in each fixed window, equal by stationarity to their density times length. Thus in either case total uncompleted size-biased mass is asymptotically one. For each fixed \(k\), the limiting \(\mu_k\) has mean \(k(5/41)\) since \(V\)'s mean is the distinct-tooth density. For \(k_N\to\infty\) the law of \(m/(k_N N)\) has the same mean \(5/41\) *in the weak limit* by true large-power phase-speed identification (642bd09c §3), while the finite mean tends to one. The whole deficit lies beyond every fixed multiple of \(kN\), precisely in the iterated limit:
\[
 \lim_{L\to\infty}\liminf_{N\to\infty}\inf_{k\ge1}
       \sum_{m>LkN}\frac{m}{kN}|b_{k,m}|^2
  =\lim_{L\to\infty}\limsup_{N\to\infty}\sup_{k\ge1}
       \sum_{m>LkN}\frac{m}{kN}|b_{k,m}|^2
  =\frac{36}{41}.                                                    \tag{7}
\]
For rigor, any sequence of \(k\)'s has a subsequence constant or tending to infinity. In each case the normalized clock measures have a weak limit with mean \(5/41\). For fixed \(L\), the upper semicontinuous truncated moment \(u{\bf1}_{u\le L}\) gives \(\limsup\) interior moment \(\le5/41\), hence the required uniform lower tail. If the upper equality failed, select \(L_j,N_j\to\infty\) and \(k_j\) with larger tails; any fixed nonnegative continuous compact interior truncation of \(u\) is eventually below \(u{\bf1}_{u\le L_j}\). On the convergent subsequence such tests increase to mean \(5/41\), contradiction. This is an all-orders statement, not an asserted rate at any predetermined diverging \(L_N\). At exactly bare coupling the same limit response fields occur but finite full \(\deg S_N/N\to5/41\); both tails in (7) are then zero by the same proof (each finite bare tooth Haar-active, locally active with high probability for the frozen-good direction and unit tooth intensity). Thus arbitrarily weak nonzero algebraic splitting has a specific, strictly positive return-energy effect invisible in all bounded first-return probability tests. This is not a claimed conclusion about \(N\to\infty\) at literal \(\tau=10^{-80}\); the finite table above and this infinite varying-coupling theorem have different scopes.
