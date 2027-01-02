# Exact scalar soft-return comparator: why natural L¹ and coefficient caps do not settle L²

This is an abstract finite-matrix frontier, not a counterexample to the literal fixed BGS model. It retains all general soft Schur algebra and its relative averaging premise, but not the native local phase-space aperture construction.

Let U be any N-dimensional unitary and $C=aI$ for $0<a<1$, $r=Na$. The exact soft return is
$$S(z)=a zU[I-(1-a)zU]^{-1}=s_a(zU),\qquad s_a(z)=\frac{az}{1-(1-a)z}.$$
Hence for every positive integer k,
$$\operatorname{Tr}S(z)^k=\sum_{m\ge k} \binom{m-1}{k-1}a^k(1-a)^{m-k}z^m p_m,\qquad p_m=\operatorname{Tr}U^m,$$
and normalized Haar Parseval at the same common origin gives the exact identity
$$E_\Theta|\operatorname{Tr}S(e^{-i\Theta})^k|^2
=\sum_{m\ge k}\left[\binom{m-1}{k-1}a^k(1-a)^{m-k}\right]^2|p_m|^2.\tag{1}$$
Thus the scalar return L² is precisely a squared negative-binomial weighted original form factor, centered at m=k/a with width $\sqrt{k(1-a)}/a$. This is an exact comparator, not an assertion that the native nonconstant aperture may be replaced by a scalar in high powers. In the actual soft-return relative-Gram approximation, known o(1) errors in the reciprocal variable at scale $\sqrt r$ can create angle error o($r^{-1/2}$) but high powers k~r amplify it by $\sqrt r$; they do not justify (1) for the nonconstant C.

In particular take $U=I_N$ and $a=a_N\to0$, $Na\to\infty$ at the same slow rate as the moving ball. Both relative QE conditions for C and B=C(I−C) hold exactly with zero variance. The positive hard block $(I-C)U$ contracts uniformly after J comparable to 1/a, which is much smaller than log N on the admitted slow scales. The uniform complex angular cusp also holds: the scalar occupation letter has modulus $|1-a+a e^{i\theta}|$, whose squared defect is $2a(1-a)(1-\cos\theta)$, so J comparable to 1/a gives a uniform block loss proportional to $\sin^2(\theta/2)$. The exact physical occupation polynomial is $N(1-a+aw)^m$, and
$$|[w^k]N(1-a+aw)^m|\le C\sqrt{N/a}$$
for m~N and all k, with comparable lower value at the central count k≈ma by Stirling. Thus it meets (indeed saturates up to constants) the natural signed coefficient cap of 9cb55550 on the proportional windows.

For this scalar comparator,
$$|\operatorname{Tr}S(e^{-i\Theta})^k|=N|s_a(e^{-i\Theta})|^k,\qquad
|s_a(e^{i\theta})|^2=\frac{a^2}{a^2+2(1-a)(1-\cos\theta)}.$$
With $k\asymp r\to\infty$ and a→0, direct Gaussian rescaling $\theta=a u/\sqrt{k(1-a)}$ gives
$$E|\operatorname{Tr}S^k|\sim\frac{Na}{\sqrt{2\pi k(1-a)}}\asymp\sqrt r,\qquad
E|\operatorname{Tr}S^k|^2\sim\frac{N^2a}{2\sqrt{\pi k(1-a)}}\asymp N\sqrt r.$$
For rigor, on the principal angle interval the integrand is bounded by $(1+c\theta^2/a^2)^{-k/2}$ (or power -k for the square); after rescaling, dominated convergence on bounded u and direct polynomial-tail estimates outside any growing cutoff give the Gaussian integrals. These exact values show that the natural full-boundary L¹ bound of f7fe6cd5 and the natural coefficientwise square-root cap do not imply any reduced L² universality, even with exact relative QE and a strong soft cusp. The actual native local geometry and signed action dynamics exclude this trivial identity example, so it is an information frontier, not a physical counterexample or a claim that the actual signed residual cannot be evaluated.
