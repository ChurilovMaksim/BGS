# Arbitrary plateau limits near the actual map in its own eigenbasis

**BGS-TRACE-722.** Stability obstruction for commuting comparison spectra near the literal map.

## J1. An information barrier at one mean spacing, not a law for U

Let \(U=U_N=e^{iN\tau A_N}M_N\) be the actual zero-character matrix,
\(\tau=10^{-80}\), through all sufficiently large odd dimensions. Put
\[
 V_N(W)=\sum_m w(m/N)|\operatorname{Tr}(W^m)/N|^2,\qquad
 w(t)=16(1-4|t-3/2|)_+^2 .
\]
Use any orthonormal eigenbasis of U, even in multiple eigenspaces.
By [TRACE-113](fixed_kick_uniform_trace_bound.md) there are fixed
\(C_0<\infty\), \(1<a<\sqrt{3+2\sqrt2}\) with
\(|\operatorname{Tr}U^m|\le C_0a^m\) for every \(m\ge1\).
For any integers \(k=k_N\to\infty\) with \(a^{2k}=o(N)\), and **any**
\(v\in(0,\infty)\), there exist comparison unitaries W diagonal in
this same basis with
\[
 \begin{split}
 \det W&=\det U,\qquad
 \operatorname{Tr}W^m=\operatorname{Tr}U^m\quad(1\le m\le k),\\
 \|W-U\|_{\rm op}&=O((\log N)/N),\qquad
 \|W-U\|_{2,\operatorname{tr}}=O(1/N),\qquad
 V_N(W)\longrightarrow v.
 \end{split}                                                       \tag{J1}
\]
Here \(\|B\|_{2,\operatorname{tr}}^2=\operatorname{Tr}(B^*B)/N\).
The constants may depend on the target v. For **\(v=0\)** one may
retain everything except that the normalized Hilbert--Schmidt bound
is \(O(H_N/N)\) for any prescribed \(H_N\to\infty\), however slowly.
In both cases we also retain the uniform pressure-type trace bound.
The trace match holds for the powers of the flat-state compressions
through k, by \(D=Q-zQ'/N\) and logarithmic differentiation,
with \(Q(z)=\det(I-zU)\), and similarly for W. For growth we will
choose \(k\ge c_a\log N\), by increasing the required matching range
to at least \(\lfloor\log N/(4\log a)\rfloor\) if necessary.
For \(m>k\) the unnormalized trace difference is at most
\(mN\|W-U\|_{\rm op}=O(m\log N)=O_a(a^m)\) by telescoping.
Thus \(|\operatorname{Tr}W^m|\le C'a^m\) throughout.

One may require W to have simple spectrum and no algebraic value of
\(\prod_j \lambda_j(W)^{n_j}\) for any nonconstant integer vector n.
No simplicity of U or equality of the two full commutants is needed.
In particular the data in (J1), without the specified limit, do not
even determine the sign of the discrepancy from \(8/3\).
W is not asserted to be the quantization of the physical map. The
auxiliary randomness below only constructs deterministic comparison
sequences; there is no averaging of the physical trace.

## J2. Opposite offsets with a suppressed first moment on the band

Use \(e(u)=\exp(2\pi i u)\) and Fourier transform with kernel \(e(-ux)\).
Fix a nonzero real even smooth g supported on \([-1/2,1/2]\), and set
\(f=|\check g|^2/\|g\|_2^2\). This is an even Schwartz probability
density whose Fourier transform is supported on \([-1,1]\).
All independent offsets X below have density proportional to
\[
                 f(x)e^{-\pi x^2/G},\qquad G=100\log N.             \tag{J2}
\]
The normalizer tends to one. The Fourier transform of the numerator
is the convolution of \(\widehat f\) with
\(\sqrt G e^{-\pi Gs^2}\); at distance at least \(1/4\) from
\([-1,1]\) it is \(O(\sqrt G e^{-\pi G/16})=O(N^{-10})\).
Thus uniformly on \(5/4\le t\le7/4\),
\[
                  |\mathbb E e(tX)|+|\mathbb E e(2tX)|
                            \ll N^{-10}.                           \tag{J3}
\]
All fixed absolute moments are uniformly bounded, and among at most
N draws the maximum is \(O(\log N)\) with probability tending to one
by the Gaussian cutoff.

## J3. Determinant-preserving moves and variance

Write the actual eigenvalues as \(e(x_j/N)\) with
\(0\le x_1\le\cdots\le x_N<N\). For integers \(p\ge1,L>2\)
group consecutive positions in blocks of \(2p\), leaving fewer than
\(2p\) final positions unchanged. First take p and L fixed.
The sum of block spans is at most N, hence we can select
\(\max(0,\lfloor(1-2/L)N/(2p)\rfloor-1)\) blocks of span at most
\(Lp\). The selected fraction of **atoms** tends to \(1-2/L\).
Use the following independent constructions across blocks.

* In an unselected block group the positions into adjacent pairs.
  To each pair add \(+X,-X\) using an independent draw.
* In a selected block let c be the arithmetic mean of its original
  positions, and use one draw X. For the **low** construction use
  the \(2p\) new positions \(c\pm(X+j+1/2)\), \(0\le j<p\).
  For the **high** construction use p copies of \(c+X,c-X\).
  Assign these by any deterministic order. We will remove all
  accidental and intentional multiplicities in J5.

The displacements \(d_j\) sum to zero separately within each selected
block or unselected pair. With probability tending to one,
\[
       \max_j|d_j|=O(\log N),\qquad
       \sum_j |d_j|^2=O(N(1+(Lp)^2)).                              \tag{J4}
\]
These estimates also hold when \(Lp\le\log N\) varies: the weighted
sum of the independent \(X^2\), with weights the numbers of affected
atoms, has expectation \(O(N)\) and variance \(O(pN)=o(N^2)\).
Let \(\widetilde U\) be the resulting diagonal unitary in U's basis.

For a block B put \(Y_B(m)=\sum_{j\in B}e((x_j+d_j)m/N)\).
Its mean on the plateau is \(O(pN^{-10})\).
By (J3), with \(t=m/N\), its expected squared modulus is, respectively,
\[
  2p,\qquad 2\left|\sum_{j=0}^{p-1}e(tj)\right|^2,\qquad 2p^2
\]
up to \(O(p^2N^{-10})\) for the unselected, low and high choices.
For selected blocks, the two halves are complex conjugate sums
after removing \(e(tc)\); the cross term carries \(e(2tX)\).
Thus, putting \(W_0=\int w=8/3\), the three limiting integrated
costs **per atom** are
\[
 W_0,\qquad
 D_p=p^{-1}\int w(t)\left|\sum_{j=0}^{p-1}e(tj)\right|^2dt
        \le 2W_0/p,\qquad p W_0 .
\]
The inequality follows from \(|\sin\pi t|\ge1/\sqrt2\) on the band.
For any prescribed \(v>0\), take p and L large enough that
\[
 (2/L)W_0+(1-2/L)D_p<v<(2/L)W_0+(1-2/L)pW_0 .
\]
Use high and low on deterministic respective fractions of the selected
blocks interpolating between these endpoints, rounding to whole blocks.
The sum of diagonal block costs
\(N^{-2}\sum_m w(m/N)|Y_B(m)|^2\) tends in probability to v by
Riemann sums and independence (each cost is \(O_p(1/N)\) for fixed p).
The same holds with each \(Y_B\) centered, since the total centering
error in these squares is \(o(1)\).

For clarity, the off-diagonal total vanishes in probability as well.
Write \(d_N(y)=\operatorname{dist}(y,N\mathbb Z)\). Two elementary
bounds suffice:
\[
 \left|N^{-2}\sum_m w(m/N)e(my/N)\right|
          \ll N^{-1}(1+d_N(y))^{-2},\qquad
 \sup_y\#\{j:d_N(y-x_j)\le1\}\ll N/\log N.                         \tag{J5}
\]
For the first, the sum of absolute second differences of the weights
is \(O(1/N)\) by the bounded variation of \(w'\) (including its jump).
Use summation by parts twice and the trivial bound.
For the second use the mean-one Fejér kernel of order
\(h=\lfloor\log N/(2\log a)\rfloor\) on angles in turns.
The sum of its translates over all eigenangles at any point is at most
\(N+2C_0\sum_{m<h}a^m=N+O(\sqrt N)\), while the kernel is at least
\(4h/\pi^2\) within \(1/(2h)\) of the center.

For \(B\ne C\) take the cross cost \(T_{BC}\), using
\(Y_B\overline{Y_C}\) instead of \(|Y_B|^2\), with both factors centered.
Expanding into uncentered factors costs \(O(N^{-11})\) in each
cross cost; constants here may depend on the fixed p and L.
By (J5) and the uniform fourth moments,
\[
 \mathbb E|T_{BC}|^2\ll
 N^{-2}\sum_{i\in B,j\in C}(1+d_N(x_i-x_j))^{-4}+O(N^{-22}).
\]
Indeed \(1+d_N(x_i-x_j)\) is bounded by the displaced counterpart
times \(1+|d_i|+|d_j|\). Distinct unordered pairs of blocks have
zero covariance even if they share one block, by conditioning and
centering the other factor. Thus (J5), summed in unit shells,
bounds the variance of the off-diagonal total by \(O(1/\log N)\).
In the weighted trace-vector norm (square root of the band cost),
the unchanged remainder costs \(O(N^{-1/2})\) and restoring all means costs
\(O(N^{-19/2})\). It follows that \(V_N(\widetilde U)\to v\)
in probability.

For target zero instead set
\(p=L=\lfloor\sqrt{\min(H_N,\log N)}\rfloor\) and select as before,
using only the low construction. No variance estimate with growing p
is needed. The expected centered diagonal sum is
\(O(1/p+1/L+p/N+pN^{-10})\) by the same uniform geometric-sum bound
and the number of unselected atoms. Centered cross terms have mean zero
by independence. The remainder costs \(O(p/\sqrt N)\) in band norm;
all means together still cost \(O(N^{-19/2})\).
Hence \(V_N(\widetilde U)\to0\) in probability by Markov's inequality.

## J4. Exact low-trace correction

We can now select outcomes satisfying (J4) and
\(V_N(\widetilde U)=v+o(1)\). We may also require \(4k+3\) designated
displaced points, one per distinct full block, to be pairwise separated
by at least \(N^{-1/2}\) in unfolded distance. Indeed each difference
modulo N has bounded density: condition on one block and use the
uniform Schwartz majorant in (J2) after periodization in the other.
A union bound costs \(O(k^2N^{-1/2})=o(1)\).

Set \(\theta_j=(x_j+d_j)/N\) in turns,
\(p_m=\operatorname{Tr}U^m,\ \tilde p_m=\operatorname{Tr}\widetilde U^m\).
For \(1\le |m|\le 2k\) use the zero displacement sum in each group B
(one selected block or one unselected pair) of original span \(\delta_B\):
\[
  |\tilde p_m-p_m|
    \ll \frac{m^2}{N^2}
       \left(\sum_B\delta_B\sum_{j\in B}|d_j|+\sum_j|d_j|^2\right)
    \ll \frac{m^2(\log N)^2}{N}.                                    \tag{J6}
\]
Indeed Taylor expand in \(d_j/N\) and in each first-order group subtract
the exponential at its leftmost original point, costing
\(2\pi |m|\delta_B/N\). Use (J4), \(\sum_B\delta_B\le N\) and
\(p\le\log N\) eventually.

Add to each unfolded point the real shift
\(h(\theta_j)=\sum_{|l|\le k}c_l e(-l\theta_j)\),
\(c_{-l}=\bar c_l\). The desired equations are
\(Gc+R(c)=b\), indexed by \(-k\le m\le k\), with
\[
 G_{ml}=\tilde p_{m-l}/N,\qquad b_0=0,\qquad
 b_m=(p_m-\tilde p_m)/(2\pi i m)\quad(m\ne0).
\]
The row at zero has \(R_0=0\): it imposes exactly
\(\sum_j h(\theta_j)=0\), retaining the determinant. The other
remainders are
\[
 R_m(c)=\sum_j e(m\theta_j)
       \frac{e(mh(\theta_j)/N)-1-2\pi i m h(\theta_j)/N}{2\pi i m}.
\]
All maps preserve the conjugate-symmetric real subspace. By (J6),
\[
 \|G-I\|_{\ell^1\to\ell^1}
 \le N^{-1}\sum_{1\le |m|\le2k}|\tilde p_m|
 \ll a^{2k}/N+k^3(\log N)^2/N^2=o(1),\qquad
 \|b\|_1=O(k^2(\log N)^2/N).
\]
On a ball of radius \(r_0\) in \(\ell^1\), the nonlinear map has
Lipschitz constant \(O(k^2r_0/N)\) by the exponential first difference.
Hence \(c=b-(G-I)c-R(c)\) has a fixed point in radius \(2\|b\|_1\).
The extra unfolded shifts are \(O((\log N)^4/N)\), preserving the
specified separations up to a factor two. Their change in each normalized
trace on the band is at most \(O((\log N)^4/N)\), so the weighted
trace-vector error is \(O((\log N)^4/\sqrt N)=o(1)\).
Together with (J4) this proves (J1).

## J5. Optional avoidance of all exact monomial coincidences

Use lifted angles and the real moment map consisting of their sum
and both parts of the closed powers through k. Any \(2k+1\) columns
of its derivative at **distinct** angles are invertible: a real
trigonometric polynomial of degree at most k vanishing there must
vanish identically. Thus the fixed-data fibre is smooth locally and
the designated \(4k+3\) angles remain mutually distinct in a small
neighborhood. For any one coordinate, freeze \(2k+1\) other distinct
angles and compensate a small variation of that coordinate using
a disjoint \(2k+1\) distinct coordinates by the implicit function
theorem. The size \(4k+3\) suffices even if the varied index belongs
to the distinguished group.

If a linear form with integer coefficients n were locally constant on
this fibre then n would belong to the derivative row span at every
point there. Its coordinates would equal evaluations of a single real
trigonometric polynomial of degree at most k at that point's angles.
During the preceding variation the frozen evaluations fix the polynomial
uniquely. The varied angle sweeps an interval with constant evaluation,
forcing the polynomial and hence n to be constant. Consequently for
any nonconstant n and any prescribed algebraic value, the corresponding
monomial level set on the fibre is closed with empty interior.
The Baire theorem in a local chart avoids all these countably many
sets simultaneously, including pairwise equality. Take the final
angular perturbation smaller than \(N^{-4}\) in each coordinate;
the determinant, low traces, estimates and limit in (J1) persist.
This concerns **comparison** eigenvalues only. The literal fixed-map
plateau and the microscopic radial-angular energy of its critical
roots are not evaluated.
