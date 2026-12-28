# Near-full physical charge resolution into uniformly Schmidt-delocalized coherent subspaces

Use the true stage24 hypotheses and notation of 50164b27 and bb30443e.
Suppose ε=o(1), so the latter source gives simultaneous operator-localized
charge packets E′_j of rank sum (1−o(1))d. Fix *any* integer sequences
M=M_N→∞ and 1≤r=r_N≤N with Kr/N→0, K≤floor(N^(1/12))²+1 the number
of original charge cells (including the remainder). There exists a further
orthogonal resolution into subspaces S_{j,h}≤E′_j with the following
properties.

* Their combined rank is (1−o(1))d. There are at most M pieces per
original charge. If the retained original cell has rank m=rank E′_j≥M
and contributes subspaces, it is retained **entirely**, partitioned into
M spaces of ranks floor(m/M) or ceil(m/M). When m<M the contributed
pieces are lines. Thus each retained piece has rank at least m/(2M);
M may grow arbitrarily slowly.
* In every individual retained S, every normalized ψ, including every
coherent superposition across any basis in S, satisfies
F_r(ψ)=o(1) **uniformly**. All its true tensor-unitary transports have
identical Schmidt spectra; all of its vectors retain the simultaneous
positive charge-filament bounds of bb30443e throughout the indicated
signed logarithmic times. This is not a statement about superposing
different S, even if they came from the same charge.
* On every such S, every density σ supported there has
half trace distance ≥1−o(1) from **every** convex combination τ of pure
states of Schmidt rank ≤r. Indeed Tr(P_S τ)≤sup_{unit v,rank≤r}
||P_S v||²=sup_{unit ψ in S}F_r(ψ), whereas Tr(P_S σ)=1.
For every decomposition of σ, all its constituent pure states are in
S and have entanglement entropy ≥(1−o(1))log(r+1), since sorted Schmidt
weights after the first r are ≤1/(r+1). The same lower bound holds for
the convex-roof entanglement of formation. In particular taking
r=floor(N^(5/6)/log(2N)) yields (5/6−o(1))log N, now uniformly for
**all pure and mixed preparations** on each retained S. The isolated
eigenvectors of unrelated operators or low-rank convex combinations
supported across several S are not being classified.

**Mechanism and prior work.** Random subspace entanglement and the
sphere concentration plus net method are classical, not claimed as new:
P. Hayden, D. Leung, A. Winter, *Aspects of generic entanglement*,
Commun. Math. Phys. 265 (2006), 95–117,
[arXiv:quant-ph/0407049v2](https://arxiv.org/abs/quant-ph/0407049),
Lemma III.1(1), PDF p.5 (Euclidean-Lipschitz concentration about the
**mean**), and Theorem IV.1 for the ambient unrestricted random-subspace
entanglement result. We use only the explicit sphere lemma as an external
dependency. The new input here is that the ambient spaces are the
non-generic **native jointly localized ragged charge subspaces**, whose
marginals need not be close to tracial cell by cell. We partition almost
their whole direct sum, with vanishing global rank loss independently of
the number of charges. The root-of-unity flat basis in b5199c35 is a
separate stronger coefficient statement for a single chosen basis; flat
coordinate magnitudes are not asserted for all vectors of a subspace.

**Finite estimates.** Keep the *original* parent E/d, G=G_1⊗G_2 and
Δ from 50164b27. For every nonempty E′_j set m_j=rank E′_j,
p_j=m_j/d, δ_j=Tr[(I−G)E′_j]/m_j and
a_j=δ_j+2 sqrt(r/(Np_j)). These p_j may sum to less than one.
For uniform ψ on the complex unit sphere of E′_j, the exact trimmed
Haar calculation and singular-value contraction from 50164b27 give
E F_r(ψ)≤a_j, *with no ambient full-space assumption*. Indeed replacing
E_j by E′_j only decreases G E_j G before renormalization. Consequently
$$\sum_j p_j a_j\le A=\Delta+2\sqrt{Kr/N}=o(1).$$
Set u²=max(sqrt(A),M^(-1/2)); for large N this is positive and o(1).
Drop every cell with m_j≥M and a_j>u²: their total relative rank is at
most A/u². For m_j<M choose a basis with average F_r≤a_j by sphere
averaging, and discard those individual vectors with F_r>16u². These
additional discarded lines have total relative rank ≤A/(16u²).

In a remaining m-dimensional large cell let f(v)=sqrt(F_r(v)) extended
homogeneously: it is the supremum of |⟨w,v⟩| over unit w of Schmidt
rank ≤r. It is a norm, ≤||v|| on the whole space, and Euclidean 1-Lipschitz.
Its uniform unit-sphere mean is ≤sqrt(a_j)≤u.
Partition a fixed coordinate basis of the cell into M groups as equal
in size as possible. Let one auxiliary Haar basis rotation act on *all*
groups. In a group of q≤2m/M coordinates take a Euclidean 1/2-net of
the complex unit sphere of cardinality ≤5^(2q): a maximal separated net
has disjoint radius-1/4 balls in the radius-5/4 ball in real dimension 2q.
Every rotated net point is uniform on the sphere of E′_j, even though
the points across different groups are not independent. Lemma III.1(1)
yields Pr[f>2u]≤2 exp(−c m u²) with an absolute c>0. If every net
point of one group obeys f≤2u, its rotating subspace has
sup f≤2u+(sup f)/2, by the homogeneity of this *same* norm on that
subspace. Thus sup F_r≤16u² throughout. The probability of failure
anywhere inside this cell is at most
$$2M\exp[(4m/M)\log5-c m u^2] <1$$
for all sufficiently large N **uniformly over m≥M**: since u²≥M^(-1/2),
the exponent is ≤−c m/(2sqrt M), which dominates log(2M).
Choose a successful orthogonal rotation for each individual good large
cell. This requires no union bound over the number K of native charges.
The additional total normalized omitted rank is at most
17A/(16u²)=o(1); the explicit uniform Schmidt-fidelity bound is 16u².
Everything transports by actual local unitaries; no spectral mixing
under the full winding channel or BGS closure follows.
