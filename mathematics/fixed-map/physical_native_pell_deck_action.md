# An arithmetic action test for nonzero Weyl deck classes before cancelling individual kick terms

**BGS-TRACE-503 (scoped).**

Along the exact native odd-dimensional map at \(\tau=10^{-80}\), the [large-radius cutoff](physical_native_weyl_deck_eighty_percent.md) uses coherent summation through end intervals. In contrast the present criterion controls the **absolute sum over individual ordered Lie insertion histories**, even in certain nonzero deck classes. It is weaker in the number of classes but permits arbitrary bounded microscopic masks inside those specified classes.

Write \(T=S^T,\ L=1+\sqrt2,\ \lambda=L^2\), \(u(w)=w_1+w_2/\sqrt2\), \(s(w)=w_1-w_2/\sqrt2\), \(Q(w)=u(w)s(w)\). For nonzero integral representatives set
\[
  \Gamma(w)=\sqrt{|Q(w)|/2}\,
     \frac{\cosh\!\left(\mathrm{dist}\left(\frac12\log\frac{|u(w)|}{|s(w)|},
                                    (\mathbb Z+1/2)\log L\right)\right)}
          {\cosh((\log L)/2)}.                                                         \tag{1}
\]
Let \(\varepsilon_\tau=10^6|\tau|\). If \(m/N\ge\Gamma(w)/(1-\varepsilon_\tau)+\delta\) with fixed \(\delta>0\), the mass in the class of \(w\) is \(O(e^{-c\delta N})\); the constants can be chosen uniformly after a cyclic change of root. In each compact positive Heisenberg band this applies also to the **union** of all such classes of qualifying representatives, up to harmless constants and an \(O(m)\) factor. Only finitely many reduced integer representatives can qualify on a fixed band. This is a sufficient action test, not a converse or an evaluation of the surviving return.

For example \(\Gamma(1,0)=1/\sqrt2\), \(\Gamma(0,1)=\Gamma(1,1)=1/2\), and
\(\Gamma(2,1)=(1+\sqrt2)/2\). The coarser quadratic-AM–GM criterion for the last one would give \(\sqrt{7/4}\): a band near \(m/N=5/4\) separates the two tests. For any fixed example one must also check that the class is nonzero at the actual clock; the lattice spacing in [the cap theorem](physical_native_weyl_small_deck_classes.md) ensures that for large clocks. The [sharp bare prime witnesses](physical_native_weyl_small_deck_classes.md) show that nonzero bare return requires representative quadratic norms exponentially large in time relative to \(N^2\); its absence on these bounded-action classes is not evidence that the full pinned quantum return is small.

## Asymmetric weighted columns and root covariance

Use arbitrary \(h(v)=\exp(b|s(v)|-a|u(v)|)\), \(a,b>0\). One bare step decreases the exponent by
\[
         D_{a,b}(v)=A|u(v)|+B|s(v)|,\quad
            A=(\lambda-1)a,\quad B=(1-\lambda^{-1})b .
\]
For endpoint shift \(d=Nw\) the weight loss is at most \(N[a|u(w)|+b|s(w)|]\). The absolute true Moyal column bound, with the same rising-factor proof as in [the exact null-class estimate](physical_native_weyl_null_deck_class.md), is at most \(\exp[-(1-\varepsilon_\tau)D_{a,b}(v)]\) provided the chosen anisotropy has its physical parameters in the compact range specified below. In fact fix \(\sqrt{ab}=1/128\), and write \(a=e^z/128\), \(b=e^{-z}/128\) with \(|z|\le(3/2)\log L\). Then \(\min(a,b)>1/512\), \(\max(a,b)<1/32\), a single native insertion changes \(\log h\) by at most \(9(a+b)<1\), and \(D_{a,b}(v)\ge (4/5)(1/512)\|v\|_\infty\). The perturbative rising logarithm is at most \(2W e\,|\tau|\|Tv\|_\infty<2000|\tau|\|v\|_\infty\). Slightly sharper than these rounded simultaneous bounds, \(a+b\le( L^{3/2}+L^{-3/2})/128<1/30\), so the per-insertion exponential is \(<e^{0.3}<1.35\), and the perturbative coefficient is below \(945|\tau|\); hence the stated uniform \(10^6|\tau|\) margin follows.

Let \(d_{a,b}=\min_{v\in\mathbb Z^2\setminus\{0\}}D_{a,b}(v)\). As in the null proof, an initial column factor is summable over all integer lifts and later columns cost at most \(e^{-(1-\varepsilon_\tau)d_{a,b}}\). Thus the absolute mass for a specified class representative is at most
\[
        C\exp\{N[a|u(w)|+b|s(w)|]-(m-1)(1-\varepsilon_\tau)d_{a,b}\}.               \tag{2}
\]
There is no sign cancellation either between rooted carriers or within kick lists in (2).

The absolute mass of a class is invariant under \([w]\mapsto[T^j w]\) for any integer \(j\). Indeed rotate the cyclic starting clock of the indexed insertion lists and the corresponding initial finite carrier. On comparing integer lifts, the new endpoint difference is \(NT^j w\) for a start shifted by \(j\) clocks. Continuing a lifted trajectory after a full turn amounts to adding \(NT^j w\) to that clock label: individual sine factors may acquire signs but their moduli, coefficient factors, and Taylor denominators are unchanged. This is an actual bijection of rooted histories (including varying per-step insertion counts); \(T^m=I\) on deck classes extends it to all \(j\). Root rotation can change the class, and is used here as a mass-preserving correspondence, not an assertion that the integer representative stays fixed. Choose such a rotation so \(\lambda^{-1}\le |u(w)|/|s(w)|\le\lambda\), making \(|\theta|\le\log L\) for \(\theta=\tfrac12\log(|u(w)|/|s(w)|)\). The action (1) is invariant under this operation.

## Exact lattice optimization

A nonzero integer frequency has \(|Q(v)|\ge1/2\). The half-norm points have precisely
\[
          (|u|,|s|)= (L^n,L^{-n})/\sqrt2,\quad n\in\mathbb Z .
\]
Indeed multiplication of \(\sqrt2 u\) by \(L\) acts through the unimodular integer map \((k,c)\mapsto(k+c,2k+c)\) and multiplies the conjugate modulus by \(L^{-1}\). Conversely \(\sqrt2 u=c+k\sqrt2\) has algebraic norm \(\pm1\) in this case. Change sign and multiply by a suitable power of \(L\) to place its real value \(x\) in \([1,L)\), with conjugate \(y=\pm1/x\). The integer coefficient \(k=(x-y)/(2\sqrt2)\) then has \(0\le k<1\) (for the plus sign use \(x-1/x<L-L^{-1}\), for the minus sign \(x+1/x<L+L^{-1}=2\sqrt2\)); hence \(k=0\) and \(x=1\). This proves the claimed enumeration. Every other lattice point has \(|Q|\ge1\), so its decrement is at least \(2\sqrt{AB}\). At the nearest half-norm point the decrement is at most \(\sqrt{2AB}\cosh((\log L)/2)<2\sqrt{AB}\). Thus the exact minimum is realized among these Pell points, and
\[
 d_{a,b}=2\sqrt{2ab}\,
              \cosh\big(\mathrm{dist}(z,(\log L)\mathbb Z)\big),
       \qquad z=\tfrac12\log(a/b),
\]
where \(A/B=\lambda a/b\), \(AB=4ab\). Meanwhile the loss numerator in (2) is \(2\sqrt{ab |Q(w)|}\cosh(z+\theta)\). To optimize their ratio, on the \(n\)-th lattice cell put \(z=n\log L+y\), \(|y|\le(\log L)/2\). The nonconstant ratio is
\[
 \frac{\cosh(z+\theta)}{\cosh y}
            =\cosh(n\log L+\theta)+\tanh(y)\sinh(n\log L+\theta).
\]
It is monotone or constant on each cell. The global minimum is therefore obtained at a half-lattice boundary closest to \(-\theta\); its value is (1) after restoring the common scale. This optimizer obeys \(|z|\le(3/2)\log L\) after the reduction above. Since \(d_{a,b}\) is bounded away from zero and above in this compact range, (2) proves the stated uniform decay. On a given bounded band (1) bounds \(|Q(w)|\); after balancing \(|u|/|s|\) there are only finitely many such integer representatives, each with a deck orbit of size at most \(m\). For \(w=(2,1)\) the formula simplifies to \((U+LV)/(\sqrt2(1+L))=(1+\sqrt2)/2\), \(U=2+1/\sqrt2,V=2-1/\sqrt2\).

The [exact replay](../../computations/verification/replay_native_weyl_deck_cap.py) tests the action of \((2,1)\), representative separation and the bare prime examples. The uniform analytic inequality (2) is independent of those tests.
