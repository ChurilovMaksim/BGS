# Fresh core interaction enclosure and correction of the twist-digit error

The original N15 core calculation uses binary64 and a standing one-ulp phase-evaluation premise. The historical pure relative twist digit bound in the c3 script is not valid for all computed digits. In the fresh input reconstruction, exact quadratic-ring comparison at 143,722 positions gives instead, modulo one,
\[
 |d-\widehat d|_{\mathbb R/\mathbb Z}
 \le 2.3\cdot10^{-16}|\widehat d|+10^{-23}.
\]
The pure relative bound has 56 nonzero counterinstances; an additive allowance of 10^-24 also fails. The displayed allowance passes every checked position, including all 3,120 windows and both alternate representatives. It is a finite certificate on the reproduced inputs, not a theorem about arbitrary mpmath inputs.

For each Fourier index |n| <= 30, the extra angular error is at most 2 pi |n| 10^-23 < 1.9e-21 by the Lipschitz bound for complex exponentials on the unit circle. In the maintained local-radius formula the corresponding positive coefficient majorant is already included. Reserving even 1.25 times the recorded derivative budget 5.879e-14 leaves at least 2.65e-14 below the 1e-13 component of KAP, so the additive contribution is absorbed by the existing conservative radius. No original radius is decreased. The actual fresh c3 replay covers all 1,560 jobs; outward Arb scalar assembly of all 1,350 interactions yields
\[
 \delta^{\mathrm{core}}_{\mathrm{int}} < 5.144750211235220\cdot10^{-7}
 < 5.14476\cdot 10^{-7}.
\]

See the [exact evidence and proof-scope review](../../record/audits/legacy_batch211_20261229/trace307/review.md), [reproduction procedure](../../record/audits/legacy_batch211_20261229/trace307/REPRODUCE.md), and [finite arithmetic Lean module](../../formalization/Bgs/Trace307FreshSlackFinite.lean). The fresh arrays are independently regenerated exact fresh hashes rather than recovered original historical bytes; the historical vector identity remains unverified. The phase survey is specific to the reproduced argument set/environment, not a general libm proof. Targeted full-Arb enclosures are substantially wider; the whole dense chain remains CA-fp, with only scalar assembly outward Arb. The old-witness class has a separate conditional stability bound and is not the true-functional H4 claim.

Historical c3 source and original evidence are retained byte-for-byte; the original pure-relative premise must not be used without this correction and its stated scope.
