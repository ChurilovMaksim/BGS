# Actual stationary soft aperture selection and optimal short-clock filtering obstruction

**Registry:** BGS-TRACE-1327.

## Individual angular crossing velocities

For the fixed broad one-copy physical hard aperture and exterior scattering construction above, let $\alpha_G=m_{\rm area}\{u:\|u\|_*\le r_G\}$. Every nonstationary directed gap $t_{ab}=\arg(\lambda_a/\lambda_b)$ is simple by exact projective charge distinction. For its actual normalized product eigenvector $E_{ab}
=\psi_a\otimes\overline{\psi_b}$, set $p_{ab}=\|P E_{ab}\|^2$. For every fixed $\epsilon>0$ and integer $p\ge1$, outside at most $C_{\epsilon,p}N/(\log N)^p$ exceptional Floquet labels, one has $$|p_{ab}-\alpha_G|\le\epsilon$$ uniformly for ordered distinct pairs of the remaining labels. Indeed bound the exact ordinary hard total projection above and below by the ordinary Weyl quantizations of fixed smooth total cutoffs whose integrals differ from the ball's area by arbitrarily little. They are ordered scalar multipliers of the exact commuting balanced total harmonics. Approximate these smooth cutoffs by finite Fourier sums with a fixed sufficiently small operator error; each nonzero total harmonic on a product eigenvector factors into the two ordinary one-particle diagonal Fourier matrix elements, with the incoming one conjugated. The established high fixed logarithmic moment quantum ergodicity estimate for each fixed smooth harmonic and fixed threshold bounds its bad eigenstate fraction by $O_p((\log N)^{-p})$. A finite union over the fixed Fourier labels proves the asserted estimate.

At the true gap crossing, the actual eigenvector of the unmarked gap operator has split $(X(e^{it})y,y)$, with $t=t_{ab}$. Its squared inside and outside norms are $p_{ab}$ and $1-p_{ab}$. Since the corresponding eigenvalue one of $V(t)$ is simple, its locally lifted eigenphase $\phi_{ab}$ satisfies the exact unitary derivative formula $$-\phi_{ab}'(t_{ab})
 =\frac{\langle y,(I+X(e^{it_{ab}})^*X(e^{it_{ab}}))y\rangle}
              {\|y\|^2}
 =\frac1{1-p_{ab}}.$$ Consequently the individual actual crossing speed is within $C\epsilon$ of $1/(1-\alpha_G)$ on every good pair (take $\epsilon<(1-\alpha_G)/4$); the corresponding exterior $S$-phase speed has signed derivative within $C\epsilon$ of $-\alpha_G/(1-\alpha_G)$. This statement is about actual crossing instant eigenvectors, not eigenvectors of the frozen exterior matrix.

For any arc $I$ of radius at most $L/N$, let $M_N(I)$ denote its nonstationary directed gap count. The true short-clock Fejér cap bounds the number of possible partner labels for a fixed bad eigenstate by $C_LN/\log N$. Thus the count of pairs touching bad labels is $O_{L,\epsilon,p}(N^2/(\log N)^{p+1})$, uniformly in the arc center. The reciprocal-speed weighted angular count obeys $$\left|\sum_{t_{ab}\in I}\frac1{-\phi_{ab}'(t_{ab})}
             -(1-\alpha_G)M_N(I)\right|
  \le\epsilon M_N(I)+C_{L,\epsilon,p}\frac{N^2}{(\log N)^{p+1}} .$$ This is an actual constraint on the crossing velocities even in a microscopic interval, particularly for a potential large cluster at the coarse maximal Fejér-cap scale. It does not control the unweighted count at order $N$ or the crossing positions themselves. The stationary multiplicity is treated by the static pencil, not assigned to simple crossing branches in this calculation.

## Positive soft aperture and stationary absorption

A positive soft ordinary Weyl aperture gives an exact comparison between the physical detector measure and unweighted gap counts. Unlike a general hard projection, this aperture is chosen so that its associated Weyl conjugation channel is positive on the matrix Hilbert space.

::: theorem
[]{#thm:native-soft-aperture-stationary-excess label="thm:native-soft-aperture-stationary-excess"} Let $\mathscr B_N$ be an ordinary integer rectangle of side lengths proportional to the fixed broad hard physical radius $\tau N$, chosen sufficiently small that its centered difference box lies within the actual broad hard one-copy aperture. Define its cyclic autocorrelation on the finite Weyl label group by $$f_N(v)=\frac{|\mathscr B_N\cap(\mathscr B_N+v)|}{|\mathscr B_N|},
 \qquad S_N=\sum_v f_N(v)=|\mathscr B_N|,\qquad
 \alpha_N=S_N/N^2 .$$ Then $0\le f_N\le1$, $f_N(0)=1$, and $\alpha_N\asymp_\tau1$ with its fixed small physical value of order $\tau^2$. Let $$P_f=\sum_v f_N(v)|W_v\rangle\langle W_v|,\qquad
 p_{ab}=\langle E_{ab},P_f E_{ab}\rangle,\qquad
 e_a=p_{aa}-\alpha_N,\quad
 \mathcal E_N=\sum_a e_a,$$ where $E_{ab}$ are the actual normalized Hilbert--Schmidt gap eigenoperators of the zero-twist $Q=\operatorname{Ad}U_N$. The stationary excess satisfies $$\mathcal E_N=\operatorname{Tr}(P_fP_{\rm stat})-\alpha_NN,
 \qquad p-\alpha_N{\bf1}{\bf1}^{T}\succeq0,\qquad
 e_a\ge0,\quad |p_{ab}-\alpha_N|\le\sqrt{e_ae_b}.           \label{eq:native-soft-selection-1}$$ For an arbitrary angular interval $I$ of radius at most $L/N$, with $M_N(I)$ its actual directed gap count, $$\left|\sum_{\theta_{ab}\in I}p_{ab}
                -\alpha_N M_N(I)\right|
       \le C_L\frac{N}{\log N}\mathcal E_N .               \label{eq:native-soft-selection-2}$$ The estimate also holds if the stationary pairs are omitted from both sums.

For bounded nonnegative $w_m$ supported in a semi-discrete clock interval of length $O(N)$, in particular the original canonical tent, the complete normalized bias satisfies $$0\le\frac1{N^2}\sum_m w_m\bigl\{
          \operatorname{Tr}(P_fQ^m)
                 -\alpha_N|\operatorname{Tr}U_N^m|^2\bigr\}
       \le C\frac{\mathcal E_N}{\log N}.                  \label{eq:native-soft-selection-3}$$ The lower inequality alone holds for every finitely supported nonnegative clock weight. The actual stationary excess has the bound $$\mathcal E_N=O_\tau(N/\log N).
 \label{eq:native-soft-selection-4}$$ In particular $\mathcal E_N=o(\log N)$ would eliminate the physical detector bias for both compact microscopic tests and the whole canonical clock band, regardless of gap clustering. Estimate [\[eq:native-soft-selection-4\]](#eq:native-soft-selection-4){reference-type="eqref" reference="eq:native-soft-selection-4"} is not strong enough for that conclusion.
:::

::: proof
*Proof.* *Positive channel and exact stationary excess.* By its cyclic autocorrelation definition the finite symplectic Fourier transform of $f_N$ is a normalized squared modulus. Consequently the actual Weyl conjugation channel $$\Phi(Y)=S_N^{-1}
                             \sum_v f_N(v)W_vYW_v^*$$ is self-adjoint and positive semidefinite on the normalized Hilbert--Schmidt matrix space: every ordinary Weyl $W_u$ is an eigenvector with eigenvalue $$\gamma_u=\left|S_N^{-1}
            \sum_{v\in\mathscr B_N}e_N(\sigma(u,v))\right|^2,
 \qquad \gamma_0=1 .
 \label{eq:native-soft-selection-5}$$ Here $e_N(t)=e^{2\pi i t/N}$, and $\sigma$ is the ordinary integer symplectic pairing in the consistent Weyl convention. The channel is unital and trace preserving.

Compress $\Phi$ to the actual Floquet diagonal matrix subspace. In its orthonormal diagonal basis the matrix entries are $$D_{ab}=S_N^{-1}\sum_v f_N(v)|(W_v)_{ab}|^2 .$$ This is real symmetric, positive semidefinite and bistochastic, by positivity of the compressed channel and unitarity of every $W_v$. Removing its scalar eigenvector gives $D-N^{-1}{\bf1}{\bf1}^T\succeq0$. On the other hand the exact squared normalized Weyl coefficient of $E_{ab}$ is $|(W_v)_{ab}|^2/N$. Thus $p_{ab}=(S_N/N)D_{ab}$, proving the positive matrix in [\[eq:native-soft-selection-1\]](#eq:native-soft-selection-1){reference-type="eqref" reference="eq:native-soft-selection-1"}. Its diagonal is $e_a$, and its two-by-two principal minors give $|p_{ab}-\alpha_N|\le\sqrt{e_ae_b}$. The exact stationary projector includes all $N$ actual diagonal eigenoperators, giving the trace expression for $\mathcal E_N$ without discarding the scalar.

For each reference eigenangle, the actual short-clock Fejér cap bounds the number of other phases in an arc of radius $L/N$ by $C_LN/\log N$. The same estimate holds in both orientations. Summing $2\sqrt{e_ae_b}\le e_a+e_b$ over the directed condition $\theta_{ab}\in I$ proves [\[eq:native-soft-selection-2\]](#eq:native-soft-selection-2){reference-type="eqref" reference="eq:native-soft-selection-2"}.

*The complete signed bias.* For nonnegative $w_m$, the matrix $$K_{ab}=\sum_m w_m e^{im(\theta_a-\theta_b)}$$ is positive semidefinite, as a nonnegative sum of rank-one outer products. The trace pairing of $K$ with the positive real matrix $G=p-\alpha_N{\bf1}{\bf1}^{T}$ is therefore nonnegative. Because $p$ is real symmetric the pairing, independently of the directed gap sign convention, is the weighted detector trace minus the weighted full trace multiplied by $\alpha_N$. This proves the lower inequality.

For the upper bound, write $G=\sum_r g_rg_r^*$, so $\sum_r\|g_r\|^2=\operatorname{Tr}G=\mathcal E_N$. The exact pairing is $$\sum_r\sum_m w_m
                   \left|\sum_a\overline{g_r(a)}
                                      e^{im\theta_a}\right|^2 .$$ Majorize the bounded nonnegative weights on their interval by a constant times shifted triangular Fejér coefficients $(1-|m-m_0|/M)_+$, with $M=C_0N$ and integer $m_0$ chosen so they are bounded below on the support. Their shifted Fourier kernel has absolute value at most $$\frac{CN}{1+N^2
       \operatorname{dist}(\theta_a-\theta_b,2\pi\mathbb Z)^2}.$$ The actual arc cap supplies at most $CN/\log N$ labels in each circular shell of angular width $1/N$ centered at a fixed reference eigenangle. Summing this envelope over shells bounds both row and column absolute sums of the kernel by $CN^2/\log N$. Schur's inequality bounds the quadratic form for $g_r$ by $CN^2\|g_r\|^2/\log N$. Summation over $r$ and division by $N^2$ prove [\[eq:native-soft-selection-3\]](#eq:native-soft-selection-3){reference-type="eqref" reference="eq:native-soft-selection-3"}, without a decay assumption on the original tent kernel.

*Actual logarithmic stationary bound.* The Weyl expansion of $E_{aa}$ and [\[eq:native-soft-selection-5\]](#eq:native-soft-selection-5){reference-type="eqref" reference="eq:native-soft-selection-5"} give exactly $$e_a=\alpha_N\sum_{u\ne0}\gamma_u
                      |\langle\psi_a,W_u\psi_a\rangle|^2,
 \qquad
 \mathcal E_N=\alpha_N N\sum_{u\ne0}\gamma_u
     \left(N^{-1}\sum_a|\langle\psi_a,W_u\psi_a\rangle|^2\right).
 \label{eq:native-soft-selection-6}$$ For the fixed-proportion ordinary box the two finite geometric sums in [\[eq:native-soft-selection-5\]](#eq:native-soft-selection-5){reference-type="eqref" reference="eq:native-soft-selection-5"} give, on centered residues and up to the fixed symplectic permutation, $$\gamma_u\le C_\tau
                        \prod_{j=1}^2(1+|u_j|)^{-2}.$$ Thus the weighted logarithmic moment $\sum_u\gamma_u(1+\log(2+|u|))$ is bounded uniformly, and the tail outside $|u|_\infty\le N^\delta$ is $O_\tau(N^{-\delta})$.

For some fixed small $\delta,\eta>0$, the actual diagonal second moment obeys $$N^{-1}\sum_a|\langle\psi_a,W_u\psi_a\rangle|^2
   \le C\frac{1+\log(2+|u|)}{\log N}+O(N^{-\eta}),
                   \qquad0<|u|\le N^\delta .              \label{eq:native-soft-selection-7}$$ To verify uniformity, average the physical Weyl over $J=\lfloor c\log N\rfloor$ true conjugation dates; its Floquet diagonal is unchanged. Fixed-order actual finite Weyl Egorov and the two-factor product and trace estimates bound the squared normalized Hilbert--Schmidt norm of the average by the squared area $L^2$ norm of the corresponding classical time average, up to an inverse power. On this growing corridor all required fixed derivative norms are bounded by $C_k(1+|u|)^k e^{C_kj}$ along a signed j-step trajectory. Choose $\delta,c$ sufficiently small for their polynomial growth to be absorbed in the actual inverse-power symbol errors. Diagonal compression is a Hilbert--Schmidt contraction. The nonzero character has zero area mean and unit magnitude. Actual exponential Hölder mixing bounds its lag-$j$ classical correlation by $\min(1,C(1+|u|)^{C_0}e^{-c_0j})$. The sum of this envelope is $O(1+\log(2+|u|))$, by splitting at a fixed multiple of the logarithm. Dividing the double correlation sum of the average by $J^2$ proves [\[eq:native-soft-selection-7\]](#eq:native-soft-selection-7){reference-type="eqref" reference="eq:native-soft-selection-7"}. Insert it in [\[eq:native-soft-selection-6\]](#eq:native-soft-selection-6){reference-type="eqref" reference="eq:native-soft-selection-6"}, use the weighted logarithmic moment, and bound all remaining diagonal entries by one. This proves [\[eq:native-soft-selection-4\]](#eq:native-soft-selection-4){reference-type="eqref" reference="eq:native-soft-selection-4"}. ◻
:::

The exact stationary-excess criterion isolates a quantitative missing input. A complete bound on one-time soft unmonitored returns, or sharper stationary diagonal moments, is needed; a power gap of the consecutively monitored hard aperture does not provide either estimate.

## Limits of positive logarithmic spectral filters

The stationary-excess bound cannot be improved simply by optimizing a nonnegative scalar spectral weight within the logarithmic correspondence window. In fact the exact optimum of this strategy is determined by a strictly positive classical spectral density.

::: theorem
[]{#thm:native-optimal-soft-short-clock-filter label="thm:native-optimal-soft-short-clock-filter"} Keep the genuine positive soft channel $\Phi_N$ and $\alpha_N,\gamma_{N,u}$ from Theorem [\[thm:native-soft-aperture-stationary-excess\]](#thm:native-soft-aperture-stationary-excess){reference-type="ref" reference="thm:native-soft-aperture-stationary-excess"}, with ordinary rectangular side lengths $\lfloor a_iN\rfloor+O(1)$ and fixed small $a_i>0$. For every integer $L=L_N\to\infty$ with $L\le c_*\log N$, where $c_*>0$ is sufficiently small, $$\inf_{\substack{\deg p\le L\\p(1)=1}}
 \mathcal F_N(p)
 =\frac{\alpha_N N}{L+1}\{\rho_{\rm soft}(0)+o(1)\},
 \qquad
 \mathcal F_N(p)=\alpha_NN
 \left(\operatorname{Tr}[\Phi_N p(Q)^*p(Q)]-1\right).$$ Here the infimum is over complex scalar polynomials, $\rho_{\rm soft}$ is a fixed positive continuous classical density defined below, and $\mathcal F_N(p)\ge\mathcal E_N$ for each admissible $p$. The same optimum holds for Laurent polynomials supported in any consecutive clock interval of length $L$, and for nonnegative trigonometric polynomials of degree at most $L$ with value at least one at zero.
:::

::: proof
*Proof.* For every $\theta$ the exact spectral theorem gives $p(Q)^*p(Q)\succeq P_{\rm stat}$, since the value at the stationary eigenphase is one and the remaining spectral values are nonnegative. Taking the positive trace pairing with $\Phi_N$ proves $\mathcal F_N(p)\ge\mathcal E_N$. The ordinary Weyl eigenbasis of $\Phi_N$ gives exactly $$\mathcal F_N(p)=\alpha_NN\sum_{u\ne0}
                  \gamma_{N,u}\|p(Q)W_u\|_{2,N}^{\,2}.$$ In particular, the subtraction of the scalar contribution is exact.

Let $K$ be the area-preserving classical Koopman operator in the sign convention corresponding to $Q$, and write $a_u(x)=e^{2\pi i u\cdot x}$. For $u\ne0$ put $c_t(u)=\langle a_u,K^t a_u\rangle_{L^2}$. The true nonlinear exponential mixing estimate for these characters is $$|c_t(u)|\le
 \min\{1,C(1+|u|)^{C_1}e^{-c_1|t|}\}.$$ Every such sequence is positive definite. The fixed-label limiting channel eigenvalue is $$\gamma_{\infty,u}=
 \prod_{j=1}^{2}\left|
 \frac{\sin(\pi a_j(\mathcal J u)_j)}
      {\pi a_j(\mathcal J u)_j}\right|^2,$$ with continuous value one for each zero denominator, where $\mathcal J$ is the signed symplectic coordinate permutation. The finite centered and infinite weights satisfy the uniform bound $C_\tau\prod_j(1+|u_j|)^{-2}$. Define the classical summed correlation coefficients and their spectral density by $$C_t=\sum_{u\in\mathbb Z^2\setminus0}\gamma_{\infty,u}c_t(u),
 \qquad
 \rho_{\rm soft}(\theta)=\sum_{t\in\mathbb Z}C_t e^{-it\theta}.$$ This series is absolutely convergent with exponentially decaying coefficients: split the $u$-sum at $|u|\le e^{a|t|}$, where $a>0$ is sufficiently small to retain exponential decay in the mixing estimate, and use the product Fourier tail $O_\tau(e^{-a|t|})$ on the complement. Thus $\rho_{\rm soft}$ is continuous and bounded. Positivity follows from the positive definite correlations. Furthermore, the actual fixed detector $u_0=(1,-2)$ has scalar Schur spectral function $g_\infty(z)=(1-z f_\infty(z))^{-1}$, with $\|f_\infty\|_\infty<1/2$ on the closed disk. Consequently its classical density $2\Re g_\infty(e^{-i\theta})-1$ lies between $1/3$ and $3$. Since $\gamma_{\infty,u_0}>0$ on the indicated small physical box and the other spectral measures are nonnegative, $\rho_{\rm soft}\ge\gamma_{\infty,u_0}/3>0$.

Set $C_{N,t}=\sum_{u\ne0}\gamma_{N,u}
 \langle W_u,Q^tW_u\rangle_{2,N}$. Uniformly for $|t|\le c_*\log N$, $$|C_{N,t}-C_t|\le C N^{-\eta}$$ for some fixed $\eta>0$. Indeed, retain $|u|\le N^\delta$, where $\delta>0$ is sufficiently small. Actual finite one-step Weyl Egorov, Fourier trace comparison and the derivative envelope $C_k(1+|u|)^k e^{C_k|t|}$ give an inverse-power comparison with the classical correlation uniformly there. Summation with the finite weights costs a constant; the remaining finite and infinite tails are $O_\tau(N^{-\delta})$. For each retained $u$ the finite geometric sum differs from its unit normalized interval integral by $C_\tau(1+|u|)/N$, by a mesh Riemann estimate and bounded side rounding. Squaring the averages preserves this order. Summing the weight comparison costs $O_\tau(N^{-1+3\delta})$. Negative lags follow by conjugation. Choose $\delta,c_*$ sufficiently small in these estimates.

The Toeplitz Gram matrices formed from $C_{N,t}$ and $C_t$ through lag $L$ thus differ by $o(1)$ in operator norm. The classical form on the coefficient vector of $p$ is $$\int_{-\pi}^{\pi}
            \rho_{\rm soft}(\theta)|p(e^{i\theta})|^2
                                     \,\frac{d\theta}{2\pi}.$$ Since the density is bounded away from zero, this form and its exact quantum counterpart differ by a relative $o(1)$ uniformly over every coefficient vector, with no prior bound on that vector.

For $\rho=\rho_{\rm soft}$ define the ordinary reproducing polynomial $D_L(\theta)=\sum_{j=0}^L e^{ij\theta}$. The equality $$p(1)=\int_{-\pi}^{\pi}p(e^{i\theta})
                 \overline{D_L(\theta)}\,\frac{d\theta}{2\pi}$$ and weighted Cauchy--Schwarz imply $$\int\rho|p|^2\,\frac{d\theta}{2\pi}\ge
 \left(\int\rho^{-1}|D_L|^2\,\frac{d\theta}{2\pi}\right)^{-1}
 =\frac{\rho(0)+o(1)}{L+1}.$$ The last equality is the Fejér approximate-identity property applied to the continuous inverse density. The explicit choice $p=D_L/(L+1)$ gives the matching upper bound by the same approximate-identity property. The relative form comparison proves the stated exact quantum optimum. Common Laurent translations preserve the quadratic norm because $Q$ is unitary. Finally, the scalar Fejér--Riesz theorem factors a nonnegative trigonometric polynomial as the squared modulus of an ordinary scalar polynomial. Normalizing its value at zero reduces the infimum to the case just proved. ◻
:::

In particular, the optimal positive filter gives a quantity of order $N/\log N$ at the maximal logarithmic clock horizon. This is a lower bound on this particular upper-bound procedure, not on the stationary excess: nonstationary spectral mass also lies within the filter.
