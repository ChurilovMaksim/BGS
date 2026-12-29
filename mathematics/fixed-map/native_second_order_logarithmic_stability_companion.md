# Logarithmically relaxed second-order Egorov weak spectral stability

Use the positive two-generator theorem of native_second_order_egorov_weak_spectral_rigidity.md (SHA 52289034a7643553b561e008f524168e65fb4a182c66701eb528a097d533092a), including its same physical Weyl representation and actual fixed native Egorov/ergodicity. Assume instead a normalized Hilbert--Schmidt generator agreement bound B_N N^-2, with B_N>=1 and B_N=o(sqrt(log N/loglog N)) (for all large N). Then the same weak-law conclusion holds, with an explicit mean unfolded optimal matching cost after scalar rotation bounded by
    C B_N sqrt(loglog N/log N)+o(1).
Constants depend only on the fixed map and uniform derivative/mixing constants, not on the comparison.

Proof. Repeat the exact gradient bound in the theorem with K replaced by B_N: the centered D=C U^* differs from its scalar phase by O(B_N/N) in normalized HS and O(B_N/sqrt N) in op. The centered Hermitian H_N=N Im(conj(z)D) has weighted Fourier l² norm O(B_N), hence ||H_N||_{2,N}=O(B_N), tail above R O(B_N/R), and low truncation H_R obeys ||H_R||op<=C B_N R by Cauchy--Schwarz on the O(R²) modes. The phase approximation error in normalized HS is O(B_N² N^-3/2). Thus the earlier matching comparison from conj(z)C to V_R(1)=exp(i H_R/N)U has cost O(B_N²/sqrt N+B_N/R).

Choose R=max(1,floor(sqrt(log N))) and L=floor(c log N) with fixed c>0 sufficiently small, as in native_transport_subpower_weyl_escape.md (SHA 7a66716debe8047a795984fb51183bb03999538d43aed8559de56e612127f8c7). The centered unit-L² polynomial average bound (that source's (2)-(4)) is uniform on the entire Fourier ball up to R:
    ||L^-1 sum_{l<L} U^-l Op(a) U^l||_{2,N}
     <= C sqrt(log(2+R)/log N)+O(N^-1/2),  ||a||L²=1.
This used native exponential smooth mixing, not a uniform mixing assumption on individual arbitrary high-frequency states. Apply to the centered H_R symbol after scaling by its L² norm, at most C B_N (zero symbol causes no issue). The resulting bound is O(B_N sqrt(log(2+R)/log N)+B_N N^-1/2). For V_R(t)=exp(itH_R/N)U the op distance from U is at most C B_N R/N, uniformly t. The normalized HS difference between their l-conjugations of H_R is at most 2l ||V_R(t)-U||op ||H_R||_{2,N} <= C l B_N² R/N, by telescoping the unitary powers in operator norm. Thus the V_R(t) average differs by O(L B_N² R/N). Its diagonal gives the same mean-square eigenbasis control as in the earlier theorem, uniformly t, with RMS bounded by the displayed estimates. Analytic unitary branch-angle velocity integration and mean unfolded matching then give total cost at most
    C [B_N²/sqrt N+B_N/R+
       B_N sqrt(log(2+R)/log N)+B_N N^-1/2+L B_N² R/N].
With chosen R,L and assumed B_N, all terms other than the stated leading B_N sqrt(loglog N/log N) are o(1), and the leading term tends to zero. The same smooth-test common-origin coupling proves weak spectral equivalence. No uncensored pair estimates, native Sine-two asymptotic or canonical scalar conclusion follows.
