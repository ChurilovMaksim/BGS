# Deterministic forward words: near-maximal Weyl spreading and exact time capacity of each short-period monodromy

**Native statement.** Fix the original zero-twist $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, at every odd $N\ge3$. At *every* date insert arbitrary individually prescribed Weyl translations (in particular the true high, low, or zero $Z$-marks); write $Y_m$ for the resulting forward chronological word with $m\ge1$ copies of $U_N$. Translations can depend on $N$, time and the entire chosen deterministic calendar; they are not averaged. Write $T_N(v)$ for the native Weyl basis, in either its raw or ordinary phase normalization. There are system-only constants $C,c>0$ with
$$
 \max_{v\bmod N}|\operatorname{Tr}(T_N(v)^*Y_m)|\le C e^{Cm}
       \qquad(1\le m\le c\log N).                                           \tag{1}
$$
In particular this is an $O_m(1)$ **unnormalized** trace bound, simultaneously in every one of the $N^2$ Weyl readouts, for each fixed $m$. No Markov or Hilbert--Schmidt exceptional direction is discarded in (1). The old FM-013 bounded the unmodified trace at each fixed time with time-dependent constants; we control every Weyl readout and every deterministic history with one exponential clock budget. For $m=o(\log N)$ the exact probabilities $p_v=|\mathrm{tr}_N(T_N(v)^*Y_m)|^2$ obey
$$
 \sum_v p_v=1,\qquad \max_v p_v\le C e^{Cm}N^{-2},\qquad
       H_{\min}(p)\ge 2\log N-Cm-C.                                       \tag{2}
$$
Thus the true word, including $Y_m=U_N^m$, occupies at least $N^{2-o(1)}$ Weyl modes and has participation number $1/\sum_v p_v^2\ge N^{2-o(1)}$ (equivalently, the inverse participation ratio $\sum_v p_v^2\le N^{-2+o(1)}$) at all such clocks. The exponent in $N$ for (1) at fixed $m$ is optimal as an upper bound uniform over $v$, since the exact probabilities sum to one. The normalized coefficient bound decays for sufficiently short positive logarithmic clocks and does not estimate an unmarked Heisenberg-time trace at one fixed $m\asymp N$.

**Deterministic period.** For any prescribed period of $p=p_N=o(\log N)$ such positive dates, let $Q_N=Y_p$, repeated *identically* each period, and $L=\lfloor a\log N/p\rfloor\to\infty$ for a sufficiently small fixed $a>0$. Its *own* tracial spectrum (not a density-one substitute) has circle-arc discrepancy $O(1/L)$. At every $1\le H=o(\sqrt L)$ it has an actual exactly wandering isometry for $Q_N^0,\ldots,Q_N^H$ of rank $r$ with
$$
                     0\le1-(H+1)r/N\le C(H+1)/\sqrt L.                  \tag{3}
$$
At $H\log(2H)=o(L)$ one instead has a globally exact rank $\lfloor N/(2H+1)\rfloor$ code, while at $H=o(L)$ there is an $o(1)$-operator-approximate wandering register of full possible rank $\lfloor N/(H+1)\rfloor$. These are unaveraged statements on the chosen monodromy; they also apply with no inserted marks whatsoever. In addition, on all but $o(1)$ of strides $d$ in *any* interval of length $B\ge L$ (including Heisenberg and later), $Q_N^d$ itself has an exactly wandering rank $r'$ at height $H'=\lfloor L^{1/3-6/q}\rfloor$, $q=\lfloor\sqrt{\log\log L}\rfloor$, with $(H'+1)r'=(1-o(1))N$. This last assertion is uniform over the chosen histories in its bounds, not a simultaneous good-stride set for every history. These global codes are not asserted localized in the original generator eigenbasis.

## 1. Fully localized ordinary torus states at exact discrete centers

Use the ordinary integer-label Weyl calculus (raw basis phases change no absolute trace). In a compatible position convention a primitive character $e_k$ acts as
$$
 [W_N(k)u](x)=e^{\pi i k_1 k_2/N} e^{2\pi i k_2 x/N}u(x+k_1),
$$
where $x$ is centered modulo $N$; reversing symplectic coordinate signs or exchanging primitive axes changes no estimate. Normalize $G_N(x)=c_N\sum_{l\in\mathbb Z}\exp[-\pi(x+lN)^2/N]$ to unit discrete $\ell^2$. The states $G_z=W_N(a)G_N$ under all $N^2$ lattice Weyl translates are indexed by the exact $N^{-1}$ phase torus grid (with the harmless quarter-turn relabeling). Weyl covariance translates symbols to their expansions at $z$. The exact Weyl twirl gives $N^{-2}\sum_z |G_z\rangle\langle G_z|=I/N$.

We need the finite packet estimate: when $f$ and all its partial derivatives of order $1,2$ vanish at $z$,
$$
                 \|\mathrm{Op}_N(f)G_z\|\le C N^{-3/2}\sum_k(1+|k|)^3|\widehat f(k)| .    \tag{4}
$$
Here are details to avoid extending a fixed-symbol estimate past its allowed scale. At center zero, for $|k|\le\sqrt N$ interpolate the displayed Weyl action on $G_N$ by the explicit function of real $t\in[0,1]$,
$$
 L(t,x)=e^{\pi i t^2 k_1k_2/N+2\pi i t k_2 x/N}G_N(x+tk_1).
$$
Use the periodized Gaussian at its real argument, keeping $x$ in its fixed centered representatives. This interpolation is not claimed to be a torus quantum action for nonintegral labels. Taylor to second order at zero gives vector coefficients polynomial of total degrees $0,1,2$ in $k$. Its third derivative has discrete $\ell^2$ norm $\le C(|k|/\sqrt N)^3$ uniformly along $[0,1]$. Explicitly $c_N\asymp N^{-1/4}$, and for $0\le u\le3$, $0\le v\le3$, $|s|\le\sqrt N$ one has
$$
 \big\|(|x|/\sqrt N)^v G_N^{(u)}(x+s)\big\|_{\ell^2(x)}\le C_{u,v}N^{-u/2} .
$$
Indeed each differentiated Gaussian is $N^{-u/2}$ times a fixed polynomial in $(x+s+lN)/\sqrt N$ times that Gaussian. For the central term $|x|/\sqrt N\le1+|x+s|/\sqrt N$; the translated Gaussian moment sum is $O(\sqrt N)$ before normalization, uniformly by summing unit-width shells in the scaled coordinate. The noncentral lifts for centered $x$ and $|s|\le\sqrt N$ are exponentially small even with the displayed polynomial factors, after adjusting constants for finitely many small $N$. The phase derivative costs $O(|k_2|(|x|+|k_1|)/N)$ and the second phase derivative costs $O(|k|^2/N)$, proving the third-derivative estimate. For $|k|>\sqrt N$ unitarity at integer $k$ and the same Taylor coefficient bounds at zero ($C(|k|/\sqrt N)^j$ for $j=0,1,2$) bound the Taylor residual by $C(|k|/\sqrt N)^3$ as well. Multiply by $\widehat f(k)$ and sum absolutely: all Taylor polynomial terms vanish by the specified jets of $f$. Exact Weyl translation proves (4) at any grid point. Ordinary alias signs are retained throughout. For smooth symbols the frequency sum in (4) is controlled by one fixed $C^s$-norm.

## 2. A cubic observability estimate for a true word, including the first Moyal cancellation

Adjoin the extra terminal Weyl readout to the true word at no derivative cost; write the resulting quantum word as $Y$ and its actual classical transformation as $g$. Primitive Weyl observables $F=\mathrm{Op}_N f$, $f=e_{(1,0)}$ or $e_{(0,1)}$, are unitary. By finite-length fixed-kick ordinary Weyl Egorov, uniformly over all translations,
$$
 \|Y^*FY-\mathrm{Op}_N(f\circ g)\|_{op}\le C N^{-2} e^{Cm}.                 \tag{5}
$$
For each single date the cubic sine remainder times weighted third Fourier absolute sums gives $O(N^{-2}\|f\|_{C^s})$ for a fixed sufficiently large $s$; bare metaplectics and Weyl translations implement their actual affine actions exactly. Each pullback on that one fixed $C^s$ norm has a common finite bound, hence telescope $m$ such comparisons to get (5). This is the native ordinary-Egorov convention of TRACE1932 and TRACE2043; using a raw quadratic alias as if it were the ordinary principal symbol would not suffice.

With $z$ a packet center and $c_z=f(gz)$ put $u=f\circ g-c_z$. One has
$$
 \|(Y^*F Y-c_z)^3-\mathrm{Op}_N(u^3)\|\le C e^{Cm}N^{-2} .                \tag{6}
$$
In fact the first-order Weyl product correction for smooth symbols $u,v$ is a fixed constant times $N^{-1}\{u,v\}$, with remainder $O(N^{-2}\|u\|_{C^s}\|v\|_{C^s})$. This is just the Taylor remainder for the elementary phase $e^{\pi i\omega(k,l)/N}$ summed against Fourier coefficients before finite aliasing. Both $\{u,u\}=0$ AND $\{u^2,u\}=0$, valid for complex $u$, so the square and then the cube have $O(N^{-2})$ rather than merely $O(N^{-1})$ ordering error. The growing smooth constants and the few operator norm factors in cubing are bounded by $C e^{Cm}$ by increasing fixed $C$. The symbol $u^3$ vanishes with its first two jets at $z$, with fixed-$s$ norm at most $C e^{Cm}$. Thus (4)--(6) prove
$$
 \|(F-f(gz))^3 YG_z\|\le C e^{Cm} N^{-3/2},\qquad
 \|(F-f(z))^3G_z\|\le C N^{-3/2} .                                     \tag{7}
$$
The second inequality follows by the same calculation with the identity map. Use the spectral projections of the normal $F$ cutting at $|F-f(z)|=|f(gz)-f(z)|/2$. In the far sector the first input packet is small by (7), in the near sector the output packet is small by (7) for its own center, by the triangle inequality between the two complex centers. Choosing the primitive coordinate giving the larger circle chord proves for $r(z)=\operatorname{dist}(g(z),z)$ on the phase torus
$$
 |\langle G_z,YG_z\rangle|\le\min\{1, C e^{Cm} N^{-3/2} r(z)^{-3}\}.  \tag{8}
$$
At $r(z)=0$ use the trivial unit bound. These are cubic state norms, not unproved pointwise propagation of a Gaussian through a nonlinear kick. Using only quadratic moments in (8) would give a spurious two-dimensional logarithmic loss.

## 3. Uniform return area by the classical displacement covering

In the eigenbasis of the native bare hyperbolic matrix $S$ (or $S^{-1}$ with the unstable direction first) its eigenvalues are $\lambda_0=3+2\sqrt2$ and $\lambda_0^{-1}$. On one genuine date including translations, the actual classical derivative is uniformly within $1/10$ entrywise of $\operatorname{diag}(\lambda_0,\lambda_0^{-1})$ in that basis. To verify the margin, the literal transformed compact kick has bounded second derivatives (even the loose bound $10^8$ for the first derivative of its Hamiltonian vector field follows from the native finite Fourier mass $<4$ and frequencies $\le9$ in the adapted coordinates). Its flow and inverse have derivative within $e^{10^8|\tau|}-1$ of identity there; fixed native coordinate and eigenbasis changes plus the single bare factor have bounded norm (even $10^6$ is more than needed). This is far smaller than $1/10$ at $\tau=10^{-80}$. Native common translations, even chosen afresh at every date or at the terminal readout, have identity derivative. The positive cone $x>0,|y|\le x/2$ is mapped strictly within itself, the $x$-component expanding by at least five. Each product derivative $Dg(z)$ acts on the compact slope interval with a fixed slope by the intermediate value theorem. It has a positive eigenvalue $\lambda\ge5^m$ on that eigenline and, by area preservation, the other eigenvalue $1/\lambda$. Thus
$$
 |\det(Dg(z)-I)|=\lambda+\lambda^{-1}-2\ge(1-1/5)^2 5^m .
$$
The smooth torus displacement $z\mapsto g(z)-z$ is everywhere a local diffeomorphism and hence a finite covering. Its unsigned sheet number is $|\det(S^m-I)|=\lambda_0^m+\lambda_0^{-m}-2\le\lambda_0^m$: this is its action on top homology, since translations and Hamiltonian kicks are homotopic to identity and the sign of the Jacobian is constant. By ordinary change of variables, for every torus ball of radius $R$ one has
$$
 \operatorname{area}\{z:\operatorname{dist}(g(z)-z,y)\le R\}
             \le C(\lambda_0/5)^m R^2                                                \tag{9}
$$
uniformly in $y$, with the cap by one understood. In particular this is not an assumption of independent classical endpoints. The same proof works for any compact smooth family of quantized area-preserving two-torus diffeomorphisms with uniformly bounded one-step ordinary Egorov as in (5), shared strictly expanding positive cone, bounded homology, and uniformly bounded fixed-derivative pullbacks: replace the native constants by the cone constants and exponential degree bound. For this general statement the cone is taken in a fixed global linear coordinate frame, as above.

For $m\le c\log N$ with $c>0$ sufficiently small, the Lipschitz norm of $z\mapsto g(z)-z$ divided by $N$ is $\le C/\sqrt N$ since $\operatorname{Lip}(g)\le C_0^m$. Each gridpoint cell has diameter $O(1/N)$. Hence the grid fraction with $r(z)\le R$ is $\le C e^{Cm} R^2$ for all $R\ge N^{-1/2}$ by enlarging the target radius by $C/\sqrt N$ in (9). Average (8) using the exact state twirl. The innermost $r\le N^{-1/2}$ costs $C e^{Cm}/N$. On the shell $2^j N^{-1/2}<r\le2^{j+1}N^{-1/2}$ the bound is at most
$$
              C e^{Cm} 2^{-3j}\, e^{Cm}\,2^{2j}/N .
$$
Their sum is geometric, proving (1). Orthonormality of the Weyl basis in normalized Hilbert--Schmidt norm now gives (2) exactly. No differentiability or faithfulness of the mark schedule is needed, only that each actual date has the specified positive forward dynamic; arbitrary mixed products with inverse forward maps need not preserve the cone and are not covered.

## 4. Actual period spectra and exact capacity, including the prescribed original unitary

The $k$th power of $Q_N$ contains exactly $kp$ genuine forward dates. From (1) with zero readout, decreasing the fixed $a>0$ if necessary gives $|\mathrm{tr}_N Q_N^k|\le C N^{-1/2}$ for every $1\le k\le L$. Let $\mu$ be the true empirical eigenangle probability. Every mean-one positive trigonometric kernel of bandwidth at most $L$ convolves it to within $O(LN^{-1/2})$ of one in supremum norm, by the finite Fourier sum. Since the usual Fejér kernel of order $\asymp L$ is $\ge cL$ on $[-c/L,c/L]$, this gives the arc upper bound $\mu(I)\le C(|I|+1/L)$ by covering $I$, including endpoint atoms. Use the normalized square of a Fejér kernel of degree $\le L/2$: it is bandwidth $\le L$, mass one, and has first absolute circular moment $O(1/L)$ via its envelope $C L(1+L|s|)^{-4}$. The indicator difference of $I$ and $I+s$ lies in two arcs of length $|s|$ near the endpoints. Integrating their preceding cap against this kernel gives
$$
              |\mu(I)-|I||\le C(1/L+L N^{-1/2})=O(1/L).
$$
Here $L\le C\log N$; the error is truly $O(1/L)$, not a claim that the atomic spectral measure is close in total variation.

For (3) use the alternating-spectrum layer construction of the exact-full-capacity companion (SHA 991979d9…). Put $P=H+1$, $T=P\lfloor\sqrt L\rfloor$. Every one of $T$ equal angular bins contains at least $N/T-CN/L$ original eigenvectors. Avoid endpoints by one common translation, take the rotation-class minimum with the cap $\lfloor N/T\rfloor$, and apply that finite lemma's rank bound $Pr\ge M-PH\lfloor N/T\rfloor$. The dropped fraction $1-M/N$ is at most $C T/L+T/N$ by the uniform discrepancy. The further physical fraction $PH/T$ is $O(H/\sqrt L)$, proving (3). For $H\log(2H)=o(L)$ the older direct positive trigonometric cardinal quadrature on $2H+1$ interleaved sorted phases has operator error $O(H\log(2H)/L)=o(1)$ in its row-sum inversion, giving actual exact rank $\lfloor N/(2H+1)\rfloor$. For $H=o(L)$ the same companion's $H+1$-cycle comparison synthesis differs from an exact isometry by $O(e^{CH/L}-1)=o(1)$ in operator norm at full possible rank; this last prepared register is only approximate.

Finally $|\mathrm{tr}_N Q_N^k|^2$ are the nonnegative Fourier coefficients of $\mu*\widetilde\mu$, with bounded initial sum over $k\le L$ by the prefix above. The tracial specialization of the translated Fejér/multiplicative sampling argument in the stride histogram proof therefore gives $\mathbb E_d\sum_{k\le M}|\mathrm{tr}_N Q_N^{kd}|^2\le C M L^{-1+1/q+o(1/q)}$ for $M\le L$, uniformly over the prescribed stride interval. The exact-full-capacity companion applies with this $L$, giving the high-stride conclusion. This last step estimates high powers of a single repeated deterministic monodromy statistically over strides, not a freely changing history at every future stride. None of the forward spreading, discrepancy or exact capacity conclusions gives the physical signed $-4/3$ or the local Sine-two law.
