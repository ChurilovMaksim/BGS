#!/usr/bin/env python3
"""Fail-closed mapping/status/link check, not an independent proof audit."""
from pathlib import Path
import hashlib
import json
import re
from wave2_checked_replay import require, safe_path, strict_json, source_bytes
from wave2_portable_replay import sealed_source_bytes

ROOT=Path(__file__).resolve().parents[2]

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def external_amendments(root):
    """Load the reviewed external-epoch amendment store, or [] when absent.

    The store is record/external_epoch_amendments.json, schema
    bgs-external-epoch-amendment-v1, a JSON object with exactly the keys
    'schema' and 'amendments' (a list of rows). Absence means the empty set:
    that is fail-closed, not a bypass — a missing store can never admit a
    change, it can only make an amended contract fail, because an amended
    contract differs from its sealed row with no recorded amendment. A
    present-but-malformed store fails loudly via strict_json/require below.
    The committed live tree always carries the file (empty at landing).
    """
    path=root/'record/external_epoch_amendments.json'
    if not path.is_file():
        return []
    try:
        store=strict_json(path.read_bytes())
    except Exception:
        raise RuntimeError('malformed external epoch amendment store')
    require(isinstance(store,dict) and set(store)=={'schema','amendments'} and
            store['schema']=='bgs-external-epoch-amendment-v1' and
            isinstance(store['amendments'],list),
            'malformed external epoch amendment store')
    return store['amendments']

def reviewed_dr_operator_successor(root, identifier, predecessor, successor):
    """The one exact 2026-12-27 reviewed scalar-to-operator use extension.

    Not a general exception: the complete v1 predecessor, complete successor,
    and independent review bytes must match. This preserves the historic
    scalar source and every other sealed contract. The separately selected
    bibliographic metadata cache must itself validate the active successor.
    """
    if identifier != 'EXT-DR-2009':
        return False
    digest = lambda value: hashlib.sha256(json.dumps(
        value, sort_keys=True, separators=(',', ':'), ensure_ascii=False
    ).encode()).hexdigest()
    receipt = root / 'record/audits/hilbert_handoff_20261227/audit_EXT_DR_2009_exact_565_574_reconciliation.md'
    return (
        digest(predecessor) == 'e4b0b3e4a05477a81f6cde92ce4ed23c6bb8fd06f3cb91a56cdbd5a7d5bb03bf'
        and digest(successor) == '899f9bcc80f32fb5f46216c8cc0c6cb93311493b0c1bdf8f4769118cb199601c'
        and receipt.is_file()
        and sha(receipt) == 'a018f75d5a67b780b31b2d28e732b2da9c752d1e52c0f63423df6e9a92d8809d'
    )


def check_external_epoch(root, epoch):
    """Preserve the sealed 39-row leaf while admitting explicitly reviewed later sources.

    Seal doctrine (governance extension of the claims channel): the seal
    detects unrecorded change, it does not forbid legitimate succession.
    A sealed contract passes iff it is byte-identical to the sealed record
    (apart from the provenance-only metadata_audit pointer, checked
    separately by bibliographic_metadata_audit.py) OR it differs only in
    fields recorded in record/external_epoch_amendments.json, at exactly
    the recorded values. Any other difference fails.

    Amendment rows (one row per amended field; a contract with two amended
    fields carries two rows) carry: id, field, old_value, new_value,
    historical_contract_sha256 (canonical JSON of the sealed row, same
    serializer as check_prior_claims), wave, disposition, review (a
    manifest/review pointer, as in the claims channel). The checker is
    fail-closed: a row for an unknown id (including the
    admitted-later ids, which are not byte-sealed and need no channel),
    a mismatched old value or contract hash, a vacuous amendment, a
    duplicate (id, field) pair, an attempt to amend 'id' or
    'metadata_audit', or any malformed row fails loudly, never silently.

    The admitted-later ids are NOT byte-compared here, by design of the
    pre-existing seal: only their declared set is checked (declared ==
    allowed, total id set == sealed + allowed). Their field values are
    covered instead by scientific_registry_audit.py (require_path on every
    project_sources entry) and by bibliographic_metadata_audit.py, which
    compares title/authors/identifier/pinned_version/locator/mapping/
    project_sources/additional_uses of every registry row against the
    reviewed metadata cache (succession there follows the dated-snapshot
    doctrine, e.g. the Pittel refresh). A wave that moves an admitted-later
    row's project_sources therefore still needs the cache-refresh recipe;
    it needs no row in this store. No separate hardcoded per-wave amendment
    list is kept for the sealed rows (unlike the claims channel): the binding guarantees
    the set provided there — sealed-leaf SHA pin, per-row contract SHA,
    and old-value equality — are all present here, and keeping the code
    free of a per-wave literal keeps the channel testable in scratch
    roots without editing the checker itself.
    """
    extension=epoch.get('external_dependency_extension',{})
    snapshot=safe_path(root,extension.get('historical_registry',''))
    require(snapshot.is_file() and
            sha(snapshot)=='e55207391ff6df4870e53d81a875b267f5e848a2be38bee058843df5e350bcbb',
            'historical external leaf changed')
    previous=strict_json(snapshot.read_bytes())
    current=strict_json((root/'literature/external_dependencies.json').read_bytes())
    require(current['schema']==previous['schema'],'external registry schema changed')
    rows=current['dependencies']; active={row['id']:row for row in rows}
    old={row['id']:row for row in previous['dependencies']}
    allowed={'EXT-OO-1997','EXT-MATSUMOTO-2007','EXT-VV-2017','EXT-JM-2015',
             'EXT-HSW-1999','EXT-TROPP-2011','EXT-AGG-1989','EXT-PITTEL-2016','EXT-KPSS-2002','EXT-BF-2023','EXT-CS-2006','EXT-STANLEY-1981',
             'EXT-BR-1975','EXT-WANG-1982','EXT-FI-1980','EXT-ZAGIER-1997',
             'EXT-BORDA-2020','EXT-BT-1971',
             'EXT-RS-1962','EXT-BHV-2001','EXT-CARMICHAEL-1913',
             'EXT-VINOGRADOV-1937','EXT-WEYL-1916','EXT-DAVENPORT-1980',
             'EXT-WEIL-1948',
             'EXT-OSV-2023','EXT-OSV-2024','EXT-CP-2011','EXT-BOURGAIN-2005','EXT-HUANG-SERT-2022','EXT-MILNE-2008','EXT-STACKS-01WN','EXT-EISENBUD-HARRIS-SCHEMES','EXT-DYDA-2012','EXT-DLMF-BESSEL-TAIL','EXT-BJORKLUND-BYLEHN-2026','EXT-COELHO-PARRY-1990','EXT-KACHKOVSKIY-SAFAROV-2015','EXT-CHOI-2000-SELBERG-WINDOW','EXT-MELBOURNE-NICOL-2006','EXT-KALININ-2011','EXT-FERNANDO-PENE-2022','EXT-WALTERS-1975-BERNOULLI','EXT-NAYAK-1999-RANDOM-ACCESS','EXT-GROSS-1975-GAUSSIAN-LOGSOBOLEV','EXT-BROOKS-1941-COLORING',
             'EXT-BONA-FLYNN-2009-HULTMAN', 'EXT-LECLERC-2026-FOURIER',
             'EXT-CAPUTO-LIGGETT-RICHTHAMMER-2010','EXT-FORD-2002-EXPLICIT-VMVT',
             'EXT-VACOSSIN-2024','EXT-DJN-2022','EXT-NEWHOUSE-1979',
             'EXT-NONNENMACHER-2010','EXT-ZS-2000',
             'EXT-MECKES-2019-HAAR-CONCENTRATION',
             'EXT-BIERSTONE-MILMAN-1988-STRATIFICATION',
             'EXT-BRESSAUD-LIVERANI-2002-MIXING',
             'EXT-DYATLOV-JEZEQUEL-2023-TORUS-CALCULUS',
             'EXT-SIU-1969-FRISCH-NOETHERIAN',
             'EXT-BADALUCCO-FRANCHI-2026-PADIC-FUP',
             'EXT-DYATLOV-2019-REAL-FUP',
             'EXT-SIEGEL-MOSER-1971-HYPERBOLIC-NORMAL-FORM',
             'EXT-MELBOURNE-NICOL-2009-VECTOR-ASIP',
             'EXT-RUELLE-1976-AXIOM-A-MIXING',
             'EXT-MSS-2007-SECOND-ORDER',
             'EXT-THOMPSON-1965-GT',
             'EXT-JONES-2014-PRIMITIVE-CYCLES',
             'EXT-MILNOR-1964-BETTI',
             'EXT-JIN-ZHANG-ZHANG-2026-ANISOTROPIC-FUP',
             'EXT-COHEN-2025-HIGHER-FUP',
             'EXT-BAK-OBERLIN-SEEGER-2002-RADON',
             'EXT-BRIN-STUCK-2002-AC',
             'EXT-KATZ-1970-MONODROMY',
             'EXT-NAZAROV-1993-EXPONENTIAL-REMEZ',
             'EXT-BADEA-BECKERMANN-CROUZEIX-2009-ANNULUS',
             'EXT-ERDOS-TURAN-1948-DISCREPANCY',
             'EXT-BOWEN-1970',
             'EXT-GRAF-VAGHI-2006',
             'EXT-BISCIO-LAVANCIER-2016',
             'EXT-GABRIELLI-2004',
             'EXT-ASSIOTIS-2026',
             'EXT-LEBLE-SERFATY-2017',
             'EXT-KUIJLAARS-MINA-DIAZ-2019',
             'EXT-COTLAR-COMEZ-2006',
             'EXT-SIEMASZKO-WOJTKOWSKI-2011',
             'EXT-NISSIM-2026-WEINGARTEN',
             'EXT-SCHENSTED-1961-LDS',
             'EXT-ZEHNDER-2019-TORUS-FP',
             'EXT-ADLER-1996', 'EXT-LYONS-2014-DPP-NA', 'EXT-ALGOET-COVER-1988-BREIMAN-AEP', 'EXT-MCSWIGGEN-2021-UNITARY-HCIZ', 'EXT-UELTSCHI-2004-KP',
             'EXT-COLLINS-SNIADY-2004-UNITARY-WG', 'EXT-BOWEN-1975-GIBBS-ANOSOV', 'EXT-LEDRAPPIER-YOUNG-1985-DIMENSION', 'EXT-BARREIRA-PESIN-SCHMELING-1999', 'EXT-ZEILBERGER-ZUDILIN-2020-PI-IRRATIONALITY',
             'EXT-TIKHOMIROV-2018-COVARIANCE',
             'EXT-CHHAIBI-NAJNUDEL-2026-CIRCULAR-GMC',
             'EXT-BERTACCO-2023-SUBCRITICAL-GMC',
             'EXT-BUFETOV-2019-EXCESS', 'EXT-BOURGADE-SODIN-ZEITOUNI-2026-EXCESS',
             'EXT-ETINGOF-2026-COMPACT', 'EXT-MILNE-2018-REDUCTIVE', 'EXT-BECKER-MOSHEIFF-2018-PERMUTATIONS', 'EXT-CP-2014', 'EXT-HLW-2006', 'EXT-BPR-QE', 'EXT-ZHU-2004-BIRKHOFF', 'EXT-AUDENAERT-2007', 'EXT-RUELLE-1976-GENERALIZED-ZETA', 'EXT-PP-1990-PRESSURE-DERIVATIVE', 'EXT-JUNGE-XU-2007', 'EXT-KRS-2009', 'EXT-DEWITT-DOLGOPYAT-ZHANG-2026', 'EXT-PEMANTLE-PERES-2014-DPP-CONCENTRATION', 'EXT-HOLCOMB-VALKO-2015-OVERCROWDING', 'EXT-KATO-ANALYTIC-EIGENBRANCHES', 'EXT-GREEN-TAO-2012-WEYL', 'EXT-CHUNG-2020-STATIONARY-SURFACE', 'EXT-FORRESTER-WARNAAR-2008-SELBERG', 'EXT-BRASCAMP-LIEB-1976-VARIANCE', 'EXT-BOBKOV-LEDOUX-2000-CONVEX-VARIANCE', 'EXT-RAVICHANDRAN-SRIVASTAVA-2019-MULTIPAVING', 'EXT-PP-1990-STATIONARY-CLT', 'EXT-DLMF-BESSEL-ZEROS-PRODUCT',
             'EXT-LI-SZE-2008-NUMERICAL-RANGE', 'EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION', 'EXT-RAINS-1998-UNITARY-TRACE-LIS', 'EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE', 'EXT-BROUWER-CLOSED-BALL', 'EXT-KONTOYIANNIS-HARREMOES-JOHNSON-2005-POISSON-ENTROPY', 'EXT-AGL-2000-CYCLIC-FACTOR', 'EXT-DLW-2007-S1-LIVSIC', 'EXT-DLMM-1985-SMOOTH-LIVSIC'}
    allowed.add('EXT-SOSHNIKOV-2000-FINITE-CUE-KERNEL')
    # New exact reviewed secular-law source contracts, not a relaxation of the gate.
    secular_pins = {'EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY': '4eb426ef7428bf43b6be8c7ed3d608c096b37e3f53754746c170dc4b96ba0f04', 'EXT-CHHAIBI-NAJNUDEL-NIKEGHBALI-2014-MICROSCOPIC-CUE-ENTIRE': '1712af6a688dd8b55eccd2393a33c7ab7962330ccd0284102d7e569dc66413b9'}
    # One reviewed individual analytic-disc approximation contract, pinned in full.
    secular_pins['EXT-POLETSKY-1992-JENSEN-DISKS'] = 'e733610880cfccf5d4ae203cc9b17748bce1a2e26f4152a685c6d1b5a3453702'
    allowed.update(secular_pins)
    allowed.add('EXT-PICHORIDES-1972-HILBERT')
    allowed.add('EXT-KURLBERG-RUDNICK-2001-ORDER')
    allowed.add('EXT-MOW-2009-REFLECTION')
    allowed.add('EXT-BUMP-GAMBURD-2006-SCHUR')
    allowed.add('EXT-GREGORATTI-WERNER-2003-REVERSIBILITY')
    allowed.add('EXT-GREGORATTI-WERNER-2004-FEEDBACK')
    allowed.add('EXT-VV-2009-CAROUSEL-TERMINAL')
    allowed.add('EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG')
    allowed.add('EXT-FAURE-TSUJII-2013-FIXED-MODE')
    allowed.add('EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION')
    allowed.add('EXT-DHLM-2021-SINE-BETA-CANONICAL-DLR')
    allowed.add('EXT-VDD-MILLER-1996-OMINIMAL-UNIFORM-FIBERS')
    allowed.add('EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL')
    allowed.add('EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE')
    allowed.add('EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE')
    allowed.add('EXT-LINDVALL-1999-STRASSEN-ORDER-COUPLING')
    allowed.add('EXT-LYONS-2014-DPP-DOMINATION')
    allowed.add('EXT-TRACY-WIDOM-1994-FINITE-HERMITE-PROJECTION')
    allowed.add('EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN')
    allowed.add('EXT-BREZIN-HIKAMI-1998-FINITE-EXTERNAL-SOURCE')
    recovered_hilbert_pins = {'EXT-KANNO-2006-RATIONAL-UNITARY-CHARACTER': '1115a69471d0b4548b01be4e701df463c71c51574299629c41ce6adf228dcb42', 'EXT-JOHANSSON-LAMBERT-2021-MULTIVARIATE-HAAR-TRACES': 'dc6fb52223a9a984ed3af0da19a068f033fda4f2663e03d961b5e8312ec9dcd2', 'EXT-BARNUM-GRAYDON-WILCE-2020-JORDAN-STRUCTURE': 'edd736b7ff97ad8972b3d67a34b26cb42d27d806cc3c5af0f9ad94119993a044'}
    allowed.update(recovered_hilbert_pins)
    groth_20270101_grothendieck_20270101_2683_2703_external_pins = {'EXT-NAJNUDEL-VIRAG-2021-BEAD': '55b092ffe739712e715fd9e175fb81921771439c0d0878b9f7aaeb7170396a32'}
    allowed.update(groth_20270101_grothendieck_20270101_2683_2703_external_pins)
    # DLMF contract scopes for the common-power Mellin continuation only.
    power_mellin_pins = {'EXT-DLMF-GAMMA-COMMON-POWERS': 'd5f1d37e9154484878e627664d0052ed25383f995e4ea3e979ec4d4670735db6', 'EXT-DLMF-ZETA-COMMON-POWERS': '347dc56bc6aba3cca077a8f4f80371d55a31bfaa0e9a6a0459714038f787c245'}
    allowed.update(power_mellin_pins)
    # Narrow January 1 ordinary-character contracts, independently source-pinned.
    dirac_reserved_eight_pins = {'EXT-RAM-REMMEL-1997-FROBENIUS': 'd4a878ba486bd77a1025e3a37a1f22b14a0fb3807a7cb8edc00a3477331ee7be', 'EXT-MARIN-2011-HOOK': '2c9db50f5bd5c6984f70cacbfec4bcd92d3c8ef83390d1b4b0651e5300f38a3b'}
    allowed.update(dirac_reserved_eight_pins)
    for key, wanted in dirac_reserved_eight_pins.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'reserved relay external contract differs: '+key)
    # Reviewed narrow Dirac type-A / spin weight contract.
    dirac_native_frontier_pins = {'EXT-ETINGOF-2024-TYPEA-DIMENSION':'a823c761b8d4f30e224dfdd5f2a520197ad61e99c1aa7264c59a7db78a1e53b1'}
    allowed.update(dirac_native_frontier_pins)
    for key, wanted in dirac_native_frontier_pins.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'Dirac native frontier external contract differs: '+key)
    declared=extension.get('added_ids',[])
    require(len(declared)==len(allowed) and set(declared)==allowed,
            'external extension requires explicit epoch review')
    require(len(active)==len(rows) and set(active)==set(old)|allowed,
            'duplicate or undeclared external dependency')
    for key, wanted in power_mellin_pins.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted common-power Mellin contract differs: '+key)
    for key, wanted in recovered_hilbert_pins.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted recovered Hilbert contract differs: '+key)
    for key,wanted in secular_pins.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted secular-law contract differs: '+key)
    # New restricted-analytic uniform fiber contract: exact mathematical fields pinned.
    rec={name:value for name,value in active['EXT-VDD-MILLER-1996-OMINIMAL-UNIFORM-FIBERS'].items() if name!='metadata_audit'}
    raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
    require(hashlib.sha256(raw).hexdigest()=='e43ddaa9aba919fb50c023f9b5ce8f81484f817f3979028cc91261020807148e','newly admitted uniform fiber contract differs: EXT-VDD-MILLER-1996-OMINIMAL-UNIFORM-FIBERS')
    # Pin the complete newly admitted theorem application contracts, not only their IDs.
    # The mutable cache pointer is provenance, as for the historical contracts.
    for key, wanted in {
        'EXT-BUFETOV-2019-EXCESS': 'd962df5b067145847871982c1037eeda6aceea7f55d43f9bf83f9b213f41f625',
        'EXT-BOURGADE-SODIN-ZEITOUNI-2026-EXCESS': '549b238f02a1f267b98b6a8ebe08ff9e234d9c23857ca5f3433743cc2ab27730',
    }.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Paley-Wiener contract differs: '+key)
    # These are reviewed full mathematical contracts, not merely whitelisted IDs.
    for key, wanted in {'EXT-ETINGOF-2026-COMPACT': 'f21af452b085a7991000610eead2ed1068cd0e27f98fc923488d8e57eeb518f1', 'EXT-MILNE-2018-REDUCTIVE': '0abab813d65663215f978ce1ac34380b3da05c1baa12a460c7c90e16250dc503'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted compact-group contract differs: '+key)
    # Full reviewed contract of the new two-permutation input (all prior guards remain).
    for key, wanted in {'EXT-BECKER-MOSHEIFF-2018-PERMUTATIONS': '19922c61f6091dbad061443cecaf873d6a0d61f9d0dc21c0d3468598ceefd599'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted permutation repair contract differs: '+key)
    # Exact finite state-dependent bases and POVMs input, appended after prior contracts.
    rec={name:value for name,value in active['EXT-CP-2014'].items() if name!='metadata_audit'}
    raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
    require(hashlib.sha256(raw).hexdigest()=='5e63edf75301ddac2c00851c0b7389167ce72ed12175021d98d0d64f1a20aac1','newly admitted finite entropy contract differs: EXT-CP-2014')
    # Two independent reviewed contracts, never substituted for a physical estimate.
    for key,wanted in {'EXT-HLW-2006': 'c6ead2d423d1ca0a3820e65840a12107de343727fe94ae82cddae20a64a2e061', 'EXT-BPR-QE': 'ab199c6d72edb759d2192c26f2d84ba4c6baeb6173a8f06c7cb3ba6d87c5c7c7'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted concentration or elimination contract differs: '+key)
    # Two distinct finite source inputs; all earlier pinned fields remain active.
    for key,wanted in {'EXT-ZHU-2004-BIRKHOFF': 'da7e65c6a63a1265c922b45a44d0a83b0c6c844582d10324db37d09287e959d5', 'EXT-AUDENAERT-2007': '22da76b38d847afc4f0c25b7ee8e9584151aaeb026a68ac6eaac5183e26b5439'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted matching or continuity contract differs: '+key)
    # These four new exact contracts are independent of all older substantive pins.
    for key,wanted in {'EXT-RUELLE-1976-GENERALIZED-ZETA': 'f2ad4540d18a27fb1627eabdcca7f5c2992fd6c4378509d3ba514f5eef4e4c51', 'EXT-PP-1990-PRESSURE-DERIVATIVE': '2e22b17fddac2899a9efbb9a354c9c926b5ed6de669d09e2f807983a03bbbcde', 'EXT-JUNGE-XU-2007': '0b4e3df09e234aa4371f482216a11cdcc3c1b99f85ab603aa0cab43faf09fedd', 'EXT-KRS-2009': 'cbdebb734d0013cae242b2f671d6e95e5e209e6a7c629edf1add327f06a0733d'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted pressure or occupancy contract differs: '+key)
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-DEWITT-DOLGOPYAT-ZHANG-2026': '8b9eadbbbe5c07c00a75b67080840ad002a5c7aba27b0fe1dc078903c8cb975d', 'EXT-PEMANTLE-PERES-2014-DPP-CONCENTRATION': '390b804b884b8cf395e0a8939703fef0c3cc11e21ee426a390ef7f6ba89b7028', 'EXT-HOLCOMB-VALKO-2015-OVERCROWDING': '1e5f7280ca0c4b1d62ec3a7c60b9de209507f8dbc5dabfa33f56e0941fbc5c14', 'EXT-KATO-ANALYTIC-EIGENBRANCHES': '65195c14b04a937942b5dfd38a30f9b02bf9f05274f9434b522412007200b403', 'EXT-GREEN-TAO-2012-WEYL': '82c5b67bd2e6df7f070b1b43c780b3a949bbdce3dcf0f2f7b2ed9c9997b95ba0'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-CHUNG-2020-STATIONARY-SURFACE': 'c5b14542697908e9d0e4fbd0a836495002a00eb882a0adc06c02335fa4dd581a', 'EXT-FORRESTER-WARNAAR-2008-SELBERG': '608faa60b8da77cd3d91320d005e5b1152faf20230329e343442a729a88b1c46', 'EXT-BRASCAMP-LIEB-1976-VARIANCE': '11b3f907e8a981e18c44d90356f5082ec524b8e974f258dd8cc07bb81a7fad11', 'EXT-BOBKOV-LEDOUX-2000-CONVEX-VARIANCE': 'b36a79a19368db638d49cfa7dc1846c67f893959d706f83c6be606597fff7001', 'EXT-RAVICHANDRAN-SRIVASTAVA-2019-MULTIPAVING': 'b900c272002e06297ec427800ed1c54f584a4edfa8fcbbc93f7284f76877fbb3'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-PP-1990-STATIONARY-CLT': 'e9ab91ce9c42056fbbbc074f94433d01f6ae466c3d9e8e994b904c113cefdaaa'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-DLMF-BESSEL-ZEROS-PRODUCT': 'dc3c56b010b06d917ff1637ba3df6e3c947acb2d7e3588416d36226488f49e01'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    li_sze={name:value for name,value in active['EXT-LI-SZE-2008-NUMERICAL-RANGE'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(li_sze,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')).hexdigest()=='8bc9687fb7d247e4c9654eedc94500b5ec5a5e9011cca83451aece00b41cddc5','reviewed Li-Sze contract differs')
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION': 'cabf7aeca4a16147d629c25535635c9e4d48ca649a38cb48be3a5ecb679a4d29', 'EXT-RAINS-1998-UNITARY-TRACE-LIS': 'fb0c7018ccf8adbd76b5d8d80cd9c18f8209c4c7e020d1f918664b71e7bf780c'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE': '3957dbb5acb9325c484b80279338c91f7a1c0b2a9f792931476c9106a6466a23', 'EXT-BROUWER-CLOSED-BALL': '61a8242b8ceb4ca8b6f55706eefb3d2b00f700506331fd16ed868a5329e5ee58'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    # Independently reviewed 29 December analytic source contracts.
    for key,wanted in {'EXT-KONTOYIANNIS-HARREMOES-JOHNSON-2005-POISSON-ENTROPY': '4a59f1f2b5b2267d79f84e0e4137d1d2003dc6d2f5b25b53c0f7033a1711ed69'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Hilbert analytic contract differs: '+key)
    # Independently reviewed Dirac Livsic and cyclic-factor contracts, 29 December 2026.
    projection={k:v for k,v in active['EXT-SOSHNIKOV-2000-FINITE-CUE-KERNEL'].items() if k!='metadata_audit'}
    require(hashlib.sha256(json.dumps(projection,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='2ce84c08cd8476d99636de6c0ecb14be5ef0fb746bda1e0f1409c80fba79b6b6','finite CUE projection contract differs')

    order={k:v for k,v in active['EXT-KURLBERG-RUDNICK-2001-ORDER'].items() if k!='metadata_audit'}
    require(hashlib.sha256(json.dumps(order,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='a39404fc7627dbdbab354ccefa9c7af3e6ace514c24e317b3531a71ffa7f8cb6','Kurlberg–Rudnick order contract differs')

    for key,wanted in {'EXT-AGL-2000-CYCLIC-FACTOR': '9b8c7559a0e4f29727cd76b4859aaf2a1d0143ea9c2b01ee6447f805a8257965', 'EXT-DLW-2007-S1-LIVSIC': 'bfe65c3e7c97e18cd725c34693db59974d63a178c89a1e72ec2b83feb1a15c26', 'EXT-DLMM-1985-SMOOTH-LIVSIC': '431b063d5cf9433a60b917b38e7024aa1b9b24c6dd3da5e5733b382a0d066a6e'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'newly admitted Dirac analytic contract differs: '+key)
    pichorides={k:v for k,v in active['EXT-PICHORIDES-1972-HILBERT'].items() if k!='metadata_audit'}
    require(hashlib.sha256(json.dumps(pichorides,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='ab3b9a8675fb7a53d8e3c9835bb2d10d3068b5f8c9c8c86b2c966966671e7242','newly admitted Pichorides conjugation contract differs')
    for key,wanted in {'EXT-MOW-2009-REFLECTION': '628e8bf22e86cfbacb4aab6e2b61148704926087ed14e59bab54bd68de2b031d', 'EXT-BUMP-GAMBURD-2006-SCHUR': 'b1485c5d616a10382624183642cc64837f594613cd7be2f2830eea229815557f', 'EXT-GREGORATTI-WERNER-2003-REVERSIBILITY': '9d02041e89dc192f081206d7fc074293fcd602777a1d5566145c621c531d02cf', 'EXT-GREGORATTI-WERNER-2004-FEEDBACK': 'efa977c82c7b04cc58ba81e481e9e8266b4308f6a38343eb2f7eebd3566d2931'}.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        digest=hashlib.sha256(json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        require(digest==wanted,'newly admitted reviewed legacy primary contract differs: '+key)
    vv={name:value for name,value in active['EXT-VV-2009-CAROUSEL-TERMINAL'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(vv,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='00d106af3c976aee5f1fddbd5dea9d966b19e2aabf577e0ecf62f2e842e5a1b9','newly admitted Valko--Virag terminal contract differs')
    new_contract={name:value for name,value in active['EXT-FAURE-TSUJII-2013-FIXED-MODE'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='c83d8c54e7f702d3c46b6469860faf7e193d4723a882d165e4138872b206ba80','newly admitted exact narrow contract differs: EXT-FAURE-TSUJII-2013-FIXED-MODE')
    new_contract={name:value for name,value in active['EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='be87c1593f54cf014eaf180046713933cc1d0930787ea6a45b707117c3ab93c0','newly admitted exact narrow contract differs: EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG')
    new_contract={name:value for name,value in active['EXT-BREZIN-HIKAMI-1998-FINITE-EXTERNAL-SOURCE'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='fe9fe1117959daf4a48b3e6ad8da7e5bd0aee9d6510acb79a5e5a1da6dddb803','newly admitted exact narrow contract differs: EXT-BREZIN-HIKAMI-1998-FINITE-EXTERNAL-SOURCE')
    new_contract={name:value for name,value in active['EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='682dd999ca6f163e80d5e7a1135c1b433b8f4043b3d7e7c2017b90f65489ab04','newly admitted exact narrow contract differs: EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN')
    new_contract={name:value for name,value in active['EXT-TRACY-WIDOM-1994-FINITE-HERMITE-PROJECTION'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='da59013b18e80064f47c6a4bedde9d131c0e209e3e7188d2b001f4e0b4bdfb01','newly admitted exact narrow contract differs: EXT-TRACY-WIDOM-1994-FINITE-HERMITE-PROJECTION')
    new_contract={name:value for name,value in active['EXT-LYONS-2014-DPP-DOMINATION'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='5be8855a1dbc9d479e257d9b238462d87b4ecd7f3551f5bf5551097ab10951eb','newly admitted exact narrow contract differs: EXT-LYONS-2014-DPP-DOMINATION')
    new_contract={name:value for name,value in active['EXT-LINDVALL-1999-STRASSEN-ORDER-COUPLING'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='4e7cd95742bbbbd2d0825a30b797fadc00e660df2a1497c62f83accd2b302bb7','newly admitted exact narrow contract differs: EXT-LINDVALL-1999-STRASSEN-ORDER-COUPLING')
    new_contract={name:value for name,value in active['EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='d07e7be7a23598fbc9c6f5c1127b5004eb716ae26c1daae31db107209c048e83','newly admitted exact narrow contract differs: EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE')
    new_contract={name:value for name,value in active['EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='525040bff2f5fb2814dd74c933180310d00a1f5d862508c71d401830c9c24436','newly admitted exact narrow contract differs: EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE')
    new_contract={name:value for name,value in active['EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='76416963b823d3e38f25db48737119dbc03c5bcf08a674aed37aa5c2a427488e','newly admitted exact narrow contract differs: EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL')
    new_contract={name:value for name,value in active['EXT-DHLM-2021-SINE-BETA-CANONICAL-DLR'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='0d9d8ed284484440a89515674bfb87950d2153b679c992b62fd4217c38964e6a','newly admitted exact narrow contract differs: EXT-DHLM-2021-SINE-BETA-CANONICAL-DLR')
    new_contract={name:value for name,value in active['EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION'].items() if name!='metadata_audit'}
    require(hashlib.sha256(json.dumps(new_contract,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='3fe1f4502d9789df1c3efee2e1efccdec29d8c1effa8cfa97b78b0d7ce210b29','newly admitted exact narrow contract differs: EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION')
    for key, wanted in groth_20270101_grothendieck_20270101_2683_2703_external_pins.items():
        rec={name:value for name,value in active[key].items() if name!='metadata_audit'}
        raw=json.dumps(rec,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
        require(hashlib.sha256(raw).hexdigest()==wanted,'additional narrow contract differs: '+key)
    amended={}
    for row in external_amendments(root):
        require(isinstance(row,dict) and
                set(row)=={'id','field','old_value','new_value',
                          'historical_contract_sha256','wave','disposition','review'},
                'malformed external epoch amendment')
        identifier=row['id']
        require(identifier in old,'unknown external amendment id: '+str(identifier))
        sealed=old[identifier]
        digest=hashlib.sha256(json.dumps(sealed,sort_keys=True,separators=(',',':'),
                                         ensure_ascii=False).encode()).hexdigest()
        require(row['historical_contract_sha256']==digest,
                'external amendment provenance differs: '+identifier)
        field=row['field']
        require(isinstance(field,str) and field in sealed and
                field not in ('id','metadata_audit'),
                'invalid external amendment field: '+identifier)
        require(sealed[field]==row['old_value'],
                'external amendment old value differs: '+identifier)
        require(row['new_value']!=row['old_value'],
                'vacuous external amendment: '+identifier)
        require(isinstance(row['wave'],str) and row['wave'] and
                isinstance(row['disposition'],str) and row['disposition'] and
                isinstance(row['review'],str) and row['review'],
                'external amendment provenance differs: '+identifier)
        require((identifier,field) not in amended,
                'duplicate external amendment: '+identifier)
        amended[(identifier,field)]=row['new_value']
    for identifier,row in old.items():
        # A later cache pointer is provenance, not a theorem-contract change.
        # bibliographic_metadata_audit.py independently checks the selected
        # cache and all load-bearing identity/mapping fields.
        contract=lambda entry:{k:v for k,v in entry.items() if k!='metadata_audit'}
        expected=contract(row)
        for (amended_id,field),new_value in amended.items():
            if amended_id==identifier:
                expected[field]=new_value
        actual=contract(active[identifier])
        # Once the new direct applications are registered, rollback to the
        # scalar-only record is itself a contract error. Sealed scratch
        # fixtures without a live claim registry retain the original path.
        live_claims=root/'record/claims.json'
        operator_use=(identifier=='EXT-DR-2009' and live_claims.is_file() and
                      any(c.get('id') in {'BGS-TRACE-1856','BGS-TRACE-1859'}
                          for c in strict_json(live_claims.read_bytes())['claims']))
        successor=reviewed_dr_operator_successor(root, identifier, expected, actual)
        require(successor if operator_use else (actual==expected or successor),
                'historical external contract changed: '+identifier)
    return len(old),len(allowed)

def check_prior_claims(previous, current, epoch):
    """Apply only explicitly documented amendments to immutable old rows."""
    rows=epoch.get('historical_claim_amendments',[])
    amendments={row['id']:row for row in rows}
    approved={'BGS-CAYLEY-001','BGS-CAYLEY-002','BGS-CAYLEY-003','BGS-CAYLEY-004','BGS-FM-005','BGS-FM-008',
              'BGS-FM-010','BGS-FORMAL-001','BGS-FORMAL-003','BGS-RES-006',
              'BGS-RET-001','BGS-TRACE-008','BGS-FLOW-011','BGS-FLOW-021',
              'BGS-FM-013','BGS-FM-016','BGS-FM-019','BGS-TRACE-011',
              'BGS-TRACE-012','BGS-TRACE-013',
              'BGS-LOOP-001','BGS-FLOW-016','BGS-FLOW-017','BGS-FLOW-018',
              'BGS-FLOW-019','BGS-FLOW-020','BGS-FM-018','BGS-FM-020',
              'BGS-TRACE-014','BGS-FM-021','BGS-FM-022','BGS-TRACE-015',
              'BGS-FM-023','BGS-TRACE-016','BGS-FORMAL-002','BGS-TRACE-017',
              'BGS-FM-024','BGS-TRACE-018','BGS-FM-025','BGS-TRACE-019',
              'BGS-TRACE-020','BGS-FM-026','BGS-TRACE-021','BGS-TRACE-022',
              'BGS-FLOW-003','BGS-FLOW-004','BGS-FLOW-005','BGS-FLOW-006',
              'BGS-FLOW-007','BGS-FLOW-008','BGS-FLOW-009','BGS-FLOW-010',
              'BGS-FM-006','BGS-FM-007','BGS-FM-009','BGS-FM-012',
              'BGS-FM-014','BGS-FM-015','BGS-FUP-001','BGS-RES-004',
              'BGS-RES-005','BGS-TRACE-009','BGS-TRACE-010','BGS-FM-027',
              'BGS-FLOW-012','BGS-FLOW-013','BGS-FLOW-014','BGS-FLOW-015',
              'BGS-FM-017','BGS-RES-001','BGS-RES-002','BGS-FM-002','BGS-RET-002','BGS-FM-028','BGS-FM-029','BGS-FM-030','BGS-TRACE-001','BGS-TRACE-002','BGS-TRACE-003','BGS-TRACE-004','BGS-TRACE-006','BGS-TRACE-023','BGS-CUE-001','BGS-BGS-001','BGS-FLOW-001','BGS-FLOW-002','BGS-FM-001','BGS-FM-003','BGS-FM-011','BGS-RES-007','BGS-TRACE-007','BGS-FM-004','BGS-TRACE-005'}
    require(len(amendments)==len(rows) and set(amendments)==approved,
            'historical claim amendments require explicit epoch review')
    for old in previous:
        expected=dict(old)
        if old['id'] in amendments:
            row=amendments[old['id']]
            digest=hashlib.sha256(json.dumps(old,sort_keys=True,separators=(',',':'),
                                             ensure_ascii=False).encode()).hexdigest()
            require(row.get('historical_row_sha256')==digest and row.get('disposition')
                    and row.get('review'), 'historical claim amendment provenance differs')
            # Wave 4(b) extension (2026-10-30): 'closure_condition' is a
            # closing-condition note, not a contract change: it alters no
            # state, title, boundary, evidence or source. An approved
            # amendment row may therefore ADD it to a sealed row. Every
            # other field must still already exist in the sealed row.
            # The SHA binding, disposition/review requirements and the
            # 93-ID set guard are unchanged.
            require(isinstance(row.get('fields'),dict) and row['fields']
                    and set(row['fields'])<=set(old)|{'closure_condition'}
                    and 'id' not in row['fields'],
                    'invalid historical claim amendment fields')
            expected.update(row['fields'])
        require(current.get(old['id'])==expected,
                'old claim contract changed outside reviewed amendment: '+old['id'])

def run(root=ROOT):
    mapping=strict_json((root/'record/wave2_promotion_mapping.json').read_bytes())
    require(mapping['base_commit']=='129c676b8e6457e7e5f1bd6f786b3939cbd84653','base changed')
    require(mapping['preparation_seal']=='342a585d20134a12100053d16af767d03a07dc18e50cabbe8ff5105330b4f7e8','preparation seal changed')
    require(len(mapping['cards'])==6,'missing/extra scoped cards')
    require(len(mapping['immutable_copies'])==85,'prepared immutable closure changed')
    immutable=[]
    for row in mapping['immutable_copies']:
        immutable.append((row['proposed_repository_path'],row['sha256'],row['bytes']))
    ward=next(c for c in mapping['cards'] if c['claim_id']=='BGS-TRACE-027')
    for row in ward['immutable_copies']:immutable.append((row['path'],row['sha256'],row['bytes']))
    require(len(ward['immutable_copies'])==7,'Ward copied closure changed')
    for rel,digest,size in immutable:
        p=safe_path(root,rel);require(sha(p)==digest and p.stat().st_size==size,'immutable copy changed: '+rel)
    require(not list((root/'evidence/wave2_checked_20261007').rglob('*.xml')),'private source extracts copied')
    registry=strict_json((root/'record/claims.json').read_bytes())
    current={c['id']:c for c in registry['claims']}
    previous=strict_json((root/'evidence/wave2_checked_20261007/raw/provenance/base_navigation/record/claims.json').read_bytes())
    epoch=strict_json((root/'record/claim_integration_epochs.json').read_bytes())
    check_prior_claims(previous['claims'],current,epoch)
    ids={'BGS-TRACE-024','BGS-FM-031','BGS-TRACE-025','BGS-TRACE-026','BGS-TRACE-027'}
    later=set()
    continuation=root/'record/wave3_promotion_mapping.json'
    if continuation.is_file():
        later={c['id'] for c in strict_json(continuation.read_bytes())['cards']}
        require(later=={'BGS-TRACE-028','BGS-TRACE-029'},'undeclared later ID set')
    # Future registrations are explicitly reviewed as a separate epoch. This
    # preserves the historical Wave2 delta and rejects undeclared new IDs.
    epoch=strict_json((root/'record/claim_integration_epochs.json').read_bytes())
    require(epoch['schema']=='bgs-follow-on-claim-epoch-v1' and
            epoch['base_epoch']=='2026-10-07-wave3','claim epoch schema/base changed')
    rows=epoch['after_wave3']
    follow_on={row['id'] for row in rows}
    require(len(follow_on)==len(rows) and follow_on and
            not follow_on.intersection(ids|later|{c['id'] for c in previous['claims']}),
            'duplicate, empty or historically overlapping follow-on epoch')
    for row in rows:
        active=current.get(row['id'],{})
        require(active.get('state')==row['state'] and
                active.get('source')==row['source'] and row.get('disposition'),
                'follow-on ID/state/source requires explicit epoch review: '+row['id'])
    require(set(current)-{c['id'] for c in previous['claims']}==ids|later|follow_on,
            'new stable ID set differs from explicitly reviewed epochs')
    require(current['BGS-BGS-001']['state']=='open' and current['BGS-TRACE-005']['state']=='open','BGS/TRACE005 strengthened')
    require({c['claim_id'] for c in mapping['cards']}==ids|{None},'card mapping duplicate or theorem/audit confused')
    for c in mapping['cards']:
        path=safe_path(root,c['source'])
        if c['claim_id']:
            require(c['claim_id'] in path.read_text(),'ID missing from wrapper')
            require(sha(path)==c['integrated_wrapper_sha256'],'integrated wrapper mapping changed')
            require(current[c['claim_id']]['formalization']==[],'uncompiled formalization claimed')
    words={cid:(root/current[cid]['source']).read_text() for cid in ids}
    require('no aggregate rate' in words['BGS-TRACE-024'].lower(),'one-pinch rate exclusion lost')
    require('smooth' in words['BGS-TRACE-024'] and 'bounded' in words['BGS-TRACE-024'],'weight distinction lost')
    require('fixed-N' in words['BGS-FM-031'] and 'N>=3' in words['BGS-FM-031'],'centering fixed-N boundary lost')
    require('no particular proof method' in words['BGS-TRACE-025'],'rounding strategy strengthened')
    require('e_j(A)=0 for j>N' in words['BGS-TRACE-026'] and '-exp(-2s)/(4s^2)' in words['BGS-TRACE-026'],'hook extension/plateau sign lost')
    require('ceil(T_N/2)<=m<=T_N' in words['BGS-TRACE-027'] and 'full-prefix' in words['BGS-TRACE-027'] and '403' in words['BGS-TRACE-027'],'Ward window/export scope lost')
    # Source pins are historical inputs, not silently refreshed current statuses.
    inputs=sealed_source_bytes(root)
    scoped=strict_json(inputs['record/wave2_scoped_input_bindings.json']);require(len(scoped['files'])==50,'targeted closure changed')
    for rel,row in scoped['files'].items():require(hashlib.sha256(inputs[row['source']]).hexdigest()==row['sha256'],'reviewed pin changed: '+rel)
    contract=strict_json(inputs['record/wave2_replay_contract.json']);require(len(contract['tasks'])==8 and len({t['domain'] for t in contract['tasks']})==6,'replay domain closure differs')
    links=0
    for rel in [c['source'] for c in mapping['cards']]+['record/wave2_checked_integration_20261007.md']:
        p=root/rel
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' not in link:
                require((p.parent/link.split('#')[0]).resolve().is_file(),'broken wrapper/integration link: '+rel+' -> '+link);links+=1
    manuscript=root/'manuscript/unified_sections/reviewed_phase_signed_trace.tex';text=manuscript.read_text()
    mm=strict_json((root/'record/wave2_manuscript_mapping.json').read_bytes())
    require(sha(root/mm['section'])==mm['section_sha256'],'manuscript mapping changed')
    require(set(mm['authoritative_wrappers'])=={c['source'] for c in mapping['cards']},'manuscript source closure differs')
    for rel,digest in mm['authoritative_wrappers'].items():require(sha(root/rel)==digest,'manuscript source binding changed')
    for cid in ids:require(cid.removeprefix('BGS-') in text,'missing manuscript scope '+cid)
    require('upper-half' in text and 'negative plateau' in text and 'remain open' in text,'manuscript scope exclusions lost')
    check_external_epoch(root,epoch)
    return {'status':'passed','immutable_copies':len(immutable),'prepared_copies':85,'ward_sealed_files':7,'reviewed_input_pins':50,'scoped_cards':6,'new_theorem_ids':5,'historical_prior_claims':len(previous['claims']),'unchanged_prior_claims':len(previous['claims'])-len(epoch['historical_claim_amendments']),'explicitly_amended_prior_claims':len(epoch['historical_claim_amendments']),'wrapper_links':links,'replay_tasks':8,'bounded_domains':6,'private_XML_extracts':0,'unavailable_Ward_archive_replayed':False,'scope':'Mapping, bytes, status and links; not proof audit or aggregate suite.'}

if __name__=='__main__':print(json.dumps(run(),indent=2))
