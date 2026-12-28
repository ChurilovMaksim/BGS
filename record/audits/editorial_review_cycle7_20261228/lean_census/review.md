# Cycle 7 — full historical #603 Lean axiom-print census

Exact historical PR head 8a21a97c7353f1ec744088d571591d27605222c2,
tested merge b8d890955c6620c1530296638d506b54ab7fb6f7,
tree b072b7441784c8262bc2859b36fedb8374f716fe.
Run 52232330477 / job 161523011796. Exact log SHA
ed1c88567120b071ccc2d102a029e8b26602b3d55c0987a497011318f7adc148.
Original archived receipt confirms 9410 successful Lake jobs, 704 built
project modules. Both archived Git commit objects checked by SHA1 and
actual Git tree; every built module read directly from that immutable
head. This is not a new compiler run or an exhaustive environment-level
axiom scan. Current audit base 2c6bd4c9..., public equivalent commit 5a5f00d2be7b18657c29c823f2ba27ffdbf480cb (tree 40cf8c922b10263f17b0741b0835071a6fa61618), not represented as tested tree.

## Complete printed disclosure observations

* 3,748 raw compiler print events, 3,747 distinct declaration names.
  55 events were multiline wrapped, 18 other initial parser misses had
  apostrophe-suffixed names; corrected parser matches all.
* Every event matches the exact built-source file, exact #print axioms
  source line and declaration-name suffix. All 3,748 match an identifiable
  lexical declaration (3,395 theorem, 344 lemma, 4 def, 5 instance print
  records). No source-command mismatch or unmatched lexical declaration.
* Ordinary foundational lists 2,725 events; separately 8 raw short-name
  “choice” records (all two source modules explicitly open Classical,
  consistent with pretty-printer spelling of Classical.choice; do not
  silently change raw evidence). Axiom-free prints 976. Native-decision
  trust disclosures 39 across 10 files. No unexpected printed axiom name.
  No “sorryAx” reported in any parsed axiom list.
* One repeated name: Bgs.LineD.OrbitPairFull.gammaMulAction, two explicit
  source print commands at lines 150 and 2149, same foundational list.
  No duplicate disagreement.
* Four printed defs and five instances are not theorem proof counts.
  3,739 theorem/lemma print events; the sole duplicate is an instance.
* Lexical source census (rough, not compiled environment enumeration):
  5,164 theorem/lemma declaration incidences; 1,425 lack a matched exact
  individual print. Their trust is unassessed; it is incorrect to call
  them axiom-free or fully disclosed. No active lexical tokens sorry,
  admit, sorryAx, axiom, unsafe in all 704 read source modules (nested
  comments and ordinary strings excluded). Nineteen excluded draft
  modules contain 203 lexical sorry tokens; these are not in this build.
  A warning-as-error + actual environment axiom policy is still needed
  to prevent future successful-compile incomplete-proof failures.

## Native policy and actual high-priority links

128 lexical native_decide tokens in 38 active modules. The 10 modules
with native trust prints contain 39 tokens; 28 other modules contain
89 tokens but have **zero native trust disclosures** in this historical
log. Lexically there are 79 named-declaration-context token sites and 10
anonymous-example-context token sites. These 28 modules have 34 distinct direct claim IDs, including
load-bearing finite margins in TRACE672/673/674/675, the selected
Heisenberg marked frame TRACE749, and TRACE745/746 finite quartic
polynomial guards. This is a material *trust-disclosure* gap, not a
counterexample to their mathematical claims.

Examples (exact source check):
* NativeBandDeficitGuard.lean (TRACE672) uses native_decide for explicit
  rational inequalities, exact exponent and cutoff arithmetic; no
  native trust print. This certifies neither the full actual spectral
  deficit theorem nor its asymptotic extrapolation.
* NativeRelativePlateauGuard.lean (TRACE673) checks rational finite sign
  thresholds; native decision is not a proof of a weak-law obstruction.
* NativeSevenCotangentSignsGuard.lean and NativeSevenProtectedTurn.lean
  (TRACE675/674) verify exact residue/weight arithmetic, not the full
  chronological contribution.
* NativeQuadraticQuarticGuard.lean (TRACE745/746) has six anonymous
  native_decide examples for finite polynomial coefficients/evaluations
  and L1 norms. Give stable names, print their axioms and connect to
  specific constituent expressions.
* Printed native trust includes 22 explicit SevenPrimary.lean
  declarations (BGS-FORMAL-003), FFT/finite root and arithmetic guards
  in other carrier modules. A printed generated native axiom names a
  trusted native evaluation boundary, not a sorry or arbitrary newly
  declared mathematical assumption. Do not describe these proofs as
  pure ordinary-kernel reduction.

Recommended narrow intervention before next global audit: explicitly
name the anonymous examples at 10 token sites, print axioms for 79 named-context
sites, prioritize actual finite threshold margins of TRACE672/673 and
replace simple rational native arithmetic with proven Mathlib norm_num
where feasible (tested compiler/unchanged propositions; not mechanical
rewrite now). Then use an environment-level declaration enumeration
with policy allowlist, rejection of sorryAx/unapproved axioms and
documented finite native trust exception. A complete printed census
still is not the complete compiler axiom census.

## Comparison to #602 and correction of historical Cycle5 receipt

Correct multiline+apostrophe parser also recovers #602 exactly: 3,741
prints, 3,740 names, 55 wrapped records; same 39 native and 976 axiom-free.
#603 adds precisely seven ordinary auxiliary prints of
NativeCanonicalBandStatement; none of the previous print tuples removed
or changed. #603 active module source roster differs only by root import
change and added canonical module. The seven new prints verify those
auxiliary propositions on that historical tree, not canonicalTarget.

The earlier Cycle5 parser failed to capture the wrapped #602 print of
Bgs.Fm009TraceObstruction.trace_cube_eq_zero_of_common_reversor;
comparison_602.json gives the exact three raw lines and corrected
classification. It has ordinary foundational axiom disclosure. The three
Fm009CubeArith names still lack individual prints. Thus Cycle5 additional
mapping should be read as 22 printed theorem occurrences / 3 built named
theorems without individual print / 7 statement definitions, not 21/4/7.
This correction does not change scope or mathematical validity of the
antiunitary obstruction or the absent full cyclotomic nonvanishing proof.
Do not silently overwrite old immutable receipts; preserve this addendum.

## Reproduction
census.py --root /path/to/BGS --check reconstructs exact deterministic
receipt from archived log and tested Git head. Run in normal and -O.
negative_controls.py tests forged axiom/source hash/log line rejection,
wrapped+apostrophe parsing, unknown/native trust classification and
malformed continuation failure. compare_602.py produces old/new exact
event comparison plus rectifying print; native_source_review.py
records each native token and nearest lexical declaration context.
No user repository files or CI altered.
