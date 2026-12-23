# Exact alignment cancellation and bounded cutoff smoothing

**BGS-TRACE-1019.** This note gives two algebraic tools for the circular-word expansion. The
first groups natural continuations without discarding any complex
weight. The second smooths the induced free-clock weight while keeping
the original observable. Neither is an estimate of the full signed
Heisenberg remainder. The related [all-start word sieve](native_all_start_position_mobius_sieve.md)
and the [finite regression](../../computations/verification/native_restart_fusion_exact.py)
are separate from the formal identities below.

## 1. Cancellation of internal cuts in a natural continuation

Let $w=(w_i)_{i\in\mathbb Z/m\mathbb Z}$ be a fixed upper word. Let
$W_v$ be finite-dimensional matrices indexed by its alphabet,
$U=\sum_v W_v$, and $R(z)=(I-zU)^{-1}$ as a formal power series.
For the chronological upper segment of length $\ell$ beginning at $i$,
write $W(w[i,i+\ell))=W_{w_{i+\ell-1}}\cdots W_{w_i}$ and put
\[
 P_\ell(w,z)=\sum_i W(w[i,i+\ell))(I-zW_{w_{i-1}}),\qquad
 D_0(w;z,x)=\det\left(I+R(z)\sum_{u\ge1}x^u z^{uL}P_{uL}(w,z)\right).
\]
All operations here are formal: the matrix in the determinant has
constant term $I$ and a fixed coefficient uses finitely many terms.

For $kL<m$, the coefficient $-m[z^m x^k]\log D_0$ is
$(-1)^k$ times the signed trace sum over placements of $k$
disjoint length-$L$ intervals on the lower circle, each with a
prescribed upper start. At a positive preceding lower gap $g$ for the
block that copies upper start $i$, the free gap operator is
$(U-W_{w_{i-1}})U^{g-1}$; at a zero gap it is $I$. Omit a placement
if two consecutive lower intervals touch and their prescribed upper
intervals also concatenate in the same order. No grade inequality is
imposed at a zero gap with different upper alignment.

**Proof.** The trace log at restart count $a$ has prefactor
$(-1)^{a+1}/a$. Expanding the resolvent between successive copies gives
disjoint lower blocks of lengths $u_1L,\ldots,u_aL$, with
$\sum_j u_j=k$. The coefficient rule for the gap follows by expanding
$(I-zW_{w_{i-1}})R(z)$. In the outer factor $-m$, $m$ restores
the physical lower root. After restoring this coordinate, each placement
occurs $a$ times because any one of its distinct lower starts can
distinguish the ordered trace. This does not divide by an upper-word
period or assume distinct upper starts. The aggregate sign is
$(-1)^a$.

Fuse every touching pair that continues at the immediately following
upper start. This is possible on maximal linear runs: some lower gap
has positive length since $kL<m$. At a fused link the intervening
operator is $I$; the upper chronological matrices concatenate and the
guard at the start is unchanged. For a fixed fused placement with
$p$ maximal runs of lengths $d_1L,\ldots,d_pL$, the inverse choices
are all subsets of the $\sum_j(d_j-1)=k-p$ internal lattice cuts.
They have the identical matrix weight. Their signs sum to
$(-1)^p(1-1)^{k-p}$. This leaves exactly the stated placements.
\(\square\)

The identity concerns the natural factor $D_0$. It does not identify it
with the full avoidance determinant, and it does not extend to
$kL=m$ by this argument. In the native dictionary calculation the
full determinant also includes foreign transitions; simply omitting
them is not justified by this identity.

## 2. A smoothed free clock without a phase average

Take $L_0(m)=\lceil 7m/100\rceil$, let $f$ be a compactly supported
Lipschitz weight that is piecewise twice continuously differentiable
with bounded second derivative between finitely many junctions, and
set the free clock $M=m-kL(m)$ for integer $m$. In the native application
only positive $m$ occur in the support of $f(m/N)$.
One bounded distribution of cutoffs works simultaneously for every
$2\le k\le14$. Write
\[
 P_k=100-7k,\quad g_k=\gcd(k,P_k)=\gcd(k,100),\quad
 Q_k=P_k/g_k,\quad c_k=100/P_k.
\]
Take independent $X_k,Y_k$ uniform on
$\{0,\ldots,Q_k-1\}$ and $\{-(Q_k-1),\ldots,0\}$
respectively, and write $Z=\sum_k(X_k+Y_k)$.
For $a\in\{0,\ldots,99\}$ define
$t_a=\lceil7a/100\rceil-7a/100$ and let $B_a$ be
$-1$ with probability $t_a$, zero otherwise, independently of $Z$.
Use $L(m)=L_0(m)+Z+B_{m\bmod100}$ and set
\[
 \widetilde W_{k,M}
   =\mathbf E\sum_{m:\,m-kL(m)=M} f(m/N).
\]
This is a finite average over deterministic choices of a threshold,
not one over maps or eigenphases. In particular any exact decomposition
of the same original clock observable remains exact after taking this
average.

Uniformly in integer $M$,
\[
 \widetilde W_{k,M}=c_k f(c_kM/N)+O(N^{-2})
\]
except at a bounded number of indices within bounded distance of a
rescaled junction, where the error is $O(N^{-1})$. Furthermore
$\widetilde W_{k,M}-\widetilde W_{k,M+1}=O(N^{-1})$ uniformly.

**Proof.** Write $m=100h+a$ and $d_{k,a}=a-k\lceil7a/100\rceil$.
The necessary and sufficient congruence for a unique integer $h$ is
$M+k(Z+B_a)\equiv d_{k,a}\pmod {P_k}$. It can hold only if
$a\equiv M\pmod {g_k}$, and there are exactly $100/g_k$ admissible
residues. For an admissible residue the congruence has probability
$1/Q_k$, since $k/g_k$ is invertible modulo $Q_k$. Moreover the
first moment of $Z+B_a+t_a$ multiplied by this indicator is zero:
condition on any summand of that shift and use a different independent
uniform factor of modulus $Q_k$ to retain probability $1/Q_k$.
Each first moment is therefore its unconditional first moment times
$1/Q_k$, and the sum of those unconditional first moments vanishes.
The corresponding clock is $m=c_k M+c_k k(Z+B_a+t_a)$.
Taylor expansion gives the claimed error off junctions; the uniform
Lipschitz estimate controls the remaining indices. The first difference
follows by comparison to the Lipschitz weight at neighboring indices.
\(\square\)

For the native squared-tent test use $f(t)=t^2w(t)$.
If a single-insertion cubic has the form
$\sum_M (\widetilde W_{3,M}-\widetilde W_{3,M+1})A_{N,M}$
with $\sum_M|A_{N,M}|=O(N/(\log N)^{3/2})$, it is $o(1)$.
The same replacement changes a cubic with absolute sum
$O(N^2/(\log N)^{3/2})$ and individual size $O(N/\log N)$
by $o(1)$, including junction indices. These statements require the
displayed bounds and apply to the **averaged decomposition**; they
are not claims of vanishing terms for the original unaveraged cutoff
or of a limit for the total form factor.
