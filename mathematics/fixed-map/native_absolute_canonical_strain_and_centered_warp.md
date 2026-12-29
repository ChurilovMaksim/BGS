# Deterministic and centered angular strain: unconditional absolute stability of the native canonical energy

**Status.** The object estimated is the original unmeasured, full canonical energy itself. Its numerical limit is not assumed or evaluated. The bounds are **additive**, even if the native energies are unbounded, and require no microscopic count uniform integrability. Positive centered angular averaging tolerates substantially more strain than an individual deterministic change. Both native scales are sharp among spectra with the same coarse arc bound. None of the comparison warps is asserted to be another exact quantization of the fixed classical map.

## Theorem

Write $w(t)=16(1-4|t-3/2|)_+^2$, $X=(\theta_1,\ldots,\theta_N)$ for the radian eigenangles of $U_N=e^{iN\tau A_N}M_N$ at the fixed literal $\tau=10^{-80}$, zero twist, $N=41^n$, and
$$
 V_N(X)=N^{-2}\sum_m w(m/N)\Big|\sum_j e^{im\theta_j}\Big|^2.
$$
Let $G(x)=x+b(x)$ be a degree-one lift of a circle warp, with $2\pi$-periodic absolutely continuous $b$, $\|b'\|_\infty\le\epsilon\le1/2$. This bounds **relative angular strain**, not the common rotation or the absolute displacement. For every odd $41$-tower dimension sufficiently large, put $L=\lfloor c\log N\rfloor$ with the constant of TRACE1380. Uniformly over these warps,
$$
 |V_N(GX)-V_N(X)|\le C_w\{ N\epsilon/L+\min(\epsilon L,L^2/N)\}.               \tag{1}
$$
For random lifts $G_\omega=x+b_\omega(x)$, suppose the same strain bound holds almost surely and $\mathbb E[b_\omega(x)-b_\omega(y)]=0$ for every $x,y$. The mean common rotation is irrelevant; neither independence between angles nor Gaussianity is assumed. Then
$$
 |\mathbb E V_N(G_\omega X)-V_N(X)|\le C_w\{N\epsilon^2/L+L^2/N\}.              \tag{2}
$$
Thus deterministic $\epsilon=o(\log N/N)$ gives pointwise absolute stability; centered $\epsilon=o(\sqrt{\log N/N})$ gives absolute **mean** stability. These are two different assertions: the centered estimate is not concentration or stability of each realization. For a fixed smooth real spectral function $f$, the first includes $e^{i a_N f(U_N)/N}U_N$ when $a_N=o(\log N)$, and (2) includes independent symmetric choice of the two opposite signs when $a_N=o(\sqrt{N\log N})$. Each control is a functional calculus of the unchanged spectrum, not a perturbation of the generator $A_N$. Uniformity also allows the fixed input spectrum to enter the choice of the warp or its law, provided the displayed strain and pairwise centering are preserved.

Both extend to any real compactly supported weight such that $t^j w(t)$ is absolutely continuous with derivative of bounded variation for $j=0,1,2$. In contrast to TRACE1419's relative-distortion estimate $O(C_N\epsilon\log(1/\epsilon))$, $C_N=N^{-1}\sum n_k^2$ for the microscopic bins can be entirely unknown. TRACE1042 proves another result for quantized smooth position/momentum symbols, assuming initial quadratic occupancy uniform integrability. The present conclusion is for angular functions of the actual operator and does not remove that hypothesis for a generic physical perturbation.

## Proof and an explicit averaged spectral filter

Set $K_N(x)=\sum_m w(m/N)e^{imx}$ and $d(x)=\min_{k\in\mathbb Z}|x-2\pi k|$. For $j=0,1,2$, the finite kernel estimate in TRACE1419 reads
$$
 |K_N^{(j)}(x)|\le C_w N^{j+1}(1+N d(x))^{-2}.                                  \tag{3}
$$
For completeness the trivial sum gives $O(N^{j+1})$. Two finite summations by parts give $O(N^{j-1}|1-e^{ix}|^{-2})$, since the sum of absolute second differences of $t^jw(t)$ on the $1/N$ grid is at most $N^{-1}$ times its derivative's total variation.

The empirical tracial spectral probability $\mu=N^{-1}\sum_i\delta_{\theta_i}$ has
$$
 \sup_y\mu\{x:d(x-y)\le1/L\}\le C/L .                                             \tag{4}
$$
Indeed TRACE1380's actual generator-basis individual spectral measures $\sigma_i$ obey $N^{-1}\sum_i\sup_{|I|\le2/L}\sigma_i(I)\le C/L$ in radians, and their average is exactly $\mu$. Thus for two independently selected **labels** (only a summation device), the probability $d(\theta_i-\theta_j)\le1/L$ is at most $C/L$, counting coincident labels too. The next estimates use no other property of the physical matrix.

For a pair of angular difference $x$ choose a shorter lifted arc, so its transformed difference is $x+h$ modulo $2\pi$ with $|h|\le\epsilon d(x)$. The distance to the lattice $2\pi\mathbb Z$ is 1-Lipschitz, giving $d(x+t h)\ge(1-\epsilon)d(x)$ for $0\le t\le1$, including a switch at the antipode. Taylor and (3), with $u=Nd(x)$, give
$$
 |K_N(x+h)-K_N(x)|\le C_w N(1+u)^{-2}\min(1,\epsilon u).
$$
In particular this is $O_w(N\epsilon)$ globally. On $d(x)>1/L$ it is also $O_w(\min(\epsilon L,L^2/N))$. Since $V_N=N^{-2}\sum_{i,j}K_N(\theta_i-\theta_j)$, average the near bound using (4) and the far bound directly. This proves (1) without an estimate of $V_N$.

For the centered case $h=b_\omega(\theta_i)-b_\omega(\theta_j)$ has mean zero. The first Taylor term cancels *before taking its absolute value*. The second derivative and endpoint bounds give
$$
 |\mathbb E K_N(x+h)-K_N(x)|\le C_w N(1+u)^{-2}\min(1,\epsilon^2u^2).
$$
This is globally $O_w(N\epsilon^2)$ and on the far region $O_w(L^2/N)$. The same positive pair count proves (2). In the absence of a rate, any nonatomic macroscopic eigenangle limit still yields the deterministic $\epsilon=O(1/N)$ and centered $\epsilon=O(N^{-1/2})$ conclusions with $o(1)$ error: replace $1/L$ by an arbitrarily small fixed arc, take $N\to\infty$, then shrink the arc. General spectra without a coarse arc input still satisfy $O_w(N\epsilon^2)$ in the centered case, without any restriction on local crowding.

For example take $b_\omega(x)=(a_N/N)(p\cos x+q\sin x)$, with $(p,q)$ drawn from a fixed centered smooth compactly supported probability density $\rho$ in the unit disk. With $e_x=(\cos x,\sin x)$ and $\widehat\rho(v)=\int e^{iv\cdot y}\rho(y)\,dy$, the resulting *exact* annealed expression is
$$
 V_N(X)=N^{-2}\sum_{m,i,j} w(m/N)e^{im(\theta_i-\theta_j)}
 \widehat\rho\big((m a_N/N)(e_{\theta_i}-e_{\theta_j})\big)+o(1),                 \tag{5}
$$
for $a_N=o(\sqrt{N\log N})$. This is a genuine angle-dependent attenuation of the original Heisenberg pair sum, not an independence assumption about the eigenphases. It suppresses mesoscopically separated pairs and leaves microscopic differences unresolved. Directly from (3),(4), if $1\le R\le N/L$, the absolute sum of **clock-summed pair kernels** on $Nd>R$, divided by $N^2$, is $O_w(N/(L R^2)+L^2/N)$. This does not take absolute values before the clock sum. The related radius $R\gg\sqrt{N/\log N}$ is already present for the signed relative half-pin radial observable in TRACE1785. No priority is claimed for this localization observation.

## Sharpness at both boundaries with the same coarse arc input

These controls concern what (4) alone allows, not a construction inside the literal physical family. Write $q=41^{\lfloor\log_{41}(\log N)\rfloor}$, for large tower levels. Then $q\asymp\log N$, $q\mid N$, $q\to\infty$, $M=N/q\to\infty$. At each grid center $2\pi j/q$, place $\lfloor M/2\rfloor$ points at that center and $M-\lfloor M/2\rfloor$ at distance $x_N>0$ to its right. In both examples $x_N=o(1/q)$. All such sequences have Haar macroscopic limit and satisfy (4) with some constant, since an arc of size $O(1/\log N)$ meets $O(1)$ double clusters. They need not have bounded canonical energies. Off different grid centers the before and after distances are $\gg1/q$, including after the maps below, so all such clock-summed kernel contributions are $O_w(q^2/N)=o(1)$ after normalization. Identical atoms give no difference. Crosses between the two piles in the same cluster carry fraction $(1+o(1))/(2q)$ of all ordered pairs; their contribution uses the **real** kernel by opposite orientations.

The exact continuous transform, with radians and positive sign, is
$$
 W(r)=\int w(t)e^{irt}\,dt=e^{3ir/2}\left(\frac{256}{r^2}-\frac{1024\sin(r/4)}{r^3}\right),
$$
with its removable value at zero. This follows by transforming the distributional second derivative $512\,1_{[5/4,7/4]}-256\delta_{3/2}$. Fourier-series periodization, absolutely convergent by this formula, gives $K_N(x)=N W(Nx)+O_w(1/N)$ for $|x|\le\pi$; in fact $K_N(x)=N\sum_{k\in\mathbb Z} W(Nx+2\pi Nk)$. This alias identity and the shape of the squared-tent kernel have prior native uses, including TRACE1785.

For the deterministic boundary let $a=q$, $G(x)=x+(a/(Nq))\sin(qx)$, $\epsilon=a/N$, and $x_N=r_0/N$. Choose a fixed $r_0>0$ with $r_0\operatorname{Re}W'(r_0)\ne0$, possible since $\operatorname{Re}W''(0)=-\int t^2w(t)dt<0$. The centers stay fixed and the near pair's unfolded difference changes by $\delta r=(a/q)\sin(qr_0/N)=(1+o(1))a r_0/N$. Taylor at $r_0$, the alias estimate and the pair fraction show
$$
 V_N(GX)-V_N(X)\longrightarrow (r_0/2)\operatorname{Re}W'(r_0)\ne0.                 \tag{6}
$$
The positivity of $\operatorname{Re}W$ is neither needed nor presumed. This is a microscopic common drift with growing spatial derivative, not a scalar shift.

For the centered boundary let $a=\sqrt{Nq}$, choose symmetric lifts $G_\pm(x)=x\pm(a/(Nq))\sin(qx)$ and take $r_N$ a nearest multiple of $4\pi/3$ to $N/a$, $x_N=r_N/N$. Then $r_N\sim N/a\to\infty$, $q x_N\to0$, $a x_N\to1$. Hence the transformed near-pair arguments are $r_N\pm\delta r$ with $\delta r=(a/q)\sin(qx_N)\to1$. Since $e^{3ir_N/2}=1$ and $N/r_N^2\sim q$,
$$
 \frac{\tfrac12\operatorname{Re}[K_N(x_N+\delta r/N)+K_N(x_N-\delta r/N)]-
       \operatorname{Re}K_N(x_N)}{q}\longrightarrow 256(\cos(3/2)-1).
$$
After the exact intra-cluster fraction this gives the nonzero limit $128(\cos(3/2)-1)$ in (2)'s left-hand **signed** difference, at $\epsilon=\sqrt{q/N}$. Choosing the carrier phase before averaging prevents an incorrect cancellation from an arbitrary lattice rounding. The same clusters show the order $\sqrt{N/\log N}$ cannot be decreased to little-oh for absolute clock-summed pair truncation based only on (4): before either warp their near-pair radius is $r_N\asymp\sqrt{N/\log N}$ and their absolute normalized contribution tends to $128$.

Neither sharpness family is the original quantized matrix. In particular (1), (2), and (5) do not evaluate the retained physical microscopic correlations, do not establish weak Sine-two and do not infer that the deterministic signed canonical remainder tends to $-4/3$.
