# One positive physical commutator-resolvent family suffices for the complete microscopic native form factor, without an extra uniform-integrability premise

**Object.** The literal $N=41^n$ tower, zero-boundary fixed $U_N=e^{iN10^{-80}A_N}M_N$, original modular midpoint. The true two-copy contact exterior $C=Q(U_N\otimes\bar U_N)Q|_Q$ and its positive Hermitian pencil $S=\Re(I-C)\succ0$, $K=\Im(I-C)$, $G=S^{-1/2}KS^{-1/2}$ are exactly those of 00a3952d, with the full native intensity rank proved independently. We identify a directly computable **positive** local-scale test family, derive its exact finite Haar benchmark, and prove that convergence of this family alone to that benchmark implies the entire full raw form-factor measure on every compact positive Heisenberg band (in particular the unmodified canonical $8/3$). There is no separate moment/tightness/conditioning hypothesis. The actual convergence of these tests is not proved, and the criterion concerns the form factor, not all higher weak-Sine₂ statistics.

## 1. Exact native observable and finite Haar reference

For real $a>0$, set
\[
 P_N(a)=\frac1N\operatorname{Tr}\frac{G^2}{a^2N^2 I+G^2}
       =-\frac1N\Im\operatorname{Tr}\big[K(aNS+iK)^{-1}\big].    \tag{1}
\]
The second expression follows by conjugating the generalized inverse with $S^{1/2}$ and using cyclic trace: scalar $g/(aN+ig)$ has imaginary part $-g^2/(a^2N^2+g^2)$. It uses the actual physical commutator pencil without explicitly forming the potentially ill-conditioned $S^{-1/2}$, and unlike subtracting the trace of the real resolvent from the dimension it has no huge additive identity baseline. Both expressions are exact for the true deterministic matrix; $P_N(a)\ge0$.

For $\delta=1/(aN)$ and $r=(1-\delta)/(1+\delta)\in(-1,1)$, the scalar angular test at $g=-\cot(\theta/2)$ is
\[
 \frac{g^2}{a^2N^2+g^2}=\frac{(1-r)^2\cos^2(\theta/2)}{|1-re^{i\theta}|^2}
 =\frac{1-r}2+\frac{1-r^2}2\sum_{m\ge1}r^{m-1}\cos(m\theta) .          \tag{2}
\]
This is the geometric Poisson series times $[(1-r)/(1+r)](1+\cos\theta)/2$; the m=0 and m≥1 coefficients shown include exactly both Fourier signs. At r=0 the identity is read with the ordinary finite surviving first coefficient. The pencil has all ordered nonstationary gaps, so at every native N
\[
 P_N(a)=(N-1)\frac{1-r}2+\frac{1-r^2}{2N}\sum_{m\ge1}r^{m-1}(|\operatorname{Tr}U_N^m|^2-N).       \tag{3}
\]
This is a full unmarked signed-Abel response with an exact stationary correction, not a phase-averaged projection. In the exact finite Haar U(N) reference replace the squared trace expectation by $\min(m,N)$ (the standard single-cycle orthogonality also used in the Haar echo result). Thus $E_{\rm Haar}P_N(a)$ has (3) with the finite sum terminating at $m=N-1$. Haar almost surely satisfies the full intensity/dark conditions of the pencil (nonzero analytic intensity determinant, simple distinct gaps and nonzero coordinate entries). For fixed a, elementary Riemann sums with $r=1-2/(aN)+O_a(N^{-2})$ give the explicit limit
\[
       p_\sin(a):=\lim_NE_{\rm Haar}P_N(a)
                =\frac1a-1+\frac a2(1-e^{-2/a}).               \tag{4}
\]
This is a precise **positive microscopic target** at every a, not the sublogarithmic actual law of 44070553; the scale used here is $L=N$.

## 2. Positive-law implication with automatic endpoint control

Suppose the actual fixed map satisfies $P_N(a)\to p_\sin(a)$ for every fixed $a>0$ (or a dense positive set, using the monotone Stieltjes family; all a will suffice here). Let the exact pencil eigenvalues be $\xi_i$, including all $N^2-N$ nonstationary gap angles, and put $x_i=\xi_i/N$. For even tests work on the compactification $[0,\infty]$ of $|x|$. Define finite positive measures
\[
 \nu_N=\frac1N\sum_i \frac{x_i^2}{1+x_i^2}\,\delta_{|x_i|},\qquad
 R_a(x)=\frac{1+x^2}{a^2+x^2}\quad(R_a(\infty)=1).
\]
Then $\nu_N([0,\infty])=P_N(1)\to p_\sin(1)<\infty$ and $\int R_a d\nu_N=P_N(a)$. These test functions determine the finite weak limit completely. Indeed, putting $u=(1+x^2)^{-1}$ maps the compact into [0,1] and $R_a=1/[1+(a^2-1)u]$. All polynomial functions of u belong to the uniform closure of the linear span of this resolvent family: finite differences at coefficient parameter $a^2-1=0$ approximate its successive derivatives uniformly on [0,1], which are nonzero constants times $u^k$. Alternatively use partial fractions and Stone–Weierstrass. Since the total masses are bounded, any subsequential compact weak limit is therefore unique if a candidate with these transforms exists.

The candidate is the even measure on real x with density
\[
 \frac{x^2}{1+x^2}\rho_\sin(x)dx,
 \qquad \rho_\sin(x)=\frac{1-x^2\sin^2(1/x)}{\pi x^2},\quad x\ne0,        \tag{5}
\]
pushed forward by $|x|$. Its density is nonnegative, finite near zero after weighting, and integrable at infinity after weighting (indeed $\rho_\sin(x)=O(x^{-4})$ there). There is no atom at either endpoint 0 or infinity. To verify (4) for this candidate directly, put $s=-1/(\pi x)$. The density before weighting becomes $[1-(\sin\pi s/(\pi s))^2]ds$, exactly the sine pair density without its diagonal atom. Its $q_a(x)=x^2/(a^2+x^2)$ integral is
\[
 \int_\mathbb R\frac{1-(\sin\pi s/(\pi s))^2}{1+\pi^2a^2 s^2}\,ds
 =\frac1a-\frac2a\int_0^1(1-t)e^{-2t/a}dt=p_\sin(a),
\]
by the elementary Fourier transforms of the squared sinc and the Cauchy denominator. Thus the hypothesis gives **weak convergence of the weighted positive measures to (5)**, including precisely the necessary absence of an endpoint atom at zero or infinity. No extra UI is imposed on the unweighted measures (whose total masses grow with N).

## 3. Complete raw form-factor tests follow

Let $h\in C_c^2((0,\infty))$ be any real clock pulse (or continuous piecewise $C^2$ with derivative of bounded variation after extension by zero, e.g. the canonical tent-square). Define
\[
 F_{N,h}(x)=\frac1N\sum_m h(m/N)\Re\left[-\frac{1-iNx}{1+iNx}\right]^m,
 \qquad F_h(x)=\int_0^\infty h(t)\cos(2t/x)dt,\quad x\ne0 .   \tag{6}
\]
For $|x|\ge d>0$, including infinity, $F_{N,h}\to F_h$ uniformly: the phase of the finite Cayley expression is $2\arctan(1/(Nx))=2/(Nx)+O_d(N^{-3})$, all contributing clocks have $m=O_h(N)$, and the Riemann sum convergence is uniform since its t derivatives on that domain are bounded. At infinity, both correspond to the total weight. Also for all x the exact discrete finite-difference bound gives
\[
 |F_{N,h}(x)|\le C_h\min(1,x^2+N^{-2}) .                     \tag{7}
\]
Indeed two differences of the compact cut coefficients yield $\sum_m|\Delta^2 h(m/N)|\le C_h/N$; the Fourier denominator is $|1+(1-iNx)/(1+iNx)|^2=4/(1+N^2x^2)$, and the normalized sum also has sup $O_h(1)$. The same $O_h(\min(1,x^2))$ bound for $F_h$ follows by continuous integration by parts. These bounds are valid at all angles, including almost vanishing Cayley eigenvalues where a direct uniform relative approximation would fail.

By the complete actual Cayley identity 00a3952d,
\[
 V_{N,h}=N^{-2}\sum_m h(m/N)|\operatorname{Tr}U_N^m|^2
         =N^{-1}\sum_m h(m/N)+N^{-1}\sum_i F_{N,h}(x_i).
\]
On $|x|\ge d>0$ divide $F_{N,h}$ by $q_1=x^2/(1+x^2)$ and use uniform convergence of the resulting bounded tests and weak convergence of $\nu_N$. This is legitimate with a continuous cutoff in d (or any positive d boundary of target zero mass). The part $|x|\le d$ has absolute bound $C_h\nu_N([0,d])+O_h(1/N)$ by (7), since $\min(1,x^2)\le2q_1(x)$ and the number of labels is at most $N^2$. The limiting weighted measure has no atom at zero, making this error vanish as d decreases. Therefore
\[
 \lim V_{N,h}=\int_0^\infty h(t)dt+\int_\mathbb R F_h(x)\rho_\sin(x)dx .
\]
Substitute $s=-1/(\pi x)$. The second term is the integral of the even cosine transform of h against $1-(\sin\pi s/(\pi s))^2$. The pure constant term is zero by Fourier inversion since h vanishes near zero; the squared-sinc term is $-\int_0^1 h(t)(1-t)dt$ by its triangular Fourier transform. All these exchanges are justified by the $O_h(1/s^2)$ decay from two integrations by parts; for the piecewise smooth tent the bounded variation derivative gives the same bound. Thus
\[
                 \boxed{\lim V_{N,h}=\int_0^\infty h(t)\min(t,1)dt.}    \tag{8}
\]
By positivity of the original time-square measure and smooth majorants of compact intervals, (8) for smooth compact h implies ordinary vague convergence on positive compact clock bands for all continuous compact tests. In particular with the actual tent h=w the asserted implication gives exactly $8/3$. The full complete unselected unmatched W6 contribution, not merely a selected family, is included by the exact unmarked identity before this passage.

By rank interlacing in 00a3952d, each test (1) is stable with additive error $O(r/N)$ under any compression of the physical Hermitian pencil by r dimensions (bounded variation of $q_a$, including extra dimension term). In particular all these positive microscopic target values are robust to any $o(N)$ pencil surgery, without an inverse-conditioning requirement or stochastic assumption. The hypothesis in §2 remains an **unproved actual microscopic resolvent convergence statement**. The nonnative sharp logarithmic barrier 44070553 explains why the exact native entry flatness and algebraic rank alone cannot yield it. No full weak Sine₂ law or higher-order universality is inferred solely from the raw form factor.
