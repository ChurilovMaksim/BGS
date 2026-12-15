# Pinned two-particle Cayley probe: microscopic transversality and additive transfer
BGS-TRACE-753. Quantitative project proof, 15 December 2026. All dimensions below tend to infinity through odd integers. The map is the **unchanged** zero-character \(U=KM,\ K=\exp(i\tau N A_N),\ \tau=10^{-80}\), with \(A_N,M=M_N,S\) from fixed_model_symmetry_theorem.md. We use the fixed-word trace theorem of literal_fixed_word_freeness.md, F1, on this same map, and exact modular Weyl Egorov. No twist sampling, auxiliary map or angular average is used. Tr denotes ordinary trace in whichever space the operator acts, and \(\|\cdot\|_p\) denotes the unnormalized Schatten norm. In particular HS means \(p=2\). Angles here are radians.

The new physical estimate is microscopic transversality of the actual pair-gap shells and the bare antipodal shells, in the precise trace sense of T3 below. It controls the **additive** error of two matrix corrections in a Hermitian count, not the value of the count itself. There is no assumption of simple spectrum, no growth bound on the physical band or Laplace energy, and no assertion of the CUE/Sine₂ law.

## T1. Construction before using any eigenangles of U

On the \(N^2\)-dimensional Hilbert space of complex matrices let \(\mathcal M=\operatorname{Ad}_M\), \(\mathcal U=\operatorname{Ad}_U\) where \(\operatorname{Ad}_U X=UXU^*\), and let \(G X=A_N X-X A_N\). Here \(\mathcal U=\exp(iN\tau G)\mathcal M\). For \(T=\operatorname{ord}_N S\), define
\[
  \phi=\begin{cases}0&T\text{ odd},\\ \pi/T&T\text{ even},\end{cases}\qquad
  C=\tan((N\tau G+\phi I)/2),\qquad D=\tan((\arg\mathcal M-\phi I)/2).
\]
In particular \(\pi+\phi\) lies halfway between adjacent points of the \(2\pi/T\) grid. By exact Weyl Egorov \(\mathcal M^T=I\). The bare tangent is finite and \(\|D\|\le\cot(\pi/(2T))\). Also C is finite: the eigenvalues of \(G\) are algebraic by the prescribed finite Weyl symbol, whereas \((2k+1)\pi-\phi\) is a nonzero rational multiple of \(\pi\) (use \(T\ge2\) for \(N\ge3\)). Thus algebraicity of \(N\tau\) excludes a pole. The split phases are auxiliary and cancel exactly; the physical pair frequency is fixed at zero.

Choose \(R=(e^{-i\phi}\mathcal M)^{1/2}\) with square-root arguments in \((-\pi/2,\pi/2)\). Put \(S_0=(R+R^*)/2=(I+D^2)^{-1/2}\) and
\[
           \mathscr B=S_0(C+D)S_0.
\]
For a fixed real \(s>0\), use \(r=e^{-s/N}\), \(d=(1+r)/(1-r)\) (different convention from the single-particle variance note), and \(f(x)=x/(x-i)\) with \(f(\infty)=1\). Compute
\[
 B=f(D/d),\quad L=I-B,\quad Z=R^*(I-id\mathscr B)^{-1}R,\quad
 P=L^{-1}(Z-B)L^{-1},\quad J=P-PBP.                            \tag{T1}
\]
Every displayed quantity uses only the actual Jacobi kick generator, the bare operator, and arithmetic data. In particular the detected rank and singular values do not require addressing the physical eigenvalue \(1\) of \(\mathcal U\) by excluding or moving it. The inverse in Z exists even on the kernel of \(\mathscr B\).

We prove below, for **every** fixed \(s>0\), that
\[
 \left\|J-A\right\|_1=o_s(N),\qquad
 A=\frac{1-r}{2}(I+\mathcal U)(I-r\mathcal U)^{-1}.              \tag{T2}
\]
The trace norm here is unnormalized on \(N^2\) states. This gives
\[
 \boxed{\quad \frac{\|J\|_{\rm HS}^2}{N}
   =\frac{N(1-r)}2\left[1+\frac{1+r}{r}F_N(s)\right]+o_s(1)
   =\frac s2+s F_N(s)+o_s(1),\quad
 F_N(s)=\sum_{m\ge1}e^{-sm/N}|z_m|^2,\quad z_m=N^{-1}\operatorname{Tr}U^m.\quad} \tag{T3}
\]
The canonical band has an unconditional additive transfer as well (T9). In particular the matrix probe is not presented as an asymptotic evaluation.

## T2. Bare arithmetic through all odd N

Write \(\omega=\omega(N)\) for the number of distinct primes. For a divisor \(a\mid N\) write \(T_a=\operatorname{ord}_a S,\ T_1=1\). For odd primes p the polynomial \(X^2-6X+1\) has distinct roots over \(\mathbb F_{p^2}\). These are inverse to each other, and Frobenius fixes both or interchanges them, so \(T_p\) divides \(p-1\) or \(p+1\), more precisely \(p-(2/p)\). Binomial lifting gives \(T_{p^e}\mid p^{e-b} T_{p^b}\) for \(1\le b\le e\). Taking least common multiples gives
\[
 \frac{T}{N}\le 2^{1-\omega}\prod_{p\mid N}(1+1/p),\qquad
 \frac{T}{T_a}\le (N/a)\prod_{p\mid N/a}(1+1/p).                  \tag{T4}
\]
Indeed all the candidate prime-power upper multiples \(p^{e-1}(p-(2/p))\) are even, giving the factor \(2^{1-\omega}\). For the second bound, multiply \(T_a\) by the respective lifting factor at each prime already present, and by the full prime-power multiple at each missing prime. In particular \(T=O(N)\), so \(\|B\|\le\rho_s<1\) uniformly, because \(D/d\) has bounded norm and \(|f(y)|=|y|/\sqrt{1+y^2}\).

Let \(m_j\), \(j\in\mathbb Z/T\), be the multiplicities of M in a common rotation of the \(2\pi/T\) grid. Such a rotation exists since \(M^T\) commutes with the full Weyl algebra. If \(0\le h<T\), put \(n_h=\max\{a:a\mid N,\ T_a\mid h\}\) (equivalently the greatest divisor modulo which \(S^h=I\)). Then
\[
  |\operatorname{Tr}M^h|^2=\operatorname{Tr}\mathcal M^h
       =\#\ker(S^h-I\bmod N)=n_h^2 .
\]
The index of the Weyl basis may use an equivalent transpose or symplectic conjugate without affecting this count. For completeness, write \(S^h=\left(\begin{smallmatrix}x&4y\\2y&x\end{smallmatrix}\right)\), \(x^2-8y^2=1\). At any odd \(p\mid x-1\), \(v_p(x-1)=2v_p(y)\), by \((x-1)(x+1)=8y^2\). Since \(\det(S^h-I)=2(1-x)\), the two local elementary divisors have equal valuation \(v_p(y)\); the other primes are nonsingular. The case \(h=0\) is immediate.

For any \(u>0\) set \(J_u(a)=a^u\prod_{p\mid a}(1-p^{-u})\); this positive divisor weight satisfies \(\sum_{a\mid n}J_u(a)=n^u\). Consequently
\[
 \sum_{h<T}n_h^u=\sum_{a\mid N}J_u(a)T/T_a.
\]
Discrete Parseval at \(u=2\) and (T4) give
\[
 \sum_j m_j^2
 \le (N^2/T)\prod_{p\mid N}
      \left(1+\frac{1+1/p}{p-1}\right)
   =:(N^2/T)H_N.                                                  \tag{T5}
\]
Indeed the divisor sum after division by \(N^2\) is bounded by \(\sum_{e\mid N}e^{-1}\prod_{p\mid e}(1+1/p)\), with \(e=N/a\). Both \(H_N\) and \(\prod(1+1/p)\) are \(O_\varepsilon(e^{\varepsilon\omega})\) for every fixed \(\varepsilon>0\), by isolating the finitely many small primes. Thus along \(T=o(N)\) one has \(T H_N=o(N)\), whether \(\omega\) stays bounded or grows.

On any subsequence \(T\ge cN\), (T4) forces \(\omega\) bounded in terms of \(c>0\). Using \(u=3/2\) gives \(\sum_{h<T} n_h^{3/2}\ll_c N^{3/2}\) by the convergent geometric series at each of the bounded number of primes (\(\sum_{e\mid N}e^{-1/2}\prod_{p\mid e}(1+1/p)\ll_c1\)). Inverse discrete Fourier transformation on T points has norm at most \(T^{-2/3}\) from counting \(\ell^{3/2}\) to counting \(\ell^3\), by interpolation between \(1\to\infty\) and \(2\to2\) with norms \(T^{-1},T^{-1/2}\). Applying this to the rotated trace sequence yields
\[
                 \sum_j m_j^3\ll_c N.                            \tag{T6}
\]

## T3. Physical microscopic transversality

Choose **any** orthonormal eigenbasis \((v_k)\) of the bare M, including any resolution of multiplicities. For every fixed \(m\ne0\),
\[
 \sum_k |\langle v_k,U^m v_k\rangle|^2=o_m(N).                  \tag{T7}
\]
Indeed the diagonal is unchanged on replacing \(U^m\) by \(L_0^{-1}\sum_{h=0}^{L_0-1} M^{-h}U^m M^h\) for any fixed \(L_0\). Its squared HS norm divided by N tends to \(1/L_0\): the off-diagonal terms are normalized traces of fixed commutators of \(U^m\) and a nonzero power of M. These vanish by F1 of literal_fixed_word_freeness.md, since \(U=KM\) and \((KM)^m\) does not commute with a nonzero power of M as words in the free group (equivalently \(KM,M\) constitute another free basis). Take the upper limit in N and then let \(L_0\) grow. This proof is uniform in the basis, not in m.

For \(T\ge cN\), let \(Q_a\) be the spectral projection of \(\mathcal M\) at \(e^{2\pi i a/T}\). Its rank is \(\sum_j m_j m_{j-a}\ll_c N\) by (T5). Let \(E_j\) be the M-eigenprojections and \(t_j=\operatorname{Tr}(E_j U^m)\). Then
\[
  \big|\operatorname{Tr}(Q_a\mathcal U^m)\big|
   =\left|\sum_j t_j\overline{t_{j-a}}\right|
   \le\sum_j|t_j|^2
   \le \Big(\sum_j m_j^3\Big)^{1/2}
       \Big(\sum_k|\langle v_k,U^m v_k\rangle|^4\Big)^{1/2}
   =o_{c,m}(N)
\]
for fixed \(m\ne0\), uniformly in a. The penultimate inequality follows by Cauchy on each eigenspace and then over the basis with weight \(m_{j(k)}\). This uses (T6), (T7) and unitary entries of modulus at most one. For **any** sequence \(\epsilon_N\downarrow0\) and spectral interval of angular radius \(\epsilon_N\) centered at any \(\alpha\), it follows that
\[
  \sup_{a,\alpha}
  \operatorname{Tr}\left(Q_a\,\mathbf 1_{\operatorname{dist}(\arg\mathcal U,\alpha)
                               \le\epsilon_N}\right)=o_c(N).
\]
Indeed the mean-one Fejér kernel of fixed order H is at least \(H/2\) there for large N after translating its center to \(\alpha\); the constant coefficient costs \(O_c(N/H)\) and the remaining coefficients \(o_{c,H}(N)\). Pass to the upper limit, then let H grow. This controls the **overlap**, not either unweighted physical rank or any individual overlap entry. In particular at the fixed pair center zero,
\[
                  \sup_a\operatorname{Tr}(Q_a A^*A)=o_{c,s}(N),
\]
since on the complementary angles of distance \(>N^{-1/2}\) the multiplier \(|(1-r)(1+\lambda)/(2(1-r\lambda))|^2\) is \(O_s(N^{-1})\) and everywhere bounded by one.

Index the bare grid points by the integer part \(h\ge0\) of the distance to \(\pi+\phi\) in grid units. There are at most two points in each shell and
\[
       |B|^2|_{Q_a}\le C_s(T/N)^2(1+h)^{-2}I|_{Q_a}
\]
by the midpoint choice and the cotangent bound. If \(T\ge cN\), the preceding estimate summed with these weights gives \(\|AB\|_{\rm HS}^2=o_{c,s}(N)\). If \(T=o(N)\), use (T5) and the same weights to get
\(\|AB\|_{\rm HS}^2\le\|B\|_{\rm HS}^2\ll_s T H_N=o_s(N)\) directly. These two alternatives cover all subsequences by further extraction. Thus
\[
             \boxed{\quad \|AB\|_{\rm HS}^2=o_s(N).\quad}          \tag{T8}
\]
The only vanishing rate asserted is little-o. No uniformity for times m growing with N was needed in (T7).

## T4. Pole-safe correction, including the physical diagonal

Here is the algebra on the \(N^2\)-dimensional space. First replace \(\mathcal U\) by \(W=e^{-i\vartheta}\mathcal U\) and C by \(\tan((N\tau G+\phi I-\vartheta I)/2)\) for \(\vartheta\) avoiding poles and eigenangles. The short verification below uses this only for continuity of a rational matrix identity, never to average. Put \(X=i(W+I)(W-I)^{-1}/d,\ Y=D/d\). Then \(f(X)=(1-r)(I+W)/(2(I-rW))\) and \(Z=f(X+Y)\). For the second identity let \(X_0=e^{i(\phi-\vartheta)}\exp(iN\tau G)\), \(Y_0=e^{-i\phi}\mathcal M=R^2\), so \(W=X_0Y_0\). The identity
\[
 C+D=-2i(I+X_0)^{-1}(W-I)(I+Y_0)^{-1}
\]
follows by multiplication. Invert it and use \(I+Y_0=2RS_0,\ R^{-1}S_0^{-1}=I-iD,\ I+X_0=(I+Y_0^{-1})+(W-I)Y_0^{-1}\). This yields \(R^*\mathscr B^{-1}R=dX+D\), proving the claim about Z.

Write \(A=f(X)\) temporarily. Multiplication by \(I-A=(I+iX)^{-1}\) and \(L=I-B=(I+iY)^{-1}\) on the two sides of \(I+i(X+Y)\) gives \(I-AB\). Consequently
\[
 I-Z=L(I-AB)^{-1}(I-A),\qquad Z-B=L(I-AB)^{-1} A L.
\]
Every factor in the second identity has a continuous limit as \(\vartheta\to0\), since \(\|A\|\le1,\ \|B\|\le\rho_s<1\). This proves it for the original values including the full physical eigenspace at 1. In particular
\[
 P=(I-AB)^{-1} A,\qquad
 J-A=-(I-AB)^{-2}(AB)^2 A .
\]
Thus (T8) gives
\[
   \|J-A\|_1\le(1-\rho_s)^{-2}\|AB\|_{\rm HS}^2=o_s(N),
\]
which is (T2). The correction \(PBP\) kills the first-order error of P; losing a square by an HS estimate on P alone would not give the same unconditional additive statement.

Both \(\|J\|\) and \(\|A\|\) are bounded in terms of s alone. Thus the difference of squared HS norms costs at most \((\|J\|+\|A\|)\|J-A\|_1=o_s(N)\). Since \(\Re f(x)=|f(x)|^2\) for real x and at infinity, \(\|A\|_{\rm HS}^2=\Re\operatorname{Tr} A\). Expand A using \(r<1\) and \(\operatorname{Tr}\mathcal U^m=|\operatorname{Tr}U^m|^2\) to obtain the first equality of (T3). For the second equality use \(N(1-r)/2=s/2+O_s(1/N)\), \(N(1-r^2)/(2r)=s+O_s(1/N^2)\), and \(F_N(s)\le r/(1-r)=O_s(N)\). The latter remainder does not require bounded F.

## T5. Direct additive transfer of the actual canonical band

Let \(w(t)=16(1-4|t-3/2|)_+^2\), and for \(0\le t\le1\) define
\[
 u=e^{2i\arccos t},\qquad
 k_{N,s}(t)=\Re\left\{N^{-1}\sum_{m\ge1} w(m/N)
                      \left(\frac{u+r}{1+ru}\right)^m\right\}.
\]
Continue the function constantly for \(t>1\). Then
\[
 \boxed{\quad V_N:=\sum_m w(m/N)|z_m|^2
             = N^{-1}\operatorname{Tr} k_{N,s}(|J|)+o_s(1).\quad} \tag{T9}
\]
To see this first with \(|A|\) and no error, on the \(\mathcal U\)-eigenvalue \(\lambda\) one has \(2A-I=(\lambda-r)/(1-r\lambda)=e^{i\beta}\). Hence \(|A|=|\cos(\beta/2)|\) spectrally. The choice of \(\pm\beta\) is immaterial after taking real parts. Summing over the \(N^2\) pair levels gives the formula exactly.

The functions \(k_{N,s}\) have a Lipschitz bound uniform in N at fixed s. Let \(\lambda=e^{i\alpha}=(e^{i\beta}+r)/(1+r e^{i\beta})\) for \(0\le\beta\le\pi\), and \(P_N(\alpha)=\Re N^{-1}\sum_m w(m/N)e^{im\alpha}\). Then
\[
 |P_N'(\alpha)|\le C\min\{N,(N|1-e^{i\alpha}|^2)^{-1}\},\qquad
 |P_N''(\alpha)|\le C N^2.
\]
Indeed \(t w(t)\) is continuous and compactly supported with derivative of bounded variation; the absolute sum of second differences of its samples at spacing \(1/N\) is \(O(1/N)\). This follows by integrating consecutive first derivative differences on intervals of length \(1/N\), then summing their disjoint intervals. Apply two summations by parts to \(P_N'\); the other bounds are immediate. Since
\[
 \alpha'(\beta)=\frac{1-r^2}{|1+r e^{i\beta}|^2}
               =\frac{|1-r e^{i\alpha}|^2}{1-r^2},
\]
the \(\beta\)-derivative of \(P_N(\alpha(\beta))\) is \(O_s(1)\). For \(0\le\beta\le1\) both \(\alpha',\alpha''=O_s(1/N)\), so the second derivative of the composition is \(O_s(1)\), and its first derivative vanishes at zero by evenness. This supplies \(O_s(\beta)\) there and cancels the sole endpoint singularity when dividing by \(|dt/d\beta|=\frac12\sin(\beta/2)\). The Lipschitz bound follows. The singular-value trace inequality \(\sum_j|\sigma_j(J)-\sigma_j(A)|\le\|J-A\|_1\) now proves (T9). Equivalently, apply the Hermitian trace-norm eigenvalue inequality to the two Hermitian dilations with off-diagonal blocks J and A and their adjoints; both sides then double.

Therefore the actual unmarked TRACE-696 G1 signed distinct-primitive complement at the prescribed normalization is \(N^{-1}\operatorname{Tr}k_{N,s}(|J|)-8\gamma+o_s(1)\) for fixed allowed \(\gamma\). The open physical input is an estimate on this full signed singular-value statistic, or the positive squared count in (T3) over an open interval of fixed s. The expected positive count for CUE is
\(s/2+(1-e^{-s})/s=1+s^2/6+O(s^3)\) at small s. The exact physical eigenspace at 1 has dimension \(\sum_\lambda\operatorname{mult}(\lambda)^2\ge N\), with equality if simple, so it already contributes at least one to (T3) before the \(o_s(1)\) correction. No estimate here proves either agreement or a discrepancy in the excess, and a mismatch at only one s would not by itself determine the prescribed canonical band.

## T6. Quantitative all-odd rate using the maintained physical logarithmic frame

This optional strengthening, with thanks to the independent full-band audit for the interpolation, uses TRACE-749 (F12) from physical_native_marked_log_frame.md in place of fixed-word freeness. Take \(J_0=\lfloor.004\log N\rfloor\) and fix \(0<\epsilon<1\). In (T7) take \(L_0=J_0\). For all \(0<|m|\le J_0\), each off-diagonal trace after normalization is \(O_\tau(N^{-1/10})\) by (F12) with equal nonzero bare powers \(h-k\) and zero Weyl marks. Hence
\[
             \sum_k |\langle v_k,U^m v_k\rangle|^2
                         \ll_\tau N/J_0.                            \tag{T10}
\]
Uniformly in all odd N put
\[
 H_\epsilon=\prod_{p\mid N}\left(1+\frac{1+1/p}{p^\epsilon-1}\right).
\]
The T2 computation at \(u=1+\epsilon\) and the geometric divisor sums give \(\sum_{h<T}n_h^{1+\epsilon}\le N^{1+\epsilon}H_\epsilon\). Interpolation of the same inverse Fourier operator gives norm at most \(T^{-1/(1+\epsilon)}\) from \(\ell^{1+\epsilon}\) to \(\ell^{1+1/\epsilon}\), so
\[
  \left(\sum_j m_j^{1+1/\epsilon}\right)^\epsilon
        \le N^{1+\epsilon}H_\epsilon/T,\qquad
  T H_\epsilon\ll_\epsilon N .
\]
The latter follows directly from (T4): half the product of the two relevant factors at p tends to \(1/2\) as \(p\to\infty\), and the exceptional finite set costs only a constant. Writing \(u_k=\langle v_k,U^m v_k\rangle\), apply Hölder after Cauchy within each eigenspace:
\[
 |\operatorname{Tr}(Q_a\mathcal U^m)|
 \le\sum_j|t_j|^2
 \le\sum_k m_{j(k)} |u_k|^2
 \le\left(\sum_j m_j^{1+1/\epsilon}\right)^\epsilon
       \left(\sum_k|u_k|^{2/(1-\epsilon)}\right)^{1-\epsilon}
 \ll_\tau \frac{N^2 H_\epsilon}{T J_0^{1-\epsilon}}.
\]
At \(m=0\) the rank bound (T5) gives \(N^2 H_\epsilon/T\). Apply Fejér at order \(J_0\) on the arc of radius \(1/(2J_0)\) radians about 0. Its constant coefficient after dividing by the lower bound on the arc costs \(O(N^2 H_\epsilon/(T J_0))\) and the other terms together cost \(O_\tau(N^2 H_\epsilon/(T J_0^{1-\epsilon}))\). Outside that arc \(|A|^2\ll_s J_0^2/N^2\) spectrally. Thus
\(\sup_a\operatorname{Tr}(Q_a A^*A)\ll_{\tau,s}N^2 H_\epsilon/(T J_0^{1-\epsilon})\).
The summable T3 weights give the unconditional quantitative form
\[
 \boxed{\quad \|AB\|_{\rm HS}^2\ll_{\tau,s,\epsilon}
                  N/(\log N)^{1-\epsilon}.\quad}                    \tag{T11}
\]
Consequently the error in (T2) is \(O_{\tau,s,\epsilon}(N/(\log N)^{1-\epsilon})\), and the **additive** errors in (T3) and (T9) are \(O_{\tau,s,\epsilon}((\log N)^{-1+\epsilon})\). No rate for the separately imported G1 asymptotic or for convergence to a proposed CUE value follows.

## T7. A single fixed signed test for the canonical band

The dimension-dependent test in (T9) can itself be replaced unconditionally
by a fixed function of the singular values. For \(0<t\le1\) set
\[
 z=s\sqrt{1-t^2}/t,\qquad
 k_s(t)=\int_{\mathbb R}w(\ell)\cos(\ell z)\,d\ell
       =\frac{256}{z^2}\left(1-\frac{\sin(z/4)}{z/4}\right)\cos(3z/2).
\]
Set \(k_s(0)=0\), \(k_s(1)=8/3\), and continue it constantly beyond
one. The formula follows by integrating the squared tent on each
half of its support. The prefactor is nonnegative; all signs are
in the single cosine. Then
\[
 \sup_{t\ge0}|k_{N,s}(t)-k_s(t)|=O_s(N^{-4/3}),\qquad
 V_N=N^{-1}\operatorname{Tr}k_s(|J|)
              +O_{\tau,s,\epsilon}((\log N)^{-1+\epsilon}).
\]
To prove the uniform comparison, let
\(\alpha=2\arctan[\tanh(s/(2N))\sqrt{1-t^2}/t]\).
For \(t\le N^{-2/3}\), two finite differences bound the sampled
Fourier transform by \(O_s(t^2+N^{-2})\) using
\(|1-e^{i\alpha}|^{-2}\ll_s 1+N^2t^2\); the ordinary Fourier
transform decays as \(O((1+z^2)^{-1})\) and obeys the same bound.
Otherwise \(\alpha=O_s(N^{-1/3})\). Poisson summation of
\(w(\ell)e^{iN\alpha\ell}\) on the \(1/N\) grid has total nonzero
alias contribution \(O_s(N^{-2})\), since the ordinary Fourier
transform of \(w\) decays quadratically. Also
\(N\alpha=z+O_s(N^{-2}t^{-3})\), with relative error
\(O_s(N^{-2}t^{-2})\) for \(z\ne0\). The derivative of the
ordinary Fourier transform of \(w\) is \(O((1+z^2)^{-1})\)
by two integrations by parts on \(\ell w(\ell)\); the change in
its argument therefore costs \(O_s(N^{-2}/t)\).
Both regimes give the claimed uniform rate. Taking the trace
over \(N^2\) states and dividing by \(N\) adds only \(O_s(N^{-1/3})\);
no bound on the actual value of \(V_N\) or on a singular-value
tail is needed. The fixed test does not determine the value of its trace.

## T8. An ordinary Hermitian micro-count at the pinned pair center

All notation and assumptions are as above. In particular \(\mathscr B\) is the explicit Hermitian matrix of T1 on \(N^2\) states, \(s>0\) is fixed, \(r=e^{-s/N}\), \(d=(1+r)/(1-r)\), \(T=\operatorname{ord}_N S\), \(Q_a\) is the exact bare pair projection at the grid point \(a\bmod T\), and \(J_0=\lfloor.004\log N\rfloor\). All dimensions tend to infinity through odds, and all traces and Schatten norms below are unnormalized except \(\operatorname{tr}=\operatorname{Tr}/N\) on the single-particle space. The statement is not a value or a sign theorem for the off-diagonal count.

The actual eigenvalues of \(\mathscr B\) suffice for the following **unconditional additive** transfer with no angular integration, matrix correction or singular-vector data:
\[
 \boxed{\quad
 \frac1N\left\{\operatorname{Tr}(I+d^2\mathscr B^2)^{-1}
           -\operatorname{Tr}\frac{D^2}{d^2+D^2}\right\}
    =\frac{s}{2}+sF_N(s)+O_{\tau,s}\left(\frac{\log\log N}{\log N}\right).
 \quad}                                                               \tag{S1}
\]
Here the second term on the left is separately computable from the known bare grid and multiplicities; it is not assumed small. In addition the matrix transfers (T2), (T3), (T9) have errors \(O_{\tau,s}(N/\log N)\), \(O_{\tau,s}(1/\log N)\), \(O_{\tau,s}(1/\log N)\), respectively. The last statement concerns the actual prescribed tent, not just smooth approximants.

### S2. Uniform control of the multiplicity weight by sparse Clifford decomposition

Set \(H=H_N=\prod_{p\mid N}(1+(1+1/p)/(p-1))\) as in T2. For each \(0<|m|\le J_0\) we claim
\[
  \sup_a\left|\operatorname{Tr}(Q_a\mathcal U^m)\right|
     \ll_\tau \frac{N^2 H}{T J_0}.                                   \tag{S2}
\]
The only additional analytic input is TRACE-749 (F12): for \(0<|b|,|c|,|m|\le J_0\), and **arbitrary** Weyl labels \(v,w\),
\[
  \left|\operatorname{tr}\big((D_w M^c)^* U^m(D_v M^b)U^{-m}\big)\right|
           \ll_\tau N^{-1/10}.
\]
Here \(D_v\) denotes a unitary raw Weyl, unrelated to the bare tangent D.

Let \(E_j\) be the bare M-eigenprojections with multiplicities \(m_j\) and set \(t_j=\operatorname{Tr}(E_j U^m)\). Define
\[
 W_{\rm mult}=\sum_j m_j E_j
       =T^{-1}\sum_{h=0}^{T-1}\overline{\operatorname{Tr} M^h}\, M^h,
 \qquad
 Y=J_0^{-1}\sum_{b=0}^{J_0-1} M^{-b}U^m M^b.
\]
The first formula follows from grid orthogonality with any common rotation. As \(E_jY E_j=E_j U^m E_j\), Cauchy in each eigenspace gives
\[
    |\operatorname{Tr}(Q_a\mathcal U^m)|
    \le\sum_j|t_j|^2
    \le\operatorname{Tr}(W_{\rm mult}YY^*).
\]
In this expansion the terms with the two b-indices equal contribute exactly
\(J_0^{-1}\operatorname{Tr}W_{\rm mult}=J_0^{-1}\sum m_j^2\le N^2H/(T J_0)\) by (T5). For a nonzero index difference \(0<|\ell|<J_0\) it remains, up to \(N^2/T\), to bound
\[
 \sum_{h<T}\frac{n_h}{N}|\operatorname{tr}(M^h X)|,\qquad
 X=M^{-\ell}U^m M^\ell U^{-m},\quad n_h=|\operatorname{Tr} M^h|.  \tag{S3}
\]
This follows by cyclicity moving the right bare power next to the left one.

The divisor calculation at exponent one in T2 yields
\[
   \Lambda:=\sum_{h<T}n_h/N
    \le\sum_{a\mid N}(a/N)(T/T_a)
    \le \#\{a:a\mid N\}\prod_{p\mid N}(1+1/p)
    =N^{o(1)} .
\]
For the last equality it suffices to bound the number of divisors by \(O_\epsilon(N^\epsilon)\) for every fixed \(\epsilon>0\): at sufficiently large p, \(b+1\le 2^b\le p^{\epsilon b}\), and at the finitely many remaining p the same estimate holds with a constant per prime. The product is bounded by the divisor count.

For \(n_h\ge N^{1-\delta}\), \(M^h\) commutes with every Weyl indexed by \(\ker(S^h-I\bmod N)\) in the appropriate exact Egorov convention. This subgroup has size \(n_h^2\) by T2. Hence the Weyl expansion of \(M^h\) is supported on its symplectic annihilator of size \(N^2/n_h^2\) (the modular symplectic pairing is perfect, or sum the subgroup characters over all labels). Its coefficient \(\ell^2\) norm is one by normalized HS unitarity, so its \(\ell^1\) norm is at most \(N^\delta\). Each resulting trace in (S3) is bounded by (F12): a left factor \(D_v M^{-\ell}\) is the adjoint, up to a unit scalar, of a Weyl times \(M^\ell\); both bare powers in the estimate are \(\ell\), and the lag is m. The whole high-\(n_h\) contribution is \(O_\tau(\Lambda N^{-1/10+\delta})\).

For \(n_h<N^{1-\delta}\), the sum of squared weights \((n_h/N)^2\) is at most \(N^{-\delta}\Lambda\). The Gram of the unit vectors \(M^{-h}\) in normalized HS has each absolute row sum exactly \(\Lambda\) by projective periodicity. Hence
\(\sum_{h<T}|\operatorname{tr}(M^h X)|^2\le\Lambda\) for the unitary X. Cauchy bounds this contribution by \(N^{-\delta/2}\Lambda\). Take \(\delta=1/15\); the bound on (S3) is \(O_\tau(N^{-1/30+o(1)})\), negligible against \(1/J_0\). The averaged off-diagonal terms therefore prove (S2).

As in T6, Fejér on a radius \(1/(2J_0)\) and the tail bound for \(A^*A\) give
\[
   \sup_a\operatorname{Tr}(Q_a A^*A)
      \ll_{\tau,s} N^2 H/(T J_0).
\]
The summable midpoint weights for \(B^*B\) and \(TH\ll N\) then give
\[
          \|AB\|_{\rm HS}^2\ll_{\tau,s}N/J_0.                       \tag{S4}
\]
This implies the improved T2/T3/T9 rates by their proofs without any further change.

For completeness \(H\ll\log\log N\) needs only elementary bounds. Each local factor is \((1+p^{-2})/(1-p^{-1})\). Primes \(p>\log N\) cost a bounded factor since their count among divisors is \(O(\log N)\); the numerators including small primes cost a bounded factor by summability. For \(x=\log N\), the product of \((1-p^{-1})^{-1}\) up to x is \(O(\log x)\): use \(u=1+1/\log x\), bound the product with exponent u by \(1+1/(u-1)\) using the positive Dirichlet series, and bound the log difference by \(C(u-1)\sum_{p\le x}\log p/p=O(1)\). The last prime sum is \(O(\log x)\) by dyadic subdivision, since \(\sum_{j<p\le2j}\log p\le\log\binom{2j}{j}\le 2j\log2\) for integer j.

### S3. Scalar cancellation of the first mixed terms

Use \(Z=B+L(I-AB)^{-1}A L\) from T4 and \(\|B\|\le\rho_s<1\). Expanding the first two terms and taking the trace gives
\[
  \operatorname{Tr}(Z-B-A)
     =-2\operatorname{Tr}(AB)+\operatorname{Tr}(AB^2)
                      +\operatorname{Tr}(A^2B)+O_s(\|AB\|_{\rm HS}^2).
                                                                    \tag{S5}
\]
Indeed \(\operatorname{Tr}(LAL)=\operatorname{Tr}(A(I-B)^2)\);
in \(\operatorname{Tr}(LABAL)\) the two unwanted terms are traces of \((AB)^2\) and \((AB)^2B\). Higher powers cost the same HS square times a geometric series by the trace ideal inequalities. No commutation of A and B is used.

On an eigenvalue \(\mu\) of \(\mathcal M\), put \(z=-e^{i\phi}\bar\mu\). Then \(z^T=-1\) and
\[
             B=\frac{1-r}{2}\frac{1+z}{1-rz}.
\]
Thus in \(B=\sum_{h=0}^{T-1}b_h\mathcal M^{-h}\) every \(|b_h|\ll_s N^{-1}\): use \((1-rz)^{-1}=(1+r^T)^{-1}\sum_{h<T}r^h z^h\), then fold the one endpoint by \(z^T=-1\). The coefficients of \(B^2\) obey the same bound, by cyclic convolution and \(T=O(N)\). Taking absolute values before this midpoint folding would lose control when \(T\ll N\).

The decisive positivity uses the true two-particle lift. For \(j=1,2\) and every h,
\[
 \operatorname{Tr}(A^j\mathcal M^{-h})\ge0.
\]
Indeed A has an absolutely convergent power series in \(\mathcal U\) with nonnegative coefficients and \(\operatorname{Tr}(\mathcal U^m\mathcal M^{-h})=|\operatorname{Tr}(U^m M^{-h})|^2\). The series squared has the same positivity. Sum over h to get exactly \(T\operatorname{Tr}(Q_0 A^j)\). For \(j=1\) the trace on the right is real, hence \(\operatorname{Tr}(Q_0 A^*A)\) since \(\Re A=A^*A\). For \(j=2\), normality and expansion in the A eigenbasis give \(|\operatorname{Tr}(Q_0 A^2)|\le\operatorname{Tr}(Q_0 A^*A)\). Thus each of the three mixed traces in (S5) is bounded by
\[
     (C_s T/N)\operatorname{Tr}(Q_0 A^*A)\ll_{\tau,s}NH/J_0.
\]
Now \(\Re \operatorname{Tr}Z=\operatorname{Tr}(I+d^2\mathscr B^2)^{-1}\), and \(\Re \operatorname{Tr}B=\operatorname{Tr}D^2/(d^2+D^2)\). Take real parts and use (S4) and the exact physical trace in (T3). This proves (S1) without any estimate or boundedness hypothesis on \(F_N(s)\).

At fixed real s, agreement with \(s/2+(1-e^{-s})/s\) on an open interval would settle the canonical band by positivity and Laplace uniqueness; (S1) alone does not establish that agreement. At a single s the ordinary count and the directly canonical singular-value test (T9) are not interchangeable.
