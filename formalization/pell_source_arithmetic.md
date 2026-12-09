# Two exact Pell arithmetic kernels

These modules concern two different subsequences. In both, the documented
identities are over the integers and do not depend on the coupling.

## Negative Pell: two-centre coordinates

Let \(N^2-2v^2=-1\), put \(a=4v^2-1\), \(b=2Nv\), and define
\(i=2vk-Nl\), \(j=-Nk+vl\). The matrix taking \((i,j)\) to \((k,l)\)
has rows \((v,N)\), \((N,2v)\), and determinant one. Consequently
\[
  (k,l)\pm(ak-bl,-2bk+al)
  =
  \begin{cases}(2vi,4vj)&(+),\\(2Nj,2Ni)&(-).\end{cases}
\]
The two-centre relations do not assume a choice of torus face or a choice
of representative for an oscillatory phase. The additional checkerboard
certificate concerns the integer numerator \(C(k,l)=a(2k^2-l^2)+8vkl\).
For odd \(a,v\) it gives
\[
 C(k+2ve_1,l+4ve_2)-C(k,l)
   \equiv 8v(e_1 k+e_2 l+e_1) \pmod{16v}.
\]
It does not derive \(C\) from quantization or count the orbit labels.
The [negative-Pell module](Bgs/NegativePellTorusGrid.lean) checks all of
these integer identities and the expanded shift formula without a case
enumeration over \(k,l,e_1,e_2\).

## Positive Pell: antipodal winding source numerators

For \(\lambda=3+2\sqrt2\), write \(\lambda^r=a+b\sqrt2\).
Then \(S^r=\left(\begin{smallmatrix}a&2b\\ b&a\end{smallmatrix}\right)\)
and \(a^2-2b^2=1\). Direct multiplication gives
\[
 (S^{2r}-I)(a,-b)^\top=(0,2b)^\top,\qquad
 S^r(a,-b)^\top=(1,0)^\top .
\]
Thus for \(r\ge 1\) the native source labels are
\(d_0=(a/(2b),-1/2)\) and \(d_r=(1/(2b),0)\) modulo the integer
lattice. In particular \(d_0=a\,d_r+(0,1/2)\) there and \(a^2\equiv1
\pmod{2b}\). The odd-index coefficients \(b_{2j+1}\) follow the recurrence
\(c_{j+2}=34c_{j+1}-c_j\) with \(c_0=2,c_1=70\) because
\(\lambda^2+\lambda^{-2}=34\); both \(c_j\equiv2\pmod4\) and oddness
of \(N=b_r/2\) for odd \(r\) follow. The
[antipodal-source module](Bgs/PellAntipodalSourceArithmetic.lean) checks
the first two multiplications, the Bézout identity for the horizontal
multiplier, and the recurrence-to-residue implication over all \(j\ge0\).
In coordinates \(X=2bq\), \(Y=4bp\), the first source translates by
\((a,-2b)\). For odd \(a\), the same module certifies invariance of
\(Y+2bX\) modulo \(4b\) under every integer multiple of that source.
The same module checks the two centered integer matrix differences used
for the even and odd low Weyl charges in the [same-time readout](../mathematics/fixed-map/physical_same_time_low_weyl_mark_readout_20261209.md).
It does not formalize the quantum trace, the Fourier band, or the stencil.
The classical group and source conventions are those of the
[paired-character identity](../mathematics/fixed-map/paired_character_identity.md)
and [winding locality](../mathematics/fixed-map/winding_defect_locality.md).

The [exact integer replay](../computations/verification/pell_source_arithmetic_replay_20261209.py)
checks 20,000 negative-Pell cases and 128 positive-Pell levels. The sampled
replay is additional to the universally quantified Lean statements.

The [finite-translation module](Bgs/PellPhaseFiniteAverages.lean) separately
checks that the real mixed correction sums to zero over a complete cyclic
row, even for two different vertex functions, and that adding a constant
adds exactly the cardinality times that constant. The bare Green term is a
separate calculation in the maintained phase note.

These modules do not check the quantum stationary phase, the nonlinear Green
matrix, its pressure moments, the full signed trace estimate, or Sine₂.
