# Pinned short imbalance: verification scope

Node normal and --jitless runs produced byte-identical output. Output SHA-256: e385f597ec34aa9daf2a1d6cff53a9198f117c19477f385a1b323cb0a63040ed. Replay summary:

```text
{
  lambda: [
    '5.8284271247461900975933774484193961571393437507538961',
    '5.8284271247461900976133774484193961571393437507538962'
  ],
  pi: [
    '3.1415926535897932384626433832795028841971693993750432',
    '3.1415926535897932384626433832795028841971693993751704'
  ],
  J1: [
    '1.0178495748663795088080349887766574073090348349114536',
    '1.0178495748663795088167379116638937675834041743977330'
  ],
  J2: [
    '-0.0425715102597604242162845332268373633530949861272419',
    '-0.0425715102597384648833826211959916266549131335839299'
  ],
  physicalFourPointCoefficient: [
    '-1.5729295883812020644292409685425028692275612496302544',
    '-1.5729295883803907123107861983019929822929807809797579'
  ],
  exactLaurentCancellationChecks: 4096
}
{
  analyticAPLowerBound: [
    '11.4652642500000000000000000000000000000000000000000000',
    '11.4652642500000000000000000000000000000000000000000000'
  ],
  certifiedJointExteriorLower: '9.0381938383803907123107861983019929822929807809797579'
}
{
  positiveAP: [
    '11.6988262034426283677252166598342750423955265684452136',
    '11.6988262034426283677252166598342750423955265684471396'
  ],
  jointPositive: [
    '13.2717557918230190800360028581362680246885073494249715',
    '13.2717557918238304321544576283767779116230878180773940'
  ],
  independentFiniteOperations: '128-term positive log series x=1/3,1/9; 192-term positive dilogarithm series x=1/2,1/4; outward tail bounds.'
}
```

Independent review checked exact trace coefficient transfer, the chart phase, one-to-one rooted counting, log-separated Gibbs volume, the certified coefficient interval, disjointness from the AP sector, uniform per-timing bounds for the enlarged families, and exact containment up to absolute o(1) boundary losses. A separate outward rational replay reproduced the stated interval. The Lean guards certify only finite comparisons, not uniformly weighted periodic-orbit limits or the original BGS limit.

[Proof](../../../mathematics/fixed-map/physical_native_short_imbalance_signed_sector.md) · [Python replay](../../../computations/verification/verify_short_imbalance_signed_sector.cjs) · [Lean guards](../../../formalization/Bgs/NativeShortImbalanceSignedSectorGuard.lean).
