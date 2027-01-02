# Sharp mixed-inner phase disk, regular clock extremality, and quantitative stability

**General theorem.** Let f,g be arbitrary inner functions on the unit disk with real values $f(0)=R$, $g(0)=S$, $0<R,S<1$. Use normalized angular Haar measure and set $Z=\int f\overline g$. Then the complete complex mixed mean lies in the disk
$$\left|Z-\frac{RS(2-R^2-S^2)}{1-R^2S^2}\right|
\le\frac{(1-R^2)(1-S^2)}{1-R^2S^2}.\tag{1}$$
In particular
$$RS-\frac{(1-R^2)(1-S^2)}{1+RS}\le\Re Z
\le RS+\frac{(1-R^2)(1-S^2)}{1-RS}
=1-\frac{(R-S)^2}{1-RS}.\tag{2}$$
Both real bounds, and the full disk boundary, are sharp over general pairs of inner functions. This is a mixed bounded phase inequality at two distinct radii; it is not the previous single-radius convex order of the positive Poisson field.

## 1. Conditional projection onto a common inner coordinate

Write $\phi_R(z)=(R+z)/(1+Rz)$ and define $u=\phi_R^{-1}(f)=(f-R)/(1-Rf)$, an inner function with u(0)=0. Its boundary pushes normalized Haar to Haar exactly: all nonzero integer moments vanish since positive moments average to u(0)^k and negative ones conjugate. Let $h(u)=E[g\mid u]$ on the angular probability space. The measurable conditional factor h on the circle has norm at most one, and has no negative Fourier coefficients: for k≥1,
$$\widehat h(-k)=E[g\,u^k]=g(0)u(0)^k=0.$$
Its constant coefficient is S. Therefore its Poisson extension is analytic Schur with h(0)=S (boundary value h). This is an ordinary conditional expectation on the existing uniform origin, not an extra averaging. It also satisfies the exact projection identity
$$\|g-h(u)\|_2^2=1-\|h\|_2^2.$$

Now
$$Z=E[\phi_R(u)\overline{h(u)}]=\langle \phi_R,h\rangle
=\frac S R-\frac{1-R^2}{R}\overline{h(-R)},$$
using $\phi_R(z)=R+(1-R^2)\sum_{j\ge1}(-R)^{j-1}z^j$ and Hardy inner product linear in first factor. Schwarz–Pick for h at 0 and −R says h(−R) lies in the Euclidean disk of center $S(1-R^2)/(1-R^2S^2)$ and radius $R(1-S^2)/(1-R^2S^2)$. The exact affine reflection above gives (1) and (2). Every boundary point is attained with $h(z)=\phi_S(e^{i\omega}z)$ and $g=h(u)$ for any inner u zero at origin. In particular the upper real extremizer is $h=\phi_S$, lower $h(z)=\phi_S(-z)$.

## 2. Equality and quantitative near-upper rigidity of the common inner factor

For upper equality the Schwarz–Pick extremizer is exactly $h(z)=\phi_S(z)$ by its equality case at the interior point −R (or apply Schwarz lemma to $\phi_S^{-1}h$). As h is inner, conditional variance vanishes, so $g=\phi_S(u)$ almost everywhere; conversely this gives equality. Thus the normalized inner factors of f,g are exactly equal. Lower equality similarly forces the normalized factors to be negatives of each other.

Let $\Delta=1-(R-S)^2/(1-RS)-\Re Z\ge0$. At fixed R,S there is a quantitative stability constant
$$\|\phi_R^{-1}(f)-\phi_S^{-1}(g)\|_2^2\le C_{R,S}\Delta.\tag{3}$$
To prove it set $k(z)=\phi_S^{-1}(h(z))/z$, a Schur function by Schwarz lemma (removable at zero). Then $h(-R)=\phi_S(-Rk(-R))$. For $v=k(-R)$ and c=RS, the exact difference from the leftmost disk value is
$$\phi_S(-Rv)-\phi_S(-R)=\frac{(1-S^2)R(1-v)}{(1-cv)(1-c)}.$$
With v=x+iy,
$$\Re\frac{1-v}{1-cv}
=\frac{(1-x)(1-cx)+c y^2}{|1-cv|^2}\ge\frac{1-c}{(1+c)^2}(1-x).$$
The mixed mean formula therefore bounds $1-\Re k(-R)$ by $C\Delta$. Harnack for the nonnegative harmonic $1-\Re k$ on the disk bounds $1-\Re k(0)$ by $(1+R)/(1-R)$ times this (if identically zero the conclusion is immediate). Then
$$\|k-1\|_2^2\le2(1-\Re k(0))\le C\Delta.$$
The disk automorphism $\phi_S$ is Lipschitz on the closed disk for fixed S, so $\|h-\phi_S\|_2^2\le C\Delta$. More specifically,
$$1-|h|^2=\frac{(1-S^2)(1-|k|^2)}{|1+Szk|^2}\quad(|z|=1),$$
implies $1-\|h\|_2^2\le C(1-\|k\|_2^2)\le2C(1-\Re k(0))\le C\Delta$. The exact conditional variance identity and the measure-preserving u therefore give $\|g-\phi_S(u)\|_2^2\le C\Delta$. Apply the Lipschitz inverse disk automorphism to obtain (3). No spectral spacing or pair-count moment premise is involved.

## 3. Exact application to the original determinant phases

For any finite unitary U, set $r=e^{-\alpha/N}$, $s=e^{-\beta/N}$, $R=e^{-\alpha}$, $S=e^{-\beta}$. In the notation of 90029232,
$$B_r(z)=\det(rI-zU)/\det(I-rzU),\quad B_s(z)=\det(sI-zU)/\det(I-szU).$$
These are inner with constants R,S; their common unit winding factor $(-1)^N z^N\det U$ cancels in $B_r\overline{B_s}=H_\alpha\overline H_\beta$. Thus (1) and (2) are exact universal bounds on the **bounded original mixed phase** in the question, with (3) stable for the normalized inner factors. The exact soft and hard phase transfer a632c443/9328c78d/cb2b6799 carries them to the corresponding shifted-free induced bounded phases up to o(1) on the actual native aperture; it does not turn them into a CUE evaluation.

For distinct α,β, the upper equality for these same angular zero lists holds **if and only if the N eigenvalues form the regular N-clock (up to rotation)**. Indeed let $p_m=\operatorname{Tr}U^m$ and let $m_0\le N$ be the first positive m with $p_m\ne0$, which exists by Newton identities and nonzero determinant. On a disk about zero the exact determinant logarithm gives
$$\log(B_r(z)/R)=-\sum_{m\ge1}(r^{-m}-r^m)p_m z^m/m.$$
The first nonzero coefficient of its normalized inner factor $u_r=\phi_R^{-1}(B_r)$ is therefore
$$[z^{m_0}]u_r=-\frac{p_{m_0}}{m_0}\frac{\sinh(\alpha m_0/N)}{\sinh\alpha}.$$
If $u_r=u_s$ by equality, these coefficients agree. For $0<x<1$ the scalar $\sinh(\alpha x)/\sinh\alpha$ is strictly decreasing in α>0, since $y\coth y$ is strictly increasing on y>0. Thus $m_0=N$ is forced. Newton's identities then make all intermediate elementary coefficients zero, so the roots are a regular N-gon. Conversely the regular N-clock gives a common normalized inner $u_r(z)=-\chi z^N$ for all r. The lower real extremum of the general disk is **never attained** by these same angular zero lists: it would require $u_s=-u_r$, impossible by the first nonzero coefficient formula since both scalar sinh factors are positive.

For comparison, the exact finite CUE benchmark (90029232) is
$$C_N^{\rm CUE}(r,s)=(rs)^N+
\frac{(1-r^2)(1-s^2)}{(1-rs)^2}[1-(rs)^N].$$
Its microscopic limit is strictly below the upper clock bound in (2) whenever α≠β. Indeed its real deficit from 1 is $(1-RS)(\alpha-\beta)^2/(\alpha+\beta)^2$, while the clock deficit is $(R-S)^2/(1-RS)$; the strict inequality follows from
$$\frac{|R-S|}{1-RS}=\frac{\sinh(|\alpha-\beta|/2)}{\sinh((\alpha+\beta)/2)}
<\frac{|\alpha-\beta|}{\alpha+\beta}.$$
Thus even a sharp universal mixed-phase bound is not the CUE evaluation. Quantitative near-upper saturation gives the precise bounded-data condition (3), stronger than a single mean inequality; by itself it is not a proof of native non-saturation by a fixed amount, nor a claim of Sine₂. The native arithmetic nonattainment/qualitative rigidity excludes exact finite clock under the previously audited hypotheses, but exact nonattainment cannot be converted into a limiting gap without further native information.
