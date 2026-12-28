# One bit of the absolute secular slope is reversible, even at microscopic scale

**Claim.** For a simple $N$-point spectrum on the circle, $P(z)=\det(z-U)$ and $L(\theta)=\log|P(e^{i\theta})|$, record the bounded two-color function
\[
        A_N(t)={\bf1}\{|(2/N)L'(2\pi t/N)|<1\},\qquad t\pmod N.                         \tag{1}
\]
Values at zeros and threshold endpoints can be chosen arbitrarily. This single binary mask, not the value/sign of the derivative, knows the full spectral measure. It is stable in a dimension-independent energy distance (§2). Under one uniform origin, the *local occupation-measure law alone* recognizes the whole weak Sine$_2$ law (§3); no measurements of poles, zeros of a derivative, curvatures, or an additional boundary phase are needed on the observed side. All statements apply to the unmodified fixed-physical native map, but do not evaluate its actual sine limit.

## 1. Exact strip inverse and finite reconstruction

For the eigenangles $\theta_j$ and unit disk variable $w$, let
\[
 F(w)=\frac1N\sum_j\frac{e^{i\theta_j}+w}{e^{i\theta_j}-w},\quad S=(F-1)/(F+1).
\]
More generally the same arguments hold for arbitrary positive unit-sum spectral masses; (1) is the flat specialization. Then $\Re F>0$, $F(0)=1$, and $S$ is a rational inner function vanishing at zero. At an ordinary boundary point $F=iC$ where $C=N^{-1}\sum_j\cot[(\theta-\theta_j)/2]=(2/N)L'(\theta)$. Define the single-valued analytic strip function
\[
     K=\log\frac{F+i}{F-i}-i\pi/2,\qquad K(0)=0,\qquad |\Im K|<\pi/2 .                \tag{2}
\]
Indeed $g=(F+i)/(F-i)$ has strictly positive imaginary part for $\Re F>0$. At the boundary, $g=(C+1)/(C-1)$ is negative exactly when $|C|<1$. Thus its boundary argument is $\pi A_N$, and $\Im K=\pi(A_N-1/2)$ at almost every angle. The bounded harmonic imaginary part is the Poisson extension of these values (use radial limits and bounded convergence); its circle mean is zero, so the fair fraction $N^{-1}\int_0^N A_N(t)dt=1/2$ is **exact for every spectrum**. If $B_m=N^{-1}\int_0^N A_N(t)e^{-2\pi i mt/N}dt$, the power-series identity is
\[
     K(w)=2\pi i\sum_{m\ge1} B_m w^m,\qquad S=i\tanh(K/2)=-\tan\!\left(\pi\sum_{m\ge1}B_m w^m\right),\quad F=(1+S)/(1-S).                      \tag{3}
\]
For (3), $g=i(1-iS)/(1+iS)$, while the analytic Poisson extension $2\sum B_mw^m$ has real boundary data $A_N-1/2$ and no constant. The interior Herglotz function $F$ fixes the point measure by its Poisson real part, including masses as well as positions. In particular two distinct OPUC boundary-level spectra $(C=-1,C=1)$ bound the observed colored arcs: the original poles are **strictly outside** those boundaries. A single uniform random bit is completely uninformative; the spatial dependence is essential. For example all simple spectra, including clocks, have the same fair one-point law.

More generally $\Pr(c_2<C<c_1)=(\arctan c_1-\arctan c_2)/\pi$ at uniform angle for any fixed $c_2<c_1$ and any finite positive atomic input. Replace $g$ by $(F-ic_2)/(F-ic_1)$ and apply its bounded harmonic argument at $F(0)=1$. This classical Cauchy one-point phenomenon is not a new random-matrix distribution and gives no evidence for Sine$_2$. Formula (3) uses only one of these *unsigned*, bounded threshold masks.

## 2. Two-sided finite control in actual return amplitudes

For any two finite spectral measures of this kind on the same angular circle, let $d$ be the normalized length of the symmetric difference of their masks and $D=\|S_1-S_2\|_{H^2}$ (circle means normalized to one). Then
\[
           D^2\le2\pi^2d,qquad d\le\frac2\pi\arcsin \epsilon+D^2/\epsilon^2\quad(0<\epsilon<1).     \tag{4}
\]
In particular convergence in either distance is equivalent independently of dimension, with $d=O(D^{2/3})$ for small $D$. The Schur-coefficient energies here include **all** clocks, not only a fixed smoothed time. For a finite unitary and its spectral vector $S=1-g^{-1}$ with $g(w)=\langle v,(I-wU^*)^{-1}v\rangle$; hence these are the actual (adjoint orientation) first-return coefficients, not trace differences at a finite prescribed frequency.

Indeed $|d(i\tanh(K/2))/dK|=1/(2|\cosh(K/2)|^2)\le1$ throughout the convex strip in (2), since $|\cosh(K/2)|^2=\sinh^2(\Re K/2)+\cos^2(\Im K/2)\ge1/2$. Apply the segment inequality on each smaller disk. From (3) and Parseval, $\|K_1-K_2\|_{H^2}^2=2\pi^2d$ because $A_1-A_2$ is real with zero mean and squared $L^2$ norm $d$. Take radial limits. For the other direction, $A={\bf1}\{\Re S<0\}$ on the boundary since $C=\cot(\arg S/2)$. The inner $S_1$ sends boundary Haar to boundary Haar: all its positive nonconstant Fourier moments have mean $S_1(0)^k=0$, the negative moments are conjugate, and the total mass is one. A sign disagreement therefore lies either where $|\Re S_1|\le\epsilon$ (measure $2\arcsin(\epsilon)/\pi$) or where $|S_1-S_2|\ge\epsilon$ (measure at most $D^2/\epsilon^2$). This proves (4). It does not imply a uniform inverse estimate for unsmoothed individual eigenangles at a collision.

## 3. Microscopic equivalence for one binary occupation measure

Let $\Xi$ be unit-intensity Sine$_2$ or any stationary ergodic simple point process of intensity one, and $C_\Xi$ its real meromorphic normalized field from the intrinsic peak-curvature theorem: residue $1/\pi$ per pole, derivative $-\pi^{-1}\sum_x(z-x)^{-2}$, canonical high-half-plane pin $iC_\Xi(iR)\to1$ in probability. Let $A_*(t)={\bf1}\{|C_\Xi(t)|<1\}$. This bounded field is a deterministic translation-equivariant factor of $\Xi$, hence stationary ergodic. Write $\Xi_N=\sum_{j,k}\delta_{N\theta_j/(2\pi)-X+kN}$ for the original common-origin zero measure, $X\sim\mathrm{Unif}[0,N)$. Then
\[
                \Xi_N\Rightarrow\Xi\quad\Longleftrightarrow\quad
                  A_N(t+X)\,dt\Rightarrow A_*(t)\,dt .                                     \tag{5}
\]
Both convergences are in distribution in the vague topology on the line. In the forward direction the two objects converge jointly. In reverse there is **no** accompanying point process on the right, no separate convergence of the two arc endpoint processes, no moment or eigenvector premise, and in particular no unobserved far principal-value constant.

In the forward direction use the local meromorphic convergence of the actual cotangent fields, established for arbitrary simple stationary ergodic intensity-one limits by the intrinsic peak theorem. The limit's poles and threshold points $C_\Xi=\pm1$ are locally finite, by strict decrease and one solution per gap for each threshold. Off these points the signs are stable; bounded convergence on compact sets gives (5) (equivalently compare finite windows avoiding small neighborhoods of these finitely many points). Use the same implication for the typical deterministic reference approximants of that theorem; it gives $\mathbb E A_*(0)=1/2$ by finite exact fairness and stationarity.

For the reverse use **only** the observed binary occupation law. Write $a_N=A_N(\cdot+X)-1/2$ and $a_*=A_*-1/2$. The finite circle kernels $P_{N,h},Q_{N,h}$ are the real and imaginary kernels of its normalized disk Herglotz transform at $w=e^{2\pi i(t+X+ih)/N}$; use $P_h,Q_h$ for the line kernels as in the intrinsic peak proof. With convolution taken in the shifted coordinate, (2)–(3) give
\[
       K_N(t+ih)=i\pi\,P_{N,h}*a_N(t)-\pi\,Q_{N,h}*a_N(t) .                             \tag{6}
\]
For each fixed $R>h$, $P_{N,h}$ and $Q_{N,h}-Q_{N,R}$ are integrable tests uniformly in large $N$ (tails respectively $O_h((1+|u|)^{-2})$ and $O_R((1+|u|)^{-3})$ on the shortest representative). Their convolutions converge jointly by vague convergence locally and bounded finite densities. The one remote term is controlled *in mean square*: exact zero Fourier mode of $a_N$ and equal magnitudes of the nonzero conjugate-Poisson and Poisson multipliers give
\[
       \mathbb E_X |Q_{N,R}*a_N(t)|^2=\mathbb E_X |P_{N,R}*a_N(t)|^2.
\]
For fixed $R$, the right side converges by boundedness to $\mathbb E|P_R*a_*(t)|^2$; this tends to zero as $R\to\infty$ by stationarity, ergodicity and mean zero. One may average the centered interval means against $-2uP'_R(u)$; their $L^2$ convergence follows from the ergodic theorem and boundedness. Thus the joint laws of (6) at every finite set of endpoints are determined by the observed limit, with no free additive constant. In particular they are identical in the limit to those of the deterministic reference approximants to $\Xi$.

Apply (3) to these endpoint fields. In the reference, real part of $iC_\Xi$ is strictly positive in the upper half-plane, so the inverse $(1+S)/(1-S)$ is continuous at the attained values. We conclude that every finite list of input real Poisson fields has the same limit as for $\Xi$. Tightness and the Poisson identification argument in the intrinsic peak theorem now recover $\Xi_N\Rightarrow\Xi$: any subsequential vague input limit has expected intensity at most one, the fixed-height tails are controlled, and $P_h*f\to f$ in $L^1$ identifies all joint compact-test laws. This completes the reverse.

An equivalent bounded test family on the right is all joint moments of finitely many compact smooth occupation integrals (they are bounded, so polynomials determine their joint laws). Thus a family of bounded local color statistics is a complete observable for the original weak point law even though the single-color fraction is exactly the same for every geometry. The equivalence does not make these native multi-position probabilities known.

**Prior work and scope.** Circular bounded-argument/Herglotz exponentials and harmonic-measure Cauchy laws are standard ideas. The local input-field convergence and its normalization are from the immediately preceding intrinsic peak-curvature theorem, whose remote-tail bound uses TRACE-2025 §1. TRACE-1599 uses a first-return observable for an energy comparison; it does not assert binary tomography. Finite global H² estimates and weak local equivalence are distinct: (5) does not assert a global almost-sure aligned symmetric-difference bound. No claim about fixed-physical Sine$_2$ beyond the stated necessary-and-sufficient criterion is inferred.
