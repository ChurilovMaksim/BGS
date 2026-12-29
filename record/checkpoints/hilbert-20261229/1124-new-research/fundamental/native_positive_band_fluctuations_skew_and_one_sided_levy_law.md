# Positive jump rigidity, exact limiting right tail, and a positive skew test for Gaussian band noise

This companion uses the complete aggregate-band fluctuation theorem 762e7cdf and the complex waveform/no-site-spike bound 7a9c8dba. Keep the unaltered positive W6 weight, the same native short probe, and the notation $Z_N,C,J,l,d,s$. Assume only $M_N=o(N)$, which is already known for the literal tower. Put $\eta_N=(M_N/N)^{1/4}+N^{-1/10}$. No upper bound on the central physical pin is assumed and none is proved by this shape theorem.

**Positive cumulants.** For every fixed integer $k\ge3$, the true standardized band fluctuation satisfies
\[
 \kappa_k(Z_N)=\frac{2^{k-1}(k-1)!\operatorname{Tr}C^k+
                  2^{k-3}k!\,l^{\mathsf T}C^{k-2}l}{s^k}
                       +O_k(\eta_N).                                   \tag{1}
\]
Both displayed terms are nonnegative, **including at odd orders**. In particular Gaussian convergence along a specified sequence is equivalent to the vanishing of the third cumulant (equivalently of the third moment, since the true mean differs from zero by superpolynomial error). The physical skew witness is
\[
          \frac{8\operatorname{Tr}C^3+6l^{\mathsf T}Cl}{s^3}.          \tag{2}
\]
This is a nonnegative spectral observable, not a cancellation assumed to be small. Finite-$N$ skew need not itself be nonnegative from the stated approximation.

**Proof.** From $P=A/T\le C_0 B_N$, $B_N\le C_0(s/T)^2$, and $B_N\le C_0 NM_N$ in 7a9c8dba,
\[
 \|C/s-J/s\|_{\rm op}\le(N\mu+|d|)/s
   \le C_0\{P/(N(s/T))+1/(s/T)\}\le C_0\{\sqrt{M_N/N}+N^{-1/2}\}.
\]
The sum of squared entries of $C/T$ is $O(B_N)$ by the displacement-shell bound. Thus $C/s,J/s$ have bounded Frobenius and operator norms and $l/s$ has norm at most one. Every nonvanishing limiting quadratic eigenvalue is therefore **positive**, not negative. The subtraction of the scalar and of the diagonal normalized fluctuations cannot leave a negative isolated eigenvalue.

The site-by-site comparison from 7a9c8dba transfers every fixed moment of the centered numerator $Q/s$ to the full Gaussian quadratic expression at cost $O_k(\eta_N)$. In detail, in the expansion of a $k$-th power around the polynomial with the current site removed, terms of order 0,1,2 cancel under the matching bivariate block moments. At order $j\ge3$ Hölder and the uniform fixed higher moment bounds for every hybrid and deleted-site value (762e7cdf, after (5)) cost $C_k u_i^{j/2}$ at a site with squared normalized influence $u_i$. Coefficient linear forms in other sites have fixed norms $O_k(\sqrt{u_i})$ by the same independent-block bound. Since $\sum_i u_i\le2$ and $\sqrt{\max u_i}=O(\eta_N)$, the sum is $O_k(\eta_N)$. For Haar the *exact* Gamma relation is
\[
 E Z_N^k=\frac{[N(N+1)(N+2)(N+3)]^{k/2}}{N(N+1)\cdots(N+2k-1)}E(Q/s)^k,
\]
since the Dirichlet proportions are independent of their total. Its fixed-$k$ prefactor is $1+O_k(N^{-1})$. The marked native law has the same moments up to $O_k(N^{-\infty})$ by fixed-design comparison and the established lower bound on $s$. Cumulants are fixed polynomials in the first $k$ uniformly bounded moments, so have the same quantitative comparison. This quantitative moment statement does not require a growing-order design.

For one normal mode $\lambda(G^2-1)+aG$ its centered log moment generator is $-z\lambda-\tfrac12\log(1-2\lambda z)+a^2z^2/[2(1-2\lambda z)]$. At order $k\ge3$ the independent Gaussian dust contributes zero; the coefficient times $k!$ is $2^{k-1}(k-1)!\lambda^k+2^{k-3}k!\lambda^{k-2}a^2$. Summing gives (1) with $J$ in place of $C$. Replace $J/s$ by $C/s$ using the displayed operator bound. For the trace use telescoping; besides the difference there are $k-1\ge2$ factors, two bounded in Frobenius norm and the rest in operator norm. The quadratic form uses ordinary operator submultiplicativity. This proves (1). Gaussian convergence implies skew tends to zero by uniform higher moments. Conversely $C\ge0$ and $\operatorname{Tr}(C/s)^3\ge\|C/s\|_{\rm op}^3$; if skew vanishes, (1) and the displayed operator comparison force $\|J\|_{\rm op}/s\to0$. The no-site-spike theorem and the Gaussian criterion of 762e7cdf conclude. The logic applies to every subsequence of the prescribed native map.

## A one-sided infinitely divisible law for every subsequential limit

Every subsequential law is that of $Z=\sigma G_0+\sum_{k}[\lambda_k(G_k^2-1)+a_k G_k]$, with independent standard Gaussians, **all** $\lambda_k>0$ (zero modes are absorbed in $\sigma G_0$), and $\sigma^2+\sum_k(2\lambda_k^2+a_k^2)=1$. This follows by the eigenmode and Gaussian-dust limiting argument of 762e7cdf applied to the full Gaussian surrogate, with positivity by the preceding spectral comparison. All the upper bounds concern scalar laws; no convergence of eigenvectors in a common cross-dimensional basis is needed.

In particular the law is infinitely divisible with no negative jumps. In the compensated convention $e^{itx}-1-itx$, its independent-jump measure is
\[
       \nu(dx)=\mathbf1_{x>0}\sum_k e^{-x/(2\lambda_k)}
             \left[\frac1{2x}+\frac{a_k^2}{16\lambda_k^3}\right]dx.     \tag{3}
\]
To verify this without any classification assumption, the centered central-square summand has the logarithm obtained by integrating the first density (differentiate once in $t$, or use the elementary exponential integral). The second density is that of a compound Poisson variable of rate $a_k^2/(8\lambda_k^2)$ with exponential jumps of mean $2\lambda_k$, centered by its mean. Its compensated transform is precisely the remaining $a_k^2 (it)^2/[2(1-2it\lambda_k)]$. Thus the sum of those two compensated log transforms equals the single-mode log above, even though its linear and square coordinates are not independent in the original Gaussian representation. The second moment of (3) is $\sum_k(2\lambda_k^2+a_k^2)<\infty$, so compensation and the full independent sum are valid. A Gaussian remainder of variance $\sigma^2$ is allowed; the laws themselves are not constrained to have nonnegative support.

There is a universal sub-Gaussian *lower* tail: for every such limit and every $u\ge0$,
\[
                       \Pr(Z\le-u)\le e^{-u^2/2}.                         \tag{4}
\]
Indeed for $t\ge0$, $x-\log(1+x)\le x^2/2$ bounds the centered-square part of the one-mode log Laplace transform by $t^2\lambda^2$ at $x=2t\lambda$, and the linear contribution by $t^2a^2/2$. Multiply over independent finite partial sums and use Fatou after $L^2$ convergence (or the explicit transform): $E e^{-tZ}\le e^{t^2/2}$. Optimize Chernoff. On any non-Gaussian limit let $\lambda_* =\max_k\lambda_k>0$, attained by square summability. In contrast, the *upper* tail has the exact exponential slope
\[
       \lim_{u\to\infty}\frac{-\log\Pr(Z>u)}u=\frac1{2\lambda_*}.          \tag{5}
\]
For any $0<t<1/(2\lambda_*)$ the log moment sum is finite by square summability and denominators uniformly away from zero, giving the lower bound on the slope. For the reverse bound retain one maximizing mode, restrict the independent rest to a half-line $[-A,\infty)$ of positive probability, and complete the square in the retained Gaussian. The elementary normal tail then has slope $1/(2\lambda_*)$, unchanged by its finite shift or its noncentrality. Statements (3)–(5) are about limit laws; no uniform finite-$N$ tail bound at thresholds growing with $N$ is claimed. They distinguish actual deterministic-spectral band fluctuations from arbitrary signed quadratic chaos without proving a deterministic mean.
