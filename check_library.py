"""Check the library, with optional verification against public upstream PDFs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent


def require(ok, description):
    if not ok:
        raise ValueError(description)


def check_source(paper):
    request = Request(paper['source_pdf'], headers={'User-Agent': 'Research-library-verification/1.0'})
    with urlopen(request, timeout=40) as response:
        digest = hashlib.sha256(response.read()).hexdigest()
    require(digest == paper['sha256'], f"Source PDF differs for {paper['title']}")


def check_citations(papers, bibliography):
    # This catalog writes one braced field per line. Compare fields within the
    # same BibTeX entry so swapping two papers' URLs cannot pass verification.
    records = re.findall(r'^@misc\{([^,\s]+),\n(.*?)^\}', bibliography, re.M | re.S)
    require(len(records) == len(papers), 'Citation count mismatch')
    keys = set()
    references = {}
    for key, body in records:
        require(key not in keys, f'Duplicate citation key: {key}')
        keys.add(key)
        fields = dict(re.findall(r'^\s*(\w+)\s*=\s*\{(.*)\},?\s*$', body, re.M))
        title = fields.get('title', '').removeprefix('{').removesuffix('}')
        require(title and title not in references, f'Missing or duplicate title in citation {key}')
        references[title] = fields
    for paper in papers:
        ref = references.get(paper['title'], {})
        require(ref.get('url') == paper['manuscript'] and ref.get('year') == str(paper['year'])
                and ref.get('howpublished') == paper['type'] and paper['source_commit'] in ref.get('note', ''),
                f"Citation fields disagree with catalog: {paper['title']}")


def check(online):
    papers = json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
    readme = (ROOT/'README.md').read_text(encoding='utf-8')
    index = (ROOT/'CATALOG.md').read_text(encoding='utf-8')
    require('[full catalog](CATALOG.md)' in readme, 'Missing link to the catalog')
    bibliography = (ROOT/'references.bib').read_text(encoding='utf-8')
    paths = {p['paper'] for p in papers}
    require(len(paths) == len(papers) > 0, 'Missing or duplicate paper paths')
    require(paths == {p.relative_to(ROOT).as_posix() for p in (ROOT/'papers').glob('*.pdf')}, 'PDF inventory mismatch')
    for paper in papers:
        file = ROOT/paper['paper']
        data = file.read_bytes()
        require(data.startswith(b'%PDF-') and b'%%EOF' in data[-256:], f'Invalid PDF {file.name}')
        require(hashlib.sha256(data).hexdigest() == paper['sha256'], f'Checksum mismatch for {file.name}')
        require(re.fullmatch('[a-f0-9]{40}', paper['source_commit']), f'Invalid commit for {file.name}')
        require(paper['source_commit'] in paper['artifact'], f'Unpinned artifact for {file.name}')
        require(f"[{paper['title']}]({paper['paper']})" in index and paper['artifact'] in index, f'Missing index entry for {file.name}')
    check_citations(papers, bibliography)
    for link in re.findall(r'\]\(([^)]+)\)', readme + '\n' + index):
        if not link.startswith(('https://', '#')):
            require((ROOT/link).is_file(), f'Broken README target {link}')
    if online:
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(check_source, papers))
    print(f'{len(papers)} PDFs, citations and artifact references passed.' + (' All public source PDFs matched byte for byte.' if online else ''))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true', help='download the public source PDFs and verify their checksums')
    check(parser.parse_args().online)
