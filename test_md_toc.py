import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from md_toc import slugify, generate_toc

class TestMdToc(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello World!"), "hello-world")
        self.assertEqual(slugify("Python 3.14 & Features"), "python-314-features")

    def test_generate_toc(self):
        test_file = "test_sample.md"
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("# Header 1\n## Sub Header 2\n### Deep Header 3\n")
        
        toc = generate_toc(test_file)
        self.assertTrue(len(toc) == 3)
        self.assertIn("- [Header 1](#header-1)", toc[0])
        
        if os.path.exists(test_file):
            os.remove(test_file)

if __name__ == '__main__':
    unittest.main()
