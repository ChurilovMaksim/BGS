# Microscopic positive-edge localization and sharp reversible reciprocal-derivative transport

**Companion to BGS-TRACE-2071.** This is an exact deterministic theorem for odd simple circular spectra, hence in particular for the actual native simple tower \(N=41^n\) (FM-008). The input is the positive edge representation of TRACE2071 and the full exact Lagrange coefficient identities. No averaging, operator comparison, microscopic occupancy bound or entropy divergence assumption is used.

For odd \(N\ge3\), let \(t_1<\cdots<t_N<t_1+2\pi\) be the actual ordered angle lifts of a simple unitary spectrum, \(z_i=e^{it_i}\), and \(P(z)=\prod_i(z-z_i)\). Normalize inverse derivative amplitudes by
\[
 a_i=\frac{|P'(z_i)|^{-1}}{\big(\sum_j |P'(z_j)|^{-2}\big)^{1/2}},
 \qquad p_i=a_i^2,\qquad \sum_i a_i^2=1 .
\]
By TRACE2071 there are unique strictly positive cyclic edge amplitudes \(b_i\) with \(a_i=b_{i-1}+b_i\), where \(b_i\) connects labels \(i,i+1\). Extend \(t_{i+N}=t_i+2\pi\) and \(b_{i+N}=b_i\). Put \(g_i=t_{i+1}-t_i>0\).

**Theorem.** With universal constants, e.g.
\[
 c=\frac{\log 4}{32\pi},\qquad C=12\pi,
\]
one has the microscopic bound
\[
 \boxed{\quad b_i\le C e^{-c N g_i}\quad}
 \tag{1}
\]
for every edge of every such spectrum. In particular for every \(0<\delta\le1\), if a label has \(p_j\ge\delta\), one of its *actual adjacent* neighbors \(j'\) satisfies both
\[
 p_{j'}\ge\delta/4,\qquad
 N g_{\{j,j'\}}\le c^{-1}\log(2C/\sqrt\delta),
 \tag{2}
\]
where the gap in (2) is the corresponding forward cyclic edge length, including the wraparound edge. Thus if along the literal native tower the source Shannon entropy \(H_N=\sum_i p_i\log(1/p_i)\) is bounded by \(H_0\), there is an actual adjacent pair with both normalized reciprocal derivative masses at least \(e^{-H_0}/4\), and their unfolded gap (turn units \(Ng/(2\pi)\)) is bounded by the fixed constant \((2\pi c)^{-1}(\log(2C)+H_0/2)\). This strengthens the previously available adjacency conclusion from a merely vanishing angular gap to a bounded **unfolded** gap. It gives no lower bound on that gap, no positive fraction of such pairs and no native entropy asymptotic or BGS conclusion.

## 1. The signed edge function has an exact half-integer Fourier gap

For every integer \(k=0,\ldots,N-2\), finite Lagrange interpolation gives
\[
 \sum_{j=1}^N \frac{z_j^k}{P'(z_j)}=0 .
 \tag{3}
\]
Indeed the left side is the coefficient of degree \(N-1\) in the interpolation polynomial of z^k, which has smaller degree. On the chosen lifts, the factorization
\[
 z_j-z_l=2i e^{i(t_j+t_l)/2}\sin((t_j-t_l)/2)
\]
has alternating product sign \((-1)^{N-j}\) (negative factors are precisely \(l>j\)). Summing the exponents over \(l\ne j\), the phase of \(P'(z_j)\) is a common unit scalar times \((-1)^j\exp(i(N-2)t_j/2)\); all magnitudes give \(a_j\) up to their common normalization. Thus (3) is exactly
\[
 \sum_j (-1)^j a_j e^{i\ell t_j}=0,
 \qquad
 \ell=k-(N-2)/2,\quad k=0,\ldots,N-2 .
 \tag{4}
\]
For odd N these \(\ell\) are the nonzero half-integer frequencies in the symmetric band \(|\ell|\le(N-2)/2\).

Define a piecewise constant real signed edge function on the lifted line by
\[
 B(t)=(-1)^i b_i,\qquad t_i\le t<t_{i+1},\quad i\in\mathbb Z .
\]
Because N is odd, \(B(t+2\pi)=-B(t)\) exactly. Its jump at \(t_i\) is
\((-1)^i b_i-(-1)^{i-1}b_{i-1}=(-1)^i a_i\). For any \(\ell\) in (4), integration by parts on an interval of length \(2\pi\) whose endpoints are not jumps therefore gives
\[
 0=\sum_{\text{one period}}(-1)^i a_i e^{i\ell t_i}
     =-i\ell\int_{\text{one period}} B(t)e^{i\ell t}\,dt .
 \tag{5}
\]
The product \(B(t)e^{i\ell t}\) is periodic, since both factors change sign across \(2\pi\); the same is true of the jump evaluation signs times \(e^{i\ell t_i}\). Hence changing the cut does not change the integral or the sum, and the integration by parts has no boundary term. Equation (4) supplies the vanishing sum on the chosen original lift, and therefore on any period. Since \(\ell\ne0\), all the corresponding Fourier integrals in (5) vanish. The same holds for any finite linear combination of these half-frequency exponentials, with arbitrary centering. Also \(|B|\le1\), since \(b_i\le\min(a_i,a_{i+1})\le1\).

## 2. A positive bandlimited probe of one complete gap

Fix a gap \(g=g_i\) and its real midpoint \(t_*=(t_i+t_{i+1})/2\). It has \(0<g<2\pi\). For \(L\ge2\) and \(m\ge1\) integers put
\[
 K(x)=\left(\frac{\sin(Lx/2)}{L\sin(x/2)}\right)^{2m}.
\]
It is a nonnegative real trigonometric polynomial, \(0\le K\le1\), with integer frequencies bounded in magnitude by \(m(L-1)\) (write the base ratio as the average of L symmetric exponentials, which may have half-integer frequencies if L is even, and raise to the even power). Its value at zero is one. If \(m(L-1)\le(N-3)/2\), the real probe \(\cos(x/2)K(x)\) fits the half-integer band in (5). In the centered cut \(-\pi<x\le\pi\) it is nonnegative, and \(B(t_*+x)\) is the constant \((-1)^i b_i\) throughout \(|x|<g/2\). Equation (5) therefore implies
\[
 b_i\int_{|x|<g/2}\cos(x/2)K(x)\,dx
   \le \int_{g/2\le |x|\le\pi} K(x)\,dx ,
 \tag{6}
\]
where we used \(|B|\le1\) and \(|\cos(x/2)|\le1\) outside. All integrations are ordinary Lebesgue integrals; jump endpoints have no effect.

Choose specifically
\[
 L=\lceil 4\pi/g\rceil,\qquad
 m=\left\lfloor\frac{N-3}{2(L-1)}\right\rfloor.
 \tag{7}
\]
If \(Ng\ge32\pi\), then necessarily \(N\ge6\), \(L\ge3\), and because \(L-1<4\pi/g\) and \(N-3\ge N/2\), one has
\[
 m\ge Ng/(16\pi)-1\ge Ng/(32\pi)\ge1.
\]
Thus the required band inclusion holds. Moreover \(4\pi\le Lg<4\pi+g<6\pi\).

On the tiny inner interval \(|x|\le1/(Lm)\), one has \(|Lx/2|\le1/(2m)\). The elementary sine Taylor inequality for that range gives \(\sin(Lx/2)/(Lx/2)\ge1-1/(24m^2)\); because \(0<\sin(x/2)/(x/2)\le1\), the chord ratio is at least this much. Bernoulli's inequality yields
\(K(x)\ge(1-1/(24m^2))^{2m}\ge1-1/(12m)\ge11/12\).
Also \(|x|\le1/(Lm)\le1/2\) so \(\cos(x/2)\ge\cos(1/4)>1/2\). The interval is inside the gap since \(Lg\ge4\pi\). Consequently
\[
 \int_{|x|<g/2}\cos(x/2)K(x)\,dx \ge 1/(2Lm).
 \tag{8}
\]
This deliberately loose constant is uniform.

On the opposite region \(g/2\le|x|\le\pi\), the elementary lower bound \(|\sin(x/2)|\ge|x|/\pi\) gives
\[
 \begin{split}
 \int_{g/2\le|x|\le\pi}K(x)\,dx
 &\le2(\pi/L)^{2m}\int_{g/2}^\infty x^{-2m}\,dx\\
 &=\frac{g}{2m-1}\left(\frac{2\pi}{Lg}\right)^{2m}
 \le\frac{g}{2m-1}\,4^{-m}.
 \end{split}
 \tag{9}
\]
The integrated power tail is essential here: using just a pointwise kernel bound on a full period would incur an extra N factor and produce only a logarithmically growing unfolded gap.

Combine (6), (8), (9) and \(Lg<6\pi\), \(m/(2m-1)\le1\):
\[
 b_i\le \frac{2 L m g}{2m-1}4^{-m}
       \le 12\pi\,4^{-m}
       \le 12\pi\,\exp\!\left(-\frac{\log4}{32\pi}Ng\right).
\]
When \(Ng<32\pi\) the same estimate follows from the trivial \(b_i\le1\), since its right hand side is at least \(12\pi/4>1\). This proves (1) at all odd dimensions covered, without a hidden minimum-N assumption.

## 3. Native consequence and exact boundary

Since \(a_j=b_{j-1}+b_j\), at least one incident edge has \(b_i\ge a_j/2=\sqrt{p_j}/2\). Its other endpoint has amplitude \(a_{j'}\ge b_i\); hence \(p_{j'}\ge p_j/4\). Equation (1) then gives precisely (2). If \(H_N\le H_0\), use \(H_N\ge\log(1/\max_jp_j)\) to choose such a j with \(p_j\ge e^{-H_0}\). This proves the claimed actual heavy pair within bounded unfolded distance. More generally (1) gives the individual weighted gap inequality
\[
 p_j\le 2C^2\big(e^{-2cNg_{j-1}}+e^{-2cNg_j}\big).
\]
This remains a bound on inverse-secular-derivative concentration in terms of actual neighboring spacings, not a bound on the unweighted number or distribution of microscopic gaps. In particular arbitrarily small nonzero gaps are fully compatible with it. It is not a new form-factor estimate, a proof of entropic diffuseness or a microscopic universality discriminator. No nonnative replacement or extra native trace assumption is used in this lemma.

## 4. Sharp globally weighted reversible adjacent transport

Under the preceding notation, \(a_i=b_{i-1}+b_i\) and \(\sum_i a_i^2=1\), \(p_i=a_i^2\), with all \(b_i>0\). Define edge masses
\[
 w_i=b_i\min(a_i,a_{i+1}).
\]
There is a symmetric probability measure \(\gamma\) on ordered label pairs, supported on equal and adjacent labels, with
\[
 \gamma(i,i+1)=\gamma(i+1,i)=w_i,\qquad
 \gamma(i,i)=p_i-w_{i-1}-w_i,
 \tag{10}
\]
and all other entries zero. The diagonal is nonnegative because \(w_i\le b_i a_i\), \(w_{i-1}\le b_{i-1}a_i\), so the row sum is exactly \(p_i\). Symmetry gives both marginals equal to \(p\); this is a reversible one-step coupling of the original deterministic reciprocal-derivative probability weights.

**Sharp off-diagonal bound.** Write
\[
 S=\sum_i b_i^2,\quad T=\sum_i b_i b_{i+1},\quad
 M=\sum_i b_i\min(b_{i-1},b_{i+1}).
\]
Then \(\sum_i w_i=S+M\) and \(2(S+T)=1\) by normalization. At each vertex i choose the neighboring b of greater value, breaking ties arbitrarily. Let \(n_e\in\{0,1,2\}\) count how many of the endpoints choose a given edge \(e=(i,i+1)\). Each vertex's smaller-neighbor contribution appears in \(M\), so \(M=\sum_e(2-n_e)b_i b_{i+1}\) and
\[
 2T-3M=\sum_e(3n_e-4)b_i b_{i+1}\le S.
\]
Only mutual-choice edges \(n_e=2\) have a positive summand; they form a matching since each vertex chooses at most one neighboring edge. Each such summand is \(2b_i b_{i+1}\le b_i^2+b_{i+1}^2\), and their sum is at most \(S\). All others are nonpositive. Thus \(S+3M\ge2T\), whence
\[
 \boxed{\quad\mathbb P_\gamma(i\ne j)=2(S+M)\ge2/3.\quad}
 \tag{11}
\]
This is sharp: the fixed-dimensional symmetric three-node cluster of TRACE2071 has limiting \(p=(1/6,2/3,1/6,0,\ldots)\) up to cyclic order. For any coupling of this probability measure to itself supported on equal/adjacent labels (indeed even without the support restriction), a label with mass \(p_{\max}>1/2\) can leave with off-diagonal row mass at most \(1-p_{\max}\), by the other column marginals. The total off-diagonal mass is then at most \(2(1-p_{\max})\), tending to \(2/3\) along the cluster family. The construction above is therefore uniformly sharp, not an optimality assertion for each individual finite spectrum.

**Actual microscopic displacement.** By (1), \(b_i\le C e^{-c N g_i}\) for the angle gap \(g_i\), and \(a_i\le1\) so \(w_i\le b_i\). Also \(w_i\le p_i\). Thus
\[
 c\sum_i w_i N g_i
 \le \sum_i w_i\log(1/w_i)+(\log C)\sum_i w_i
 \le H(p)+1/e+\tfrac12\log C .
\]
For the last inequality write \(w_i\log(1/w_i)=w_i\log(1/p_i)+w_i\log(p_i/w_i)\le p_i\log(1/p_i)+p_i/e\), using \(x\log(1/x)\le1/e\) on \(0<x\le1\) with \(x=w_i/p_i\). Since \(\sum_i w_i\le1/2\), the logarithmic constant follows. If displacement equals the forward cyclic edge length of an adjacent pair in either direction and zero on the diagonal, the coupling's mean displacement in unfolded radian units is exactly \(2\sum_i w_i N g_i\), bounded by
\[
 \boxed{\quad
 \mathbb E_\gamma(N\,\mathrm{gap})\le
 \frac2c\left(H(p)+\frac1e+\frac12\log C\right).
 \quad}
 \tag{12}
\]
In particular along the actual odd simple native tower, bounded inverse-derivative entropy forces the entire reversible off-diagonal \(p\)-weighted displacement law to be tight at the unfolded scale, with total off-diagonal probability at least \(2/3\). Markov's inequality controls its tail uniformly. This is stronger than existence of a single heavy nearby pair, but does not estimate *unweighted* local level counts or actual entropy, and does not prove or disprove BGS. In the native application no randomization of the spectrum is introduced; \(\gamma\) is a mathematical probability measure on its deterministic ordered labels.
