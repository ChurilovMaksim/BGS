# The root-energy and relative-only regimes are sharp under full short-power flatness

**BGS-TRACE-441 (scoped).**

This is **not the nonlinear BGS unitary**. It is an explicit family of
deterministic odd-dimensional unitaries in a prescribed coordinate basis,
with exactly the same random flat-phase preparation, satisfying even
\(\max_{x,y}|(U^r)_{xy}|\le200^r/\sqrt N\) for all integers \(r\ge1\).
It shows what cannot follow from this short-power input and the preparation
alone. On one full contiguous unweighted Heisenberg band, with \(T\asymp\log N\),
\[
 \operatorname{Var}H\asymp (\mathbb EH)/T,\qquad
 \Pr(|H-C-L|\ge c\sqrt N/T)\ge c',\qquad
 \Pr(|\sqrt H-\sqrt{C+L}|\ge c/\sqrt T)\ge c'
\]
for fixed positive constants and all large dimensions in the sequence.
Thus the [physical upper theorem](physical_native_band_exponential_tails.md)
cannot generally be turned into absolute energy concentration when its
central band energy grows, nor into uniformly \(o_{\Pr}(1/\sqrt T)\)
root-energy error. No claim is made that the physical BGS spectrum
attains these adverse bounds.

### Exactly flat enough at all short powers

Set \(K=2^m\), \(N=5^{2^m}\), and use the finite field
\(\mathbb F_N\). Here \(\log N=(\log 5)K\) and \(3K\mid N-1\):
\(5\equiv-1\pmod3\) and repeated squaring gives the asserted power of 2.
In the multiplicative cyclic group choose characters \(\chi,\psi\) of
orders \(K,3\). Use an additive Fourier basis of the field as the
eigenbasis of the unitary, with eigenvalues indexed by \(x\in\mathbb F_N\)
as follows:
\[
  \lambda_0=1,\qquad
  \lambda_x=\begin{cases}\chi(x),&\psi(x)=1,\\
                       e^{\pi i/K}\chi(x),&\psi(x)\ne1 .
           \end{cases}
\]
The two character coordinates are independent on the nonzero field
elements because their orders are coprime. Thus the even and odd sites
of the \(2K\)-root circle have multiplicities respectively
\((N-1)/(3K)\) and \(2(N-1)/(3K)\), with just one additional copy at
1. The native position basis is the coordinate basis related to this
eigenbasis by the flat additive Fourier transform; it need not be the
torus quantization of any prescribed classical map.

For \(1\le r<K\) put \(z=e^{\pi i r/K}\). On nonzero \(x\),
\(\lambda_x^r=\chi^r(x)[z+(1-z)(1+\psi(x)+\psi(x)^2)/3]\).
All three multiplicative characters \(\chi^r\psi^j\) are nontrivial,
and coefficient absolute sum is at most \(7/3\).
For a nontrivial additive character, the Fourier sum of any nontrivial
multiplicative character has modulus \(\sqrt N\). Indeed in the squared
sum substitute \(x=uy\): the inner sum over \(y\ne0\) is \(N-1\) if
\(u=1\), and \(-1\) otherwise. Summing the multiplicative character of
\(u\) gives \(N\). At the trivial additive character that sum is zero.
Every matrix entry is the appropriate additive Fourier sum divided by
\(N\), including the extra \(x=0\) contribution of at most \(1/N\).
Thus \(\max|(U^r)_{xy}|\le4/\sqrt N\) for \(1\le r<K\);
for \(r\ge K\) the trivial bound one suffices since \(200^K>\sqrt N\).
Adjoints cover negative powers. In particular this is stronger than
merely arranging vanishing short normalized scalar traces.

### A completely positive contiguous time band

Let the band be \(0\le r<M=2K\lfloor N/(2K)\rfloor\sim N\), all weights
one. Write \(P_i\) for the \(2K\) phase projections, \(p_i={\rm tr}_N P_i\),
and \(\delta_i=\langle w,P_iw\rangle-p_i\). Put \(P=\sum_{i\text{ even}}P_i\),
\(\delta=\langle w,Pw\rangle-\alpha_N\), \(\alpha_N={\rm tr}_N P\to1/3\).
Let \(a=(N-1)/(3N)\), \(b=2(N-1)/(3N)\).
Orthogonality along complete \(2K\)-cycles gives exactly
\[
  H=M\sum_i(p_i+\delta_i)^2,\quad C=M\sum_i p_i^2,\quad L=M/N,
\]
\[
 H-C=\frac{2M(a-b)}K\delta+\frac{2M}{N}\delta_0+Q,\qquad
                 Q=M\sum_i\delta_i^2\ge0.                              \tag{1}
\]
Since the eigenbasis is flat, each \(P_i\), and also \(P\), has diagonal
entries exactly equal to its normalized rank. Direct independent-phase
pairing therefore yields
\[
 {\rm Var}(\delta)=\alpha_N(1-\alpha_N)/N,\quad
 {\rm Var}(\delta_i)=p_i(1-p_i)/N,\quad
 \mathbb E Q=(M/N)(1-\sum_i p_i^2)=O(1).
\]
For every projection \(R\), the scalar \(\langle w,Rw\rangle\) is
\(2/\sqrt N\)-Lipschitz in the phase angles, uniformly in its rank.
The elementary Gaussian representation of these angles in the linked
tail theorem gives a central fourth moment \(O(N^{-2})\).
Thus \(\|Q-\mathbb EQ\|_{L^2}\le 2M\sum_i\|\delta_i^2\|_{L^2}=O(K)\),
and \(\|(2M/N)\delta_0\|_{L^2}=O(N^{-1/2})\).
The leading term in (1) has standard deviation of order \(\sqrt N/K\),
asymptotically larger than these bounds. Minkowski in both directions
now gives the sharper asymptotic
\[
 {\rm Var}H=(1+o(1))\,
  \frac{4M^2(a-b)^2\alpha_N(1-\alpha_N)}{N K^2}.
\]
As \(C\sim N[(1/3)^2+(2/3)^2]/K\) and \(\mathbb EH=C+O(1)\),
this has precisely the order \((\mathbb EH)/K\).

Finally the exact second moment and fourth-moment bound for \(\delta\)
give \(\Pr(|\delta|\ge c/\sqrt N)\ge c_0>0\) by Paley–Zygmund on
\(\delta^2\). The remainder \(Q+|(2M/N)\delta_0|+L\) is
\(o_{\Pr}(\sqrt N/K)\) by its bounded expectation. Hence
\(|H-C-L|\ge c'\sqrt N/K\) with probability bounded away from zero.
Also \(H/(C+L)\to1\) in probability by the preceding variance formula;
division by \(\sqrt H+\sqrt{C+L}\asymp_{\Pr}\sqrt{N/K}\) gives the
root-scale obstruction. This provides a countermodel for extrapolating
the coarse assumptions, not for the actual native band or a local BGS law.
