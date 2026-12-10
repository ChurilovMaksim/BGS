# The original primitive-edge normalization: exact quadratic coefficient and literal-coupling bound

**Claim ID:** `BGS-TRACE-369`

**10 December 2026.** This computes a classical edge constant in the actual December 9 marked-return theorem. It does not evaluate the quantum energy or imply a Heisenberg-time limit. Same original midpoint symbol and same real coupling throughout. This is separate from the moment and concentration arguments in the single-mark criterion.

Let \(\mu(\tau)=\int\cos\Phi_\tau\) be the two-mark real normalization in [the December 9 pair equivalence](physical_full_pair_equivalence_two_primitive_marks_20261209.md), \(z(\tau)=\int e^{i\Phi_\tau}\) its one-mark analogue, and Haar area have mass one. For the original \(\tau=10^{-80}\), with
\[
 V=\pi^2\left(\frac7{500000}+\frac{29967903}{2000000}\sqrt2\right)
   = 209.142063559412\ldots ,
\]
we have
\[
 \left|\frac{1-|z(\tau)|^2}{\tau^2}-V\right|<2\cdot10^{-31},
 \qquad \left|\frac{1-\mu(\tau)}{\tau^2}-\frac V2\right|<10^{-31}. \tag{1}
\]
Throughout \(0<|\tau|\le2\pi10^{-12}\), \(108\tau^2<1-|z(\tau)|^2\le120000\tau^2\).
In particular neither a floating-point return at one nor a perturbative limit with an uncontrolled remainder is being used to distinguish the literal normalization from one.

## The principal edge phase and a finite-horizon error

Use \(L=S^{-1},\ S=((3,4),(2,3)),\ T=S^{\mathsf T},\ \lambda=3+2\sqrt2\). Write
\[
 u=(1/2,-1/(2\sqrt2)),\quad v=(1/2,1/(2\sqrt2)),\quad s=-\lambda^{-1}v .
\]
These are the original endpoint displacements; \(S u=\lambda^{-1}u,\ Sv=\lambda v\). Put \(\kappa=\tau/(2\pi)\),
\(F_\tau=\Phi_g^{-\kappa}\circ L\), so \(U^*\operatorname{Op}(a)U\) has principal symbol \(a\circ F_\tau\) in the [original convention](fixed_model_symmetry_theorem.md#2-classical-theorem).
The finite Weyl symbol there gives
\(\|\nabla g\|_\infty\le400,\ \|D^2g\|_\infty\le3000\) in Euclidean norms.

Here is the relative-kick calculation fixing the arguments of the two ends. Set \(D(w)=U(w/N)U^{-1}=K_{g(\cdot+w/N)}K_g^{-1}\), where \(K_g=e^{iN\tau\operatorname{Op}(g)}\). Its principal symbol is \(\exp(i\tau q_\tau(w,x))\), where \(q_\tau\) is the time-one average of \(w\cdot\nabla g\) along the autonomous kick flow from \(x\) to \(\Phi_g^{\kappa} x\). Indeed, differentiating \(K_g^{-b}K_{g(\cdot+w/N)}^b\) for \(0\le b\le1\) gives a bounded interaction-regime generator: its principal symbol is \(i\tau(w\cdot\nabla g)\circ\Phi_g^{-b\kappa}\). The principal ODE is scalar. Reconjugate by \(K_g\) to convert the endpoint into \(D(w)\); this replaces the flow time by \((1-b)\kappa\). Only bounded-time Egorov is used. Therefore \(\int q_\tau(w)=0\), and uniformly
\[
 |q_\tau(w,x)|\le400|w|,\quad
 |q_\tau(w,x)-w\cdot\nabla g(y)|
 \le 3000 |w|\,[400|\kappa|+d(x,y)] .                              \tag{2}
\]
Use the torus metric for \(d\). The early edge is a product of \(U^\ell D(\lambda^{-\ell}u)U^{-\ell}\); the late edge consists of \(U^{-(\ell+1)}D(\lambda^{-\ell}s)U^{\ell+1}\). For finite truncation these follow by writing \(U(w/N)=D(w)U\) and telescoping the bare factors, without approximating long-time quantum propagation. The scalar principal phases add. Taking the uniform geometric limit of the finite symbols gives the real zero-mean phase with
\[
 \Psi_\tau(x):=\Phi_\tau(x)/\tau
 =\sum_{\ell\ge0}\lambda^{-\ell}\left[
 q_\tau(u,F_\tau^{-\ell}x)+q_\tau(s,F_\tau^{\ell+1}x)\right].       \tag{3}
\]
At zero coupling its continuous limit is the real function
\[
 B(x)=\sum_{\ell\ge0}\lambda^{-\ell}\left[u\cdot\nabla g(S^\ell x)
                    +s\cdot\nabla g(S^{-\ell-1}x)\right].             \tag{4}
\]
The sum of displacement norms is \((|u|+|s|)/(1-\lambda^{-1})=\sqrt3/2\), so \(\|B\|_\infty,\|\Psi_\tau\|_\infty\le200\sqrt3\). For an explicit truncation after \(R\) terms, \(\|S^{\pm1}\|_2<7\) and \(d(F_\tau^{\pm1}x,F_0^{\pm1}x)\le2800|\kappa|\) yield, for \(j\le R\), orbit discrepancy at most \(2800|\kappa|(7^R-1)/6\). Use (2) on the first \(R\) terms and bound both remaining tails directly:
\[
 \|\Psi_\tau-B\|_\infty\le
 400\sqrt3\,\lambda^{-R}
 +1500\sqrt3\,|\kappa|\left(400+2800(7^R-1)/6\right)=:e_R.        \tag{5}
\]
This proves the asserted continuity, without differentiating an unbounded-time Egorov estimate. For \(|\kappa|\le10^{-12}\), \(e_4<0.604\), and for the literal coupling \(e_{48}<2\cdot10^{-34}\).

## Exact Fourier evaluation

Write \(g(x)=\sum_n c_n e^{2\pi i n\cdot x}\) with ordinary midpoint Fourier indices \(n=(k,l)\). Use the actual \(g\), not its raw Weyl symbol. A mode \(n\) contributes \(2\pi i c_n d_r(n)\) to \(\widehat B(T^r n)\), where
\[
 d_r(n)=\begin{cases}\lambda^{-r}A,&r\ge0,\\ -\lambda^r D,&r<0,\end{cases}
 \quad A=n\cdot u,\quad D=n\cdot v.
\]
For \(j\ge0\) the overlap of modes \(n,T^j n\) is
\[
 B_j(n)=\sum_{r\in\mathbb Z}d_r(n)d_{r-j}(T^jn)
 =\frac{\lambda^{-2j}A^2+\lambda^{-2}D^2}{1-\lambda^{-2}}-j AD .
\]
The three ranges are \(r\ge j,r<0,0\le r<j\), respectively. The finite support has \(|k|\le9,|l|\le1\); for any nonzero supported mode \(\sqrt2-1\le|\sqrt2 k+l|\le 9\sqrt2+1\). This expanding projection is multiplied by \(\lambda\) under \(T\), and \((9\sqrt2+1)/(\sqrt2-1)=19+10\sqrt2<\lambda^2\). So only \(j=0,1\) can contribute. Algebra gives
\[
 B_0=\frac{\sqrt2(6k^2+3l^2-8kl)}{32},\quad
 B_1=\frac{\sqrt2(6k^2+3l^2)}{32}-\frac{k^2}{2}.
\]
In particular Parseval gives
\[
 \int B^2=4\pi^2\left[\sum_n |c_n|^2B_0(n)
              +2\sum_{n:Tn\,\mathrm{supported}}\Re(c_n\overline{c_{Tn}})B_1(n)\right].
\]
There are 32 nonzero modes. Direct expansion of the original displayed trigonometric symbol gives
\[
 \tfrac18\sum_n |c_n|^2(6k^2+3l^2-8kl)=4794867/320000.
\]
The two forward intersections are \((1,-1)\mapsto(1,1)\) and \((-1,1)\mapsto(-1,-1)\), each with \(\Re(c_n\overline{c_{Tn}})=-7/4000000\). Substitution gives exactly \(V\) in (1). The previously studied classical pressure variance and its score are different observables; the common finite support comes from the same physical midpoint kick. The companion exact replay reconstructs the symbol, orbit overlaps, variance and rational error bounds. It also checks truncated Fourier norms against the exact coefficient as a sanity check.

## Bounds at fixed coupling

For independent Haar points \(x,y\),
\[
 1-|z|^2=\mathbb E[1-\cos(\Phi_\tau(x)-\Phi_\tau(y))].
\]
Using \(\int\Phi_\tau=0\), \(\mathbb E[(\Phi_\tau(x)-\Phi_\tau(y))^2]/2=\tau^2\int\Psi_\tau^2\).
Also \(1-\mu=\int(1-\cos\Phi_\tau)\).
Thus \(|\int\Psi_\tau^2-V|\le400\sqrt3\,e_R\) and the errors of the quadratic cosine approximation, after dividing by \(\tau^2\), are at most \((400\sqrt3)^4\tau^2/24\) and \((200\sqrt3)^4\tau^2/24\), respectively. Use \(R=48\) in (5) for (1).

For the uniform strict estimate it is enough to isolate the single frequency \((7,0)\): all other iterates of this frequency have second component of absolute value at least 28, and \(c_{7,0}=9/20\). Thus \(\widehat B(7,0)=i63\pi/20\). Equation (5) at \(R=4\) gives \(|\widehat\Psi_\tau(7,0)|>9\). The phase difference is in \([-1,1]\), where \(1-\cos d\ge d^2/3\). Parseval and the conjugate negative frequency yield
\(1-|z|^2\ge(2/3)\tau^2\int\Psi_\tau^2>(4/3)81\tau^2\). The upper bound follows from \(1-\cos d\le d^2/2\) and \(\|\Psi_\tau\|_\infty\le200\sqrt3\).

### A finite nonperturbative loss at a fixed (very large) charge

The classical phase of an individually fixed charge \(j\) is \(j\Phi_\tau\), by linearity in the displacement in (2)–(3). At the literal coupling take the single **fixed** integer \(j=10^{78}\); this is not a uniform-in-\(N\) use of fixed-time Egorov with a growing charge. Then
\[
 0.0197 < 1-\left|\int e^{ij\Phi_\tau}\right|^2 < 0.02092.         \tag{6}
\]
Indeed, direct native Fourier assembly also gives
\(\sum_{k,l}(|\Re c_{kl}|+|\Im c_{kl}|)(|k|+|l|)=7491/1000\).
Thus \(\|\Psi_\tau\|_\infty\le (\sqrt3/2)2\pi(7491/1000)<41\). Put \(b=j\tau=1/100\), \(V_\tau=\int\Psi_\tau^2\), and \(D=\Psi_\tau(x)-\Psi_\tau(y)\) with independent Haar inputs. Then \(\mathbb E D^2=2V_\tau\), \(\mathbb E D^4\le(82)^2\mathbb E D^2\). The elementary two-sided cosine estimate sandwiches (6)'s middle term between \(b^2 V_\tau(1-41^2 b^2/3)\) and \(b^2 V_\tau\). Use (5) with \(R=48\) and the displayed exact \(V\) to get \(209.1<V_\tau<209.2\). This is an edge normalization only; a nonzero macroscopic charge contrast does not prove decay of a quantum return or cancellation of a trace.
