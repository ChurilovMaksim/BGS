"""Regression controls for literal graph completeness and serialized publication."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from computations.maintenance import manuscript_pdf_parts as publisher
from computations.maintenance.build_unified_manuscript import inputs


def digest(data):
    return hashlib.sha256(data).hexdigest()


class ManuscriptPublicationLock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.manuscript = self.root / 'manuscript'
        self.manuscript.mkdir()
        self.master = self.manuscript / 'BGS_unified.tex'
        self.master.write_text('synthetic text')

    def tearDown(self):
        self.tmp.cleanup()

    def build(self, tag):
        data = b'%PDF-' + tag.encode() + b'%%EOF'
        pdf = self.root / (tag + '.pdf')
        pdf.write_bytes(data)
        return pdf, dict(status='PASS', sources_unchanged=True, forbidden_warnings=[],
                         page_count=1, pdf_bytes=len(data), pdf_sha256=digest(data),
                         source_sha256=inputs(self.root))

    def test_literal_whitespace_include_comments_and_unsupported_input(self):
        child = self.manuscript / 'child.tex'
        child.write_text('old child')
        for command in (r'\input {child}', r'\include{child}', '\\input% comment\n{child}',
                        r'\\\input{child}', r'\% escaped percent \input{child}'):
            with self.subTest(command=command):
                self.master.write_text('% \\input{missing}\n' + command)
                pdf, record = self.build('before')
                self.assertIn('manuscript/child.tex', record['source_sha256'])
                self.assertEqual(len(record['source_sha256']), 2)
                child.write_text('changed child')
                with self.assertRaisesRegex(ValueError, 'stale or unsafe TeX'):
                    publisher.publish_verified_parts(self.root, pdf, record, 'stale')
                child.write_text('old child')
        self.master.write_text(r'\\input{missing}')
        self.assertEqual(set(inputs(self.root)), {'manuscript/BGS_unified.tex'})
        self.master.write_text(r'\\% even slash comment \input{missing}')
        self.assertEqual(set(inputs(self.root)), {'manuscript/BGS_unified.tex'})
        self.master.write_text(r'\input child')
        with self.assertRaisesRegex(ValueError, 'Unsupported nonliteral'):
            inputs(self.root)
        self.master.write_text(r'\input{\someMacro}')
        with self.assertRaisesRegex(ValueError, 'Unsupported or unsafe'):
            inputs(self.root)
        self.assertFalse((self.manuscript / 'current_snapshot.json').exists())

    def test_concurrent_publication_refuses_second_and_keeps_first_receipt(self):
        a, ra = self.build('first')
        b, rb = self.build('second')
        entered, release = threading.Event(), threading.Event()
        original = publisher.replace_index

        def delayed_write(path, record):
            entered.set()
            if not release.wait(timeout=10):
                raise RuntimeError('test publication gate timed out')
            return original(path, record)

        with patch.object(publisher, 'replace_index', delayed_write), concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            first = pool.submit(publisher.publish_verified_parts, self.root, a, ra, 'first')
            try:
                self.assertTrue(entered.wait(timeout=10))
                second = pool.submit(publisher.publish_verified_parts, self.root, b, rb, 'second')
                with self.assertRaisesRegex(ValueError, 'publication is active'):
                    second.result(timeout=10)
            finally:
                release.set()
            result = first.result(timeout=10)
        self.assertEqual(json.loads((self.manuscript / 'current_snapshot.json').read_text()), result)
        self.assertEqual(publisher.verify_parts(self.root, result), (ra['pdf_sha256'], ra['pdf_bytes']))
        self.assertFalse((self.manuscript / 'artifacts' / 'second').exists())
        self.assertFalse((self.manuscript / '.publication-lock').exists())
        lock = self.manuscript / '.publication-lock'
        lock.mkdir()
        with self.assertRaisesRegex(ValueError, 'lock remains'):
            publisher.publish_verified_parts(self.root, b, rb, 'other')
        self.assertTrue(lock.is_dir())  # no automatic stale lock bypass

    def test_source_mutation_after_part_write_keeps_receipt_unpublished(self):
        pdf, record = self.build('candidate')
        original = publisher.verify_parts

        def delayed_mutation(root, receipt, output=None):
            result = original(root, receipt, output)
            self.master.write_text('changed during publication')
            return result

        with patch.object(publisher, 'verify_parts', delayed_mutation):
            with self.assertRaisesRegex(ValueError, 'graph changed during publication'):
                publisher.publish_verified_parts(self.root, pdf, record, 'changed')
        self.assertFalse((self.manuscript / 'artifacts' / 'changed').exists())
        self.assertFalse((self.manuscript / 'current_snapshot.json').exists())
        self.assertFalse((self.manuscript / '.publication-lock').exists())


if __name__ == '__main__':
    unittest.main()
