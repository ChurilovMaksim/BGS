import hashlib,json,subprocess,tempfile,unittest
from pathlib import Path
from computations.maintenance.manuscript_pdf_parts import verify_parts, verify_historical, record_historical, replace_index, publish_verified_parts
class ExactPdfPartsTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);d=self.root/'manuscript/artifacts/x';d.mkdir(parents=True);self.parts=[]
        for i,data in enumerate((b'%PDF-first',b'-second%%EOF')):
            f=d/f'part{i}';f.write_bytes(data);self.parts.append(dict(path=str(f.relative_to(self.root)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
        self.data=b'%PDF-first-second%%EOF';self.rec=dict(artifact_storage='exact_byte_parts_v1',pdf_parts=self.parts,pdf_bytes=len(self.data),pdf_sha256=hashlib.sha256(self.data).hexdigest())
    def tearDown(self):self.tmp.cleanup()
    def test_exact(self):
        o=self.root/'result.pdf';self.assertEqual(verify_parts(self.root,self.rec,o),(self.rec['pdf_sha256'],len(self.data)));self.assertEqual(o.read_bytes(),self.data)
    def test_corrupt(self):
        (self.root/self.parts[0]['path']).write_bytes(b'bad');o=self.root/'result.pdf';o.write_bytes(b'prior')
        with self.assertRaises(ValueError):verify_parts(self.root,self.rec,o)
        self.assertEqual(o.read_bytes(),b'prior')
    def test_reorder(self):
        self.rec['pdf_parts']=list(reversed(self.parts))
        with self.assertRaises(ValueError):verify_parts(self.root,self.rec)
    def test_duplicate(self):
        self.rec['pdf_parts']=[self.parts[0],self.parts[0]]
        with self.assertRaises(ValueError):verify_parts(self.root,self.rec)
    def test_traversal(self):
        self.parts[0]['path']='../outside'
        with self.assertRaises(ValueError):verify_parts(self.root,self.rec)
    def test_protect_source_and_active_parts(self):
        part=self.root/self.parts[0]['path'];old=part.read_bytes()
        for path in (part,self.root/'manuscript/current_snapshot.json',self.root/'manuscript/monograph/historical.pdf'):
            with self.subTest(path=path),self.assertRaisesRegex(ValueError,'protected manuscript tree'):
                verify_parts(self.root,self.rec,path)
        self.assertEqual(part.read_bytes(),old)
        self.assertFalse((self.root/'manuscript/current_snapshot.json').exists())
    def test_symlink_alias_rejected(self):
        alias=self.root/'manuscript/artifacts/alias';alias.symlink_to(self.root/'manuscript/artifacts/x',target_is_directory=True)
        self.parts[0]['path']='manuscript/artifacts/alias/part0'
        with self.assertRaisesRegex(ValueError,'aliased'):
            verify_parts(self.root,self.rec)
    def test_historical_exact_git_reconstruction_without_live_parts(self):
        def git(*args):return subprocess.check_output(['git','-C',str(self.root),*args],stderr=subprocess.PIPE)
        self.rec.update(status='PASS',page_count=1)
        p=self.root/'manuscript/current_snapshot.json';raw=json.dumps(self.rec).encode();p.write_bytes(raw)
        git('init','-q');git('add','manuscript');git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','snapshot')
        commit=git('rev-parse','HEAD').decode().strip();tree=git('rev-parse','HEAD^{tree}').decode().strip()
        row=dict(commit=commit,tree=tree,snapshot_receipt_sha256=hashlib.sha256(raw).hexdigest(),page_count=1,pdf_bytes=len(self.data),pdf_sha256=self.rec['pdf_sha256'],parts=self.parts)
        history=dict(schema='bgs-manuscript-artifact-history-v1',verified_public_branch_baseline=commit,snapshots=[row])
        for part in self.parts:(self.root/part['path']).unlink()
        output=self.root/'old.pdf';self.assertEqual(verify_historical(self.root,history,commit,output),(self.rec['pdf_sha256'],len(self.data)));self.assertEqual(output.read_bytes(),self.data)
        with self.assertRaisesRegex(ValueError,'complete indexed'):
            verify_historical(self.root,history,'HEAD')
        row['snapshot_receipt_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'receipt digest'):
            verify_historical(self.root,history,commit,output)
        self.assertEqual(output.read_bytes(),self.data)
        row['snapshot_receipt_sha256']=hashlib.sha256(raw).hexdigest();row['pdf_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'receipt/index mismatch'):
            verify_historical(self.root,history,commit)
        row['pdf_sha256']=self.rec['pdf_sha256'];history['snapshots'].append(row.copy())
        with self.assertRaisesRegex(ValueError,'duplicate'):
            verify_historical(self.root,history,commit)

    def test_record_history_requires_exact_live_snapshot(self):
        def git(*args):
            return subprocess.check_output(['git','-C',str(self.root),*args],stderr=subprocess.PIPE)
        def commit(msg):
            git('add','manuscript')
            git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm',msg)
            return git('rev-parse','HEAD').decode().strip()
        self.rec.update(status='PASS',page_count=1)
        p=self.root/'manuscript/current_snapshot.json'
        raw=json.dumps(self.rec).encode();p.write_bytes(raw)
        git('init','-q')
        first=commit('first')
        row=dict(label='first',commit=first,tree=git('rev-parse',first+'^{tree}').decode().strip(),
                 snapshot_receipt_sha256=hashlib.sha256(raw).hexdigest(),
                 page_count=1,pdf_bytes=len(self.data),pdf_sha256=self.rec['pdf_sha256'],parts=self.parts)
        history=dict(schema='bgs-manuscript-artifact-history-v1',verified_public_branch_baseline=first,snapshots=[row])
        with self.assertRaisesRegex(ValueError,'already indexed'):
            record_historical(self.root,history,first,'duplicate')
        self.rec['page_count']=2;p.write_text(json.dumps(self.rec))
        second=commit('second')
        updated=record_historical(self.root,history,second,'second')
        self.assertEqual(len(history['snapshots']),1)
        self.assertEqual(len(updated['snapshots']),2)
        self.assertEqual(updated['verified_public_branch_baseline'],second)
        self.assertEqual(verify_historical(self.root,updated,second),(self.rec['pdf_sha256'],len(self.data)))
        index=self.root/'manuscript/artifact_history.json';replace_index(index,updated)
        self.assertEqual(json.loads(index.read_text()),updated)
        self.assertTrue(all((self.root/r['path']).exists() for r in self.parts))
        p.write_text('{}')
        with self.assertRaisesRegex(ValueError,'current receipt'):
            record_historical(self.root,history,second,'second')
        self.assertEqual(json.loads(index.read_text()),updated)

    def _new_build(self):
        master=self.root/'manuscript/BGS_unified.tex';master.write_text('synthetic TeX')
        pdf=self.root/'verified.pdf';data=b'%PDF-new-complete-data%%EOF';pdf.write_bytes(data)
        receipt=dict(status='PASS',sources_unchanged=True,forbidden_warnings=[],page_count=2,
                     pdf_bytes=len(data),pdf_sha256=hashlib.sha256(data).hexdigest(),
                     source_sha256={'manuscript/BGS_unified.tex':hashlib.sha256(master.read_bytes()).hexdigest()})
        return pdf,receipt

    def test_publisher_preserves_previous_direct_pdf(self):
        pdf,record=self._new_build()
        direct=self.root/'manuscript/BGS_unified.pdf';direct.write_bytes(b'old exact PDF')
        old=dict(pdf_bytes=direct.stat().st_size,pdf_sha256=hashlib.sha256(direct.read_bytes()).hexdigest())
        (self.root/'manuscript/current_snapshot.json').write_text(json.dumps(old))
        result=publish_verified_parts(self.root,pdf,record,'cycle_new',part_bytes=8)
        self.assertEqual(direct.read_bytes(),b'old exact PDF')
        self.assertGreater(len(result['pdf_parts']),1)
        self.assertEqual(verify_parts(self.root,result),(record['pdf_sha256'],record['pdf_bytes']))
        self.assertEqual(json.loads((self.root/'manuscript/current_snapshot.json').read_text()),result)

    def test_publisher_refuses_unindexed_current_before_writing(self):
        pdf,record=self._new_build();self.rec.update(status='PASS',page_count=1)
        current=self.root/'manuscript/current_snapshot.json';current.write_text(json.dumps(self.rec))
        old=current.read_bytes()
        with self.assertRaisesRegex(ValueError,'archive the exact current'):
            publish_verified_parts(self.root,pdf,record,'cycle_new',part_bytes=8)
        self.assertEqual(current.read_bytes(),old)
        self.assertFalse((self.root/'manuscript/artifacts/cycle_new').exists())

    def test_publisher_switches_only_after_exact_archived_previous(self):
        pdf,record=self._new_build();self.rec.update(status='PASS',page_count=1)
        current=self.root/'manuscript/current_snapshot.json';raw=json.dumps(self.rec).encode();current.write_bytes(raw)
        def git(*args):
            return subprocess.check_output(['git','-C',str(self.root),*args],stderr=subprocess.PIPE)
        git('init','-q');git('add','manuscript')
        git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','snapshot')
        commit=git('rev-parse','HEAD').decode().strip();tree=git('rev-parse','HEAD^{tree}').decode().strip()
        row=dict(label='old',commit=commit,tree=tree,snapshot_receipt_sha256=hashlib.sha256(raw).hexdigest(),
                 page_count=1,pdf_bytes=len(self.data),pdf_sha256=self.rec['pdf_sha256'],parts=self.parts)
        hist=dict(schema='bgs-manuscript-artifact-history-v1',verified_public_branch_baseline=commit,snapshots=[row])
        replace_index(self.root/'manuscript/artifact_history.json',hist)
        result=publish_verified_parts(self.root,pdf,record,'cycle_new',part_bytes=8)
        self.assertEqual(verify_parts(self.root,result),(record['pdf_sha256'],record['pdf_bytes']))
        self.assertTrue(all((self.root/r['path']).exists() for r in self.parts))
        for r in self.parts:(self.root/r['path']).unlink()
        self.assertEqual(verify_historical(self.root,hist,commit),(self.rec['pdf_sha256'],len(self.data)))
        self.assertEqual(json.loads(current.read_text()),result)

    def test_publisher_rejects_stale_or_corrupt_without_new_receipt(self):
        pdf,record=self._new_build()
        master=self.root/'manuscript/BGS_unified.tex'
        master.write_text('changed')
        with self.assertRaisesRegex(ValueError,'stale or unsafe TeX'):
            publish_verified_parts(self.root,pdf,record,'cycle_new')
        master.write_text('synthetic TeX')
        old=pdf.read_bytes();pdf.write_bytes(b'X'+old[1:])
        with self.assertRaisesRegex(ValueError,'digest changed'):
            publish_verified_parts(self.root,pdf,record,'cycle_new')
        self.assertFalse((self.root/'manuscript/current_snapshot.json').exists())
        self.assertFalse((self.root/'manuscript/artifacts/cycle_new').exists())
        self.assertFalse(any((self.root/'manuscript/artifacts').glob('.bgs-new-*')))

    def test_publisher_rejects_overwrite_and_unsafe_labels(self):
        pdf,record=self._new_build();old=(self.root/self.parts[0]['path']).read_bytes()
        with self.assertRaisesRegex(ValueError,'already exists'):
            publish_verified_parts(self.root,pdf,record,'x')
        for label in ('../escape','.hidden','bad/slash'):
            with self.subTest(label=label),self.assertRaisesRegex(ValueError,'invalid artifact label'):
                publish_verified_parts(self.root,pdf,record,label)
        target=self.root/'manuscript/artifacts/alias';target.symlink_to(self.root/'manuscript/artifacts/x',target_is_directory=True)
        with self.assertRaisesRegex(ValueError,'already exists'):
            publish_verified_parts(self.root,pdf,record,'alias')
        self.assertEqual((self.root/self.parts[0]['path']).read_bytes(),old)

    def test_publisher_rejects_receipt_omitting_reachable_input(self):
        pdf,record=self._new_build()
        master=self.root/'manuscript/BGS_unified.tex'
        master.write_text(r'\input{child}')
        child=self.root/'manuscript/child.tex';child.write_text('substantive source')
        record['source_sha256']['manuscript/BGS_unified.tex']=hashlib.sha256(master.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError,'incomplete or stale reachable'):
            publish_verified_parts(self.root,pdf,record,'cycle_new')
        record['source_sha256']['manuscript/child.tex']=hashlib.sha256(child.read_bytes()).hexdigest()
        result=publish_verified_parts(self.root,pdf,record,'cycle_new')
        self.assertEqual(verify_parts(self.root,result),(record['pdf_sha256'],record['pdf_bytes']))

if __name__=='__main__':unittest.main()
