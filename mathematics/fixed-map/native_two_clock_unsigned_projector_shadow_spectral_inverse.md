# Two Heisenberg dates and unsigned isotropic rank-one responses recover the full native spectrum

Use the literal unitary $U=e^{itA_{41^n}}M_{41^n}$ and $N=41^n$, $t\ne0$ real algebraic (especially $10^{-80}N$). At any chosen positive integer date $m$ read its unperturbed $I_m=|\operatorname{Tr}U^m|^2$. For a unit vector $v$ Haar-uniform on the complex unit sphere, consider the single **unsigned, real, scalar** first variation
\[
  Y_m(v)=\left|\left.\frac{d}{ds}
      \left|\operatorname{Tr}\big[(e^{isvv^*}U)^m\big]\right|^2
                      \right|_{s=0}\right|.
\]
Neither the complex trace nor an eigenstate, a label, a per-probe sign, or a perturbation of a specified eigenangle is observed. At each date take only $I_m$ and the even moments $\mathbb E_v Y_m^{2j}$ for $1\le j\le N+\lfloor N/2\rfloor$ (exact data).

**Theorem.** A single such list recovers the unordered entire spectrum of $U^m$ up to common rotation and reflection, uniquely among *all* $N$-dimensional unitary competitors. From the lists at two positive dates $m,h$ one recovers the spectrum of $U^{\gcd(m,h)}$ up to the same ambiguities. In particular any two **consecutive true Heisenberg dates**, e.g. $\lfloor 3N/2\rfloor,\lfloor 3N/2\rfloor+1$, recover the spectrum of $U$ up to rotation/reflection. The probes at the two dates need not be shared or matched; only their unsigned marginal moments enter. Every unperturbed power intensity, in particular the full canonical energy, is consequently determined. This is a finite-dimensional inverse and a kick-sensitive diagnostic, not precision or sample-complexity bounds, an evaluation of those moments, a derivation of the asymptotic energy, or a proof of BGS. The two dates require a law of rank-one *responses*, not just two unperturbed numbers.

## The physical no-cancellation certificate

Let $x_i$ be the true eigenvalues and $p=\sum_i x_i^m$. Define $c_i=\operatorname{Re}(\bar p x_i^m)$ and
\[
       g_i=-2m\operatorname{Im}(\bar p x_i^m).
\]
Cyclicity gives the derivative before taking absolute values as $\sum g_i|\langle v,e_i\rangle|^2$ in any orthonormal eigenbasis; this follows by differentiating each of the $m$ factors at zero and taking $2\operatorname{Re}(\bar p\, i m\langle v,U^m v\rangle)$. In particular $\sum g_i=0,\ \sum c_i=|p|^2$.

1. For the actual pin, $g_i$ have no linear relation over the algebraic numbers except multiples of $\sum_i g_i=0$. This is the scalar, single-clock tangent assertion of *The unmarked native intensity map*, since $g_i=\partial_{\theta_i}I_m$ in radians. Equivalently, test nonconstant algebraic weights $b_i$ by analytically continuing $\sum_{i,j}(b_i-b_j)(z_i/z_j)^m$; among edges with nonzero coefficient the largest slope is strictly positive and unique by opposite orientations and TRACE1354, for every labeling; the common symmetrization and Lindemann--Weierstrass argument applies. Thus $p\ne0$, every $g_i\ne0$, the $|g_i|$ are pairwise distinct ($N\ge3$), and no proper nonempty subset of the $g_i$ sums to zero.
2. Every nonempty subset of the $c_i$ has nonzero sum. In fact for any nonzero algebraic vector $b$, $\sum b_i c_i$ is transcendental. Continue twice the weighted sum to $2\sum_i b_i+\sum_{i\ne j}(b_i+b_j)(z_i/z_j)^m$. If every pair sum vanished, three distinct indices would force every $b_i=0$. For any permutation of the branch labels the surviving edges occur in both orientations, with a unique highest positive slope on the physical imaginary-time ray. Subtracting any fixed algebraic constant therefore still gives an expression with a unique nonzero growing term. Symmetric product over labelings, determinant clearing and Lindemann--Weierstrass as in the companion theorem prove the assertion at the literal pin. In particular all eligible cosines below are nonzero. These are native arithmetic facts; they need not hold for general unitary comparators.

## Even moments of a single shadow

Write $h_j(g)$ and $e_j(g)$ for complete homogeneous and elementary symmetric functions ($h_0=e_0=1$). The squared complex Haar coordinates have the Dirichlet$(1,\ldots,1)$ law (normalize independent complex Gaussian coordinates). For nonnegative integers $\alpha_i$ of total degree $k$, their monomial moment is $(N-1)!\prod_i\alpha_i!/(N+k-1)!$ by the simplex integral. Multinomial expansion gives
\[
       h_{2j}(g)=\binom{N+2j-1}{2j}\,\mathbb E Y_m^{2j}.
\]
This numerical-shadow moment identity is classical; cf. Dunkl, Gawron, Holbrook, Puchała and Życzkowski, *Numerical shadows: measures and densities on the numerical range*, Linear Algebra Appl. 434 (2011), 2042–2080, [arXiv:1010.4189](https://arxiv.org/abs/1010.4189). Here use the *even* part only, with sign information entirely missing:
\[
    \sum_{j\ge0} h_{2j}(g)u^j
        =\frac{\sum_{j=0}^{\lfloor N/2\rfloor} e_{2j}(g)u^j}
               {\prod_{i=1}^{N}(1-g_i^2u)} .                         \tag{1}
\]
Indeed average $\prod(1\mp g_i\sqrt u)^{-1}$ over the two signs. For the true pin the denominator is reduced and has degree $N$: at $u=g_i^{-2}$ evaluate the averaged numerator before symmetrizing, namely $\tfrac12[\prod(1+g_j/g_i)+\prod(1-g_j/g_i)]\ne0$, since the second product vanishes and the first has no vanishing factor. This is exactly where the absence of opposite or zero actual gradient atoms enters.

Two rational functions of the form (1) with identical first $N+\lfloor N/2\rfloor$ nonconstant coefficients and constant 1 coincide: their cross difference has degree at most $N+\lfloor N/2\rfloor$ and vanishes through that order. This argument also covers nonsimple, zero or paired competitor atoms without assuming any noncancellation on the competitor side. The true reduced denominator then forces the competitor's denominator, of degree at most $N$ and constant term 1, to coincide, and gives all distinct actual magnitudes $|g_i|$. This step can be realized by rational coefficient interpolation, not requiring a continuum of observed values.

## The two independent sign completions

Index the recovered magnitudes in any order. Of the choices $\epsilon_i|g_i|$, exactly two have sum zero: starting with the true signs, another choice flips a subset of atoms and that subset would have to sum to zero. By the certificate the only possibilities are no flip and full flip. Now $|p|=\sqrt{I_m}>0$. Relative to the (unknown) phase of $p$, the imaginary parts of the unit numbers $u_i=\bar p x_i^m/|p|$ are $-g_i/(2m |p|)$, now known up to simultaneous sign. Their real parts have known absolute values, are all nonzero, and sum to $|p|$. A different real sign choice with the same sum would flip a nonempty subset whose true real parts summed to zero, excluded by property 2. Thus precisely the true real signs work, also if all imaginary signs are reversed. The recovered sets are just $\{u_i\}$ and $\{\bar u_i\}$. This establishes the assertion for one date, including against arbitrary competitors using the preceding rational degree argument. No conditioning or uniform gap between these (finite) subset sums is asserted.

## Matching two unordered lists without labels or joint probes

Suppose an arbitrary candidate multiset $Z'$ matches both lists for the actual $Z$. There are rotations $a,b$ and signs $\epsilon,\delta\in\{+1,-1\}$ with $(Z')^m=aZ^{\epsilon m}$, $(Z')^h=bZ^{\delta h}$, using multiset powers. For the true $Z$, TRACE1387 gives that ratios of unequal two-element products are transcendental. Consequently $Z^\ell$ for every $\ell>0$ has distinct points and no nonidentity rotational symmetry: a permutation induced by a rotation forces that rotation to be torsion, and a quotient of two distinct true points cannot become torsion. Nor can $Z^\ell$ admit reflection-rotation symmetry. Such a symmetry would give a permutation for which $(x_ix_{\sigma(i)})^\ell$ is constant over all labels; two different unordered pairs of indices cannot yield the same powered product. At least two pairs must be different since $N\ge3$.

Raise both lists to the common date $mh$. Reflection exclusion forces $\epsilon=\delta$. Absence of rotational symmetry then forces $a^h=b^m$ (the common support is fixed, not merely congruent after this comparison). Every atom of $(Z')^{mh}$ determines a **unique** parent label in the true $Z^{\epsilon mh}$ up to this common rotation, so both powered lists use the *same* permutation. For Bezout integers $A,B$ with $Am+Bh=d=\gcd(m,h)$, the matched atoms give $(x'_i)^d=a^A b^B x_{\sigma(i)}^{\epsilon d}$ after the common relabeling. Conversely common rotation/reflection leaves the unsigned marginal data unchanged. If $d>1$, independent $d$th roots of unity attached to the original phases do not affect either powered list or its scalar shadow law; thus no finer root choice can in general be globally identified with these data. For $m=1$ no second date is needed.

**Scope and controls.** At the bare cat map eigenphase multiplicities force many coincident or opposite absolute gradient knots or zero trace, so the exact full degree-$N$ signature in (1) cannot be duplicated by the bare map. This is an algebraic/finite distinction on actual Heisenberg dates, not a lower bound uniform in $N$ on any individual response moment. The older global inverse (TRACE386) uses quadratic-size consecutive *unperturbed* intensity lists; the measured data here are different. The probability concerns the auxiliary isotropic probe only. It is not a change to the original spectral origin or a statement that the absolute response of an arbitrary single vector suffices.
