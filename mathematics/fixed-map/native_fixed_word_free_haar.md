# Fixed-word free Haar limits for the literal and bare maps (BGS-TRACE-993)

Let \(N\) tend to infinity through odd integers, in particular \(N=41^n\).
Use the original ordinary Weyl chart, zero character and real pinned
coupling \(\tau=10^{-80}\). Put \(V_N=U_N M_N^*=\exp(iN\tau A_N)\);
\(V_N\) here denotes a **matrix**, not the scalar BGS observable.
For any fixed finite list of distinct integers \(j\), put
\(V_{j,N}=M_N^j V_N M_N^{-j}\).

**Theorem.** In normalized, fixed-word \(*\)-moments, both the pair
\((M_N,U_N)\) and each such list \((V_{j,N})_j\) converge to free Haar
unitaries. More explicitly, for a word \(w\) in the corresponding
formal generators and a single fixed smooth torus symbol \(f\),
\[
 \operatorname{tr}_N[\operatorname{Op}_N(f)w_N]
 \longrightarrow
 \left(\int_{\mathbb T^2} f\right)\mathbf1_{\{w=1\}} .
\]
This theorem is about the literal fixed-coupling matrices in a common
physical basis. It gives no microscopic spectral comparison, no
Heisenberg-time cancellation, and no strong free convergence of
arbitrary polynomials. The same proof applies to any fixed real
nonzero algebraic \(\tau\) in this same family. This extends the named
mixed-word scope; the single-kick Haar limit and its stronger quantitative
estimate already appear in [TRACE-106](physical_kick_trace_decay.md).

## Native ordinary chart and the derivative at the common fixed point

The [fixed model](fixed_map_path_model.md) specifies the exact forced
half-shift in the ordinary symbol, the Hamiltonian \(X_g=(g_p,-g_q)\),
the kick time \(\tau/(2\pi)\), and \(S=\begin{pmatrix}3&4\\2&3\end{pmatrix}\).
The convention is pullback by \(S\circ\Phi\) under \(U_N(\cdot)U_N^*\);
\(\Phi\) is the time-\(\tau/(2\pi)\) kick. Products of such pullbacks
reverse the order of classical maps. The maps \(S\) and \(\Phi\) both
fix the origin.

For \(h=2\pi q,t=2\pi p\), let \(r(h)=(1-\cos 7h)(1+\cos h)\).
At \(h=0\) the functions \(r(h)\) and \(r(h+\pi)\) and their first
derivatives vanish; their second derivatives are respectively \(98\)
and \(2\). The exact ordinary symbol, which contains the **shifted**
\(p\)-dependent term, has Hessian in \((h,t)\) at the origin with just
one nonzero entry
\[
  -49+98/10+2\cos\alpha/100=-9803/250,
  \qquad \cos\alpha=-3/5 .
\]
In physical coordinates the Hessian is multiplied by \((2\pi)^2\).
Consequently
\[
 D\Phi(0)=I+aL_0,\qquad L_0=e_2e_1^{T},\qquad
 a=(9803/125)\pi\tau .
\]
In particular \(L_0^2=0\), \(a\ne0\), and \(a\) is transcendental
for the stated algebraic nonzero \(\tau\). If the inverse pullback
convention is used, all words are replaced by the corresponding
inverse-convention words and the argument below is unchanged.

## Excluding identity words by the exact linearized action

Conjugated kicks quantize \(S^{-j}\Phi S^j\), whose derivative is
\(I+aL_j\) with \(L_j=S^{-j}L_0S^j\). Powers with any integer exponent
\(m\) have derivative \(I+maL_j\). After cyclic reduction, any nonidentity
word in the conjugated letters either contains one nonzero power of
one letter, giving a nontrivial infinite-order shear, or has cyclic
blocks \(j_1^{m_1}\cdots j_r^{m_r}\), \(r\ge2\), with nonzero \(m_i\)
and all cyclically adjacent \(j_i\) distinct. Its derivative trace is
a polynomial in \(a\) over the rationals. The coefficient of \(a^r\),
up to reversing the displayed cyclic order, is
\[
 \left(\prod_i m_i\right)
 \prod_{i\text{ cyclic}}(S^{j_i-j_{i+1}})_{12}.
\]
This follows by multiplying \(L_j=(S^{-j}e_2)(e_1^TS^j)\) as rank-one
outer products. For \(d\ne0\), \((S^d)_{12}\ne0\): it is
\(4(\lambda^d-\lambda^{-d})/(\lambda-\lambda^{-1})\), with
\(\lambda=3+2\sqrt2>1\). Hence the trace is transcendental and the
derivative has infinite order, since finite-order matrices have
algebraic trace. Cyclic conjugation preserves this conclusion.

Now consider formal words in \(M,V\). If the total exponent of \(M\)
is \(r\ne0\), the derivative trace polynomial at \(a=0\) equals
\(\operatorname{Tr} S^r>2\). A nonconstant such polynomial has
transcendental trace at \(a\); a constant one has trace \(>2\).
Either excludes finite order for the two-by-two derivative.
If the total exponent is zero, collect the \(M\) factors to the right.
The result is a nonempty reduced word in conjugated kicks whenever
the original reduced word was nonempty: the conjugating exponents are
partial sums of the \(M\) powers, and consecutive ones differ across
each nonzero internal \(M\)-power block. The preceding argument then
applies. Finally, \(U=VM\) and \(V=UM^*\) are inverse free-group basis
changes. Thus every nontrivial mixed formal word has an infinite-order
analytic canonical map, as does each of its fixed nonzero powers.

## Passing to traces

Use the ordinary Weyl product, normalized trace and fixed-time Egorov
estimates in [FM-013](fixed_time_wavepacket_trace_bound.md) and
[TRACE-106](physical_kick_trace_decay.md). They compose for each **fixed**
word. Any nonidentity analytic canonical word has a null fixed set:
write its torus displacement via the real analytic differences of
the coordinates under a standard sine/cosine embedding, and use the
zero-set theorem for a nonzero analytic function. The result above
excludes identity maps by their derivative at a common fixed point.

To see the trace consequence, choose a smooth partition of squares
on the torus. All but a residual cutoff of arbitrarily small area
are supported in open sets disjoint from their images under the
word's map. Trace cyclicity, Egorov and the Weyl product formula
make the corresponding sandwiched trace tend to zero; its leading
symbol contains the product of two displaced supports. With a
single weight \(f\), the residual trace is bounded by
\(\|\operatorname{Op}_N(f)\|\,\operatorname{tr}_N\operatorname{Op}_N(b)^*
 \operatorname{Op}_N(b)\), which tends to a constant times the
residual area. Shrinking that area after the limit proves the
nonidentity case. An identity word reduces exactly as a matrix word
and uses the usual trace-symbol limit. This argument permits one
smooth weight; it does not assert freeness from inserted arbitrary
pseudodifferential observables.

## Consequences and limits of the method

Every fixed nontrivial reduced word has a Haar macroscopic
eigenphase law by applying the theorem to its fixed powers.
In particular \(U_N^kM_N^{-k}\) for each fixed \(k\ne0\) has Haar
eigenphases, and real phase-optimized operator and normalized
Hilbert--Schmidt distances between \(U_N^k\) and \(M_N^k\) tend to
\(2\) and \(\sqrt2\), respectively. The operator statement follows by
a finite arc cover and an eigenvalue near the antipode of every scalar
phase. For a finite Laurent polynomial the normalized squared
Hilbert--Schmidt norm tends to the sum of the squares of its combined
reduced-word coefficients, not a strong-norm upper bound.

The origin trace \(6\pm4a\) of the physical classical map differs
from \(6\) for the bare map at every point, so these two fixed
classical maps are not \(C^1\)-conjugate. In particular a fixed
canonical change of basis admitting Egorov cannot yield an
operator-small conjugated comparison. This does not exclude arbitrary
dimension-dependent spectral matching.

A finite-family diagonal argument gives some non-effective horizon
\(L(N)\to\infty\) of uniform small word traces: for each integer \(r\)
first take \(N\) large enough for all nonidentity words of length at
most \(r\) to have error \(<1/r\), then let \(r\) increase by steps.
There is no quantitative rate from this argument. Explicit growing
lengths would require uniform bounds on near-fixed sets of the
classical words in addition to their analytic derivative
nonidentity and semiclassical error constants. No such bound or
microscopic BGS consequence is asserted here.

## A rate at each fixed nontrivial word

For a fixed word and fixed smooth left weight one can obtain some
word-dependent power decay \(O_{w,f}(N^{-\eta_w})\) with
\(\eta_w>0\). This does not give a common exponent for words of
varying lengths. Let \(G_w(x)\) be the sum of squared chordal
displacements of its analytic canonical map in the sine/cosine
embedding. This is a fixed nonnegative analytic function, not
identically zero. Near each point a directional derivative of a
finite order is bounded away from zero (order zero is allowed
where the function is nonzero). Choose finitely many such
coordinate boxes. The one-dimensional sublevel estimate, followed
by Fubini, gives \(\operatorname{vol}\{G_w\le \delta^2\}
\le C_w\delta^{2/m_w}\) for some finite \(m_w\ge1\).
For completeness, on an interval where \(|g^{(m)}|\ge c>0\),
a subset of measure \(d\) with \(|g|\le\epsilon\) contains \(m+1\)
points separated by \(d/(2m+2)\). The divided-difference formula
bounds its \(m\)-th divided difference by
\((m+1)\epsilon(2m+2)^m/d^m\), while the generalized mean value
formula bounds it below by \(c/m!\). The claimed sublevel estimate
follows.

Use a square partition at spatial radius \(c_w\delta\), with bounded
overlap and \(O_w(\delta^{-2})\) cutoffs, where \(c_w\) is sufficiently
small in terms of the Lipschitz bound of the fixed canonical map.
The cutoffs meeting the \(\delta\)-near-fixed set are contained in
a constant enlargement of that set. All other cutoffs are displaced.
The quantitative ordinary Weyl product and fixed-time Egorov errors
use only finitely many seminorms, and hence grow as a fixed power
of \(\delta^{-1}\) for this partition. Including the number of
cutoffs and the trace-symbol error gives a total
\(O_{w,f}(N^{-1}\delta^{-A_w})\) for some finite \(A_w\ge1\).
Use the sublevel estimate on the residual supports and take
\(\delta=N^{-1/(2A_w)}\). This proves the claimed fixed-word power
decay. None of the exponents or constants here is uniform over
a family of growing word length.
