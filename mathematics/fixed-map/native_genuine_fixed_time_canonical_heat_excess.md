# Literal finite native canonical pair excess at a common positive Dyson time, and folded off-shell excess through level 33

**Finite, original fixed strength and zero characteristic.** Put $N=41^n$, $T=5N/41$, $u=T/N=5/41$, $p_m=\mathrm{Tr}\,U_N^m$. Use genuine normalized unitary Brownian heat $P_t$, $\mathbb E B_t=e^{-t/2}I$, applied to the full $|p_m|^2$. The positive observable is the canonical one from the original question,
\[
 V_N(U)=N^{-2}\sum_{m\ge1} w(m/N)|p_m(U)|^2,\qquad
 w(v)=16(1-4|v-3/2|)_+^2 .
\]
Then at EVERY $1\le n\le31$ and EVERY time with $1/50\le Nt\le1/25$,
\[
                       P_t V_N(U_N)>31/5.                                      \tag{1}
\]
The same $t$ is used at **all** clocks of the canonical pulse. The initial matrix is the actual unchanged one, not a resampled spectrum. The finite Haar reference is strictly less than $8/3$. Thus (1) is more than $2.325$ times that reference. It concerns a fixed positive interval of microscopic ages in $Nt$ units, not a claim for $n>31$, large times, the unheated asymptotic, or a typical Brownian realization. In the alternate variance-one unfolded time coordinate the interval is divided by $4\pi^2$.

There is a second, different conclusion for $1\le n\le33$ on the adaptive off-shell global filter of the companion:
\[
    S_N(16,1/100;0,U_N)>30\,H_N(16),\qquad S_N(16,1/2;0,U_N)>20\,H_N(16).       \tag{2}
\]
Here the $m$-th heat time is $B/m$, $B=1/100$ or $1/2$, and the clock weight is $e^{-16m/N}$. The comparison $H_N(A)=(1-e^{-A})/[4\sinh^2(A/(2N))]$ is exactly Haar for this filter. Swapping the two radial parameters reverses the additive excess by exact reciprocity. The statement through level 33 in (2) does NOT extend (1) to that level.

## Rank-fraction transfer to individual true clock squares

Fix any time $t>0$ and positive clock $m$; write $B=tm$, $r=e^{-B/(2N)}$, $d_{B,N}=4\sinh^2(B/(2N))$. For the physical Blaschke product $F_U=\prod_i(z-r\bar u_i)/(1-ru_i z)=\sum_k\beta_k(U)z^k$, the exact full positive heat formula of TRACE2489 gives
\[
 P_t|p_m|^2(U)\ \ge\ |\beta_m(U)|^2/d_{B,N}.                                  \tag{3}
\]
This simply discards its nonnegative $\sum_k\min(k,m)|\beta_k|^2$ current. Crucially, $B$ changes with $m$ in (1), so (3) uses a common heat time, not one fixed-radius scan.

Two elementary stability facts preserve the actual signed coefficient. First, for two $N$-point spectra within mean unfolded circular transport $W_1$, there is a unimodular constant for which the boundary $L^1$ difference of the Blaschke functions is $\le2\pi W_1$. Indeed remove their irrelevant product phases and use factors $f(e^{i\theta_i}z)$ with $f(v)=(v-r)/(1-rv)$. This factor traverses the unit circle positively once; the mean absolute value of its angular derivative is one (also its derivative modulus is the Poisson kernel). A shortest angular translation $\alpha$ therefore costs at most $|\alpha|$ in circle $L^1$. Telescope the product of unit-modulus factors along an optimal matching: the sum of its angular lengths is exactly $2\pi W_1$ when the circle has unfolded circumference $N$ and the empirical measures have unit total mass. Hence each coefficient modulus decreases by at most $2\pi W_1$, independently of $r$ and the clock.

Second, every analytic disk function $J$ bounded by one with constant term $J_0$ obeys $|J_k|\le1-|J_0|^2$ for every $k\ge1$. Average the rotations $J(z\zeta)$ over the $k$th roots of unity: this is $H(z^k)$, with $|H|\le1$, $H(0)=J_0$ and $H'(0)=J_k$. Composing with a disk automorphism and applying Schwarz's lemma gives the asserted bound; a constant of modulus one is trivial. Applying it to a residual product of small relative degree is stronger than throwing away all of its boundary $H^2$ norm.

By TRACE807 the bare spectrum $M_N$ contains the **whole** regular $T$-gon with multiplicity at least eight at each tooth (there are exactly $N-8T=N/41$ remaining eigenvalues). All eigenvalues of the bare map are on the rotated $T$-gon. Rotate away its common angle. Its full Blaschke product factors, up to phase, as a residual $J$ times $[(R-z^T)/(1-Rz^T)]^8$, with
\[
 R=r^T=e^{-Bu/2},\qquad |J_0|=r^{N/41}=e^{-B/82}.
\]
Thus $|J_k|\le1-e^{-B/41}\le B/41$ for $k\ge1$. Let $c_j=[z^j]((R-z)/(1-Rz))^8$. Its coefficients have squared sum one, so $\sum_{h<j}|c_h|\le\sqrt j$. At $m=jT$ convolution, and then the actual unfolded transport bound $W_1<39/10^6$ of TRACE2092 for $n\le31$, give
\[
  |\beta_{jT}(U_N)|\ge e^{-B/82}|c_j|-\sqrt j\,B/41-2\pi(39/10^6).                \tag{4}
\]
This retains the physical subleading multiplicities and does not replace the real map by a simple equally spaced spectrum.

## Four clocks at the same time and honest rational margins

Let $j=11,12,13,14$, so $jT$ lies inside the canonical pulse. Set $x=Bu$, where $B=Nt\,ju$. In these ranges $0<x<1/120$. For $j\ge8$ the coefficient is the alternating sum
\[
 c_j=\sum_{h=1}^8(-1)^h {8\choose h}{j-1\choose h-1}(1-R^2)^h R^{j+8-2h}.
\]
This follows by writing $(R-z)/(1-Rz)=R-(1-R^2)z/(1-Rz)$. The ratio of two adjacent term magnitudes (starting at $h$) is
\[
    \frac{8-h}{h+1}\frac{j-h}{h}\,(e^x-1),
\]
decreasing in $h$, with first ratio at most $\tfrac{7}{2}(j-1)x/(1-x)<1$. Consequently the first term minus the second bounds $|c_j|$ below. Put $B_j^+=ju/25,\ B_j^-=ju/50,\ x_j=B_j^+u$. The inequalities $1-e^{-x}\ge x(1-x)$, $e^{-z}\ge1-z$, $e^x-1\le x/(1-x)$, $\sqrt j<15/4$ and $2\pi<44/7$ yield from (4)
\[
 \frac{|\beta_{jT}(U_N)|}{B}\ \ge\
 C_j=(1-B_j^+/82)\,8u(1-x_j)(1-(j+6)x_j/2)
     \left(1-\tfrac72(j-1)x_j/(1-x_j)\right)
     -\tfrac{15}{4\cdot41} - \frac{44}{7}\frac{39}{10^6 B_j^-}.                  \tag{5}
\]
All multiplicative factors being replaced from below are positive. Exact rational arithmetic gives respectively
$C_{11}>0.6032,\ C_{12}>0.5551,\ C_{13}>0.5036,\ C_{14}>0.4489$.
Since $N^2 d_{B,N}\le B^2 e^{B/N}$ (integrate the exponential on the defining hyperbolic sine), its reciprocal after multiplying by $B^2$ is at least $1-B_j^+/41$. The four positive terms of (3) in the full native pulse therefore give the exact rational lower bound
\[
 P_t V_N(U_N)\ \ge\sum_{j=11}^{14} w(ju)(1-B_j^+/41)C_j^2
                         \ >\ 6.2186 >31/5.                                       \tag{6}
\]
No other clock is introduced with a negative sign. For Haar, $\mathbb E|p_m|^2=\min(m,N)$, and all pulse clocks exceed $N$. With $N=4q+1$ their weighted mean is exactly $512N^{-3}\sum_{h=0}^{q-1}(h+3/4)^2$, by symmetry about the half-integer center. Its difference below $8/3$ is $(128q+8)/(3N^3)>0$. Heat leaves Haar stationary.

## Folding the entire log determinant, without assuming phase independence

For generic finite spectra, fix $A>B>0$, any integer $k\ge1$, and $v=k/N$. With $a=e^{-(A-B)/(2N)}$, $b=e^{-(A+B)/(2N)}$, $D(z)=\det(I-zU)$, define $L=e^{-B}\int|D(az)/D(bz)|^2$ with normalized circle measure. Take the analytic logarithm of the ratio in the closed disk, with value zero at zero. Averaging this logarithm over $k$th root rotations gives $\log g(z^k)$, where $g(0)=1$ and
\[
 \log g(w)=-\sum_{\ell\ge1}
       \frac{(a^{k\ell}-b^{k\ell})p_{k\ell}}{k\ell}\,w^\ell .
\]
All series converge absolutely on the unit circle. Jensen for the ordinary exponential on each rotation fiber and then Parseval give the whole nonnegative hierarchy
\[
 L\ge e^{-B}\sum_{\ell\ge0}|[w^\ell]g(w)|^2
 \ge e^{-B}\left[1+\frac{|p_k|^2}{k^2}
                   (e^{-(A-B)v/2}-e^{-(A+B)v/2})^2\right].                    \tag{7}
\]
This is geometric averaging of the TRUE ratio within one root-of-unity orbit, not an independence ansatz. Equality in the first inequality requires the original log modulus to be constant on the rotation fibers, i.e. since the radial weights are nonzero $p_m=0$ at every positive nonmultiple of $k$; conversely this condition suffices. Successive nested divisibility subgroups give monotone positive lower certificates. Finite truncation of the right side is valid without a tail error since it is a sum of squares.

For odd $N$, the off-shell response obeys $S_N(A,B)=(L-e^{-B})/d_{B,N}+(1-L)/d_{A,N}$ with $0\le L\le1$. Drop the last nonnegative term, retain (7), and use $2\sinh(Bv/2)\ge Bv$ and $N^2 d_{A,N}\ge A^2$. For **any** input,
\[
 \frac{S_N(A,B)}{H_N(A)}\ \ge\
  \frac{A^2}{1-e^{-A}}\ e^{-B-B/N-Av}
                \left|\frac{p_k}{N}\right|^2.                                  \tag{8}
\]
For the actual $k=T$ one has $|p_T|/N>0.96415$ at $n=33$ by TRACE832. At all $1\le n\le32$ the unfolded transport in TRACE2092 is $<0.043$, while the bare $T$-th normalized trace has modulus one. The Lipschitz bound $2\pi T/N$ for the unfolded probe gives $|p_T|/N\ge1-2\pi u(0.043)>0.9670>0.96415$. Thus a common rigorous lower bound in (8) at $A=16$ is
\[
 256(96415/100000)^2\exp[-80/41-B(1+1/41)] .
\]
It is $>30$ for $B=1/100$ and $>20$ for $B=1/2$ (verification uses only rational Taylor bounds). It actually exceeds $32$ for the first choice, but no large-$N$ extrapolation follows. Equations (1) and (2) are different quantified measurements, one at the four frequencies of a fixed-time canonical pulse, the other at all frequencies on an adaptive curve. Both are derived from genuine finite native data; neither is an infinite-tower violation of BGS.

**Prior and scope.** Bare finite tooth multiplicities TRACE807, genuine return TRACE832, actual transport TRACE2092, full heat lower via TRACE2489, and the companion exact scalar/offshell identity are the direct imports. TRACE1131's unheated finite void and TRACE1138's unheated Abel deficit are distinct older measurements. Root-of-unity averaging, Schwarz, Parseval and the classical Haar power-trace reference are used in their ordinary scope. No new external dependency or global priority claimed.
