"""A teaching prototype. All claims stay in the analyst's draft."""
from guard.core import Claim, Evidence, check_claim
from lab import observations

# Historical example from bench/traces/run3_facts_blind.jsonl, not current prices.
F8 = Claim('f8', 'Freshdesk day passes cost $2, $7 and $12 per pass on Growth, Pro and Enterprise respectively.',
           'Day passes (per agent per day)', 'excerpt', 'Freshdesk')


def route(row, enabled=True):
    """Reorder attention. Never treat an unflagged claim as approved."""
    if not enabled:
        return 'standard review'
    if row['kept'] == '0':
        return 'check evidence first'
    if row['kept'] == '1':
        return 'standard review'
    raise ValueError('Missing checker decision')


def review_queue(rows, enabled=True):
    """Keep every row. Within each priority, preserve the original order."""
    items = [dict(row, review=route(row, enabled)) for row in rows]
    return sorted(items, key=lambda item: item['review'] == 'standard review')


def workload(rows):
    queue = review_queue(rows)
    flags = sum(item['review'] == 'check evidence first' for item in queue)
    missed = sum(item['label'] == 'unsupported' and item['review'] == 'standard review'
                 for item in queue)
    return flags, missed


def replay():
    # Only the quote survives in the fixture. The original vendor page is unavailable.
    excerpt = Evidence(F8.evidence_id, 'https://example.org', F8.quote, 'Freshdesk')
    result = check_claim(F8, {excerpt.id: excerpt})
    saved = next(row for row in observations('pages') if row['id'] == F8.id)
    if (result.reason, result.supported) != (saved['reason'], saved['kept'] == '1'):
        raise ValueError('The excerpt check changed. Inspect f8 before updating the test.')
    return dict(saved, claim=F8.text, quote=F8.quote, review=route(saved))
