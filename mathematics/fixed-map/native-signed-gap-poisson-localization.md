# Actual all-half-pin coarse gap cap and localized signed determinant-phase primitive

**Registry:** BGS-TRACE-1785. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Alternative unconditional coarse native estimate and new trace-sensitive reduction, not a proof of BGS or scalar parity cancellation.** At the literal $N=41^n\to\infty$, fixed physical $\tau=10^{-80}$, use each actual half-character pin $U_y=B(y)$, $y\in H=(\tfrac12\mathbb Z/\mathbb Z)^2$, fixed by the native base cat. Unlike the published zero-pin Leclerc pressure prefix (TRACE651), the short-clock estimate below needs just the genuine Weyl calculus and structural conjugacy and holds simultaneously for the four translated physical scores. It gives a coarse, **not microscopic tight**, gap-count cap. We then derive a new exact boundary/radial signed phase identity and smaller unconditional *signed* localization tails, complementing the trace-only weighted scalar parity reduction. The local relative scalar estimate still needs a new argument. No conditional deck average is substituted for a literal pin.

## 1. Uniform actual half-pin short trace power saving by a positive Weyl Fejér test

We use the ordinary Weyl operators $W_l$, $l\in\mathbb Z^2$, orthonormal in normalized one-copy HS, and the true physical $U_y=e^{iN\tau A_y}M_N$. These are the score translates of the genuine fixed-map generator; use the conventions of TRACE522 and TRACE1740, including ordinary Weyl alias signs. The one-copy adjoint acts by unitary conjugation. Classical Hamiltonian symbols satisfy $a_y=a_0\circ t_y$, where $t_y$ is translation by $y$. Since the linear cat is the identity modulo 2, its torus map commutes with $t_y$. Hence the genuine corresponding smooth classical maps satisfy $F_y=t_{-y}F_0t_y$ (or all inverse time directions, equivalently). The fixed structural conjugacy of $F_0$ to its linear cat and its inverse are Hölder: $F_0=\mathscr H S_0\mathscr H^{-1}$ and $\mathscr H,\mathscr H^{-1}$ have fixed positive Hölder exponents $b_1,b_2$. This is the native conjugacy already used, for example, in TRACE651 §§2–3 and its `exact_homoclinic_potential.md` / `physical_homoclinic_weights.md` sources. Only existence and Hölder moduli used here, not any Leclerc theorem, pressure asymptotic or arithmetic phase cancellation. $S_0$ is either direction of the same cat, eigenvalues $\lambda,\lambda^{-1}$ with $\lambda=3+2\sqrt2$.

For an integer $J\ge1$ put
\[
   p_l=J^{-2}\prod_{j=1}^2(1-|l_j|/J)_+,\qquad
   \mathcal P_J=\sum_{l\in\mathbb Z^2}p_l\operatorname{Ad}W_l .
\]
The sum of $p_l$ is one. On the ordinary Weyl basis the multiplier of $\mathcal P_J$ is the product of height-one Fejér kernels of the two symplectic residue coordinates. Each is real nonnegative, and the scalar multiplier is one. More explicitly write $\mathcal F_J(t)=J^{-2}|\sum_{j=0}^{J-1}e(jt)|^2$; the exact Weyl conjugate character identity gives multipliers $\mathcal F_J(v_2/N)\mathcal F_J(v_1/N)$. In particular $\mathcal P_J$ is positive selfadjoint and dominates the scalar orthogonal projection. For $D=U_y^m$ this proves the exact inequality
\[
  |\operatorname{tr}_N U_y^m|^2\le
  \langle D,\mathcal P_J D\rangle_{HS,N}
     =\sum_l p_l\operatorname{tr}_N(U_y^{-m}W_l U_y^m W_l^*) .       \tag{6}
\]
The right side is real nonnegative; not an assumption of dynamical mixing or a positive Fourier coefficient bound for the full pin. Common metaplectic scalar and all Weyl alias phases cancel in these conjugations.

Here are the requisite explicit short-time semi-classical bounds. For some sufficiently high fixed integer $k$ and fixed constant $C_k$, the ordinary Weyl product and sine commutator give (on smooth symbols)
\[
 \|U_y^{-m}\operatorname{Op}_N(a)U_y^m-\operatorname{Op}_N(a\circ F_y^m)\|_{op}
 \le C_k N^{-2}e^{C_k m}\|a\|_{C^k}.                              \tag{7}
\]
For completeness the one-kick differential error is the exact sine-commutator third Fourier moment remainder, $O(N^{-2})$ after multiplication by $N$ in the fixed physical generator, since $|\sin u-u|\le C|u|^3$ for all real $u$. The generator has fixed finite Fourier support; translations multiply coefficients by unit phases and do not change weighted Fourier norms. Duhamel over the fixed kick time, using unitary conjugation and fixed flow derivative bounds, gives the one-kick $N^{-2}$ estimate with high fixed $C^k$ norm. Bare metaplectic Weyl covariance is exact. Iterating and bounding the $k$ derivatives of composed smooth symbols by fixed exponential in $m$ gives (7), increasing the constant to absorb the step count. This is precisely the logarithmic-time ordinary Fourier Egorov mechanism of TRACE1044/1296 (the latter's fixed-observable spectral diagonal estimate), now with the $C^k$ norm displayed and constants uniform among the finite translated scores. No approximation in dimension of a noncommuting long Heisenberg word. To trace against $W_l^*$, $\operatorname{tr}_N(\operatorname{Op}_N(b) W_l^*)$ equals the ordinary Fourier coefficient $\widehat b(l)$ plus alias terms with labels $l+Nv$, $v\ne0$, times unit scalars. For $|l|_\infty<N/4$, their magnitude is bounded by $C_k N^{-1}\|b\|_{C^k}$ using a weighted absolutely summable Fourier moment (take $k$ larger if needed). Thus with $a=e(l\cdot x)$, $J=\lfloor N^\epsilon\rfloor$, $m\le c\log N$,
\[
  \operatorname{tr}_N(U_y^{-m}W_l U_y^m W_l^*)
   =\int_{\mathbb T^2} e(l\cdot(F_y^m(x)-x))\,dx+O(N^{-b}),
        \qquad |l|_\infty<J ,                                      \tag{8}
\]
where fixed $\epsilon,c>0$ are chosen small enough that $N^{-1}e^{C_km}J^k$ is an inverse power. The opposite sign convention for all $l$ changes nothing in the Fejér product.

The classical near-fixed set $E_{m,\delta,y}=\{x:d_\infty(F_y^m(x),x)\le\delta\}$ has area at most
\[
 |E_{m,\delta,y}|\le C\lambda^m\delta^{2b_1b_2}.                    \tag{9}
\]
Indeed after undoing the translation and applying $\mathscr H^{-1}$ the point $z$ satisfies $d_\infty(S_0^m z,z)\le C\delta^{b_2}$. Choose an integer carry in the lift. The inverse real matrix $(S_0^m-I)^{-1}$ has uniform norm for every $m\ge1$ (both hyperbolic eigenvalues separated from one), so $z$ lies within $C\delta^{b_2}$ of one exact torus fixed point. There are $|\det(S_0^m-I)|\le C\lambda^m$ such points. The Hölder forward map sends each ball into a ball of radius $C\delta^{b_1b_2}$, so area subadditivity proves (9). This argument does not assert that the conjugacy preserves area or is Lipschitz.

Averaging (8) in (6) integrates $\mathcal F_J(F_y^m(x)_1-x_1)\mathcal F_J(F_y^m(x)_2-x_2)$. Outside $E_{m,\delta,y}$ one factor is $\le C/(J^2\delta^2)$; on it both factors are $\le1$. With $\delta=N^{-\epsilon/2}$ and $c>0$ further decreased so $c\log\lambda<\epsilon b_1b_2/2$, (6)–(9) yield
\[
 \boxed{\quad |\operatorname{tr}_N U_y^m|\le C N^{-b_*},
   \qquad 1\le m\le c\log N,\quad y\in H,\quad b_*>0.\quad}       \tag{10}
\]
This is a non-effective shorter logarithmic prefix, not improvement of zero-pin TRACE651's longer pressure clock. **Nonduplication caveat:** the existing deposited TRACE918 `physical_native_complex_frame.md` quantitative complex frame already supplies short real trace prefixes simultaneously for the four translated actual pins (via W6 nuclear bound), and therefore already implies the coarse density consequence below. The present direct positive Weyl-Fejér/Hölder proof is an elementary alternative not using that W6 input; no new previously unavailable all-half-pin prefix or independent priority claim is asserted.

For $q=\lfloor c\log N\rfloor$ convolve the normalized eigenangle law of each *actual* $U_y$ with height-one Fejér $\mathcal F_q$. Its constant coefficient is $1/q$, nonconstant coefficients sum of absolute values $\le1$, so by (10) the convolution is $\le 1/q+O(N^{-b_*})\le C/q$ uniformly over all origins. On arcs of angular turns radius $1/(2q)$, $\mathcal F_q\ge c_0>0$ by the elementary sine bound. Cover an unfolded interval of length $L$ (circle circumference $N$) by $O(1+qL/N)$ such arcs; the exact resulting coarse count is
\[
  \boxed{ n_{U_y}(I)\le C(|I|+B_N),\quad B_N=N/\log N,
          \quad \text{every arc }I,\ y\in H . }                    \tag{11}
\]
No fixed microscopic upper count constant: $B_N$ diverges. The same bound for the normalized all-pair gap measure $N^{-1}\sum_{j,k}\delta_{x_j-x_k}$ on any arc $I$ follows by averaging $n_{U_y}(x_j+I)$ over the $N$ roots. Thus every pair of actual half-pin gap measures, including the zero pin versus $y=(1/2,0)$ used in the odd winding obstacle, has a coarse absolute arc domination despite the unknown microscopic signed cancellation. This strengthens the usable coarse estimate for the actual scalar parity channel without incorrectly extending TRACE651's longer prefix to each twist.

## 2. Exact boundary primitive and radial determinant phase (including zero and antipodal atoms)

Write $\nu_N$ for the signed difference of normalized gap measures of $U=U_0$ and $U_y$ on the centered microscopic circle of length $N$ as in `weighted-scalar-parity-relative-gap-phase.md` §1. It is an even circle measure, total mass zero, total variation $\le2N$. From (11),
\[
  |\nu_N|(I)\le C(|I|+B_N)\qquad\text{for every arc }I.           \tag{12}
\]
For arbitrary synthetic spectra the same is true with $B_N=N$, only from total variation; none of the next phase identities requires actual (12). Define $C_N(u)=\nu_N([-u,u])$ for $0\le u\le N/2$. Let the real odd, $N$-periodic BV function
\[
    P_N(x)=\tfrac12\operatorname{sgn}(x) C_N(|x|),\qquad 0<|x|<N/2,
\]
interpreted a.e., ignoring endpoint values. Its distributional derivative on the circle is exactly $dP_N=d\nu_N$. Positive and negative nonzero interior atoms split evenly; at zero the jump is $C_N(0)$. At the antipodal seam the jump is $-C_N(N/2^-)=\nu_N(\{N/2\})$, by total mass zero. Hence no simple-spectrum or coinciding atom assumption is needed. Mean of $P_N$ is zero by oddness, $\operatorname{Var}P_N=\|\nu_N\|_{TV}\le2N$, $\|P_N\|_\infty\le N$; actual (12) also gives $|P_N(x)|\le C(|x|+B_N)$.

Put $\Delta t_m=|\operatorname{Tr}U^m|^2-|\operatorname{Tr}U_y^m|^2$, $Q=\operatorname{Ad}U$, $H_y$ the true unitarily identified half-pin adjoint as in TRACE1775. Thus $\Delta t_m$ is real and $\int e^{-2\pi i mx/N}\,d\nu_N(x)=\Delta t_m/N$. Distributional Fourier integration by parts with Fourier coefficients defined using $dx/N$ gives for $m\ne0$
\[
     \widehat P_N(m)=\frac{\Delta t_m}{2\pi i m N} .
\]
For $a>0$, $r=e^{-a/N}$, use the probability Poisson kernel on the unfolded circle
\[
 K_{a,N}(x)=\frac1N\frac{1-r^2}{1-2r\cos(2\pi x/N)+r^2},\qquad
 P_{a,N}(x)=\int_{-N/2}^{N/2}K_{a,N}(x-y)P_N(y)dy .
\]
Convolution multiplies coefficients by $r^{|m|}$. In the analytic disk, the logarithm branch fixed to zero at origin gives
\[
 \Lambda_N(z)=\log\det(I-zQ)-\log\det(I-zH_y)
   =-\sum_{m\ge1}\frac{z^m}{m}\Delta t_m .
\]
Absolutely convergent Fourier series for $a>0$ therefore yield the exact identity
\[
 \boxed{\qquad -\frac1{\pi N}\Im\Lambda_N(r e^{2\pi i x/N})
              =P_{a,N}(x)=(K_{a,N}*P_N)(x).\qquad}               \tag{13}
\]
In particular the radial phase is a **positive Poisson smoothing of the signed relative cumulative count**, not the individual determinant phase, and the unsmoothed boundary limit equals the stated odd primitive a.e. The sign and factor $\pi N$ are fixed. Difference of determinant branches at zero is exact. Positivity here concerns only smoothing, not $P_N$. Poisson convolution preserves oddness, does not increase variation, and $dP_{a,N}=(K_{a,N}*\nu_N)dx$. The total variation upper remains $2N$, and (12) is inherited on every arc by the derivative since $K_{a,N}$ has probability mass one.

For $0<a\le A$ fixed compact upper bound, the elementary denominator $ (1-r)^2+4r\sin^2(\pi x/N)$ shows, at centered circular distance $d=d_N(x,0)$, uniformly for large $N$,
\[
 0\le K_{a,N}(x)\le C_A\frac{a}{a^2+d^2},\qquad
 |K_{a,N}'(x)|\le C_A\frac{a d}{(a^2+d^2)^2},\qquad
 \int d_N(t,0)K_{a,N}(t)dt\le C_A a\log(1+N/a).                \tag{14}
\]
Indeed $1-r\asymp_A a/N$, $1-r^2\le C a/N$, $|\sin(\pi x/N)|\ge2d/N$ and $|\sin(2\pi x/N)|\le 2\pi d/N$; differentiate numerator/denominator explicitly. This also proves $|P_{a,N}(x)|\le C_A(|x|+B_N)$ for the actual case (and for generic $B_N=N$) by the triangle inequality and the first moment in (14), which is at most $C_A\log(2N)\ll B_N$. No analogue of the individual positive microscopic pair bound assumed.

## 3. Uniformly localized **signed** radial phase pairing and smaller native radius

As before $w(s)=16(1-4|s-3/2|)_+^2$, $V_N=N^{-2}\sum_{m\ge1} w(m/N)|\operatorname{Tr}U^m|^2$. Define $h_{a,N}=N^{-1}\sum_m w(m/N)e^{am/N}\cos(2\pi m x/N)$. Finite Fourier sine orthogonality or (13) gives the exact identity
\[
 V_N(U)-V_N(U_y)=-\int P_{a,N}(x)h_{a,N}'(x)dx
                    =\frac1{\pi N}\int \Im\Lambda_N(r e^{2\pi i x/N})h_{a,N}'(x)dx . \tag{15}
\]
For $0\le a\le A$, both $h_{a,N},h_{a,N}'$ have uniform bound $C_A/(1+x^2)$ on centered interval. Indeed $w(s)e^{as}$ and $2\pi s w(s)e^{as}$ are continuous compactly supported, with first derivatives of bounded variation uniformly in a; twice integrate their continuous Fourier transforms by parts (distributional finite second derivative), and periodize exactly by Fourier inversion. At centered x, aliases cost $O_A(N^{-2})$, absorbed by this bound.

For $1\le R<N/2$ estimate the contribution in (15) outside $[-R,R]$ by integrating by parts on both outer intervals. Outer seam terms cancel by periodicity; internal boundary cost $C_A(R+B_N)/(1+R^2)$. The remaining integral is $\int_{|x|>R}h_{a,N}(x)dP_{a,N}(x)$ with absolute value bounded by dyadic annuli, since derivative arc masses are $\le C(L+B_N)$. Summing $C_A(2^jR+B_N)/(2^jR)^2$ gives $C_A(R^{-1}+B_N/R^2)$. Thus the genuinely signed phase integral localizes **unconditionally**:
\[
 \boxed{\quad V_N(U)-V_N(U_y)=\frac1{\pi N}\int_{-R}^{R}
          \Im\Lambda_N(r e^{2\pi i x/N})h_{a,N}'(x)dx
           +O_A(R^{-1}+B_N/R^2).\quad}                           \tag{16}
\]
Uniform in $0<a\le A$ and no requirement on local pair-count tightness. For arbitrary highly clustered spectra use $B_N=N$ from total variation (simpler integration by parts gives $O_A(N/R^2)$). For actual four half pins use $B_N=N/\log N$, so any $R_N\gg\sqrt{N/\log N}$ with $R_N<N/2$ removes the signed far tail. The same improvement over the previous real signed-gap tail follows using (12) directly on $g(x)=\Re\widehat w_+(x)$; periodization error is $O(N^{-1})$ as previously, integrate by parts with $C_N$ on the inner interval. This is not a bound for the absolute far phase integral: the decay is obtained by signed integration by parts against the smooth oscillatory test. In particular localized absolute sufficient condition now becomes
\[
 \frac1N\int_{-R_N}^{R_N}\frac{|\Im\Lambda_N(r e^{2\pi i x/N})|}{1+x^2}dx\longrightarrow0,
    \qquad R_N\gg\sqrt{N/\log N},\quad 0<a\le A ,                \tag{17}
\]
and the contribution of the full actual odd parity winding complement after the proved signed deletions is half of (15) plus their already established negligible error. No control of either individual spectrum at fixed microscopic scale has been inserted. The cited coarse bound does not itself imply (17).

## 4. Local absolute transfer from boundary *relative* count, odd-tail gain

For $2\le R\le N/4$, split the convolution in (13) at $|y|=R$. For the inner part and $|x|\le R/2$,
\[
 \int_{|x|\le R/2}\frac{K_{a,N}(x-y)}{1+x^2}dx\le\frac{C_A}{1+y^2},
     \qquad |y|\le R.                                           \tag{18}
\]
For $|y|\le1$ use mass one. Otherwise, when $|x-y|\le |y|/2$, the weight is $\le C/(1+y^2)$ and mass one suffices; on the complement use (14) and integrable weight. There is no wrap in this inner comparison ($|x-y|\le3R/2<N/2$). For the far part use **oddness** of $P_N$ and evenness of $K_{a,N}$, so the two far tails combine as
\[
  \int_R^{N/2} [K_{a,N}(x-y)-K_{a,N}(x+y)]P_N(y)dy .
\]
On the interpolation $y\pm x$ the shortest circular distance to zero is at least $y-|x|\ge y/2$, even when wrapping near the antipode. By (14) the kernel difference is at most $C_A a |x|/y^3$. For actual $|P_N(y)|\le C(y+B_N)$ the integral is bounded by $C_A |x|(R^{-1}+B_N/R^2)$; generic $B_N=N$ and sup $N$ give the same with term $R^{-1}$ omitted. Integrating weight $(1+x^2)^{-1}$, using (18), gives the localized absolute bound
\[
 \boxed{\quad \frac1N\int_{-R/2}^{R/2}\frac{|\Im\Lambda_N(r e^{2\pi i x/N})|}{1+x^2}dx
 \le C_A\int_0^R\frac{|C_N(u)|}{1+u^2}du
         +C_A\log(2R)(R^{-1}+B_N/R^2).\quad}                     \tag{19}
\]
For example with actual $B_N=N/\log N$ and $R_N\gg\sqrt N$, $R_N\le N/4$, a boundary signed local count bound on $[0,R_N]$ forces a radial local absolute bound on $[-R_N/2,R_N/2]$. At generic spectra the overlap condition is $R_N\gg\sqrt{N\log N}$. Equation (16) then makes this radial transfer sufficient for the same weighted scalar target. No positive spectral tightness or uniform bounded individual gap density. The odd-tail gain is essential; naive absolute convolution of far $B_N$ gives a larger error.

There is also a precise almost-boundary equivalence without coarse count hypotheses. For any periodic BV primitive, the standard translation estimate follows by integrating its variation measure over traversed arcs:
\[
 \int|P_N(x-t)-P_N(x)|dx\le d_N(t,0)\operatorname{Var}(P_N).
\]
Average against (14) to see
\[
 \|P_{a,N}-P_N\|_{L^1(\mathbb T_N)}\le C_A N a\log(1+N/a).       \tag{20}
\]
If $a=a_N$ satisfies $Na_N\log(1+N/a_N)\to0$ (for instance $a_N=N^{-2}$), every centered weighted local absolute norm of the radial phase divided by $\pi N$ and of the boundary primitive agree up to $o(1)$, uniformly in the chosen radius. This is exact BV control even at repeated eigenvalues and enormous microscopic clusters; there is no analytic continuation estimate from fixed radial height back to the boundary. At fixed a, (19) is one-direction transfer only.

## Boundary of the result

The new steps are a direct alternative derivation of the previously available all-half-pin coarse counts via positive finite Weyl Fejér; exact boundary primitive of the relative phase incl. seam and zero atom; unconditional signed localized radial phase pairing with improved actual submacroscopic radius and local absolute transfer across Poisson smoothing. They make explicit a scalar mechanism neither implied nor ruled out by the existing unshadowed operator lower. We have **not** proved that either relative counts in (19) or the signed integral / localized radial phase in (16)–(17) vanish. At $R$ fixed, the coarse cap diverges, and adversarial large clusters can genuinely prevent local absolute smallness. No assertion of BGS, 8/3, individual positive gap tightness, or exact equality of the two half-pin canonical values. The actual all-four-pin prefix is strictly weaker in clock size than established zero-pin TRACE651. All estimates compare the two genuine fixed physical pins, not any freely chosen quantization surrogate.
