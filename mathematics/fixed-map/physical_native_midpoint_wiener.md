# Physical midpoint tests beyond fixed Fourier lists

Use [the exact midpoint holonomy](physical_native_midpoint_holonomy.md)
and the crossed estimates J8–J12. Continue taking \(h=\lfloor k/2\rfloor\)
with \(k=m+1\), \(m\in I_N\). This treats the same actual flights,
zero-boundary observable, and the same once-counted family and true
complement as R1 and J14. All implied constants may depend on the
fixed \(\gamma\). The marks will be functions of the individual
midpoint labels, not of which lag put a pair in the selected set.

## K1. The weighted Wiener family and uniform rank-one formula

For \(s>0\) put
\[
  \|f\|_s=\sum_{b\in\mathbb Z^2}(1+|b|_1)^s|\widehat f(b)|,\qquad
  \mathcal A_s=\{f:\|f\|_s<\infty\}
\]
using continuous Fourier representatives. For \(f\in\mathcal A_s\) let
\[
 \begin{split}
 \alpha_{f,X}&=f(L^h X)\alpha_X,\\
 \mathbf C_N f&=\sum_b\widehat f(b)\,\Omega_b\boldsymbol B_{N,Jb},
 &C_N f&=\pi_0(\mathbf C_N f),\qquad
 c_N(f)=\tau_{\rm int}(\mathbf C_N f),\\
 p_{m,f}&=\tau_N((C_N f)U^k A),&
 \mu(f)&=\int_{\mathbb T^2} f(H^{-1}z)\,dz .
 \end{split}
\]
Here \(b=-J\ell\) in J8 means \(\ell=Jb\). These series converge
in the integer-algebra norm of J10 because the individual factors
are unitary. In particular \(|c_N(f)|,\|C_N f\|_{\rm op}\le\|f\|_s\).
Uniformly on \(\|f\|_s,\|g_0\|_s\le1\),
\[
 \begin{split}
   N^{-1}\sum_X\alpha_{f,X}
       &=p_{m,f}+O_s(e^{-c_s k}),\\
   \sum_{\mathcal R_k}\overline{\alpha_{f,X}}\alpha_{g_0,Y}
       &=2H_k(1-|z_1|^2)\overline{c_N(f)}c_N(g_0)+O_s(\log N),\\
   \sum_{j=0}^{k-1}\left|\sum_{X\in G_k^{\rm prim}}
      \overline{\alpha_{f,X}}\alpha_{g_0,L^jX}\right|
       &\le C_s\log N,\qquad c_N(f)=\mu(f)+o_s(1).                  \tag{K1}
 \end{split}
\]
Thus on the **true** complementary primitive distinct pairs
\[
 \boxed{
 \begin{aligned}
  \mathcal C_N(f,g_0)&:=
    N^{-2}\sum_{m\in I_N} w_*(m/N)
        \sum_{(X,Y)\in\mathcal C_k}
                 \overline{\alpha_{f,X}}\alpha_{g_0,Y}\\
   &=\sum_m w_*(m/N)\overline{p_{m,f}}p_{m,g_0}
     -8\gamma\,\overline{c_N(f)}c_N(g_0)
     +O_s(N^{-1}\log N).
 \end{aligned}}                                                     \tag{K2}
\]
The marks may vary with N in a bounded ball. There is no assumption
of bounded spectral energies. The last part of K1 follows by splitting
the Fourier series at a **fixed** radius B in J18 and bounding the
two remaining tails by \(2(1+B)^{-s}\) before sending B to infinity.

## K2. Uniformity up to polynomial modes

For the first line of K1, the J16–J17 proof with J1's norm error
bounds the single-mode error by
\(C(1+|b|)^2\lambda^{-\min(h,k-h)}\), where the square allows for the
seam scalar in J16. It is also bounded by two by the single-character
cap and unitarity. Split at \(|b|=\lambda^{k/10}\) and sum. In fact
this argument works at **every** compatible background \(\eta\),
and for an arbitrary centered-square insertion \(D^\#=\sum d_n E_n\)
with \(\|d\|_2\le1\), now including zero. With
\(\alpha_X(D)=\sum d_n\beta_{k,X}^n\) and
\(\chi_\eta(X)=e(\eta\cdot(L^k-I)X)\), the identity reads
\[
 N^{-1}\sum_X \chi_\eta(X) f(L^h X)\alpha_X(D)
  =N^{-1}{\rm Tr}_\eta
   (\mathcal U^{k-h}(\mathbf C_N f)\mathcal U^h D^\#)
                                +O_s(e^{-c_s k}).                   \tag{K3}
\]
In fact the estimate for twisting the initial insertion is Parseval
on each fibre, the interaction product is estimated in the norm
of J10, and the cap by one holds for each **individual** character
multiplying the whole inserted trace, since
\(\|\pi_\eta D^\#\|_\tau=\|d\|_2\). No commutation of D with U
is used in K3. At zero background with \(D=A\), cycling and
commutation give the first line of K1.

For any fixed integer \(D_0\ge1\) and
\(|b|_1,|b'|_1\le N^{D_0}\), we claim the other two geometric estimates
of K1 per pair of modes, with \(c_N\) rather than \(\mu\) and constants
depending on \(D_0\). Here are all changes in J11–J12.

* In the common truncation let \(P\) have radius
\(100(N+N^{D_0})\). The two seam shifts in the crossed operators
have total radius at most \(2N^{D_0}\). Thus the periodic forced
recurrence at degree \(D'\ge\lceil k/100\rceil\) bounds
\(r(a-b_w)\) by \(11D'+5(N+N^{D_0})\), and the same bound holds
at every date after subtracting \(T^i b_w\). For the near/far
estimate take the near radius \(200(k+N^{D_0})\). The near point
count is polynomial and the far choice
\(D'=\lfloor r(a-b_w)/50\rfloor\) still forces zero in both
truncations. All initial errors are therefore exponential after the
offset sum. The enlarged P suffices at every long-word cut.
* In J20 the backward range becomes
\(|w|\le C(1+N^{D_0}/N)\lambda^j\), of height \(e^{O_{D_0}(k)}\).
Its strip Fourier cost remains \(O_{D_0}(k^2)\). The two P endpoint
counts and the two insertion coefficient sums together with that
cost give at most \(C_{D_0}N^{4D_0+4}\) multiplying an error in the
compressed long operator. Use windows of radius
\(R=1000(D_0+2)\lceil\log N\rceil\). For a gap of length at least
\(R-1\), use B9 with parameter \(20(D_0+2)\lceil\log N\rceil\).
Each cap length is at most \(3(D_0+2)\lceil\log N\rceil\) eventually,
so the J21 proof gives \(O(N^{-200(D_0+2)})\), including the
relative truncation error. The omitted profile errors are bounded by
\(Ck N^{D_0}\lambda^{-R}\), and the initial insertion and seam scalar
errors remain exponential. These estimates absorb the full polynomial
cost above.
* At \(z=z'=0\) the short segment still has **no seam** for
\(j\le h-2R\), and has the original centered endpoints n and \(n'\).
Thus all reachable offsets are in the original strip, independently
of the enlarged P. As in J12, remove the small short perturbations
only after folding, or on the integer space for zero offset alone.
For separated windows the true scalar is \(\overline{c_N(b)}c_N(b')\),
where \(c_N(b)\) abbreviates \(c_N(e(b\cdot x))\); the merged windows
cost at most one. Short and central exceptional lag ranges have length
\(O_{D_0}(\log N)\), the latter handled by Cauchy for rotation terms.
The collision bounds are unchanged because the moduli are unchanged.

This proves the claim without requiring the J4 error uniform over
a growing mode set.

## K3. A polynomial cap even for arbitrarily large modes

It is **not** sufficient to use the number of geometric pairs for
the Fourier tail. For arbitrary b choose a different real periodic
lift of its compatible shift: take each \(\theta_i\) of J16 modulo
\(\mathbb Z^2\) in the centered square, with \(\theta_k=\theta_0\).
Now \(v_i=\theta_i-T\theta_{i-1}\) is an integer of bounded size
at every date. The same plane calculation J16 gives a translated
kick and \(E_{v_i}\) instead of the single seam, with a product of
unit scalars independent of the background. The initial centered
coefficient vector still has norm at most one. In particular J19
holds with two such sequences and possibly **different** bounded
Weyls on the left and right at each step. This change of lift is
used for a bound only, not for identifying \(c_N\).

At the joint Taylor cutoff, every forcing has radius \(\le9D'+C\)
instead of \(9D'\); the periodic recurrence absorbs the extra
constant geometrically. The original radius \(100N\) thus suffices
for P on the long operator, with the J11 truncation errors still
exponential. The compressed long operator has norm at most two,
without any replacement by a zero-mode projection. The shifted
short-row proof J20 still applies: the backward range remains
\(O(\lambda^j)\) and each extra Weyl under modulation is still a
unitary with a scalar of modulus one. Hence summing absolute values
after the row estimate costs at most
\(C N^4 N^2 N^2=C N^8\) per lag, respectively for the two endpoints,
the two coefficient sums and the strip Fourier bound. Offset zero is
no worse. All R7–R8 corrections are unchanged. Consequently
\[
       \left|\sum_{\mathcal R_k}
           \overline{\alpha_{b,X}}\alpha_{b',Y}\right|
                     \le C N^9 \quad\text{for all }b,b'.            \tag{K4}
\]
For rotations the all-mode bound \(O(k)\) suffices by the unmarked
Gram and Cauchy. Take \(D_0s>12\). The tails outside the polynomial
mode square then cost \(O_s(N^{-3})\) or less on these unnormalized
subtotals. This proves K1. The signed imprimitive removal in J12
works for every individual character with a uniform exponential
bound; sum the absolute Fourier coefficients. The same partition
and elementary clock sum as in J15 prove K2.

## K4. Smooth physical endpoint tests are included

For every \(a\in C^\infty(\mathbb T^2)\) the function
\(f=a\circ H\) belongs to \(\mathcal A_s\) for \(s=1/200\).
Indeed \(u=H-\mathrm{id}\in\mathcal A_{1/100}\) by (O5)–(O6)
at zero pulse in [the macroscopic chord proof](physical_native_raw_macroscopic_chord.md);
the local-frame inverse there is bounded since
\(2\cdot7^{1/100}<\lambda\). This is only a Fourier regularity
statement, not differentiability of H. For \(v\in\mathbb Z^2\)
split u at radius \(R=(1+|v|_1)^{200}\). Then \(v\cdot u_{>R}\)
has bounded \(\mathcal A_s\) norm and its exponential has bounded
norm by the algebra series. The real polynomial \(u_{\le R}\)
has each derivative of order \(j\le2\) bounded by \(C(1+R)^j\).
Consequently \(e(v\cdot u_{\le R})\) has \(H^2\) norm bounded by
a polynomial in \(1+|v|_1\), since the real phase gives modulus one.
Cauchy--Schwarz embeds \(H^2\) into \(\mathcal A_s\) for \(s<1\).
Multiplying by the bare character gives
\[
       \|e(v\cdot H)\|_s\le C(1+|v|_1)^{C_0}                         \tag{K5}
\]
for a fixed finite \(C_0\). Sum against the rapidly decaying
coefficients of a. Here
\(\mu(a\circ H)=\int a\), so on physical tests the deterministic
rank-one subtraction in K2 tends to the product of ordinary area
means. No replacement of \(\mathbf C_N(a\circ H)\) by an ordinary
quantization at the level of **squared** band energies follows from
K1–K5 alone.
