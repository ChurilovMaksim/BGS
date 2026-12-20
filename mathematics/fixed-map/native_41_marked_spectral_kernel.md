# Two finite signed spectral-kernel certificates at the literal Cartan return

Registered scope: **BGS-TRACE-978**.

Use the original zero-character fixed-strength \(U=U_N\), \(\tau=10^{-80}\), specifically at \(N=41^{33}\). Both conclusions concern actual different-eigenvalue terms of the canonical kernel isolated in [TRACE-976](native_wide_eigenword_entropy.md). They are finite analytic consequences of the earlier [first-return deficit](physical_native_41_n33_grouped_first_return.md) and [four-trace floors](physical_native_41_n33_full_four_clock_form_factor.md), not new trace evaluations or a tower limit. Exact scalar arithmetic is replayed by [the verifier](../../computations/verification/replay_native_41_marked_kernel_certificates.py).

Let \(T=5N/41\), \(\kappa=T/N=5/41\), \(D=1/\kappa=41/5\). On this tower the bare cat has \(M_N^T=\omega I\) (split order in TRACE-834); for eigenvalues of \(U\) after a global scalar rotation write \(\theta_a\) in turns and choose rotation so \(e^{2\pi iT\theta_a}\) are eigenvalues of \(\overline\omega U^T\). Differences are unaffected. Put \(z_m=\operatorname{tr}_N U^m\) before rotation (all formulas use moduli or offsets), \(w(u)=16(1-4|u-3/2|)_+^2\), \(w_m=w(m/N)\), \(W_N=\sum_m w_m\), and \(\mathcal K_N(\Delta)=\sum_m w_m e^{2\pi i m\Delta}\). For a real-even pair mask \(d\) define the real signed residual subtotal
\[
  \mathcal L_N(d)=N^{-2}\sum_{\alpha\ne\beta}
               d(\theta_\alpha-\theta_\beta)\,\mathcal K_N(\theta_\alpha-\theta_\beta).
\]
Here \(\mathcal L_N(1)=V_N-W_N/N\). Simplicity follows from FM-008 on the tower; the counting arguments also permit repeated labels.

## A. A strictly positive *genuinely short-spacing* marked contribution and its finite CUE excess

Take \(R=4/25=.16\) in unfolded units and \(d_R(\Delta)=\mathbf 1_{\,N|\Delta|_{\mathbb T}<R}\). Then at \(N=41^{33}\),
\[
 \mathcal L_N(d_R)>4293/312500=.0137376,\qquad
 \mathbb E_{\rm CUE}\mathcal L_N(d_R)<.0099 .
\]
Thus the actual finite marked excess is \(>.0038376\). The short mask is literal and not periodic under adding a Cartan cell.

**First-return dependence.** Write \(\delta=1-\Re(\overline\omega z_T)\). TRACE-832 proves \(\delta<.03585=717/20000\) for the actual matrix. For the fraction \(G_N(R)\) of cyclic consecutive gaps strictly shorter than \(R\), delete each label with a short outgoing gap. Each retained point's next retained neighbor is at distance \(\ge R\). In each of the \(T\) half-open bare cells retain arguments \(b\in[-\pi,\pi)\) spaced by at least \(2\pi R/D\), and energy \(1-\cos b\). The sharp ordinary packing argument of [TRACE-830](physical_native_41_n33_sharp_cartan_small_gaps.md) gives minimum cost
\[
 F_R(m)=m-\frac{\sin(m\pi R/D)}{\sin(\pi R/D)}
\]
up to the penultimate feasible cell count, and cost at least the last count at the final count (here \(s=\lfloor D/R\rfloor+1=52\)). Indeed at an optimal packing any slack gap can be closed from the side facing zero, giving a uniform progression; its cosine sum is maximized when centered as long as its amplitude is positive. \(F_R\) is convex up to \(s-1\); the secant \(\ell_{7,R}\) through 7,8 with slope in \((0,1)\) lies below every integer occupancy cost, including \(s\) since \(F_R(7)<7\). Hence
\[
 \delta\ \ge\ D^{-1}\ell_{7,R}\bigl(D(1-G_N(R))\bigr).
 \tag{1}
\]
A fully rational scalar guard for \(G_N(R)\le9/200\): evaluate this increasing secant at \(D(191/200)=7831/1000\). At occupancies \(m=7,8\), set \(x_i=(2i-m+1)\pi_-R/D\) for \(0\le i<m\), \(\pi_-=314159/100000<\pi\), and lower-bound each \(1-\cos((2i-m+1)\pi R/D)\) by \(x_i^2/2-x_i^4/24+x_i^6/720-x_i^8/40320\). Monotonicity applies since all arguments have modulus <1. Divide the interpolation by \(D\); exact rational arithmetic gives
\[
 \frac{20185305911525568461342736645626370604842278585396715364603}
      {561988336476449775695800781250000000000000000000000000000000}
 =.03591765\ldots >717/20000,
\]
contradiction. Thus \(G_N(R)>9/200\); this particular scalar secant at \(R=.16\) is new, not the previously certified \(R=1/6\) in TRACE-833. The latter is not sufficient here because the canonical kernel's lower bound vanishes at \(1/6\).

**Canonical kernel sign and size.** Since integer \(m\mapsto 3N-m\) pairs symmetric weights exactly, for unfolded \(x=N\Delta\)
\[
 \Re\mathcal K_N(x/N)
 =\cos(3\pi x)\sum_m w_m\cos\!\big(2\pi(m/N-3/2)x\big).
\]
For \(|x|\le R=.16<1/6\), this is at least \(W_N\cos(3\pi R)\cos(\pi R/2)\). Each short adjacency contributes two distinct ordered pairs, so
\[
 \mathcal L_N(d_R)
 \ge \frac{W_N}{N}\,2G_N(R)\cos(3\pi R)\cos(\pi R/2)
 > \frac{53}{20}\cdot\frac9{100}\cdot\frac3{50}\cdot\frac{24}{25}.
\]
Here \(W_N/N>53/20\) by the exact original finite sum in TRACE-834, \(\cos(3\pi R)=\sin(\pi/50)>3/50\) by the cubic Taylor lower bound, and \(\cos(2\pi/25)>24/25\) by the quadratic Taylor lower bound. This proves an actual strictly positive short marked kernel contribution, not merely a pair count.

**Finite CUE comparison.** The finite CUE unfolded pair intensity at \(x\) is \(1-[\sin(\pi x)/(N\sin(\pi x/N))]^2\) by the determinantal projection (as in [TRACE-829](physical_native_41_n33_small_gaps_from_first_return.md)), bounded by \(\pi^2 x^2/3\) for \(|x|\le R\) using \(\sin u/u\ge1-u^2/6\). Also \(N^{-1}\Re\mathcal K_N(x/N)\le(8/3)\cos(3\pi x)\) there since the inner cosines are at most one and the outer cosine is nonnegative. Thus
\[
 \mathbb E_{\mathrm{CUE}}\mathcal L_N(d_R)
 \le (16\pi^2/9)\int_0^R x^2\cos(3\pi x)\,dx
 \le (16\pi_+^2/9)\left(\frac{R^3}{3}
       -\frac{(3\pi_-)^2R^5}{10}
       +\frac{(3\pi_-)^4R^7}{168}\right)
 =\frac{857892839144760467061513849503}
        {87311491370201110839843750000000}<.0099.
\]
Use \(\pi_+=314160/100000\), cosine monotonicity on the relevant range and its quartic upper polynomial at \(3\pi_- x\). CUE comparison is an ensemble expectation, not exclusion of large values in individual realizations.

Equation (1) is the explicit sensitivity to the first-period deficit. If the **actual** \(\delta\le.03585\) happened along arbitrarily large powers with the same literal coupling, the same finite marked excess would persist there. No argument here proves that assumption, and this one marked value does not determine the unmarked value.

## B. A second finite positive residual on folded Cartan-aligned pairs

Define \(\chi(\Delta)=(1+\cos(2\pi T\Delta))/2\in[0,1]\). This tests alignment in the \(\overline\omega U^T\) circle rather than short original spacings. Its signed canonical residual is exactly
\[
 \mathcal L_N(\chi)=\sum_{m\in\mathbb Z}
 [\tfrac12 w(m/N)+\tfrac14w((m-T)/N)+\tfrac14w((m+T)/N)]
 |z_m|^2-W_N/N. \tag{2}
\]
This is finite Fourier multiplication before omitting eigenvalue diagonals; \(\chi(0)=1\) accounts for the subtraction. All shifted support stays above \(N\) since \(5/4-5/41>1\), so finite CUE expectation of (2) is **exactly zero**, using \(\mathbb E|\operatorname{Tr}U^m|^2=\min(m,N)\).

TRACE-834 §4 gives strict lower bounds \(\beta_k\) on the real demodulated full traces at \(kT\), \(k=11,12,13,14\), respectively
\[
 (58531379/156000000,\ 4755863/13000000,\
 4416841/12000000,\ 5933297/15600000).
\]
Consequently \(|z_{kT}|^2>\beta_k^2\). The combined exact rational weights in (2) at those clocks are \((6700,13616,10928,3308)/1681\). All others are nonnegative, so
\[
 \mathcal L_N(\chi)>
 \frac{701071464384882787}{249444000000000000}-\frac83
 =\frac{35887464384882787}{249444000000000000}
 > .1438698.
\]
For the physical meaning of the mark, independently TRACE-832 gives
\(N^{-2}\sum_{\alpha,\beta}(1-\chi(\Delta_{\alpha\beta}))
 =(1-|z_T|^2)/2 < (1-.96415^2)/2=.03520738875\).
This is a positive mass comparison, not a signed estimate of the discarded part of the kernel.

**Scope.** The two marked sectors can overlap, so their numbers are not additive. The new conclusions are explicit signs for two genuine actual finite spectral masks, including one strictly microscopic; the four high trace floors and low first-return deficit are themselves prior finite inputs. Neither the cutoff \(\tau N^{3/2}\) in the arithmetic antecedents nor the fixed-strength spectral block comparison is known uniformly on an unbounded 41-power subsequence. No extrapolation to that regime is made.
