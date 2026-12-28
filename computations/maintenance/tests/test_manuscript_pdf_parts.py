import hashlib,tempfile,unittest
from pathlib import Path
from computations.maintenance.manuscript_pdf_parts import verify_parts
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
if __name__=='__main__':unittest.main()
