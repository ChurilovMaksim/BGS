# A deterministic local signed-orbit test for the original unweighted trace

**BGS-TRACE-684.**
The family is the literal fixed map at
\(\tau=10^{-80}\), zero character, \(N=7^n\) and
\(m\in I_N=[aN,bN]\cap\mathbb Z\), \(0<a<b<\infty\) fixed. In particular
one can take \(m=3N/7\) in the individual estimate. All conclusions below
are identities or transfer bounds. **No estimate on the remaining signed
graph sum at the required scale is assumed proved.**

## W1. What must be tested

Let \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\),
\(d^2=2\bmod N,\ d=3\bmod7,\ u=3+2d,\ T=3N/7\). The deterministic
sample is on one *split eigenline*, not on a hyperbola:
\[
 v_j=S^j(d,1)/N=u^j(d,1)/N\pmod{\mathbb Z^2},\qquad j\bmod T .
\]
Choose a fixed nonnegative Schwartz K on \(\mathbb R^2\) of integral
one with \(\operatorname{supp}\widehat K\subset\{|\xi|<1/(2\sqrt{14})\}\),
using \(e(t)=\exp(2\pi i t)\) and negative sign in the Fourier transform.
For instance square the modulus of the inverse Fourier transform
of a nonzero smooth bump supported inside the ball of radius
\(1/(4\sqrt{14})\) and normalize. Set
\[
 K_N(t)=\sum_{p\in\mathbb Z^2}K(\sqrt N(t+p)),\quad
 B_m(z)=\sum_{x\in\operatorname{Fix}F^m}\beta_m(x)K_N(x-z),\quad
 Z_m=N^{-1}\operatorname{Tr}U_N^m .
\]
Use the actual rooted amplitudes with \(\sum_x\beta_m(x)=N Z_m\),
including the common phase. All x,y below are **physical** points,
not bare coordinates. Write \(x=H_{\rm conj}X,\ y=H_{\rm conj}Y\)
when applying any affine exclusion in the bare coordinates.

Let \(\mathcal E_m\) be any set of ordered pairs of roots with
\[
             \sum_{\mathcal E_m}|\beta_m(x)\beta_m(y)|
                          \le C e^{-c m}.                              \tag{W1}
\]
One may take the union of the proved negligible
[affine normalizer families](physical_affine_normalizer_partner_suppression_20261202.md)
within their ranges, together with all compatible nonzero N-grid
translations with rotations and the proved piecewise shadows of
[the relinked grid-partner theorem](physical_native_relinked_grid_partner_damping.md). For an exact offset the bare relation is
\(Y=S^{-j_0}X+v\) with \(Nv=0,\ S^{-m}v=v,\ v\ne0\), not equality
of the physical packet centers. No claim is made for arbitrary
approximate matches. Use each ordered pair only once. Let
\(\mathcal R_m\) consist of pairs from **different primitive orbits**
of length m, excluding \(\mathcal E_m\). For \(1\le h<T\), put
\[
 C_{m,h}(z)=\frac1T\sum_{j<T}\operatorname{Re}
       \sum_{(x,y)\in\mathcal R_m}
        \beta_m(x)\overline{\beta_m(y)}
          K_N(x-z-v_{j+h})K_N(y-z-v_j).
\]
For \(2\le H\le T\), define the one-sided local test
\[
     P_{m,H}(z)=\frac2H\sum_{h=1}^{H-1}(1-h/H)\,C_{m,h}(z).            \tag{W2}
\]
The lag weights sum to \(1-1/H\). The samples are deterministic;
H is not a time average of the quantum operator.

**Individual certificate.** At every single center z, uniformly in
\(m,H\),
\[
             |Z_m|^2\le P_{m,H}(z)+O(1/H+1/N).                        \tag{W3}
\]
For any \(z_0\in\mathbb T^2\) the corresponding two-sided extremal form is
\[
   \min_{0\le \ell<T}P_{m,H}(z_0+v_\ell)
                    =|Z_m|^2+O(1/H+1/N).                             \tag{W4}
\]
In particular at the *specified* Heisenberg clock \(m=3N/7\) a
one-sided upper bound \(P_{m,H}(z)\le o(1)\) at just one center,
even chosen after inspecting the fields, implies raw normalized trace
decay whenever \(H\to\infty\) arbitrarily slowly. For a common sequence
of centers it suffices to prove \(\limsup_N C_{m,h}(z)\le0\) for each
fixed positive lag h: send N to infinity first at fixed H, then H
to infinity. Neither criterion assumes a spectral pair law.

**Clock-band certificate.** Put \(L=\log N\),
\[
 e_{N,H}=\frac{N}{H L}+\frac1{\sqrt L}+\frac{\log N}H+\frac1N,
 \qquad A_{m,H}(z)=P_{m,H}(z)+\frac{m}{N^2}.
\]
Uniformly for every center z and every initial center \(z_0\),
\[
 \begin{split}
 \sum_{m\in I_N} (|Z_m|^2-A_{m,H}(z))_+ &\le C e_{N,H}, \\
 \frac1T\sum_{\ell<T}\sum_{m\in I_N}
      \big||Z_m|^2-A_{m,H}(z_0+v_\ell)\big|
                                      &\le C e_{N,H}.                 \tag{W5}
 \end{split}
\]
Thus \(H\gg N/\log N\) in the sense \(H\log N/N\to\infty\)
suffices; e.g. \(H=\lfloor N/\sqrt{\log N}\rfloor=o(T)\).
At this choice the error is \(O((\log N)^{-1/2})\) in the **sum**
over the entire band, \(o(1/N)\) in band mean, not a pointwise
\(o(1/N)\) theorem. For all but a vanishing fraction of the T centers
the absolute error summed over clocks is \(o(1)\), by Markov.
For every nonnegative weight \(w_m\) with fixed uniform bound,
\[
 \sum_{m\in I_N} w_m
       \frac{|\operatorname{Tr} U_N^m|^2-\min(m,N)}{N^2}
  =
  \min_{\ell<T}\sum_{m\in I_N}w_m
        \left(P_{m,H}(z_0+v_\ell)+\frac{(m-N)_+}{N^2}\right)
                +O(e_{N,H}).                                        \tag{W6}
\]
Use the **same** center for the entire band inside the minimum.
The plus sign of the plateau correction is necessary. For arbitrary
bounded signed weights, the second line of (W5) still applies without
using a minimum. This is a fixed compact-band transfer, not by itself
a small-time or infinite-tail estimate and not a Sine-kernel theorem.

## W2. Exact quadrature and the cyclic short-average variance

The split calculation in [the sparse orbit proof, §2](physical_native_sparse_split_orbit_echo.md)
gives that u has order \(T_s=3\cdot7^{s-1}\bmod 7^s\) for every
\(1\le s\le n\), and its powers are exactly the three full residue
classes \(1,2,4\bmod7\) among those residues. Indeed \(d=10\bmod49\),
\(u=2\bmod7,\ u^3=15\bmod49\), then use the binomial valuation lift.
Directly \(S(d,1)=u(d,1)\bmod N\).
For a nonzero integer frequency \(k=(k_1,k_2)\) with
\(|k|<\sqrt{N/14}\), the scalar \(b_k=k_1 d+k_2\) is **not**
divisible by \(N/7\). Otherwise \(N/7\) divides \(k_2^2-2 k_1^2\),
a nonzero integer of absolute value below \(N/7\). Thus the additive
order of \(b_k\bmod N\) is \(7^s\) with \(s\ge2\). The full average
of \(e(k\cdot v_j)\) vanishes by summing first within each one of the
three residue classes modulo 7. It follows that
\[
     T^{-1}\sum_{j<T} f(z+v_j)=\int f
         \quad\text{for }\operatorname{supp}\widehat f
                   \subset\{|k|<\sqrt{N/14}\}.                        \tag{W7}
\]
The periodization has Fourier coefficients
\(N^{-1}\widehat K(k/\sqrt N)\), so (W7) and K nonnegative yield
\[
                  \sum_{j<T}|K_N(z-v_j)|=T/N=3/7                    \tag{W8}
\]
exactly, uniformly in z, by applying (W7) to the reflected K window.

Thus \(\int B_m=Z_m\), and
(W7) applies to \(B_m\) and every product of two translates or
conjugates of this field. Write
\[
 Y_j=B_m(z+v_j),\quad C_{0,m}(z)=T^{-1}\sum_j|Y_j|^2=\int|B_m|^2,
 \quad D_{m,H}(z)=T^{-1}\sum_j\left|
                 H^{-1}\sum_{r=0}^{H-1}Y_{j+r}-Z_m\right|^2 .
\]
Keeping **all** ordered pairs in (W2) instead of \(\mathcal R_m\)
gives exactly
\[
        P^{\rm full}_{m,H}(z)=|Z_m|^2+D_{m,H}(z)-C_{0,m}(z)/H .        \tag{W9}
\]
Indeed the short averages have mean \(Z_m\), each diagonal term
occurs H times in the squared sum, and a positive lag h and its
reverse occur \(H-h\) times each. No phase positivity of the original
roots is invoked.

The variance is nonnegative, and
\[
 \frac1T\sum_{\ell<T}D_{m,H}(z_0+v_\ell)
     =\int D_{m,H}(z)dz
     \le \frac1H\left(\int|B_m|^2-|Z_m|^2\right).                                         \tag{W10}
\]
The equality uses (W7) and the doubled Fourier support. For the
inequality use Parseval in z. On a nonzero k as above put
\(f_j=e(k\cdot v_j)\); it has period \(T_s\) and zero full-period
sum. Its correlation \(T^{-1}\sum_j f_{j+r}\bar f_{j+r'}\) vanishes
unless \(u^r=u^{r'}\bmod 7^{s-1}\), equivalently
\(r=r'\bmod T_{s-1}\): apply the same three-class calculation to
\(b_k(u^r-u^{r'})\). Remove all full \(T_s\)-periods from an H-window.
For two *distinct* indices in the remaining interval of length
\(h'<T_s\) any nonzero correlation has real part exactly \(-1/6\).
Indeed the scalar difference has additive order precisely seven;
the opposite of the three residues \(1,2,4\bmod7\) completes the
six nonzero residues, whose character sum is \(-1\). Thus the averaged
squared sum of the window is at most \(h'\le H\), as off-diagonal
pairs combine with their conjugates. Divide by \(H^2\) to obtain the
bound per nonzero frequency. Removing full periods is important when
H exceeds the effective period. In particular (W9) averaged over this
center list is **at most** \((1-1/H)|Z_m|^2\).

## W3. The physical inputs and their scale

From [the pointwise parametrix (T1),(T2)](physical_native_raw_pointwise_quantum_parametrix.md),
\[
       \sup_{z,m}|B_m(z)|\le C_K,\qquad
       \sup_z\sum_{m\in I_N}|B_m(z)|^2\le C_K N/\log N.               \tag{W11}
\]
The second bound needs the same z across m; it is not a sum of
pointwise suprema. Denote by \(\rho_m(x)=\Lambda_m(x)^{-1}\) the inverse
unstable multiplier on the actual physical periodic roots. We use
\[
       |\beta_m(x)|^2=\rho_m(x)(1+O(1/N)),\qquad
                       \beta_m(Fx)=\beta_m(x).                       \tag{W12}
\]
For the first identity see [the primitive modulus calculation, §1,
(1),(3),(4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md).
Although its example interval is \(N<m<2N\), the displayed proof sums
a per-step logarithmic modulus error \(O(N^{-2})\) and a cyclic relative
remainder \(O(e^{-cm})\); this yields the same bound on every fixed
band \(aN\le m\le bN\), also for roots of shorter least period.
The second identity uses exact cyclic invariance, as in
[the synchronized proof, §R7](physical_native_raw_synchronized_analytic.md).

Write \(k_c(x)=K_N(x-c)\). Uniformly in c,
\(\|k_c\|_\infty\le C,\ \operatorname{Lip}(k_c)\le C\sqrt N\),
and \(\int k_c=1/N\). K is nonnegative. By
[periodic equidistribution, (5.5)–(5.6)](weighted_periodic_equidistribution.md),
\(\sum_x\rho_m(x) k_c(x)=N^{-1}+O(e^{-c' m})\) on this band.
Also
\[
     \sup_c\sum_{x\text{ imprimitive}}|\beta_m(x)|\, k_c(x)\le C/N .
                                                                         \tag{W13}
\]
Indeed at roots fixed by \(F^{m/2}\), when m is even, the modulus is
bounded by \(C\rho_{m/2}\) by (W12). All proper divisors below \(m/2\)
are at most \(m/3\), and their total absolute mass is exponentially small:
on a fixed subperiod d with \(p=m/d\ge3\), the mass is bounded by
\(C\sum_{F^d x=x}\rho_d(x)\sup_{F^d x=x}\rho_d(x)^{p/2-1}\).
The weight sum is bounded, and the unstable expansion at least 5 in
the adapted cone gives \(5^{-d(p/2-1)}\le5^{-m/6}\). This also gives
exponentially small imprimitive **squared** mass, including \(p=2\)
by the same argument with p in place of \(p/2\).
Use the one-mark equidistribution at \(m/2\) to finish (W13).

For an absolute constant \(C_*\) sufficiently large depending on the
fixed map, for every \(C_*\log N\le r\le m-C_*\log N\), uniformly in c,d,
\[
  \sum_{x\text{ primitive}}|\beta_m(x)|^2 k_c(x) k_d(F^r x)
                             =N^{-2}+O(N^{-3}).                       \tag{W14}
\]
Here is the two-window justification. Work in a fine mixing geometric
Markov coding at the area potential. Approximate each mark by a constant
on each word of centered radius \(J=C_1\log N\), to sup error \(O(N^{-5})\)
using the exponential diameter bound and the displayed Lipschitz norm.
The same is true for the integral. Take \(C_*\) sufficiently large that
both intervening gaps exceed \(3R\), \(R=C_2\log N\), and the relative
mixing errors are \(O(N^{-5})\). For each pair of words, the unnormalized
periodic Gibbs mass is their product stationary mass times
\(1+O(N^{-5})\). Indeed place a length-R anchor in one gap with R
spare symbols on either side. Use the proof of
[the relative periodic cylinder comparison, §1](periodic_winding_transfer_20261203.md):
on unrolling a line with the anchor at both ends, four-word relative
mixing gives the squared anchor probability times the two word
probabilities, to relative \(O(\rho^R)\). Divide by the anchor probability
and sum over anchors. Alternatively apply its long-cylinder estimate to
the interval spanning the two windows, sum over all fillings, and use
stationary relative mixing across the inner gap. Boundary transfer costs
\(O(e^{-cm})\) in absolute mass by (5.5) above, even with bounded
m-dependent marks. Thus with \(\rho_m\) the result is \(N^{-2}+O(N^{-5})\).
The (W12) relative modulus error costs \(O(N^{-3})\) by nonnegativity;
the imprimitive squared mass is exponentially small. This proves (W14).

## W4. Removing tracked pairs with the required precision

First remove the imprimitive shores from (W2). If
\(I_m(c)=\sum_{x\text{ imprimitive}}\beta_m(x) k_c(x)\), their total
signed effect at a fixed pair c,d of target centers is
\[
      I_m(c)\overline{B_m(d)}+B_m(c)\overline{I_m(d)}
                              - I_m(c)\overline{I_m(d)} .
\]
It is \(O(1/N)\) by (W11),(W13). Its absolute values summed over
\(I_N\) at fixed c,d are \(O(1/\sqrt{\log N})\) by (W11), Cauchy and
(W13). The same holds after (W2)'s positive averaging, since all target
centers are fixed over m. This does **not** bound the absolute mass of
the corresponding complete two-shore root pairs.

For the remaining pairs on the same primitive orbit, (W12) gives
exactly the sum in (W14) over all \(0\le r<m\): each partner occurs
once. The middle rotations therefore contribute
\[
               (1-1/H)m/N^2+O(\log N/N^2)
\]
to (W2). For each of the \(O(\log N)\) other rotations use (W8) at
the center indexed by \(j+h\), summing over h first at fixed j.
Its lag weight is at most \(2/H\), and the h-indices are distinct
mod T. The other center carries weighted one-mark mass \(O(1/N)\)
by (W12) and periodic equidistribution. Consequently the entire
short-rotation contribution is \(O(\log N/(HN))\) uniformly in z.
This covers also \(r=0\) and negative short lags around the seam.
Finally the selected tracked exclusions on distinct primitive pairs
cost \(O(e^{-cm})\) by (W1) and bounded windows.

Combining with (W9) we obtain the useful pointwise decomposition
\[
 \begin{split}
 P_{m,H}(z)+m/N^2&=|Z_m|^2+D_{m,H}(z)-C_{0,m}(z)/H+R_{m,H}(z),\\
 |R_{m,H}(z)|&\le C(N^{-1}+\log N/(HN)),\\
 \sup_z\sum_{m\in I_N}|R_{m,H}(z)|
      &\le C((\log N)^{-1/2}+(\log N)/H+(\log N)/N).                 \tag{W15}
 \end{split}
\]
The last logarithm over N is harmless compared with the first term.
The \(m/(HN^2)\) replacement from the missing lag weight \(1/H\)
is included. By (W11), (W15) and nonnegativity of D one gets (W3).
Use (W10) for the other direction of (W4); \(\log N/(HN)\le C/H\).
For (W5), sum (W15) using (W11) for \(C_{0,m}\) and (W10) for D.
In the first line the nonnegative D can simply be dropped. Applying
these two bounds with the same nonnegative weights over all clocks
gives (W6). This completes the proof.

In particular, on a ramp band below N an upper bound \(o(1)\) for
the weighted sum of the remaining graphs at one common center yields
the corresponding one-sided CUE upper bound on the unweighted band.
Above N one must instead beat the **negative**
\(-\sum_m w_m(m-N)/N^2\) level up to \(o(1)\).
A matching lower bound needs either the finite-center minimum or another
control on D at the chosen center. No such cancellation estimate, and
no implication for a fixed-clock \(o(1/N)\) error, is asserted here.


## W5. The canonical strict-plateau target

Use [the seven-tower plateau test](physical_native_plateau_deficit_7power.md)
with \(w(t)=16(1-4|t-3/2|)_+^2\),
\(W_N=N^{-1}\sum_m w(m/N)\), and
\(V_N=\sum_m w(m/N)|Z_m|^2\). The support is \([5/4,7/4]\).
The integrals of w and \(t w(t)\) are \(8/3\) and 4, respectively.
In fact reflection \(m\mapsto3N-m\) gives the finite identity
\[
  \sum_m w(m/N)\frac{m-N}{N^2}=W_N/2
\]
without a quadrature error. Thus (W6) states
\[
  V_N-W_N
   = \min_{\ell<T} \sum_m w(m/N)P_{m,H}(z_0+v_\ell)
                   + W_N/2 + O(e_{N,H}).                              \tag{W16}
\]
For \(H\log N/N\to\infty\) the CUE band target on the signed **remaining**
graphs is therefore **\(-4/3\), not zero**. At a single center, even one
chosen after inspection, the one-sided estimate in (W5) suffices:
an upper bound \(-4/3-\delta\) with fixed \(\delta>0\) on this graph
sum along an infinite subsequence implies \(V_N\le8/3-\delta/2\)
eventually along it. The bounded-test argument in the linked plateau
note then excludes weak Sine₂ convergence. An excess alone does not
give that implication. This is a sufficient criterion, **not**
a verified deficit in the fixed-coupling limit.
## W6. Exponential removal of signed repeated roots

One can sharpen the imprimitive estimate in (W13) for **signed**
sums, without any mixing of the phases of different primitive orbits.
For \(d\mid m,\ d<m,\ p=m/d\), let
\(G_d=\operatorname{Fix}(S^{-d})\) in the bare label torus. Then
for every bare Wiener mark J, writing \(\lambda=3+2\sqrt2\),
\[
 \left|\sum_{X\in G_d}\beta_m(H_{\rm conj}X)J(X)\right|
 \le C pN \exp\big(-(\tfrac12\log\lambda-.001)(m-d)\big)
                                      \|J\|_{\mathcal A(G_d)} .         \tag{W17}
\]
The bound does not require the least period to be d. In particular
the signed imprimitive field \(I_m(c)\) in W4 is \(O(e^{-c_1m})\)
uniformly in c on the fixed clock band.

First verify the repetition law for the full winding phase. Use
[the exact deck action](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md)
in the inverse bare convention \(L=S^{-1}\). The following repeats
[the winding calculation, §1 (7)–(9)](../spectral_research/proofs/research_round2_2026_10_20/fermionic_pseudoorbit_cutoff.md)
to avoid assuming any determinant assertion from that note.
Write \(n=(n_q,n_p)\) for a lifted d-block winding and
\(\mathcal S_1\) for the action including the endpoint subtraction
\(n_p(q_0+n_q/2)\), not yet the half-sign. Suppose the first j
blocks have winding w and action \(\mathcal S_j\), and set
\(v=L^d w\). In the next translated d-block the change in the sum of
edge actions telescopes by the deck law to
\[
  v_p(q_0+n_q)-w_p q_0+(v_p v_q-w_p w_q)/2 .
\]
Indeed the edge increment for \((Q,q)\mapsto(Q+a',q+b')\),
\(L(b',d')=(a',c')\), is
\(c'Q-d'q+(c'a'-d'b')/2\).
The new total winding is \(n+v\), hence after the endpoint terms
\[
 \mathcal S_{j+1}=\mathcal S_j+\mathcal S_1+
                                      (n_q v_p-n_p v_q)/2 .
\]
For \(\chi(w)=(-1)^{w_q w_p}\),
\(\chi(n+v)=\chi(n)\chi(w)(-1)^{n_q v_p-n_p v_q}\)
because \(L=I\bmod2\). Thus at the original odd N the extra action
phase cancels the last sign. In terms of the dimension-independent
critical action \(\mathcal S_{\rm wind}\) **including** the half-sign,
\[
      e(N\mathcal S_{{\rm wind},m}(X))
                     =e(pN\mathcal S_{{\rm wind},d}(X)) .
\]
This holds also when pN is even; the sign of a plane coefficient at
any integer K is \(e(K n_q n_p/2)\).

By [the exact Wiener sector identity, (W4)–(W6)](physical_native_exact_wiener_sector_harmonics.md),
therefore, on \(G_d\) one has the exact identity
\[
 \beta_m(H_{\rm conj}X)
   =c\,\lambda^{-(m-d)/2} b_{pN,d}(X)
                       \exp\{A_{N,m}(X)-A_{pN,d}(X)\},\qquad |c|=1,
\]
where c is independent of X, and \(b_{pN,d}\) is the auxiliary
integer-dimension **plane** coefficient. The norm on the finite
character group does not exceed the torus Wiener norm under restriction.
In that note \(\|a_0\|_{\mathcal A}<.001\) by the series for
\(\log\gamma_0\) at one; consequently
\[
 \|A_{N,m}-A_{pN,d}\|_{\mathcal A(G_d)}
  \le .001(m-d)+C(m/N+d/(pN)+.22^m+.22^d)
  \le .001(m-d)+C'.
\]
Here the first d terms of the two zero-parameter Birkhoff sums
cancel exactly, and all remaining pullbacks by L have unchanged
torus Wiener norm. The exponential series and
[the all-character cap, §1 (2)](physical_primitive_diagonal_phase_modulus_joint_20261208.md)
at dimension pN prove (W17).

On \(G_m\) the indicator of the imprimitive population is
\(-\sum_{d\mid m,\,d<m}\mu_{\rm Mob}(m/d){\bf1}_{G_d}\) by divisor
inversion. Every such d is at most \(m/2\). The mark
\(J(X)=K_N(H_{\rm conj}X-c)\) has Wiener norm \(O(e^{C\sqrt N})\):
there are \(O(N)\) Fourier modes with coefficients \(O(1/N)\),
and pulling each back by \(H_{\rm conj}=\mathrm{id}+u_0\) costs at
most \(\exp(2\pi |k|_1\|u_0\|_{\mathcal A})\) by the exponential
series, using [the small Wiener displacement, §2](physical_primitive_diagonal_phase_modulus_joint_20261208.md).
All polynomial factors and this mark cost are absorbed by the exponential
in (W17). This proves the claimed signed bound. The same argument
works for any family of marks costing \(e^{o(m)}\), with no penalty
for multiplying by a bare character of arbitrary frequency.
This does not assert absolute imprimitive mass decay.

The improvement replaces the two remainder bounds in (W15) by
\[
 \sup_z|R_{m,H}(z)|\le C\big(\log N/N^2+\log N/(HN)\big),
 \qquad
 \sup_z\sum_{m\in I_N}|R_{m,H}(z)|
             \le C\big(\log N/N+\log N/H\big).                        \tag{W18}
\]
All other terms are unchanged; in (W5),(W6),(W16) one can thus take
\(e_{N,H}=N/(H\log N)+\log N/H+\log N/N\).
At \(H=T\) every short average in (W9) is a full-period average, so
\(D_{m,T}\equiv0\), and for **each** clock and center,
\[
 \left| |Z_m|^2-\left(P_{m,T}(z)+\frac{m}{N^2}
                   +\frac{\int|B_m|^2}{T}\right)\right|
                     \le C\log N/N^2 .                               \tag{W19}
\]
The positive zero-lag term cannot be dropped at this precision from the present inputs.
Here \(H=T\) uses the complete cyclic graph; the genuinely shorter
\(H=o(T)\) graph still has the distinct scope of W1–W5.

**A full-length normalization check.** The proof of (W7) applies
already inside each residue class of \(j\bmod3\): on that class the
powers of \(u\) range over one complete tame coset. Thus each packet
has mean \(1/N\) inside every one of the three classes. Average over
all ordered pairs of indices in distinct classes, with equal weights
\(3/(2T^2)\) and lag always taken modulo \(T\). For each fixed pair of
root centers the two packet weights then average to \(1/N^2\)
exactly, at every spatial center. In this full-density normalization
there is no zero-lag subtraction. Once the imprimitive contribution
of (W17) and the exponentially small tracked terms are deleted, the
same-orbit contribution is \(m/N^2+O(N^{-2})\), by (W12) and the
periodic mass formula. This checks the sign and normalization of the
remaining signed graph. It does not replace the local short-lag
criterion, because this average uses all lags not divisible by three.
