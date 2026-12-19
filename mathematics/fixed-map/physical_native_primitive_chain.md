# A lattice obstruction to cycling primitive forward basis transitions

Registered scope: **BGS-TRACE-928**.

The actual relative-basis transition theorem [TRACE-927](physical_native_relative_flat_transition.md) exhibits entrywise near-unbiased transitions when the exact integer wedge \(\det(d_{\rm out},S^{\mathsf T}d_{\rm in})\) has absolute value one. It is not possible to turn that mechanism into a periodic forward chain of exact primitive integer wedges, even allowing arbitrary microscopic integer gauges. This is a restriction on that chain construction, not a Floquet correlation bound.

Use \(S^{\mathsf T}=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), and for a nonzero integer label \(v=(q,p)\) set
\[
 u(v)=\sqrt2 q+p,\qquad s(v)=\sqrt2 q-p,\qquad
 R(v)=|u(v)/s(v)|,\qquad H(v)=\max(|q|,|p|).
\]
Both coordinates are nonzero and \(|u(v)s(v)|=|2q^2-p^2|\ge1\). They are respectively multiplied by \(\lambda,\lambda^{-1}\) under \(S^{\mathsf T}\). Suppose \(|\det(w,S^{\mathsf T}v)|=1\). Put \(A=\lambda^{-1}u(w)s(v)\), \(B=\lambda s(w)u(v)\). Change of coordinates gives \(|A-B|=2\sqrt2\); also \(|AB|\ge1\). Consequently
\[
 \left|\sqrt{|A|/|B|}-\sqrt{|B|/|A|}\right|\le 2\sqrt2.
\]
Solving the elementary positive quadratic shows
\(|A|/|B|\ge(\sqrt2+\sqrt3)^{-2}\). Hence
\[
 R(w)\ge\Lambda^2 R(v),\qquad \Lambda=\lambda/(\sqrt2+\sqrt3)>1.
\]
This eliminates a cycle, including projective cycles where \(w=-v\) at the endpoint. Since both \(R\) and its inverse are at most \((1+\sqrt2)^2H^2\), any chain of length \(m\) satisfies \(H(v_0)H(v_m)\ge(1+\sqrt2)^{-2}\Lambda^m\). A fixed starting label therefore requires an exponentially large endpoint. In particular neither an exact fixed primitive forward basis nor a finite list recycled at successive clocks can extend the primitive estimate.

For the three original relative centre labels \(d_1=(1,2),d_2=(1,1),d_3=(2,3)\), the exact row-out/column-in wedge table is
\[
 \begin{pmatrix}-4&-3&-7\\3&2&5\\-1&-1&-2\end{pmatrix}.
\]
It confirms just the two directed forward primitive transitions \(d_1\to d_3\) and \(d_2\to d_3\), with reverse arrows for the inverse map. The original larger shifts are not ruled out. The exact integer hypothesis is essential: for any odd \(N\ge7\), \(v=((N-1)/2,N)\) is primitive and \(\det(v,S^{\mathsf T}v)=4q^2-2p^2\equiv1\bmod N\), a constant modular chain. There is no corresponding modular-only obstruction or assertion about general non-Weyl identifications, weighted traces, or the canonical spectral limit.

The same argument gives a borderline statement. If the exact wedge has absolute value at most a fixed \(D\), replace \(2\sqrt2\) by \(2\sqrt2 D\) in the displayed inequality, giving \(\sqrt{R(w)/R(v)}\ge\lambda/(\sqrt2D+\sqrt{2D^2+1})\). At \(D=2\) the denominator is exactly \(\lambda\), so \(R\) is nondecreasing. Equality forces \(|AB|=1\) and \(|A|/|B|=\lambda^{-2}\); the signs of \(A,B\) must agree, since otherwise \(|A-B|\ge\lambda+\lambda^{-1}=6>4\sqrt2\). Hence \(u(w)s(v)=s(w)u(v)\): for primitive labels \(w=\pm v\) and \(|2q^2-p^2|=1\). Thus a periodic exact-integer chain of wedges at most two is a fixed Pell projective vertex. In particular it cannot include a primitive one-step transition and return using only wedges of size at most two. This stronger statement leaves shifts of size four and modular-only rules outside its scope.

## Sharp ceiling for cycles containing a primitive arrow

In fact no periodic exact-integer chain with all wedges of absolute value at most four can contain an arrow of size one. Suppose \(R(w)<R(v)\), and let \(Q(v)=u(v)s(v)=2q^2-p^2\). The ratio in the first argument gives
\[
 8\sqrt2\ge |A-B| > 4\sqrt2\,\sqrt{|Q(v)Q(w)|}.
\]
Thus \(|Q(v)Q(w)|<4\). Primitive \(Q\) cannot be divisible by 3: its vanishing modulo 3 would require \(q^2+p^2\equiv0\), hence both divisible by 3. Therefore each absolute \(Q\) is 1 or 2. In these two cases \(R\) is a power of \(\lambda\). For completeness, if \(|Q|=1\), \(|p+\sqrt2q|\) is an integral unit and a power of \(1+\sqrt2\). To see the generator, scale a positive unit into \([1,1+\sqrt2)\) by a power; the conjugate is \(\pm u^{-1}\), so its integer coefficient of \(\sqrt2\) must be zero in the positive-norm case (yielding 1), and is strictly between zero and one in the negative-norm case. If \(|Q|=2\), \(p\) is even and division of \(p+\sqrt2q\) by \(\sqrt2\) yields an integral unit; the ratio of the absolute conjugates is unchanged. Hence a strict decrease costs at least a factor \(\lambda^{-1}\), so
\(|A-B|\ge\lambda^{3/2}-\lambda^{-3/2}=14>8\sqrt2\), contradiction. Every such arrow is nondecreasing in \(R\), while an exact size-one arrow is strictly increasing. This threshold is sharp for cycles containing a size-one arrow: the exact sequence \((0,1)\to(1,1)\to(0,1)\) has signed wedges \(1,-5\).
