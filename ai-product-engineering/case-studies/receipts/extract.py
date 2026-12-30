"""Rebuild the teaching CSV from a Receipts checkout. No inference or web requests."""
import csv
import json
import sys
from pathlib import Path

LABELS = {'clean': 'supported', 'invented': 'unsupported'}
# set name, folder of source pages, {claims file: label}, reader answers saved from the released 0.1.0 code
SETS = [
    ('round1', 'corpus', {'heldout_clean': 'clean', 'heldout_invented': 'invented'}, 'readings_round1_shipped'),
    ('round2', 'corpus2', {'round2_clean': 'clean', 'round2_invented': 'invented'}, 'readings_round2_shipped'),
    ('attack', 'corpus', {'redteam2': 'invented'}, 'readings_redteam2_shipped'),
]


def extract(root):
    sys.path.insert(0, str(root / 'src'))
    from receipts import Claim, Ledger, check_claim
    bench = root / 'bench'

    def rows(path):
        return [json.loads(line) for line in (bench / path).read_text().splitlines() if line.strip()]

    for group, corpus, files, readings in SETS:
        ledger = Ledger.load(bench / corpus / 'ledger.json')
        saved = json.loads((bench / f'{readings}.json').read_text())['readings']
        seen = set()
        for name, label in files.items():
            for r in rows(f'{name}.jsonl'):
                key = r['id']
                claim = Claim(key, r['text'], r['quote'], r['evidence_id'], r['company'])
                verdict = check_claim(claim, ledger)
                if verdict.supported:
                    seen.add(key)
                final = verdict.supported and saved[key][0]
                category = r.get('type') or r.get('technique') or LABELS[label]
                yield group, key, LABELS[label], category, verdict.reason, int(verdict.supported), int(final)
        if seen != set(saved):
            raise ValueError('The saved reader inputs differ from the current code. Check the revision.')
    labels = [{r['id']: r['page_states'] for r in rows(f'traces/labels_{x}.jsonl')} for x in 'AB']
    results = json.loads((bench / 'traces/verdicts_shipped.json').read_text())['verdicts']
    if labels[0] != labels[1] or set(labels[0]) != set(results) or not all(labels[0].values()):
        raise ValueError('The reviewed page labels have changed.')
    for key, result in results.items():
        yield 'pages', key, 'supported', 'page', result['reason'], '', int(result['kept'])


if __name__ == '__main__':
    data = list(extract(Path(sys.argv[1]).resolve()))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('set id label category reason code kept'.split())
    writer.writerows(data)
