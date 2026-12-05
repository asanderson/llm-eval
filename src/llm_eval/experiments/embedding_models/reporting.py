"""Embedding supplement over sanitized, latest-attempt measurements."""
from collections import defaultdict

from .metrics import DEFINITIONS, aggregate, indexing_summary, number
from .runtime import BENCHMARK


def report_supplement(records):
    requests, metadata = defaultdict(list), {}
    for record in records:
        if not record.get('latest_attempt'):
            continue
        data = record.get('data', {})
        if data.get('benchmark') != BENCHMARK:
            continue
        if record['record_type'] == 'request':
            requests[record['job_id']].append(data)
        elif record['record_type'] == 'metadata' and record.get('source_file') == 'metadata.json':
            metadata[record['job_id']] = data
    if not metadata:
        return None, ''
    jobs = []
    for job_id, info in sorted(metadata.items()):
        planned = info.get('planned_tasks', [])
        for category in [None, *sorted({task['category'] for task in planned})]:
            tasks = [task for task in planned if category is None or task['category'] == category]
            rows = [row for row in requests[job_id] if category is None or row.get('category') == category]
            entry = {'job_id': job_id, 'category': category, 'synthetic': info.get('synthetic', False),
                     **aggregate(rows, tasks, info['measurement']['repeats'])}
            if category is None:
                published = (info.get('published') or {}).get('ndcg_at_10')
                entry.update(indexing=indexing_summary(info.get('indexing', [])), vectors=info.get('vector_checks'),
                             inputs=info.get('inputs'), input_probe=info.get('input_probe'),
                             embedding=info.get('embedding'), suite=info.get('suite'), published=info.get('published'),
                             ndcg_at_10_minus_published=entry['ndcg_at_10'] - published
                             if number(published) and number(entry['ndcg_at_10']) else None)
            jobs.append(entry)
    value = {'schema_version': 1, 'benchmark': BENCHMARK, 'quality_repetition': 0, 'definitions': DEFINITIONS, 'jobs': jobs}

    def fmt(number_or_none, digits=4):
        return 'unavailable' if number_or_none is None else f'{number_or_none:.{digits}g}'

    def ms(seconds):
        return 'unavailable' if seconds is None else f'{seconds * 1000:.3g}'
    lines = ['## Embedding retrieval measurements', '',
             'Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and '
             'is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; '
             'recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is '
             'the reciprocal rank of the first relevant passage, zero beyond rank 10.', '',
             'Query latency uses every successful measured request; indexing throughput uses the batches of the measured '
             'passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client '
             'wall time and exclude ranking and scoring. Warmups stay in the raw records only. '
             'Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.', '',
             '| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for job in jobs:
        indexing = job.get('indexing') or {}
        latency = job['query_latency']
        lines.append('| ' + ' | '.join([
            job['job_id'], job['category'] or 'all categories', f"{job['scored_queries']} / {job['planned_queries']}",
            fmt(job['ndcg_at_10']), ' / '.join(fmt(job[key]) for key in ('recall_at_1', 'recall_at_5', 'recall_at_10')),
            fmt(job['mrr_at_10']), f"{ms(latency['p50_s'])} / {ms(latency['p95_s'])}",
            fmt(indexing.get('passages_per_s')) if job['category'] is None else '',
            fmt(indexing.get('tokens_per_s')) if job['category'] is None else '']) + ' |')
    lines += ['', 'Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe '
              'adds text after and before the longest input: `changed` means the server read it, `refused` means it '
              'rejects longer input with an error. A server that returns the same vector fails the job before any '
              'measurement.', '',
              '| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |',
              '|---|---:|---:|---:|---:|---|---:|---|']
    for job in jobs:
        if job['category'] is None:
            inputs, probe = job.get('inputs') or {}, job.get('input_probe') or {}
            lines.append('| ' + ' | '.join([
                job['job_id'], str(inputs.get('max_input_chars') or 'none'), str(inputs.get('passages_cut', 'unavailable')),
                str(inputs.get('queries_cut', 'unavailable')), str(probe.get('input_chars', 'unavailable')),
                f"{probe.get('appended', 'unavailable')} / {probe.get('prepended', 'unavailable')}",
                # The server chooses this name: keep it inside one table cell.
                fmt(probe.get('first_request_s')),
                ' '.join(str(probe.get('reported_model') or 'unavailable').split()).replace('|', '\\|')]) + ' |')
    return value, '\n'.join(lines) + '\n'
