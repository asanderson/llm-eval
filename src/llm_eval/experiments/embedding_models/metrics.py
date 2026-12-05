"""Retrieval metrics on ranked passage ids. Definitions follow trec_eval: ndcg_cut_10 with linear gain,
recall_1/5/10 over all judged-relevant passages and the reciprocal rank of the first relevant passage within 10."""
import math
from statistics import median

from llm_eval.report import quantile

CUTOFF = 10
DEFINITIONS = {
    'ndcg_at_10': 'DCG@10 / ideal DCG@10; gain is the relevance grade, discount log2(rank + 1)',
    'recall_at_k': 'judged-relevant passages in the top k / all judged-relevant passages of the query',
    'mrr_at_10': 'mean of 1 / rank of the first relevant passage, 0 when none is in the top 10',
    'top1_rate': 'share of planned queries whose first passage is judged relevant',
    'denominator': 'every planned query; a failed or absent query scores zero',
}


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def dcg(gains):
    return math.fsum(gain / math.log2(rank + 1) for rank, gain in enumerate(gains, 1))


def query_metrics(ranked, relevant):
    """Scores of one ranked list of passage ids, best first. `relevant` maps passage id to a positive grade.
    `ranked=None` is a query without a ranking: every score is zero, so it stays in the denominator."""
    ranked = ranked or []
    top = ranked[:CUTOFF]
    first = next((rank for rank, passage in enumerate(ranked, 1) if passage in relevant), None)

    def recall(k):
        return len(relevant.keys() & set(ranked[:k])) / len(relevant)
    return {'ndcg_at_10': dcg(relevant.get(p, 0) for p in top) / dcg(sorted(relevant.values(), reverse=True)[:CUTOFF]),
            'recall_at_1': recall(1), 'recall_at_5': recall(5), 'recall_at_10': recall(10),
            'reciprocal_rank_at_10': 1 / first if first and first <= CUTOFF else 0.0,
            'first_relevant_rank': first, 'quality_pass': bool(top) and top[0] in relevant}


def aggregate(rows, planned, repeats):
    """One cohort of one job. Quality uses the first measured repetition of every planned query; timing uses
    every successful measured request. Warmups are ignored."""
    measured = [r for r in rows if not r.get('warmup')]
    first = {r['task_id']: r for r in measured if r.get('repetition') == 0}
    wanted = [task['task_id'] for task in planned]
    scored = [first[t] for t in wanted if t in first and first[t].get('status') == 'ok']
    count = len(wanted)

    def mean(key):
        return math.fsum(r[key] for r in scored) / count if count else None
    times = [r['elapsed_s'] for r in measured if r.get('status') == 'ok' and number(r.get('elapsed_s'))]
    tokens = [r['prompt_tokens'] for r in measured if r.get('status') == 'ok' and number(r.get('prompt_tokens'))]
    tops = {}
    for r in measured:
        if r.get('status') == 'ok':
            tops.setdefault(r['task_id'], []).append(tuple(r.get('top_ids') or ()))
    return {'planned_queries': count, 'scored_queries': len(scored),
            'failed_queries': sum(t in first for t in wanted) - len(scored),
            'missing_queries': sum(t not in first for t in wanted),
            'planned_requests': count * repeats, 'successful_requests': sum(r.get('status') == 'ok' for r in measured),
            'ndcg_at_10': mean('ndcg_at_10'), 'recall_at_1': mean('recall_at_1'), 'recall_at_5': mean('recall_at_5'),
            'recall_at_10': mean('recall_at_10'), 'mrr_at_10': mean('reciprocal_rank_at_10'),
            'top1_rate': sum(r['quality_pass'] is True for r in scored) / count if count else None,
            'query_latency': {'requests': len(times), 'p50_s': quantile(times, .5), 'p95_s': quantile(times, .95)},
            'query_tokens_median': median(tokens) if tokens else None,
            'ranking_stability': {'queries_repeated': sum(len(v) > 1 for v in tops.values()),
                                  'queries_with_changed_top10': sum(len(set(v)) > 1 for v in tops.values())}}


def indexing_summary(passes):
    """Throughput of the measured indexing passes that completed. A pass is one embedding of the whole corpus."""
    measured = [p for p in passes if not p.get('warmup')]
    done = [p for p in measured if p.get('status') == 'ok']
    batches = [b for p in done for b in p['batches']]
    seconds = [b['elapsed_s'] for b in batches if number(b.get('elapsed_s'))]
    timed = bool(batches) and len(seconds) == len(batches)
    total = math.fsum(seconds) if timed else None
    counted = timed and all(number(b.get('prompt_tokens')) for b in batches)
    texts = sum(b['texts'] for b in batches)

    def steady(group):
        values = [b['elapsed_s'] for p in group for b in p['batches'][1:] if number(b.get('elapsed_s'))]
        return median(values) if values else None
    completed = [p for p in passes if p.get('status') == 'ok']
    opening, later = steady(completed[:1]), steady(completed[1:])
    return {'measured_passes': len(measured), 'completed_passes': len(done),
            'passages_per_pass': done[0]['passages'] if done else None,
            'passages_per_s': texts / total if total else None,
            'tokens_per_s': sum(b['prompt_tokens'] for b in batches) / total if counted and total else None,
            'tokens_per_passage': sum(b['prompt_tokens'] for b in batches) / texts if counted and texts else None,
            'batch_p50_s': quantile(seconds, .5) if timed else None, 'batch_p95_s': quantile(seconds, .95) if timed else None,
            'pass_median_s': median(math.fsum(b['elapsed_s'] for b in p['batches']) for p in done) if timed else None,
            'first_pass_slowdown': opening / later if opening and later else None}
