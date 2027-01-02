"""Negative controls for historical external-leaf preservation.

The sealed 39-row leaf admits reviewed succession only through
record/external_epoch_amendments.json: a sealed contract passes iff it is
byte-identical to the sealed record (apart from the provenance-only
metadata_audit pointer) or differs only in recorded fields at exactly the
recorded values. Scratch amendments below live only in temporary roots. The scratch
registry is built from the sealed baseline (see fixture), so the
controls stay valid after waves land their own reviewed rows in
the committed store (first: P2-MATH wave 4, five rows).
"""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/verification'))
from wave2_integration_audit import check_external_epoch, check_prior_claims, reviewed_dr_operator_successor


class ExternalEpochPreservation(unittest.TestCase):
    def test_only_reviewed_tikhomirov_extension_is_admitted(self):
        identifier='EXT-TIKHOMIROV-2018-COVARIANCE'
        epoch=json.loads((ROOT/'record/claim_integration_epochs.json').read_text())
        ex=epoch['external_dependency_extension']
        self.assertEqual(ex['added_ids'].count(identifier),1)
        self.assertIn('record/audits/external_tikhomirov_covariance_20261228.md',ex['source_reviews'])
        self.assertTrue((ROOT/'record/audits/external_tikhomirov_covariance_20261228.md').is_file())
        # A self-declared alias cannot join the fixed set, even if both the epoch
        # and live source catalogue are changed together in an isolated fixture.
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);other,registry,_=self.fixture(root)
            al='EXT-MUTATED-COVARIANCE-ID'
            for row in registry['dependencies']:
                if row['id']==identifier:
                    row['id']=al
            self.save(root,registry)
            with self.assertRaisesRegex(RuntimeError,'duplicate or undeclared external dependency'):
                check_external_epoch(root,other)
            target=other['external_dependency_extension']['added_ids']
            target[target.index(identifier)]=al
            with self.assertRaisesRegex(RuntimeError,'external extension requires explicit epoch review'):
                check_external_epoch(root,other)

    def fixture(self,root):
        epoch=json.loads((ROOT/'record/claim_integration_epochs.json').read_text())
        relative=epoch['external_dependency_extension']['historical_registry']
        destination=root/relative
        destination.parent.mkdir(parents=True)
        destination.write_bytes((ROOT/relative).read_bytes())
        (root/'literature').mkdir()
        # Sealed baseline, not the live registry: once a wave lands reviewed
        # amendment rows, the live registry already differs from the sealed
        # rows, and scratch stores (save_store replaces the committed store)
        # would leave those landed differences unrecorded. Building the
        # scratch registry from the sealed snapshot plus the live
        # admitted-later rows keeps every scratch control independent of
        # which waves have landed; admitted rows are not byte-compared.
        sealed=json.loads(destination.read_text())['dependencies']
        sealed_ids={row['id'] for row in sealed}
        live=json.loads((ROOT/'literature/external_dependencies.json').read_text())
        registry={'schema':live['schema'],'updated':live.get('updated'),
                  'dependencies':sealed+[row for row in live['dependencies']
                                         if row['id'] not in sealed_ids]}
        self.save(root,registry)
        (root/'record').mkdir(exist_ok=True)
        store=ROOT/'record/external_epoch_amendments.json'
        if store.is_file():
            (root/'record/external_epoch_amendments.json').write_bytes(store.read_bytes())
        return epoch,registry,destination

    def save(self,root,registry):
        (root/'literature/external_dependencies.json').write_text(json.dumps(registry))

    def save_store(self,root,rows):
        (root/'record/external_epoch_amendments.json').write_text(json.dumps(
            {'schema':'bgs-external-epoch-amendment-v1','amendments':rows}))

    def sealed_row(self,root):
        snapshot=json.loads((root/'archive/evidence/executions/20261011/chat-research/baselines/external_dependencies_20261007.json').read_text())
        return next(row for row in snapshot['dependencies'] if row['id']=='EXT-SOSH-2000')

    def amendment(self,sealed,field,new_value,**overrides):
        row={'id':'EXT-SOSH-2000','field':field,'old_value':sealed[field],
             'new_value':new_value,
             'historical_contract_sha256':hashlib.sha256(json.dumps(
                 sealed,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),
             'wave':'scratch control (never committed)',
             'disposition':'Temporary control row only.',
             'review':'scratch'}
        row.update(overrides)
        return row

    def relocated_registry(self,registry,field,new_value):
        for row in registry['dependencies']:
            if row['id']=='EXT-SOSH-2000':
                row[field]=new_value
        return registry

    def test_compact_group_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-ETINGOF-2026-COMPACT', 'EXT-MILNE-2018-REDUCTIVE'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted compact-group contract differs'):
                            check_external_epoch(root,epoch)


    def test_pressure_or_occupancy_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-RUELLE-1976-GENERALIZED-ZETA', 'EXT-PP-1990-PRESSURE-DERIVATIVE', 'EXT-JUNGE-XU-2007', 'EXT-KRS-2009'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted pressure or occupancy contract differs'):
                            check_external_epoch(root,epoch)






    def test_matching_or_continuity_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-ZHU-2004-BIRKHOFF', 'EXT-AUDENAERT-2007'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted matching or continuity contract differs'):
                            check_external_epoch(root,epoch)





    def test_concentration_or_elimination_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-HLW-2006', 'EXT-BPR-QE'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted concentration or elimination contract differs'):
                            check_external_epoch(root,epoch)




    def test_finite_entropy_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-CP-2014',):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted finite entropy contract differs'):
                            check_external_epoch(root,epoch)



    def test_permutation_repair_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-BECKER-MOSHEIFF-2018-PERMUTATIONS',):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted permutation repair contract differs'):
                            check_external_epoch(root,epoch)


    def test_paley_wiener_reviewed_contract_mutations(self):
        """The two newly admitted version-pinned results cannot silently substitute a different law, proof scope, version or use."""
        for name in ('EXT-BUFETOV-2019-EXCESS', 'EXT-BOURGADE-SODIN-ZEITOUNI-2026-EXCESS'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry); row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted Paley-Wiener contract differs'):
                            check_external_epoch(root,epoch)

    def test_secular_law_reviewed_contract_mutations(self):
        """Pin the three explicitly admitted recent contracts, not only their total count."""
        for name in ('EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY',
                     'EXT-CHHAIBI-NAJNUDEL-NIKEGHBALI-2014-MICROSCOPIC-CUE-ENTIRE',
                     'EXT-POLETSKY-1992-JENSEN-DISKS'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                self.assertEqual(epoch['external_dependency_extension']['added_ids'].count(name),1)
                for field in ('authors','title','identifier','pinned_version','locator',
                              'checked_on','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry)
                        row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted secular-law contract differs'):
                            check_external_epoch(root,epoch)
                # Omission must fail even when the registry and its declaration agree.
                missing=copy.deepcopy(registry)
                missing['dependencies']=[r for r in missing['dependencies'] if r['id']!=name]
                self.save(root,missing)
                altered_epoch=copy.deepcopy(epoch)
                altered_epoch['external_dependency_extension']['added_ids'].remove(name)
                with self.assertRaisesRegex(RuntimeError,'external extension requires explicit epoch review'):
                    check_external_epoch(root,altered_epoch)
                # A replacement ID, self-declared in both layers, is also forbidden.
                replacement=copy.deepcopy(registry)
                next(r for r in replacement['dependencies'] if r['id']==name)['id']=name+'-MUTATED'
                self.save(root,replacement)
                altered_epoch=copy.deepcopy(epoch)
                ids=altered_epoch['external_dependency_extension']['added_ids']
                ids[ids.index(name)]=name+'-MUTATED'
                with self.assertRaisesRegex(RuntimeError,'external extension requires explicit epoch review'):
                    check_external_epoch(root,altered_epoch)

    def test_pichorides_conjugation_exact_contract_mutations(self):
        name='EXT-PICHORIDES-1972-HILBERT'
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary); epoch, registry, _=self.fixture(root)
            base=next(r for r in registry['dependencies'] if r['id']==name)
            for field in ('authors','title','identifier','pinned_version','locator',
                          'checked_on','mapping','dependency_role','project_sources','source_url'):
                with self.subTest(field=field):
                    altered=copy.deepcopy(registry)
                    row=next(r for r in altered['dependencies'] if r['id']==name)
                    row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                    self.save(root,altered)
                    with self.assertRaisesRegex(RuntimeError,'newly admitted Pichorides conjugation contract differs'):
                        check_external_epoch(root,epoch)

    def test_kurlberg_rudnick_order_exact_contract_mutations(self):
        name='EXT-KURLBERG-RUDNICK-2001-ORDER'
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary); epoch, registry, _=self.fixture(root)
            base=next(r for r in registry['dependencies'] if r['id']==name)
            for field in ('authors','title','identifier','pinned_version','locator',
                          'checked_on','mapping','dependency_role','project_sources','source_url'):
                with self.subTest(field=field):
                    altered=copy.deepcopy(registry)
                    row=next(r for r in altered['dependencies'] if r['id']==name)
                    row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                    self.save(root,altered)
                    with self.assertRaisesRegex(RuntimeError,'Kurlberg–Rudnick order contract differs'):
                        check_external_epoch(root,epoch)

    def test_reviewed_legacy_primary_exact_contract_mutations(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary); epoch, registry, _=self.fixture(root)
            for name in ['EXT-MOW-2009-REFLECTION', 'EXT-BUMP-GAMBURD-2006-SCHUR', 'EXT-GREGORATTI-WERNER-2003-REVERSIBILITY', 'EXT-GREGORATTI-WERNER-2004-FEEDBACK']:
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','checked_on','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(name=name,field=field):
                        altered=copy.deepcopy(registry)
                        row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted reviewed legacy primary contract differs'):
                            check_external_epoch(root,epoch)

    def test_reviewed_valko_virag_terminal_exact_contract_mutations(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary); epoch, registry, _=self.fixture(root)
            name='EXT-VV-2009-CAROUSEL-TERMINAL'
            base=next(r for r in registry['dependencies'] if r['id']==name)
            for field in ('authors','title','identifier','pinned_version','locator','checked_on','mapping','dependency_role','project_sources','source_url'):
                with self.subTest(name=name,field=field):
                    altered=copy.deepcopy(registry)
                    row=next(r for r in altered['dependencies'] if r['id']==name)
                    row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                    self.save(root,altered)
                    with self.assertRaisesRegex(RuntimeError,'newly admitted Valko--Virag terminal contract differs'):
                        check_external_epoch(root,epoch)

    def test_recovered_hilbert_exact_contract_mutations(self):
        for name in ('EXT-KANNO-2006-RATIONAL-UNITARY-CHARACTER',
                     'EXT-JOHANSSON-LAMBERT-2021-MULTIVARIATE-HAAR-TRACES',
                     'EXT-BARNUM-GRAYDON-WILCE-2020-JORDAN-STRUCTURE'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                base=next(r for r in registry['dependencies'] if r['id']==name)
                for field in ('authors','title','identifier','pinned_version','locator','checked_on','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(name=name,field=field):
                        altered=copy.deepcopy(registry)
                        row=next(r for r in altered['dependencies'] if r['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(base[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted recovered Hilbert contract differs'):
                            check_external_epoch(root,epoch)

    def assert_exact_external_epoch(self,root,epoch):
        # Keep the original 39/165 boundary independently pinned on both the
        # maintained registry and the amended scratch registry. Its members,
        # not just its cardinality, are fixed against predecessor fd8671b0.
        sealed,added=check_external_epoch(root,epoch)
        mellin={'EXT-DLMF-GAMMA-COMMON-POWERS','EXT-DLMF-ZETA-COMMON-POWERS'}
        declared=epoch['external_dependency_extension']['added_ids']
        self.assertEqual(len(declared),len(set(declared)))
        self.assertTrue(mellin.issubset(declared))
        character={'EXT-RAM-REMMEL-1997-FROBENIUS','EXT-MARIN-2011-HOOK'}
        self.assertTrue(character.issubset(declared))
        type_a={'EXT-ETINGOF-2024-TYPEA-DIMENSION'}
        self.assertTrue(type_a.issubset(declared))
        predecessor=sorted(key for key in declared if key not in mellin|character|type_a)
        self.assertEqual((sealed,added),(39,170))
        self.assertEqual((sealed,len(predecessor)),(39,165))
        digest=hashlib.sha256(('\n'.join(predecessor)+'\n').encode()).hexdigest()
        self.assertEqual(digest,'e31ef494d266e842e74572e307bb069af1df53476a475d5688a389d11dcfa4c3')

    def test_explicit_mellin_contracts_reject_wrong_locators_and_fields(self):
        for name in ('EXT-DLMF-GAMMA-COMMON-POWERS','EXT-DLMF-ZETA-COMMON-POWERS'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary);epoch,registry,_=self.fixture(root)
                for field in ('authors','title','identifier','pinned_version','locator',
                              'checked_on','mapping','dependency_role','project_sources','source_url'):
                    with self.subTest(id=name,field=field):
                        altered=copy.deepcopy(registry)
                        row=next(item for item in altered['dependencies'] if item['id']==name)
                        row[field]=['unreviewed-substitute'] if isinstance(row[field],list) else 'unreviewed substitute'
                        self.save(root,altered)
                        with self.assertRaisesRegex(RuntimeError,'newly admitted common-power Mellin contract differs'):
                            check_external_epoch(root,epoch)

    def test_current_epoch_preserves_39_contracts(self):
        epoch=json.loads((ROOT/'record/claim_integration_epochs.json').read_text())
        self.assert_exact_external_epoch(ROOT,epoch)

    def test_reserved_relay_new_contracts_exact_pins_and_declarations(self):
        """The two newly reviewed character contracts remain independently pinned."""
        for identifier in ('EXT-RAM-REMMEL-1997-FROBENIUS', 'EXT-MARIN-2011-HOOK'):
            with tempfile.TemporaryDirectory() as temporary:
                root=Path(temporary); epoch, registry, _=self.fixture(root)
                self.assertEqual(epoch['external_dependency_extension']['added_ids'].count(identifier),1)
                for field in ('locator','mapping','project_sources'):
                    altered=copy.deepcopy(registry)
                    row=next(item for item in altered['dependencies'] if item['id']==identifier)
                    if isinstance(row[field],list):
                        row[field].append('unreviewed/additional/use.md')
                    else:
                        row[field]+=' [unreviewed mutation]'
                    self.save(root,altered)
                    with self.assertRaisesRegex(RuntimeError,'reserved relay external contract differs'):
                        check_external_epoch(root,epoch)
                self.save(root,registry)
                bad=copy.deepcopy(epoch)
                bad['external_dependency_extension']['added_ids'].remove(identifier)
                with self.assertRaisesRegex(RuntimeError,'external extension requires explicit epoch review'):
                    check_external_epoch(root,bad)

    def test_dirac_etingof_exact_contract_mutations(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary); epoch, registry, _=self.fixture(root)
            identifier='EXT-ETINGOF-2024-TYPEA-DIMENSION'
            self.assertEqual(epoch['external_dependency_extension']['added_ids'].count(identifier),1)
            for field in ('locator','mapping','project_sources'):
                altered=copy.deepcopy(registry)
                row=next(item for item in altered['dependencies'] if item['id']==identifier)
                if isinstance(row[field],list):
                    row[field].append('unreviewed/additional/use.md')
                else:
                    row[field]+=' [unreviewed mutation]'
                self.save(root,altered)
                with self.assertRaisesRegex(RuntimeError,'Dirac native frontier external contract differs'):
                    check_external_epoch(root,epoch)
            self.save(root,registry)
            bad=copy.deepcopy(epoch)
            bad['external_dependency_extension']['added_ids'].remove(identifier)
            with self.assertRaisesRegex(RuntimeError,'external extension requires explicit epoch review'):
                check_external_epoch(root,bad)

    def test_exact_dr_operator_extension_rejects_all_unreviewed_mutations(self):
        epoch=json.loads((ROOT/'record/claim_integration_epochs.json').read_text())
        sealed=json.loads((ROOT/epoch['external_dependency_extension']['historical_registry']).read_text())
        old=next(r for r in sealed['dependencies'] if r['id']=='EXT-DR-2009')
        store=json.loads((ROOT/'record/external_epoch_amendments.json').read_text())
        pred={k:v for k,v in old.items() if k!='metadata_audit'}
        for row in store['amendments']:
            if row['id']=='EXT-DR-2009':
                pred[row['field']]=row['new_value']
        current=json.loads((ROOT/'literature/external_dependencies.json').read_text())
        succ={k:v for k,v in next(r for r in current['dependencies'] if r['id']=='EXT-DR-2009').items() if k!='metadata_audit'}
        self.assertTrue(reviewed_dr_operator_successor(ROOT,'EXT-DR-2009',pred,succ))
        self.assertFalse(reviewed_dr_operator_successor(ROOT,'EXT-OTHER',pred,succ))
        for row,which in ((pred,0),(succ,1)):
            for field in row:
                mutated=copy.deepcopy(row)
                mutated[field]='tampered field'
                pair=[pred,succ];pair[which]=mutated
                self.assertFalse(reviewed_dr_operator_successor(ROOT,'EXT-DR-2009',*pair),field)
        with tempfile.TemporaryDirectory() as temporary:
            self.assertFalse(reviewed_dr_operator_successor(Path(temporary),'EXT-DR-2009',pred,succ))
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)
            epoch,registry,_=self.fixture(root)
            active=json.loads((ROOT/'literature/external_dependencies.json').read_text())
            active['dependencies']=[(pred if r['id']=='EXT-DR-2009' else r) for r in active['dependencies']]
            self.save(root,active)
            (root/'record/claims.json').write_text(json.dumps({'claims':[{'id':'BGS-TRACE-1856'}]}))
            with self.assertRaisesRegex(RuntimeError,'historical external contract changed: EXT-DR-2009'):
                check_external_epoch(root,epoch)


    def test_historical_claim_amendments_are_exact_and_explicit(self):
        epoch=json.loads((ROOT/'record/claim_integration_epochs.json').read_text())
        historical=ROOT/'evidence/wave2_checked_20261007/raw/provenance/base_navigation/record/claims.json'
        previous=json.loads(historical.read_text())['claims']
        current={c['id']:c for c in json.loads((ROOT/'record/claims.json').read_text())['claims']}
        check_prior_claims(previous,current,epoch)
        mutated=copy.deepcopy(current)
        mutated['BGS-CAYLEY-001']['boundary']+=' unreviewed change'
        with self.assertRaisesRegex(RuntimeError,'outside reviewed amendment'):
            check_prior_claims(previous,mutated,epoch)
        mutated=copy.deepcopy(epoch)
        mutated['historical_claim_amendments'][0]['historical_row_sha256']='0'*64
        with self.assertRaisesRegex(RuntimeError,'provenance differs'):
            check_prior_claims(previous,current,mutated)

    def test_modified_old_locator_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,registry,_=self.fixture(root)
            registry['dependencies'][0]['locator']='weakened locator'
            self.save(root,registry)
            with self.assertRaisesRegex(RuntimeError,'historical external contract changed'):
                check_external_epoch(root,epoch)

    def test_undeclared_new_dependency_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,registry,_=self.fixture(root)
            extra=copy.deepcopy(registry['dependencies'][-1]);extra['id']='EXT-UNREVIEWED'
            registry['dependencies'].append(extra);self.save(root,registry)
            with self.assertRaisesRegex(RuntimeError,'undeclared external dependency'):
                check_external_epoch(root,epoch)

    def test_changed_historical_bytes_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,_,snapshot=self.fixture(root)
            snapshot.write_bytes(snapshot.read_bytes()+b'\n')
            with self.assertRaisesRegex(RuntimeError,'historical external leaf changed'):
                check_external_epoch(root,epoch)

    def test_automatic_extension_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,_,_=self.fixture(root)
            epoch['external_dependency_extension']['added_ids'].append('EXT-UNREVIEWED')
            with self.assertRaisesRegex(RuntimeError,'explicit epoch review'):
                check_external_epoch(root,epoch)

    def test_reviewed_amendment_admitted_at_exact_value(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,registry,_=self.fixture(root)
            sealed=self.sealed_row(root)
            new=[path.replace('mathematics/return_trace_obstruction.md',
                              'mathematics/returns/return_trace_obstruction.md')
                 for path in sealed['project_sources']]
            self.save_store(root,[self.amendment(sealed,'project_sources',new)])
            self.save(root,self.relocated_registry(registry,'project_sources',new))
            self.assert_exact_external_epoch(root,epoch)

    def test_tampered_amended_value_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,registry,_=self.fixture(root)
            sealed=self.sealed_row(root)
            new=[path.replace('mathematics/return_trace_obstruction.md',
                              'mathematics/returns/return_trace_obstruction.md')
                 for path in sealed['project_sources']]
            self.save_store(root,[self.amendment(sealed,'project_sources',new)])
            tampered=list(new);tampered[-1]='mathematics/returns/elsewhere.md'
            self.save(root,self.relocated_registry(registry,'project_sources',tampered))
            with self.assertRaisesRegex(RuntimeError,'historical external contract changed'):
                check_external_epoch(root,epoch)

    def test_tamper_outside_amended_field_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,registry,_=self.fixture(root)
            sealed=self.sealed_row(root)
            new=[path.replace('mathematics/return_trace_obstruction.md',
                              'mathematics/returns/return_trace_obstruction.md')
                 for path in sealed['project_sources']]
            self.save_store(root,[self.amendment(sealed,'project_sources',new)])
            registry=self.relocated_registry(registry,'project_sources',new)
            for row in registry['dependencies']:
                if row['id']=='EXT-SOSH-2000':
                    row['locator']='tampered locator'
            self.save(root,registry)
            with self.assertRaisesRegex(RuntimeError,'historical external contract changed'):
                check_external_epoch(root,epoch)

    def test_unknown_and_admitted_later_amendment_ids_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,_,_=self.fixture(root)
            sealed=self.sealed_row(root)
            for identifier in ('EXT-UNREVIEWED','EXT-BR-1975'):
                row=self.amendment(sealed,'project_sources',sealed['project_sources'])
                row['id']=identifier
                self.save_store(root,[row])
                with self.assertRaisesRegex(RuntimeError,'unknown external amendment id'):
                    check_external_epoch(root,epoch)

    def test_amendment_old_value_and_provenance_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,_,_=self.fixture(root)
            sealed=self.sealed_row(root)
            new=list(sealed['project_sources'])
            self.save_store(root,[self.amendment(sealed,'project_sources',new,
                                                 old_value=['wrong old value'])])
            with self.assertRaisesRegex(RuntimeError,'old value differs'):
                check_external_epoch(root,epoch)
            self.save_store(root,[self.amendment(sealed,'project_sources',new,
                                                 historical_contract_sha256='0'*64)])
            with self.assertRaisesRegex(RuntimeError,'provenance differs'):
                check_external_epoch(root,epoch)

    def test_malformed_amendments_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);epoch,_,_=self.fixture(root)
            sealed=self.sealed_row(root)
            new=[path.replace('mathematics/return_trace_obstruction.md',
                              'mathematics/returns/return_trace_obstruction.md')
                 for path in sealed['project_sources']]
            good=self.amendment(sealed,'project_sources',new)
            malformed=[{key:value for key,value in good.items() if key!='review'},
                       self.amendment(sealed,'metadata_audit','pointer'),
                       self.amendment(sealed,'id','EXT-OTHER'),
                       self.amendment(sealed,'project_sources',sealed['project_sources'])]
            for row in malformed:
                self.save_store(root,[row])
                with self.assertRaisesRegex(RuntimeError,'malformed|invalid|vacuous'):
                    check_external_epoch(root,epoch)
            self.save_store(root,[good,good])
            with self.assertRaisesRegex(RuntimeError,'duplicate external amendment'):
                check_external_epoch(root,epoch)
            (root/'record/external_epoch_amendments.json').write_text('{not json')
            with self.assertRaisesRegex(RuntimeError,'.'):
                check_external_epoch(root,epoch)


    def test_scientific_registry_rejects_bad_epoch_before_expensive_audit(self):
        from unittest.mock import patch
        import scientific_registry_audit as audit
        with patch.object(audit, 'load', return_value={}), \
             patch('wave2_integration_audit.check_external_epoch',
                   side_effect=RuntimeError('undeclared external dependency')), \
             patch.object(audit, 'audit_claims') as expensive:
            with self.assertRaisesRegex(SystemExit, 'external dependency epoch'):
                audit.main()
            expensive.assert_not_called()

if __name__=='__main__':
    unittest.main()
