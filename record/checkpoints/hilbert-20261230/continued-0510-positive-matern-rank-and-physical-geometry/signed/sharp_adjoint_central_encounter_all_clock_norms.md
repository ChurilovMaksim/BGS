# The exact clock-norm price of sparse synchronous encounters for genuine adjoint propagators

Let $w(x)=16(1-4|x-3/2|)_+^2$. For a doubled propagator $K=U\otimes\bar U$, select $r$ synchronous coordinate-pair vertices, let $P$ project onto them and let $Q=I-P$. At zero generator charge with the unrestricted additional record write the once-counted hit profile
\[
 c_m=\frac{w(m/N)}{N^2}
       \big(\operatorname{Tr}K^m-\operatorname{Tr}(QK)^m\big).
\]
The true native sparse-fiber bound proves $\|c\|_2,\ \sup_\theta|\sum c_m e^{im\theta}|\le C r/N$ even for arbitrary fixed-shape shrinking or exact charges and a fixed character of an arbitrary record. Hence, for $1\le p\le\infty$,
\[
           \|c\|_p\le \frac{Cr}{N}\,N^{(1/p-1/2)_+}.                 \tag{1}
\]
For $p<2$ this uses the $O(N)$ active clock dates, not independence of them.

**One sharp family for every clock norm.** For every sufficiently large $N$ and every $1\le r\le N/6$, there exists a unitary $U$ of dimension exactly $N$ with *simple spectrum*, and $r$ synchronous pair vertices, for which on the exact central charge the reverse of (1) holds up to a universal positive constant **simultaneously for all** $p$. Moreover
\[
   \sup_\theta\left|\sum_m c_m e^{im\theta}\right|\asymp r/N,\qquad
   \sum_m|c_m|\asymp r/\sqrt N,\qquad
   \max_m|c_m|\asymp r/N.                                          \tag{2}
\]
This is a comparator within the genuine doubled *adjoint* class, including the native canonical weights; not an arbitrary $N^2$-dimensional contraction. The generator can be zero, so its exact zero-charge gate is identically one. This does not claim optimality on the one specified chaotic propagator, on nontrivially stratified generator charges, or in one selected *complete* occupation table.

**One port, and how to realize its positive spectral mass.** Take $L=\lfloor4N/5\rfloor$, $k=\lfloor3N/4\rfloor$, and let $J$ be the largest power of two at most $N/64$. Thus $N/128<J\le N/64$. Let $R_J(z)=\sum_{j=0}^{J-1}\epsilon_j z^j$ be a polynomial with signs $\pm1$ and $\|R_J\|_\infty\le\sqrt{2J}$ on the unit circle. The usual [Rudin–Shapiro recursion](https://doi.org/10.2307/2033608), starting at the pair $(1,1)$ and replacing $(A,B)$ by $(A+z^jB,A-z^jB)$ at doubling length $j$, proves this bound immediately by summing the two squared moduli. Define
\[
 C(z)=\alpha(z^k+z^{L-k}),\quad
 S(z)=z^{k+1}R_J(z),\quad
 T(z)=\frac{\beta}{\sqrt J}\big(S(z)+z^L S(1/z)\big),\quad
 P_0=C+T,\qquad \alpha=2^{-12},\quad\beta=\alpha/64 .
\]
All exponents belong to $\{1,\ldots,L-1\}$ for large $N$, and $\eta=\|P_0\|_\infty\le2\alpha+2\sqrt2\,\beta<3\alpha$. At each $L$-th root $\zeta_j$ the value $P_0(\zeta_j^{-1})$ is real by the reflected real coefficients. The numbers $\mu_j=(1+P_0(\zeta_j^{-1}))/L$ are therefore strictly positive and sum to one. Choose a unitary $U_0$ with the $L$ distinct roots as eigenvalues and a coordinate vector $e$ of spectral masses $\mu_j$: in the eigenbasis take $e=(\sqrt{\mu_j})_j$ and then rotate this vector to the coordinate vector. Finite root orthogonality gives the exact Cauchy transform
\[
          g(z)=\langle e,(I-zU_0)^{-1}e\rangle
                    =\frac{1+P_0(z)}{1-z^L},\qquad |z|<1 .
\]
For $Q_e=I-ee^*$ the cofactor identity $\det(I-zQ_eU_0)/\det(I-zU_0)=g(z)$ gives, by formal logarithmic differentiation,
\[
        \Delta_m=\operatorname{Tr}U_0^m-\operatorname{Tr}(Q_eU_0)^m
                              =m[z^m]\log g(z).                     \tag{3}
\]
The logarithm is normalized to zero at zero. Positivity of the discrete spectral masses, not just an abstract analytic sequence, is important here.

**The mass in a full block of physical dates.** In $\mathcal I=\{2k+1,\ldots,2k+J\}$ we have $m>L$ and this block contains no multiple of $L$. For large $N$, all its weights satisfy $w(m/N)>8$. The linear part of $\log(1+P_0)$ vanishes on this block. In $-P_0^2/2=-C^2/2-CT-T^2/2$ the pure carrier has no coefficient there; among the carrier–signal products the only contributor is $-\alpha\beta z^{2k+1}R_J(z)/\sqrt J$. Indeed the other copies lie near $L$ or $2(L-k)$ rather than $2k$. We retain $-T^2/2$ and every higher term as an error $E$, using the normalized circle $H^2$ norm:
\[
 \|E\|_2\le4\beta^2+\frac{\eta^3}{3(1-\eta)}
          \le4\beta^2+10\alpha^3<\alpha\beta/2 .
\]
By Parseval the coefficient errors on $\mathcal I$ therefore have $\ell^1$ norm at most $\sqrt J\,\alpha\beta/2$. All leading signed coefficients have modulus $\alpha\beta/\sqrt J$. Consequently
\[
             \sum_{m\in\mathcal I}|[z^m]\log g(z)|
                      \ge (\alpha\beta/2)\sqrt J.                   \tag{4}
\]
Independently, at the isolated clock $2L$ the denominator contributes exactly $1/2$ to the log coefficient; the numerator costs at most $-\log(1-\eta)<1/4$. Hence $|[z^{2L}]\log g|\ge1/4$. The original tent is bounded below there as $2L/N\to8/5$. The diffuse block and the isolated clock are present in the *same* unitary.

**Lifting to distinct eigenphases and genuine synchronous pairs.** Extend $U_0$ by $r$ mutually orthogonal coordinate eigenstates $f_t$ with pairwise distinct phases $\gamma_t=t/(rN^2)$, $1\le t\le r$, and fill the remaining dimension by other distinct eigenvalues not already used. No $e^{i\gamma_t}$ is an $L$-th root. Use precisely the pairs $(e,f_t)$ as the $r$ ports. The subspaces corresponding to the second index $f_t$ and first index in the active $L$-space reduce $U\otimes\bar U$ and the port projection. All other sectors cancel in the trace difference. Their scalar phase factors satisfy $|\sum_t e^{-im\gamma_t}|\ge r/2$ throughout our window, since $m\le7N/4$. Exactly,
\[
      c_m=\frac{w(m/N)}{N^2}\left(\sum_{t=1}^r e^{-im\gamma_t}\right)
                                                          \Delta_m .
\]
Equations (3)–(4) give the lower bound in (2) for the absolute sum; the isolated date gives the pointwise lower bound. On $O(N)$ dates the former forces $\|c\|_p\ge c r N^{1/p-3/2}$ for $1\le p\le2$ by Hölder, with a universal constant. The latter forces $\|c\|_p\ge c r/N$ for every $p\ge2$, and the modulated supremum is at least the largest coefficient by Fourier inversion. This proves all assertions. A common prescribed diagonal scalar generator gives the same exact charge; one can also place a nonconstant generator on unused decoupled coordinates without changing the selected hits.

Thus $r=o(\sqrt N)$ is the best universal threshold to erase the *sum of absolute per-clock* central hit subtotals in this class, whereas $r=o(N)$ is enough before taking the absolute value after the signed clock sum. At $r\asymp\sqrt N$ the former can stay of order one while the latter is $O(N^{-1/2})$. In particular no argument using only genuine adjoint structure, simple spectrum and port rank can close this gap. Precisely which cancellations are additional for the fixed nonlinear map remains open. This sharpness construction supplements, and does not replace, the physical sparse-fiber excision or TRACE-1216's unfiltered rank estimate.
