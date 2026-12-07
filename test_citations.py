import json
import unittest

from check_library import ROOT, check_citations


class CitationChecks(unittest.TestCase):
    def test_swapped_paper_urls_are_rejected(self):
        papers = json.loads((ROOT / "catalog.json").read_bytes())
        bib = (ROOT / "references.bib").read_text(encoding="utf-8")
        check_citations(papers, bib)
        first, second = (p["manuscript"] for p in papers[:2])
        swapped = bib.replace(first, "SWAP").replace(second, first).replace("SWAP", second)
        with self.assertRaisesRegex(ValueError, "Citation fields disagree"):
            check_citations(papers, swapped)
