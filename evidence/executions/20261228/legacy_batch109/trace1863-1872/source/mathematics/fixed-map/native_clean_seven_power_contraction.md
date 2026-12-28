# Stronger literal clean Weyl contraction by a seventh-power dyadic weight

**Companion to BGS-TRACE-1871.** Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Use the actual fixed $\tau=10^{-80}$, the exact clean finite Weyl lift of `physical_logarithmic_blank_winding_suppression_2026-12-04.md`, principally §§2–4, and its dyadic stable/unstable block partition. We give an independent stronger one-step estimate on the **traceless clean aperture**, valid for any no-alias aperture and any total-jump cutoff whose removed operator norm is $\delta_N\to0$. This proof does not estimate unprojected nonclean returns. The new exponent directly strengthens the signed positive-density clustered carry deletion when combined with the exact native combinatorial word-entropy bound under independent review.

## 1. Exact seventh-power estimate

In the notation of the old source, the Weyl cat $A=S^t$ has stable/unstable basis $(1,\mp\sqrt2)$ with eigenvalues $\lambda^{-1},\lambda$, $\lambda=3+2\sqrt2$. Let $r(l)=\max(|l_u|,|l_s|)$, $|l|_*=|l_u|+|l_s|$. For each nonzero integer label $l$ set $k(l)=\lfloor\log_2(4r(l))\rfloor\ge0$; give stable type when $|l_s|\ge|l_u|$, and unstable type otherwise. Replace the old fourth-power dyadic weight by
\[
 Q_7(l)=\begin{cases}2^{7(k(l)+1)},&\text{stable},\\2^{-7(k(l)+1)},&\text{unstable}.\end{cases}
\]
For every no-alias clean aperture contained in $|l|_*\le R$ and every exact total-jump truncated clean cat-kick step $T$, restricted to nonzero labels, we prove for all sufficiently large $N$,
\[
 \boxed{\|Q_7 T Q_7^{-1}\|_{2\to2}\le 1/8000,\qquad
       \|Q_7\|\,\|Q_7^{-1}\|\le (8R)^{14}.}                 \tag{1}
\]
Translated symbols along the true full Bloch character do not change any norm bound. The condition $\delta_N\to0$ is satisfied by the actual fixed-strength exponential cutoffs in the preceding clustered carry results. No general strong-coupling bound is asserted.

### Exact block sums for admitted transitions

The original source's near-jump test $x=|u|_*\le r(l)/20$ and its exact geometric bounds show that every near-jump edge from $l$ to $l'=Al+u$ belongs to an admitted block (including whole block pairs): stable to stable with $k'-k\in\{-4,-3,-2\}$, unstable to unstable with $k'-k\in\{2,3,4\}$, and stable to unstable with $|k'-k|\le4$. No unstable-to-stable near edge exists. All individual compressed blocks have unweighted norm at most $1+\delta_N$; there is no entrywise assertion of unitarity. With the new weight, the **sum** of same-type block ratios in each row or column is at most
\[
 s_p=2^{-2p}+2^{-3p}+2^{-4p}\quad(p=7),
\]
and the crossed block ratios are $2^{-p(k+k'+2)}$, whose row and column sums are at most $c_p=2^{-2p}/(1-2^{-p})$. The row/column sum for the combined admitted block matrix is therefore at most $(s_7+c_7)(1+\delta_N)$. Block Schur gives its operator norm at most this number. In particular $s_7+c_7<124/10^6$; the exact ratio is used instead of the earlier count times maximum.

### Far blocks: stronger relative Dyson moment and explicit asymmetric Schur bound

For the actual finite symbol the Fourier support satisfies $|u|_*\le9$, $\sum_u|\widehat g_u|<2$. The exact zero-deck sine bound yields, uniformly over translated phases and lifted integer input $l$,
\[
 \sum_u 2N|\widehat g_u|\,|\sin(\pi\Omega(u,l)/N)|e^{2|u|_*}
 \le 176 e^{18}|l|_*< D|l|_*,\qquad D=2\cdot10^{10}.
\]
Here $|\Omega(u,l)|<14|l|_*$, $\pi<22/7$, so the numerical 176 is conservative. The bound $176(11/4)^{18}<D$ gives a rational check. Each elementary jump increases $|l|_*$ by at most nine. The exact weighted column sum of nonzero total jumps in the full kick $K$ obeys
\[
 \sum_{u\ne0}|K_{l+u,l}| e^{2|u|_*}
 \le (1-9D\tau)^{-|l|_*/9}-1
 \le e^{2D\tau |l|_*}-1 \le 2D\tau |l|_* e^{2D\tau|l|_*}.     \tag{2}
\]
The first inequality is the absolutely summed Dyson series with factorial denominator and successive factors $|l|_*+9j$; it may count paths returning to total jump zero, which only increases the upper bound. The second follows from $-\log(1-y)\le2y$ for $0\le y\le1/2$. This uses the actual sine factors, not a phase-linearized surrogate. The same estimate for rows follows from $K^*=K$ at reversed time, with the same Fourier modulus. Dropping entries and aperture-compressing can only decrease such absolute sums.

For every disallowed block edge $l'=Al+u$, $x=|u|_*>r/20$ and $r'\le6r+x<121x$. Thus $x>r'/121$. As in the original dyadic proof, the seventh-power ratio satisfies
\[
 Q_7(l')/Q_7(l)\le (8r)^7(8r')^7
 \le 384^7(1+r)^{14}(1+x)^7,
\]
with the analogous bound using $r'$ in place of $r$ from $r\le6(r'+x)$. Use the exact elementary estimates
\[
 (1+x)^7 e^{-x}\le3(21/8)^7,\quad
 \sup_{t\ge0}(1+t)^{15}e^{-t/d}\le2(45d/8)^{15}\qquad(d=21,122).
\]
Both follow by locating the maximum of the elementary exponential-polynomial function and using $8/3<e<3$. For the column, input after cat satisfies $|Al|_*\le12r$, so (2) costs at most $24D\tau r e^{24D\tau r}$. For the row input $l'$ in the reversed kick it costs at most $4D\tau r'e^{4D\tau r'}$. The weight factor $e^x$ is paid using the $e^{2x}$ moment; the other $e^{-x}$ gives $e^{-r/20}$ for columns and $e^{-r'/121}$ for rows, and after the tiny relative-Dyson exponent these are bounded by $e^{-r/21}$ and $e^{-r'/122}$ respectively. Hence every weighted disallowed column and row absolute sum is bounded respectively by
\[
 \begin{split}
 B_c&=384^7\,3(21/8)^7\,24D\tau\,2(45\cdot21/8)^{15}<10^{-15},\\
 B_r&=384^7\,3(21/8)^7\,4D\tau\,2(45\cdot122/8)^{15}<10^{-4}.
 \end{split}                                                     \tag{3}
\]
The inequalities are exact rational powers at the literal $\tau$, and are deliberately rounded upward (numerically $B_c\approx3.705\times10^{-16}$ and $B_r\approx1.79\times10^{-5}$). Ordinary Schur bounds the disallowed operator by $\sqrt{B_cB_r}<10^{-9}$. This asymmetric Schur argument exploits genuinely different far jump bounds for row and column rather than paying the less favorable one twice. Combining the admitted and disallowed bounds gives (1), since $s_7+c_7<.000124$, $1/8000=.000125$, and $\delta_N\to0$. The stated condition number follows from $2^{k+1}\le8r\le8R$.

## 2. Explicit use in the actual clustered carry union

We keep the exact common original cutoff and full Bloch Parseval argument of `native_positive_density_clustered_carry_cancellation.md`. Replacing its clean norm by (1), for any compatible no-alias aperture fitting all retained labels, gives the following **after-root-sum** estimate, where $s$ is the actual class cardinality, at most $q$ selected zero intervals have total retained clean length at least $B$, and the common cutoff error is at most $\delta_N$:
\[
 \sum_{a\in\mathcal S}|C_m(a)|\le
 sN^2(8R)^{14q}\,8000^{-B}(1+\delta_N)^m
 +\sqrt{s}N^2m\delta_N(1+\delta_N)^m.                          \tag{4}
\]
This is the same actual physical Weyl projection, with its scalar removed by nonzero Fourier-character selection and no assumed rotation of the common truncated trace. Only the single clean norm and weight loss have improved. For example, take the already fully audited $J=\lfloor N/25\rfloor$, $R=2(J+4)$, $\delta_N=e^{-.71N}$ and 3+3 trim, so $B=m-K-6q$. Even with the crude full alphabet count $s\le(q+1)(m+1)^{2q}81^K$, on a fixed pre-Heisenberg band $aN\le m<N/4$ this gives deletion at every fixed active fraction
\[
 \epsilon<\frac{\log8000}{\log8000+\log81}
\]
when $K=\lfloor\epsilon m\rfloor$, $q=o(m/\log N)$ and $q\ge1$ eventually. The cutoff margin requires only $\epsilon\log81<5.68$, automatic. For a concrete fixed $\epsilon=.65$ the entropy is at most $2.857m+o(m)$ and clean gain at least $3.145m-o(m)$; thus the actual aggregate $\ell^1$ after-root-sum is exponentially small. This is a true stronger **full-alphabet** rooted preprefix deletion over the earlier 30% even without the new refined word-entropy theorem. It does not claim that every allowed word is realized, or arbitrary distributed carry support, or primitive-ground excision at this whole density. The actual binary subsystem from the preceding carry work again supplies fixed positive carry density and exp-positive termwise mass inside the class. By choosing $q=\lfloor m/(200\log(2N)\log\log(3N))\rfloor$ with its empty-class convention the same argument gives a single superpolynomial harmonic deletion over the entire strict prefix: nonempty forces $m\ge200\log(2N)\log\log(3N)$, the $N^2$ factor is subexponential in $m$, and the common cutoff error sums to $O(e^{-cN})$. No estimate is deduced for the full native prefix, which includes genuinely distributed dense patterns.

If the stronger independent combinatorial bound $\log s\le K\log\lambda+o(m)$ and larger rectangular native cutoff are subsequently established, (4) can be combined with them without any further change to the clean step. This would give all-alphabet rooted active fractions below $\log8000/(\log8000+\log\lambda)$ (approximately .836) subject to the actual verified cutoff margin. That is a conditional calculation only in this source; the unconditional .65 result above relies solely on previously reviewed physical results. The primitive-root excision has a separate entropy budget and is not improved by weight change alone.

## 3. Priority and precise scope

The exact clean Weyl path lift, near block admission, relative Dyson method, and bounded aperture-weight Schur argument originate in the cited physical logarithmic-blank source. The stronger common cutoff plus full Bloch Parseval and positive-density construction originate in the clustered carry source. New here are the stronger relative moment at weight 2, higher dyadic exponent 7, exact admitted geometric weight sums and asymmetric far Schur estimates, giving the explicit 1/8000 clean norm at the actual fixed strength and the stronger true exponential deletion. This does not claim the first use of geometric Schur weights; no change to physical pin and no statistical independence assumption occurs. The ultimate BGS spectral limit stays open.
