import os
import tempfile
import unittest
from pathlib import Path
from sorter import sort_folder, file_date


class SorterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.source = self.base / 'source'
        self.source.mkdir()
        self.dest = self.base / 'output'
        self.dest.mkdir()
        for name in ('report.PDF', 'notes.txt', 'no_extension', '.env'):
            (self.source / name).write_text(name, encoding='utf-8')
        (self.source / 'PDF').mkdir()
        (self.source / 'PDF' / 'nested.txt').write_text('nested', encoding='utf-8')
        os.utime(self.source / 'report.PDF', (946684800, 946684800))

    def test_extensions(self):
        output, skipped = sort_folder(self.source, self.dest, 1, ['.pdf', '.env'])
        self.assertEqual(skipped, 0)
        self.assertEqual((output / 'PDF' / 'report.PDF').read_text(), 'report.PDF')
        self.assertTrue((output / 'ENV' / '.env').exists())
        self.assertTrue((output / 'Miscellaneous' / 'notes.txt').exists())
        self.assertTrue((output / 'Miscellaneous' / 'no_extension').exists())
        self.assertTrue((output / 'Folders' / 'PDF' / 'nested.txt').exists())
        self.assertTrue((self.source / 'report.PDF').exists())

    def test_dates_ignore_extensions(self):
        output, _ = sort_folder(self.source, self.dest, 2, ['.pdf'])
        for entry in self.source.iterdir():
            self.assertTrue((output / file_date(entry) / entry.name).exists())

    def test_combined_uses_original_date(self):
        output, _ = sort_folder(self.source, self.dest, 3, ['.pdf'])
        report = self.source / 'report.PDF'
        self.assertTrue((output / 'PDF' / file_date(report) / report.name).exists())
        folder = self.source / 'PDF'
        self.assertTrue((output / 'Folders' / file_date(folder) / 'PDF' / 'nested.txt').exists())

    def test_repeat_runs(self):
        first, _ = sort_folder(self.source, self.dest, 1, ['.pdf'])
        second, _ = sort_folder(self.source, self.dest, 1, ['.pdf'])
        self.assertNotEqual(first, second)
        self.assertTrue((first / 'PDF' / 'report.PDF').exists())

    def test_invalid_inputs(self):
        for dest, method, formats in [(self.source, 1, ['.pdf']), (self.source / 'PDF', 2, []), (self.dest, 0, []), (self.dest, 1, [])]:
            with self.assertRaises(ValueError):
                sort_folder(self.source, dest, method, formats)
        self.assertFalse(list(self.dest.iterdir()))

    def test_symlinks(self):
        try:
            (self.source / 'link.txt').symlink_to(self.source / 'notes.txt')
            (self.source / 'PDF' / 'link').symlink_to(self.source, target_is_directory=True)
        except OSError:
            self.skipTest('Creating symbolic links is not permitted on this system.')
        output, skipped = sort_folder(self.source, self.dest, 1, ['.txt'])
        self.assertEqual(skipped, 1)
        self.assertFalse((output / 'TXT' / 'link.txt').exists())
        self.assertFalse((output / 'Folders' / 'PDF' / 'link').exists())

    def test_empty_folder(self):
        empty = self.base / 'empty'
        empty.mkdir()
        output, skipped = sort_folder(empty, self.dest, 2)
        self.assertEqual(skipped, 0)
        self.assertFalse(list(output.iterdir()))


if __name__ == '__main__':
    unittest.main()
