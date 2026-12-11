# A fixed insertion history selects one force bin: uniform screening for cat channels

**BGS-TRACE-476 (scoped).**

Let \(C=\begin{pmatrix}a&b\\ c&d\end{pmatrix}\in{\rm SL}_2(\mathbb Z)\),
\(b\ne0\), \(N\ge3\) odd and \(\gcd(b,N)=1\). On the \(N\)-site grid take the
free quadratic unitary
\[
 M_{xy}=N^{-1/2}\zeta_N e_N((d x^2-2xy+a y^2)/(2b)),\quad
 e_N(u)=\exp(2\pi i u/N),\quad |\zeta_N|=1,
\]
with modular division; unitarity follows from character orthogonality in
the mixed term. Allow time-dependent, even different positive and negative
kicks \(U_j^\pm=\exp(iN\tau_j^\pm A_j^\pm)M\), with real \(\tau_j^\pm\)
and Hermitian Weyl series \(A_j^\pm=\sum_{k,l}c_{kl,j}^\pm W_N(l,k)\),
in the row-shift convention \(W_N(l,k)u_x=(-1)^{kl}
e_N(k(x+2^{-1}l))u_{x+l}\). This includes analytic, non-finite symbols:
for the chosen \(s>0\) assume finite uniform bounds
\[
 H(k,l)=|bk+dl|+|l|,\quad
 w_{j,s}^\pm=|\tau_j^\pm|\sum_{k,l}|c_{kl,j}^\pm|e^{sH(k,l)},\quad
 w_s=\sup_j(w_{j,s}^++w_{j,s}^-).
\]
Assume the underlying Fourier series are absolutely summable; this is
automatic from a finite exponential coefficient norm and also required
for a zero-coupling series if it is separately specified. Put
\(t=a+d\).
For a pair of words let \(D_i=x_i-y_i\) and
\[
     \nu_i=(L_tD)_i=tD_i-D_{i-1}-D_{i+1}\pmod N.
\]
Use cyclic times for a closed trace and the \(m-1\) interior times for
an \(m\)-edge open transfer, leaving all endpoint labels arbitrary. Fix
\(\delta>0\), call time \(i\) bad if \(|\nu_i|_N\ge\delta N\), and record
the **exact** bad value there or a single clean symbol elsewhere.
Let \(\mathcal E_\gamma\) be the open doubled-coordinate transfer restricted
to exact censored profile \(\gamma\). It is a linear map on \(N\times N\)
matrices, not assumed positive or trace preserving. Let \(Z_\gamma\) be
the analogous original closed signed subtotal. Their unfiltered sums are
the exact left/right propagation and the two corresponding trace product,
respectively.

**Theorem.** If \(\eta=s\delta-2w_s>0\), put \(p_N=e^{-\eta N}\).
Uniformly in allowable times, analytic symbol tails and endpoint states,
\[
\begin{split}
 \sum_{\gamma\ne *^{m-1}}\|\mathcal E_\gamma\|_\diamond
     &\le (1+2p_N)^{m-1}-1,\\
 \sum_{\gamma\ne *^m}|Z_\gamma|
     &\le N^2[(1+2p_N)^m-1].                                    \tag{1}
\end{split}
\]
For the single difference between the unrestricted transfer/trace and
the all-clean one, the same bounds hold with \(2p_N\) replaced by \(p_N\).
The open diamond estimate is dimension-free outside its exponential and
holds with arbitrary ancilla: the input may be entangled. In particular
the open error tends to zero if \(m=o(e^{\eta N})\), for example throughout
\(m\le e^{\eta N/2}\); an upper bound \(m\le e^{\eta N}/2\) by itself
only keeps the error bounded, not tending to zero. The same closed
conclusion holds when \(N^2m e^{-\eta N}\to0\), including Heisenberg
and every fixed polynomial window. No cancellations across the discarded
profiles are used. **No hyperbolicity assumption is needed for (1).**

## 1. Why there is no polynomial dimension factor per resolved bin

Fix any required bad-time set \(S\) of size \(j\). Expand **only** the
kicks on edges \(E(S)\) incident to \(S\) in each color. All other
edges are their genuine unexpanded unitaries; \(|E(S)|\le2j\) in the
open or cyclic case even at short periods. A fixed ordered history
\(\omega\) of the touched exponential expansions has scalar coefficient
\(c_\omega\) (including factorial denominators). After taking out that
coefficient each touched edge is a unitary product of Weyl translations
times \(M\), with a harmless scalar phase. An insertion \((k,l)\) adds
the two integer frequencies \((bk+dl,-l)\) at the left and right ends
of its edge: indeed
\[
 (W_N(l,k)M)_{xy}/M_{xy}
   = {\rm const}_{N,k,l}\ e_N(b^{-1}[(bk+dl)x-ly]).
\]
Repeated insertions add their frequencies, because Weyl multiplication
only changes the constant phase. Shifting \(x_i,y_i\) jointly by \(bu_i\)
at each \(i\in S\) changes the two bare-edge phases by
\(\sum_{i\in S}\nu_i u_i\); differentiating the quadratic on both incident
edges proves it also when neighbors coincide. Write \(h_i^\pm(\omega)\)
for the total added colored frequency at \(i\). Untouched edges have no
interior endpoint in \(S\). Exact character orthogonality therefore kills
every prescribed restricted \(S\)-tuple except
\[
       \nu_i=h_i^-(\omega)-h_i^+(\omega),\qquad i\in S.          \tag{2}
\]
This holds **entry by entry for open endpoints** as well as for the closed
trace: fixing a tuple of differences does not disturb common-shift
invariance. For a fixed \(\omega\) all \(S\)-bin transfers sum to its
unrestricted transfer; all but the one tuple (2) vanish. Consequently
its surviving transfer is *exactly the unrestricted one*. On the open
chain this is \(X\mapsto V_+X V_-^*\), with \(V_+,V_-\) unitary, and
so has diamond norm exactly one even after an arbitrary ancilla. In the
closed case its scalar modulus is at most \(N^2\). This is why neither
Fourier resolution of \(N^j\) bins nor endpoint dimension estimates are
necessary. It is not a bound on the positive total variation of individual
coordinate paths.

If the entire tuple (2) is bad, all small modular representatives have
combined magnitude at least \(\delta Nj\), and the sum of the \(H(k,l)\)
over the inserted modes is at least this large. Distinct tuples in (2)
get **disjoint sets of histories**. Summing absolute coefficients once
per history and using its exponential majorant gives
\[
 \sum_{\omega:\ (2)\ {\rm all\ bad}} |c_\omega|
 \le e^{-s\delta Nj}\prod_{i\in E(S)}e^{N(w_{i,s}^++w_{i,s}^-)}
 \le e^{-\eta Nj}.                                               \tag{3}
\]
Each exponential uses its own exact ordered Taylor series; absolute
summability justifies all interchanges. One can retain the first,
inhomogeneous form of (3) if it is sharper.

For each nonempty exact active set \(T\) and its prescribed values \(v_T\),
expand the clean indicators outside \(T\). The terms now require all
sites in \(S\supset T\) to be bad, while prescribing the values on
\(T\). Sum their norms over \(v_T\). For each such \(S,T\), histories in
(3) are partitioned by their \(T\)-tuple, so the resulting norm sum
costs at most \(p_N^{|S|}\), not \(N^{|T|}p_N^{|S|}\).
There are at most \(2^{|S|}-1\) nonempty \(T\subset S\). The binomial sum
proves (1). For the single clean transfer, ordinary inclusion-exclusion
uses only one term per \(S\). For the original literal kernel take
\(a=d=3,b=-4,c=-2\): the shift used here is the negative of the
\(+4u\) convention of the [native Ward theorem](physical_native_block_ward_pell_fibers.md),
so both \(\nu\) and \(h^\pm\) change sign and all thresholds coincide.
With \(s=1/36,\delta=10^{-75},\tau=10^{-80}\) one has
\(\eta>\delta/50\) from \(\sum|c_{kl}|\le52,\ H\le36\).
The [native cluster proof](physical_native_uniform_force_shadowing.md)
gives an independent proof of uniform-in-time suppression with weaker prefactors.

Two fixed bare cats may even differ between the colors if they have the
same \(b\) and trace \(t\). On the circle the unperturbed cyclic quadratic
action then coincides; on an open chain only the two fixed endpoints can
have additional diagonal phases. Thus (1) is unchanged, with the respective
\(d_\pm\) used in \(H_\pm(k,l)=|bk+d_\pm l|+|l|\).
In particular no symmetry of the two kicks was needed to achieve a
dimension-free diamond bound.

## 2. Hyperbolic shadows and the exact modular arithmetic

If \(|t|>2\), the real periodic operator \(L_t=tI-S-S^{-1}\) and its
Dirichlet restriction to the open interior both have inverse sup norm
at most \(1/(|t|-2)\), by the Neumann series in \((S+S^{-1})/t\).
On a clean word take the small real lifts \(r_i\) of \(\nu_i/N\), and
solve \(L_t\varepsilon=r\) periodically or with zero endpoint corrections.
Then \(D_i/N-\varepsilon_i\pmod1\) follows the exact bare difference
recurrence and stays within \(\delta/(|t|-2)\) of the original path.
It has the original coordinate endpoint differences in the open case
and is periodic in the cyclic case. It is unique in that tube when
\(2\delta(|t|+2)/(|t|-2)<1\): the difference of two shadows has small
real lifts, whose \(L_t\)-image consists of integers of modulus \(<1\);
invertibility then forces those lifts to vanish. The proof does not give
unique shadows for the parabolic boundaries \(t=\pm2\). For the two-color
case the shadows describe differences of histories, not classical
tracking of a single quantum state or Egorov through the total time.

For the periodic force equations put
\(B_t=\begin{pmatrix}t&-1\\1&0\end{pmatrix}\) and \(z_i=(D_i,D_{i-1})^T\).
The condition \(L_tD=-h\) is
\[
 z_{i+1}=B_t z_i+(h_i,0)^T,\qquad
 (B_t^m-I)z_0=-\sum_i B_t^{m-1-i}(h_i,0)^T .
\]
Thus every nonempty modular force fiber has precisely
\(K=\#\ker(B_t^m-I\bmod N)\le N^2\) points. If
\(\sigma_1,\sigma_2\) are the two integral Smith factors (pad by zeros
at rank loss), \(K=\gcd(N,\sigma_1)\gcd(N,\sigma_2)\).
The unperturbed squared trace equals \(K\), by the same joint-shift
orthogonality and \(Q(D)=(2b)^{-1}D^TL_tD=0\) on the kernel.
This is generally not a square: for
\(C=\begin{pmatrix}2&1\\1&1\end{pmatrix}\), \(N=5,m=2\), the Smith
factors of \(B_3^2-I\) are 1 and 5, so \(K=5\). The native perfect-square
simplification is arithmetic special structure, not a universal cat claim.

For a force-only test and a fully expanded closed pair history, when
one solution \(D_0\) exists, summing over \(D_0+\ker L_t\) also forces
the positive source individually to lie in \({\rm im}\,L_t\); then the
negative source does too. Indeed the additional character on the kernel
is \(e_N(b^{-1}h^+\cdot\kappa)\), and a symmetric operator has
\((\ker L_t)^\perp={\rm im}\,L_t\) under the perfect finite pairing.
This optional refinement is not needed for (1) and generally fails
for arbitrary weights within the same force fiber.

## 3. A nonautonomous extension of the exact-bin argument

One may even replace the cat by a common time sequence
\(C_j=\begin{pmatrix}a_j&b_j\\ c_j&d_j\end{pmatrix}\), with every
\(b_j\) invertible modulo \(N\), shared between the two colors. At
interior time \(i\) choose a nonzero common multiple \(m_i\) of \(b_{i-1}\)
and \(b_i\) that is a unit modulo \(N\) (their signed product suffices).
A common shift by \(m_i u_i\) gives the integer stencil
\[
 \nu_i=m_i\left[
 (d_i/b_i+a_{i-1}/b_{i-1})D_i-D_{i-1}/b_{i-1}-D_{i+1}/b_i\right].
\]
The two edge frequencies of \((k,l)\) on edge \(j\) are
\(((m_j/b_j)(b_jk+d_jl),-(m_{j+1}/b_j)l)\). At unused open endpoints
choose any multiples that are units; endpoint frequencies only enlarge
the majorant. With \(H_j\) the sum of their moduli, the argument
(2)-(3) and (1) is unchanged if the corresponding \(w_s\) is finite
and \(s\delta>2w_s\). For the constant-cat specialization choose
\(m_i=b\) to recover the earlier normalization. This algebraic
nonautonomous claim does not silently assume uniform hyperbolic shadowing:
if a real periodic/Dirichlet stencil is known independently to have
inverse sup norm \(K\), the same correction has size \(K\delta\), and
uniqueness additionally requires a corresponding small-lift bound.
Otherwise no such dynamical conclusion is asserted.

All screening is for exact signed physical sums or maps. It neither
bounds the individual oscillatory summands in absolute value nor computes
their interference in the clean shadows, and gives no deterministic
random-matrix spectral law on its own.
