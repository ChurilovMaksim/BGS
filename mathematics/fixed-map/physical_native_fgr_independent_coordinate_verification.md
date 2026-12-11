# Independent small-dimension check of the compatible-boundary second-order damping

**BGS-TRACE-540 (scoped).**

**Scope.** The object is the fourth-power class observable averaged over the clock's compatible boundary twists at fixed odd N. The unperturbed fiber is the two-tensor adjoint, and β=Nt is the expansion parameter (not t alone). The following tests do not average a random kick, fit powers of the pinned finite U_N, or assert Heisenberg-time mixing. They verify the sign, normalization, first-return contribution and small-β budget of [the FGR calculation](physical_native_bloch_peripheral_fgr.md).

## Two independent coordinate constructions

Start from [the canonical midpoint matrix](fixed_map_path_model.md), not a displacement-graph implementation. In untwisted coordinates the carrier is (W_(k,c)u)_j=exp(πik(2j+c)/N)u_(j+c); the metaplectic matrix is the stated quadratic kernel. For each v form B_v=W_v⊗W_(-v) using normalized two-particle HS inner product Tr(X*Y)/N². For each of the 32 nonzero **base** Fourier frequencies of the true symbol, form the literal matrices

    C_n(v)=[W_n,W_v]⊗W_(-v)+W_v⊗[W_n,W_(-v)].

Only integer base matches matter (one must not identify different base frequencies modulo the finite quantum N). Denoting the ordinary conjugation by M⊗M by D₀, direct zero-mode extraction gives the two constant-fiber matrices

    G_uv=(1/2)Σ_n |g-hat_n|² ⟨C_n(u), C_n(v)⟩,
    H_uv=Σ_(m=Tn in support) conjugate(g-hat_m)g-hat_n ⟨C_m(u),D₀ C_n(v)⟩.

The only positive-lag pairs are (1,−1)→(1,1) and their negatives at lag one. Indeed T²(k,c)=(17k+12c,24k+17c), and for |c|≤1 and k≠0 the two coordinates have the same strict sign as k and the latter has absolute value ≥7. For k=0,c=±1 they also have equal strict sign and |second|=17. The positive same-sign cone escapes thereafter. The reduced Schur coefficient on the entire constant fiber is **−G−z⁻¹H** at a unit phase z. In a bare eigenspace at z, G+z⁻¹H compresses to the damping matrix: its eigenvalues' real parts give the first radial loss per β². Off a bare eigenspace, the quadratic form remains a directional FGR loss, not an actual perturbed eigenvalue.

The first Python replay obtains the 32 weights by two independent spatial DFT grid sizes, rounding to the known 1/4000 integer coordinate denominator, and applies dense native M conjugation to the commutator factors. Sparsification uses coordinate shifts, not the abstract sin² graph. It explicitly decomposes the bare permutation into each eigenphase, removes identity and swap only at phase 1, and diagonalizes all remaining quadratic coefficients. The resulting floating cross-checks, **not certified full-spectrum interval enclosures**, are:

| N | number of nonpermanent modes | minimum real radial coefficient | maximum |
|---:|---:|---:|---:|
| 3 | 7 | 0.391385654672 | 1.8513035625 |
| 5 | 23 | 0.231553634672 | 1.74555178796 |
| 7 | 47 | 0.002929286093 | 0.030585243028 |
| 9 | 79 | 0.229362065851 | 1.71376839155 |
| 15 | 223 | 0.335293795424 | 1.50017280292 |

As an independent real-space check, build A(x) directly at each compatible-cover point, with diagonal cos(14πq)+r(q)/10+r(q)sin(2πq)/100−1/10 and true two off-diagonals from r(q+1/2±1/(2N)) times (−3∓4i) exp(±2πix₂)/1000. The ordinary midpoint q=x₁+j/N is used; the 1/2 and ±1/(2N) shifts are both necessary. On the 257-point grid x=(j,210j)/257 modulo one, checked by direct integer enumeration to distinguish every nonzero m−T^k n, 0≤k≤3, compute the normalized HS score correlations by literal matrix multiplication. For the real two-site probe below the 0/1/2/3-lag checks versus G,H,0,0 agree within 3·10⁻¹⁵ at N=3,5,7,9. A distinct complex three-site probe with coefficients (1,i,−1−i)/2 on ((0,b),(1,b−1),(−1,b−1)), b=(N−1)/2, gives a nonzero imaginary one-lag term of magnitude >10⁻⁶ in all four dimensions, hence also detects the z⁻¹ orientation rather than only testing z=±1.

The same coordinate construction further checks the coefficient against true small finite kick increments, not only commutator symbols. With Y_β(x) denoting conjugation by exp(iβ A(x)) on both slots minus identity, the even central readout of [P Y_β P + z⁻¹ P Y_β D₀ base-pullback Q Y_β P]/β² at z=exp(0.713i) tends to −G−z⁻¹H. The Q subtraction is performed by subtracting the empirical mean grid score, not omitted; at order β² the relevant means and lag cubatures on this grid are exact. The finite β calculation is a derivative test rather than a full resolvent or exact periodic-twist sampling at all finite β. At N=9 and β=.0005, the observed real part −0.726100187465 compares to −0.726100261967; the complex error 7.46·10⁻⁸ and the β sequence are consistent with O(β²) after even differencing. No such checks resolve perturbations to a finite matrix eigenvalue by subtracting double-precision numbers at literal 10⁻⁸⁰.

## A fully integer check including composite N

For normalized g=(B_(0,b)−B_(1,b−1))/√2, the second independent script obtains native symbol coefficients exactly from the elementary trig polynomial. All Weyl and native Gauss phases are written with one primitive 4N-th root. For every coordinate entry of MW_nM* the finite summand exponent is affine in the summation index; an explicit integer slope checks whether the normalized geometric sum vanishes or is one root of unity. Multiplication and contraction of the actual coordinate monomial matrices, modulo the cyclotomic polynomial, gives two exact real-field elements G(g) and H(g). Their full power-basis numerators and denominators are in the receipt. Rational Machin/Taylor enclosures (width <10⁻⁴⁰) certify positivity, not just plausible decimals. For example,

    N=3: G(g)=49383/80000,   H(g)=63/4000000;
    N=9: 0.72608485647998938 < G(g) < 0.72608485647998940,
         0.000020366772518251 < H(g) < 0.000020366772518253;
    N=15: 0.75194673987385529 < G(g) < 0.75194673987385531,
          0.000020770549807704 < H(g) < 0.000020770549807706.

Thus the normalized directional loss at z=1 is G+H and at z=−1 it is G−H, genuinely distinct and positive, for both prime and composite dimensions. These are quadratic forms for the chosen probe; they are not labelled as the extreme eigenvalues in the table.

## Absolute perturbative budget and the generic theorem

Independently, |v₁±v₂/√2| obey the two exact hyperbolic dilation factors. Since |u|+|s|=2max(|v₁|,|v₂|/√2)≥√2||v||∞, the ratio of Fourier weights w(Tv)/w(v) is ≤exp(−||v||∞/20). Each native support shift costs at most exp(18/16)<3.1. Thus G₂≤4(31/10)(117/100)=3627/250<15. For h=15|β|, the 21/42 bare/perturbed resolvent estimates and the Neumann difference ≤1764h hold when |β|N³≤10⁻¹⁶. The two cross-factor replacements and the one resolvent replacement cost respectively 84h³,42h³,1764h³, plus h³/3 for the Taylor remainder. Their sum is ≤6379875|β|³<7·10⁶|β|³. The second-order norm bound 225(1/2+21)<5000 is also valid. With the original c=1/(80000N³), normalizing the squared-eigenvector inequality by cβ² leaves positive terms of size at most 7/62500 + 2.01·10⁻²⁰, strictly less than the negative loss 2. This confirms the advertised |t|N⁴≤10⁻¹⁶ window.

The [separate generic projective-Haar proof](physical_native_bloch_generic_projective_haar.md) does not identify a literal coupling outside its countable exceptional set. Its distinction between no eigenvalue 1 and no unit-circle eigenvalue is essential. The weighted peripheral projection can be tested using finite-polynomial correlations on ordinary L²; the rank-one invariant then lives in ordinary L² because its eigenfunction has constant norm over the ergodic base. These steps do not require multiplying weighted-space distributions and are not consequences of the numerical table. For a stronger, independently proved nonpermanent uniform **form** floor and its precise mixing-clock implication, see the [dyadic graph result](physical_native_fgr_sharp_axis_poincare.md).
