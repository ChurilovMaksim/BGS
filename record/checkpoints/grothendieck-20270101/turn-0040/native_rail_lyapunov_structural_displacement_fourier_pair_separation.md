# Rail Lyapunov asymmetry removes the last antipodal ambiguity in structural displacement Fourier pairing

**Native scope.** Literal fixed analytic kicked cat and its structural conjugacy $h={\rm id}+u$. Take the real scalar expanding coordinate displacement $u_e=\ell_e u$, where e is the stable eigenvector of the fixed linear clock and $\ell_e$ its symplectic covector. There is a finite set of actual nonzero Fourier coefficients of $u_e$ whose characters distinguish **every** two-point multiset on the physical torus from any different two-point multiset. The main new ingredient is an exact rail-period Lyapunov asymmetry argument: it supplies an actual nonzero Fourier mode with p-coordinate congruent to 2 mod 4, even though no such mode occurs in the leading linear response. This avoids computing a delicate second derivative in the coupling of the only Hölder structural conjugacy. The same implication may be stated for the other scalar eigen-coordinate by exchanging stable and unstable projection arguments, but this note proves the indicated one. We do not extract these scalar modes as actual additive quantum operators, prove a broad collective gap, or evaluate marginal $F_2$.

## 1. Physical convention and nonzero leading orbit support

Use physical $z=(q,p)$, $L=(3,-4;-2,3)$, $\lambda=3+2\sqrt2$, $H=\log\lambda$. Work in the bare-conjugated convention $F=L\Phi_\tau$ (the other standard convention $\Phi_\tau L$ is conjugate by L; structural displacements and finite Fourier labels then transform by the same fixed invertible linear map). $\Phi_\tau$ is the actual Hamiltonian time-$\tau$ flow; the Hamiltonian is

$$g(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100+r(q+1/2)\cos(2\pi p-\alpha)/100-1/10,$$
$$r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)),\qquad e^{i\alpha}=(-3+4i)/5,$$

at fixed $\tau=10^{-80}$. The Hamiltonian vector field normalization is $X_g=\pm J\nabla g/(2\pi)$; the orientation sign will not affect the conclusions. Let e be the stable unit eigenvector with components $e_q=\sqrt{2/3}$, $e_p=1/\sqrt3$, and $\ell_e z=\det(e,z)$ or its negative. Thus $\ell_e L=\lambda\ell_e$. The exact conjugacy $hF=Lh$ is the maintained degree-one homeomorphism with small lift displacement u, and its lift equation gives, with $F(z)=Lz+\psi(z)$,

$$u_e(z)=\sum_{j\ge0}\lambda^{-j-1}\ell_e\psi(F^j z).\tag{1}$$

This converges uniformly by boundedness of the periodic lift displacement and forcing. Let $\psi_1=L X_g$. A controlled first-order comparison, only in sup norm, is enough for the finite frequencies below. In the adapted norm, the lift difference $F^j z-L^j z$ satisfies $d_{j+1}\le\lambda d_j+C\tau$, so $d_j\le C\tau\lambda^j$. The true finite Fourier Hamiltonian gives sup derivative bounds for $X_g$ up to any fixed small order; for orders 0,1,2 we may take $10^6$ (larger fixed constants from changing to the adapted norm are harmless). The time Taylor bound $\|\psi-\tau\psi_1\|_\infty\le C\tau^2$ follows by integrating the vector field; also $\psi_1$ is Lipschitz. Thus on each j term in (1), replacing $\psi(F^j z)$ by $\tau\psi_1(L^j z)$ costs $C\tau^2(1+\lambda^j)$ before weighting. Take $J_0=\lfloor\tfrac12\log_\lambda(1/\tau)\rfloor$; both remaining tails are $O(\tau\lambda^{-J_0})$. Consequently

$$u_e(z)=\tau u_{e,1}(z)+O(\tau^{3/2}),\qquad u_{e,1}(z)=\sum_{j\ge0}\lambda^{-j-1}\ell_e\psi_1(L^j z).\tag{2}$$

For literal constants the remainder bound in (2) may conservatively be taken $10^{20}\tau^{3/2}$: the finite vector field bounds, adapted norm comparison and geometric sums cost far less, and $\tau^2(1+J_0)$ is smaller than $\tau^{3/2}$ here. This estimate does not assert a second coupling derivative of h.

Write Fourier labels $k=(k_q,k_p)$ with characters $e^{2\pi i k\cdot z}$ and $T=L^{\mathsf T}=(3,-2;-4,3)$. For every nonzero integer $k$ with $\widehat g(k)\ne0$ the coefficient of $\ell_e\psi_1$ at k is a nonzero fixed constant times $(e\cdot k)\widehat g(k)$ (because $\ell_e L=\lambda\ell_e$, $\ell_e J$ is the corresponding ordinary dot covector, and $e$ has irrational slope). Exact expansion of the symbol gives nonzero coefficients at

$$I_0=\{(1,0),(2,0),(0,1),(6,1),(7,1),(8,1)\}.$$

Indeed the q-only coefficients at 1 and 2 have respectively real part $1/20$ and nonzero imaginary part from $r\sin(2\pi q)/100$ (magnitude $1/400$ at 2). The p=1 coefficients at a=0,6,7,8 are $(-1)^a\widehat r(a)e^{-i\alpha}/200$, with $\widehat r(0)=1$, $\widehat r(6)=\widehat r(8)=-1/4$, $\widehat r(7)=-1/2$. The full support of g has $|k_q|\le9,|k_p|\le1$.

For k in $I_0$, its full T-orbit meets this support only at k. For the q-axis labels the nonzero other iterates have $|k_p|\ge4$ (the iterates preserve congruence p divisible by 4 and hyperbolically move away). For $(0,1)$ the first forward/backward p coordinate is 3 and subsequent magnitudes grow in the same sign cones. For $(a,1)$ with a=6,7,8 the first forward p is $-4a+3\le-21$ and q positive; inverse p is $4a+3\ge27$ and q positive, entering respectively the opposite- and same-sign growth cones, with all further magnitudes increasing. Thus no leading orbit cancellation occurs in (2): each k in $I_0$ receives the j=0 coefficient only, and the label $T(1,0)=(3,-4)$ receives exactly the j=1 coefficient from $(1,0)$. These seven leading magnitudes are bounded below by $10^{-5}$ before multiplication by $\tau$ (direct from the displayed coefficients, e components and fixed $\lambda$). Since $10^{20}\sqrt\tau=10^{-20}$, (2) gives actual nonzero coefficients on

$$I_1=I_0\cup\{(3,-4)\}.\tag{3}$$

This is not a statement that all leading harmonics remain a fixed fraction under arbitrary growing frequency or time; only these finitely many exact orbital supports are used.

## 2. A nonzero p≡2 (mod 4) displacement coefficient from the literal rail

The first response cannot by itself separate one particular antipodal ambiguity: all its p-support indices are odd or divisible by 4, since T preserves odd parity and sends p divisible by 4 into the same congruence. We now show that the full actual scalar $u_e$ has a nonzero coefficient at some fixed integer label $(a,m)$, $m\equiv2\pmod4$, without computing any second-order structural Taylor expansion.

At every point of the physical rail q=0 one has $r(q)=r(q+1/2)=0$ and both first q derivatives zero, so $\nabla g(0,p)=0$ exactly. The kick fixes this entire rail pointwise. The true periodic points

$$z_0=(0,0),\quad z_2=(0,1/2),\quad z_1=(0,1/4),\quad z_3=(0,3/4)$$

are therefore the same bare points: $z_0,z_2$ fixed and $z_1,z_3$ a two-cycle (the q-coordinate after L is an integer; p is multiplied by 3). The small conjugacy h fixes these actual periodic points: it maps each to an L-periodic point of the corresponding period, the finitely many L-period-1 or -2 points have definite positive separation, and the lift displacement bound $O(\tau)$ chooses the point itself. Thus $u(z_i)=0$ with the maintained lift.

The full Hessian of g on q=0 is exactly

$$\operatorname{Hess}g(0,p)=\begin{pmatrix}-.8(14\pi)^2+[2(2\pi)^2/100]\cos(2\pi p-\alpha)&0\\0&0\end{pmatrix}.\tag{4}$$

For verification, $r''(0)=2(14\pi)^2$, while $r''(1/2)=2(2\pi)^2$ from $r(q+1/2)=(1+\cos14\pi q)(1-\cos2\pi q)$; the sine term contributes zero to the second derivative there. The mixed/p derivatives vanish since the shifted r and its first derivative vanish. The orbit at each rail point is stationary under the kick, and the Hamiltonian linearization is a lower triangular nilpotent rank-one matrix; hence **exactly**

$$D\Phi_\tau(0,p)=I+\tau c(p)E_{21},\quad c(p)=c_0+c_1\cos(2\pi p-\alpha),\quad c_1\ne0,$$

where c(p) is the q-Hessian in (4) multiplied by the fixed signed factor $1/(2\pi)$. Write $A(p)=DF(0,p)=L(I+\tau c(p)E_{21})$. Its trace is $6-4\tau c(p)$ and determinant one. At fixed p=0,1/2 the two traces straddle $a=6-4\tau c_0$ with offsets of opposite sign and magnitude $d_f=4\tau |c_1|\cdot3/5>0$. At p=1/4,3/4 the two step matrices are $A_0\pm d_s \tau B$, $A_0=L(I+\tau c_0E_{21})$, $B=LE_{21}$, $d_s=(4/5)c_1$. Since $\operatorname{Tr}B^2=16$, cyclic trace cancels the crossed linear terms and gives the exact two-cycle return trace

$$\operatorname{Tr}(A(3/4)A(1/4))=a^2-2-16\tau^2d_s^2.$$

This lies strictly between $(a-d_f)^2-2$ and $(a+d_f)^2-2$ for the literal $\tau$ (indeed a>5 and the negative correction is quadratic, whereas $2a d_f$ is of first order with known nonzero coefficient). All three positive traces are beyond the hyperbolic threshold. Since $\log \Lambda>0$ for a positive expanding multiplier increases strictly with trace, the **per-step positive Lyapunov exponents** $\chi_p$ at the two fixed points are unequal and the common per-step exponent at the two-cycle lies strictly between them. Area preservation gives the reciprocal stable multipliers. Thus among the four rail points the exponent slope

$$\alpha_p=H/\chi_p$$

has a unique smallest value, at one of the fixed points. This conclusion is independent of the Hamiltonian orientation sign; only the identity of that fixed point changes.

We next give a direct conjugacy scaling argument, not an assumption of differentiability of h. Near a rail periodic point $(0,p)$, horizontally varying $(q,p)$ for sufficiently small q is transverse to both true local eigendirections, whose cones are close to the corresponding cat cones. Project $(q,p)$ along its local true stable plaque onto the local true unstable plaque of the rail point. The unstable leaf parameter t of the intersection satisfies $c|q|\le |t|\le C|q|$: in a local lift the stable and unstable plaques are graphs with tangent slopes in two uniformly disjoint small cones about the respective positive/negative cat slopes. Solving their two graph intersection equations gives these two-sided inequalities by elementary cone comparison (in particular the horizontal direction lies strictly between and bounded away from the two slope cones). This uses only local product geometry and continuous tangent fields, not smooth transverse foliation dependence.

Let the rail period be d=1 or 2. Iterating $F^d$ on its analytic unstable leaf expands t with derivative at the periodic point $e^{d\chi_p}$. Iterating until the first exit to a fixed small unstable annulus shows $|t|\asymp e^{-jd\chi_p}$, with constants independent of t: the product of local relative derivative distortions is bounded because each goes to zero geometrically toward the periodic point (equivalently use the uniform local analytic unstable linearization). On that fixed annulus the continuous injective conjugacy h, restricted to the true unstable plaque, maps into the linear unstable plaque with magnitude uniformly bounded above and separated from zero. The exact conjugacy relation scales its unstable displacement backward by $e^{-jdH}$, so for the initial t this magnitude is $\asymp |t|^{\alpha_p}$. Along the true stable plaque used for projection, $\ell_e h$ is constant, since h maps it to a linear stable plaque. Therefore in local continuous real lifts,

$$c_p |q|^{\alpha_p}\le |\ell_e(h(q,p)-h(0,p))|\le C_p |q|^{\alpha_p}\qquad(0<|q|\ll1).\tag{5}$$

The same conclusion includes the unstable scalar covector defined above, which detects that linear unstable displacement. No sign assumption or exact log-periodic coefficient is required.

Consider the periodic continuous scalar

$$D(q,p)=u_e(q,p)+u_e(q,p+1/2)-u_e(q,p+1/4)-u_e(q,p+3/4).$$

At $(0,0)$ it is zero, because h fixes the four rail points. For $p=0,q\to0$, its four terms minus their rail values equal the four quantities in (5) with signs, since the four affine horizontal displacement terms cancel. The unique smallest exponent yields one term with absolute lower bound $c|q|^{\alpha_*}$ and all three others $o(|q|^{\alpha_*})$. Thus $D(q,0)\ne0$ for all sufficiently small nonzero q. The Fourier multiplier of D in p is $1+(-1)^m-i^m-(-i)^m$, exactly zero for odd m or m divisible by 4 and exactly four for m≡2 (mod 4). Since D is nonzero, Fourier uniqueness on the torus proves

$$\boxed{\text{some fixed label }k_*=(a_*,m_*),\quad m_*\equiv 2\pmod4,\quad \widehat u_e(k_*)\ne0.}\tag{6}$$

This proof is at the literal coupling, without a second structural Taylor response, and no explicit modest size for $k_*$ is claimed. The exponent difference can be very small at the prescribed coupling, so the scale in (5) needed for dominance can be extremely small, but is fixed independently of N.

## 3. Complete finite two-pair separation

Let $I=I_1\cup\{k_*\}$, all Fourier coefficients of $u_e$ nonzero as above. Suppose two two-point multisets $\{(q_1,p_1),(q_2,p_2)\}$ and $\{(q'_1,p'_1),(q'_2,p'_2)\}$ have equal sums of each character indexed by I. Write $z_i=e(q_i)$, $w_i=e(p_i)$, primes accordingly, $e(t)=e^{2\pi it}$.

The two q-axis modes $(1,0),(2,0)$ give equality of $z_1+z_2$ and $z_1^2+z_2^2$. Newton's degree-two identity gives the same product and hence the same unordered q multiset, including multiplicity. Relabel so $z'_i=z_i$.

If $z_1\ne z_2$, put $A=w_1-w_1'$, $B=w_2-w_2'$. At $(a,1)$, $a=0,6,7,8$, the equations are $z_1^a A+z_2^a B=0$. The first gives B=-A; if A were nonzero the next two would force $(z_1/z_2)^6=(z_1/z_2)^7=1$, hence $z_1=z_2$, contradiction. Thus both p coordinates match individually.

If $z_1=z_2=z$, the (0,1) mode gives equal sum $w_1+w_2=w'_1+w'_2$. A nonzero sum of two unit circle points determines that unordered pair: each point lies in the intersection of the unit circle with the line whose inner product with the sum is half the squared modulus of the sum; the intersection has at most two points, determined with multiplicity. If the sum is zero then both pairs antipodal, $w_2=-w_1$, $w'_2=-w'_1$. The mode $(3,-4)$ gives $2z^3w_1^{-4}=2z^3(w'_1)^{-4}$, so $w'_1/w_1$ is a fourth root of unity. Ratios ±1 already give the same unordered pair. Ratios ±i would negate the character sum at $k_*=(a_*,m_*)$ because $m_*\equiv2\pmod4$ is even but not divisible by four; this sum is nonzero, impossible. Thus the antipodal case is also separated.

We have shown exactly that the common zero set of the finite analytic vector

$$\left(\sum_{j=1}^2 e(k\cdot z_j)-\sum_{j=1}^2 e(k\cdot z'_j)\right)_{k\in I}$$

on the compact four-point torus is the union of the two pairing diagrams, with coincidences allowed. The same compact real subanalytic Łojasiewicz inequality already used in the native analysis (Bierstone–Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHÉS 67 (1988), Thm 6.4, https://www.numdam.org/item/10.1007/BF02699126.pdf) applied to its squared norm and distance to this finite union of diagonal varieties gives a fixed positive power lower bound in distance to the true paired set. Multiplying by the fixed positive minimum of $|\widehat u_e(k)|^2$ on I and using scalar Fourier Parseval yields the actual translation-variance criterion

$$\int_{\mathbb T^2}\left|\sum_{j=1}^2 u_e(y+z_j)-\sum_{j=1}^2 u_e(y+z'_j)\right|^2dy\ge c\operatorname{dist}((z_1,z_2,z'_1,z'_2),\mathcal P)^C,\tag{7}$$

for some fixed $c,C>0$, where $\mathcal P$ is the paired union. This is a genuine physical displacement marker, uniform over every four-point configuration, and the small-coupling constants are fixed before $N\to\infty$. The mean over y of the phase difference is zero. In particular a bounded small t characteristic average loses a positive amount controlled by (7) when all pairings are excluded, using $1-\cos(t s)\ge c t^2 s^2$ on the uniform compact range of the periodic bounded displacement.

**Boundary.** Equation (7) separates physical point multisets for translates of the actual scalar displacement, not just for a freely chosen nonlinear test. To use it for the actual marginal collective quantum channel one must show that its genuine near-saturation forces these translated scalar echoes (including the proper integer deck and relative chart gauges) on its surviving quantum vectors. Classical pairing alone does not give the needed sublinear quantum rank, nor the complete same-sign broad total monitor gap. No estimate $F_2=o(N)$ or full Half/$J_2$ follows without that additional transfer and the paired quantum stripping.
