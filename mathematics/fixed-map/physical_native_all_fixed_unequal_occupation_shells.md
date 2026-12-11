# Every fixed unequal-occupation shell cancels in the literal signed trace square

**BGS-TRACE-453 (scoped).**

Fix the actual odd-dimensional \(U_N\) at \(\tau=10^{-80}\) and a growing clock \(m\). For each length-\(m\) occupation vector \(v\) let \(T_v\) be the sum of the true complex amplitudes of all original rooted closed paths with that vector. Define the unweighted, exactly counted signed shells
\[
  F_h=\sum_{\substack{v,w\\\frac12\|v-w\|_1=h}}T_v\overline{T_w}
   \qquad (h=0,\ldots,m).
\]
Then \(|\operatorname{Tr}(U_N^m)|^2=\sum_{h=0}^m F_h\), and \(F_0\) is the equal-occupation ramp. For **each fixed** positive integer \(h\), as \(m\to\infty\) with
\[
                          m=o(N^{1/(5h+26)}),
\]
one has the absolute estimate \(F_h=o(1)\). Thus \(F_h\) for fixed positive charge vanishes even without division by the ramp scale \(m\). All these statements concern **the original signed sectors**, not averages of the original trace or averages over \(N\). They do not estimate individual absolute amplitudes or imply the full form factor. For growing subpolynomial clocks the end of this note gives an explicit growing cutoff on the signed shells. The specialized one-hole proof has the stronger range \(m=o(N^{1/16})\).

**Abstract form.** The proof applies without change to any sequence of finite unitary matrices in a specified basis with \(\max_{x,y}|(U_N^r)_{xy}|\le A^r/\sqrt N\), a uniform operator gap \(\|P_N-J\|\le\rho<1\) for \(P_{xy}=|U_{xy}|^2\), and \(\|B_N\|\le\rho'<1\) for the coordinate-reversal contraction \(B_{xy}=U_{xy}\overline{U_{yx}}\). Only powers \(1\le r\le h+1\) need the flatness bounds for a fixed shell, and only \(r\le H+1\) for the growing cutoff. The literal kicked cat satisfies these inputs by the maintained fixed-power flatness, position-chain mixing and reverse-coordinate suppression theorems used in the companion proofs. The hypotheses are basis dependent; the conclusion concerns the induced occupation shell in that basis, not a basis-invariant spectral partition.

The same unequal-shell conclusions also hold in the abstract class where the reversal-gap hypothesis is replaced by a symmetric representative under diagonal unitary conjugation (or a skew-symmetric representative where such a unitary exists). By the companion marked estimate the main term is then multiplied by \(2\) (respectively \(1+(-1)^m\)), independent of \(\ell\), so the identical Hardy binomial cancellation goes through. These alternatives are not assumptions on the actual fixed map.

## Exact relation for Hardy shifts including all repetitions

Let \(p(\xi)=\operatorname{Tr}((D_\xi U_N)^m)=\sum_vT_v \xi^v\) as a polynomial. For \(|k|=m-\ell\) set
\[
 H_\ell(k)=\sum_{|a|=\ell,\,a\ge0} T_{k+a},
 \qquad C_\ell(k)=[s^\ell \xi^k]p(\xi+s\mathbf 1).
\]
Thus \(C_\ell\) is the coefficient array of the [marked-hole derivative bins](physical_native_all_fixed_multihole_derivative_norms.md), while \(H_\ell\) uses unit-weight backward shifts. Write \(s(k)=\#\{z:k_z>0\}\). The scalar identity
\[
 z^{|a-b|}=z^{a+b}+(1-z^2)\sum_{k=1}^{\min(a,b)}z^{a+b-2k}
\]
is a finite telescoping sum. Multiply it sitewise for two occupations, and then group by the retained occupation \(k\). Because both total degrees equal \(m\), setting \(t=z^2\) yields the exact polynomial identity
\[
 \sum_{h=0}^m F_h t^h=
 \sum_{\ell=0}^m t^\ell
      \sum_{|k|=m-\ell}(1-t)^{s(k)} |H_\ell(k)|^2 .
\]
There is no square-free assumption. Its coefficient at \(h\) is the alternating binomial transform with \(\binom{s(k)}{h-\ell}\).

We need to replace \(H_\ell\) by \(C_\ell\) without multiplying errors by powers of \(N\). At one site let \(S^*\xi^n=\xi^{n-1}\) for \(n\ge1\) and \(S^*1=0\), and write \(H(s)=\sum_{a\ge0}s^a(S^*)^a\) as an operator-valued series. The coefficient of \(s^a\) in \(H(s)e^{-s\partial}\xi^n\), for \(1\le a\le n\), is
\[
 \left(\sum_{j=0}^a(-1)^j\binom nj\right)\xi^{n-a}
       =(-1)^a\binom{n-1}{a}\xi^{n-a},
\]
and it is zero if \(a>n\). The coefficient at \(a=0\) is the identity. In particular, a positive lowering power gives **zero** when it would take that last exponent precisely to zero. Apply this identity at all sites (the operators on distinct sites commute), then use the translation series \(e^{s\sum_z\partial_z}p=p(\xi+s\mathbf 1)\). This gives
\[
 H_\ell(k)=C_\ell(k)+
 \sum_{b=1}^{\ell}(-1)^b
 \sum_{\substack{|a|=b\\\operatorname{supp}(a)\subseteq\operatorname{supp}(k)}}
   \left(\prod_{a_z>0}\binom{k_z+a_z-1}{a_z}\right) C_{\ell-b}(k+a).
\]
Only already occupied sites can be affected, and \(k+a\) necessarily has a repeated site. In particular, the error does not involve \(N^b\) possibilities.

## Quantitative comparison using positive repeated-retained mass

Put \(E_j=\sum_{|v|=m-j,\ s(v)<m-j}|C_j(v)|^2\). For each \(j\le h\), the marked coarse proof gives
\[
 E_j\le C_h\left(\frac{m^{2j+7}}{N}
                         +\frac{m^{2j+19}}{N^{3/2}}\right).
\]
Indeed this nonnegative mass is at most the positive factorially weighted coarse sum with one forced repeat among the \(m-j\) retained time labels; the latter is bounded by summing the marked coarse signed paths with that forced repeat. Using \(P=|U|^2\) rather than a repeated-site independence guess is essential. This estimate includes \(j=0\) by the identical coarse proof with no extra powers.

For fixed \(k\) there are at most \(C_h m^b\) allowed choices of \(a\) of degree \(b\), and each binomial product in the previous formula is bounded by \(m^b\). Conversely a fixed \(v=k+a\) can occur for at most \(C_h m^b\) such choices because \(a\) is supported on \(v\). Weighted Cauchy, using that only repeated \(v\)'s occur, gives
\[
 \|H_\ell-C_\ell\|_2^2
 \le C_h\sum_{b=1}^\ell m^{4b} E_{\ell-b}
 \le C_h\left(\frac{m^{4\ell+7}}{N}
                         +\frac{m^{4\ell+19}}{N^{3/2}}\right).
\]
This also bounds the repeated Hardy mass by \(2E_\ell+2\|H_\ell-C_\ell\|_2^2\). The \(\ell=0\) difference is zero.

The marked result, with its proof's quantitative bounds, supplies
\[
 \|C_\ell\|_2^2
 = m\binom m\ell +
 O_h\!\left( m^{2\ell+13}N^{-1/2}
       +m^{2\ell+7}N^{-1}
       +m^{2\ell+19}N^{-3/2}+m^{2\ell+1}\rho_h^m\right)
\]
for all \(\ell\le h\), for some fixed \(\rho_h<1\). No positive mass assertion is made about a signed occupation shell. In the binomial transform, replacement of \(\binom{s(k)}{h-\ell}\) by \(\binom{m-\ell}{h-\ell}\) costs at most \(C_hm^{h-\ell}(2E_\ell+2\|H_\ell-C_\ell\|_2^2)\). Replacing the Hardy norm by the marked norm costs at most \(C_hm^{h-\ell}(\|C_\ell\|_2\|H_\ell-C_\ell\|_2+\|H_\ell-C_\ell\|_2^2)\). Under the advertised range \(\|C_\ell\|_2=O_h(m^{(\ell+1)/2})\). Each of these weighted errors is \(o(1)\): for example the leading square-root errors are bounded by \(C_h(m^{(5/2)h+4}N^{-1/2}+m^{(5/2)h+10}N^{-3/4})\), while the weighted defect from the marked theorem is at most \(C_h m^{2h+13}N^{-1/2}\); the remaining terms are smaller in this range.

The remaining alternating main term is
\[
 m\sum_{\ell=0}^h(-1)^{h-\ell}\binom{m-\ell}{h-\ell}\binom m\ell
     =m\binom m h(1-1)^h=0.
\]
This proves \(F_h=o(1)\).

## A growing, explicitly specified low-charge cutoff

For \(m\to\infty\) with \(m=N^{o(1)}\), set
\[
 H=\left\lfloor\min\{m^{1/3},\,\log N/(32\log m)\}\right\rfloor .
\]
Then \(H\to\infty\) and \(\sum_{h=1}^{H}|F_h|=o(1)\), where the absolute value is of a **complete signed shell**, not of its path terms. In particular arbitrarily many low-charge sectors can be removed together when the clock is subpolynomial. The complementary \(h>H\) signed sum is still uncontrolled.

Indeed apply the uniform marked estimates in the companion. In the lowering formula the number of admissible vectors of degree \(b\) is at most \((2m)^b\), and its coefficient product is at most \(m^b\), in both directions of the summation just used. Summing over \(b\le\ell\), the resulting error is uniformly \(\|H_\ell-C_\ell\|_2^2\le C^{\ell+1}m^{4\ell+7}/N\). The same order bounds the repeated Hardy mass. For \(0\le\ell\le H\) the numerical bounds on \(H\) ensure \(\|C_\ell\|_2\le 2m^{(\ell+1)/2}\): the absolute errors in the marked formula are uniformly \(o(1)\). Insert these estimates and the exact main-term cancellation into the triangular identity, bounding each binomial weight by \(m^{h-\ell}\) and absorbing the finite \(\ell\)-count in the absolute base \(C\). For all \(1\le h\le H\),
\[
 |F_h|\le C^{h+1}\left[
 \frac{m^{2h+13}+m^{(5/2)h+4}}{\sqrt N}
 +\frac{m^{4h+7}}N
 +m^{2h+1}e^{-c m/(h+1)}\right].
\]
The first three powers tend uniformly to zero even after multiplication by \(H\): \(m^{H}\le N^{1/32}\), fixed powers of \(m\) are \(N^{o(1)}\), and \(C^H\) and \(H\le m^{1/3}\) are \(N^{o(1)}\). The exponential part also vanishes after summation, because \((H+1)\log m=O(m^{1/3}\log m)\) while \(m/(H+1)\ge c' m^{2/3}\). This proves the growing-cutoff statement without an assumption about signs across different shells.
