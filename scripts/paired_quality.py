#!/usr/bin/env python3
"""Estimate a paired difference in an accuracy or corpus-error ratio by source."""
import argparse
import json
import math
import random
from pathlib import Path


def compare(study, draws=5000, seed=1):
    direction = study['direction']
    margin = study['max_quality_loss']
    minimum = study['minimum_sources']
    if (direction not in ('higher', 'lower') or type(margin) not in (int, float)
            or not math.isfinite(margin) or margin < 0 or type(minimum) is not int or minimum < 2):
        raise ValueError('Supply a direction, finite nonnegative margin and at least two independent sources')
    if type(draws) is not int or draws < 1000:
        raise ValueError('Use at least 1000 bootstrap draws')
    groups = {}
    seen = set()
    discordant = 0      # items on which the two arms differ: what a later study is sized from
    for item in study['items']:
        key, source = item['id'], item['source']
        if not isinstance(key, str) or not key or key in seen or not isinstance(source, str) or not source:
            raise ValueError('Each paired item needs a unique ID and a nonempty source ID')
        seen.add(key)
        ref, cand, denom = (item[k] for k in ('reference', 'candidate', 'denominator'))
        if any(type(v) is not int or v < 0 for v in (ref, cand, denom)) or denom == 0:
            raise ValueError('Both arms need nonnegative event counts and a positive shared denominator')
        if direction == 'higher' and max(ref, cand) > denom:
            raise ValueError('Correct answers cannot exceed the number of scored opportunities')
        discordant += ref != cand
        delta, weight = groups.get(source, (0, 0))
        groups[source] = (delta + cand - ref, weight + denom)
    if not groups:
        raise ValueError('No paired items')
    values = [groups[k] for k in sorted(groups)]
    def rate(pairs):
        return sum(p[0] for p in pairs) / sum(p[1] for p in pairs)
    result = {'items': len(seen), 'sources': len(groups), 'discordant_items': discordant, 'candidate_minus_reference': rate(values),
              'interval95': None, 'quality_margin': 'insufficient independent sources'}
    if len(groups) >= minimum:
        rng = random.Random(seed)
        samples = sorted(rate(rng.choices(values, k=len(values))) for _ in range(draws))
        low, high = samples[math.floor(.025 * (draws - 1))], samples[math.ceil(.975 * (draws - 1))]
        meets = low >= -margin if direction == 'higher' else high <= margin
        result.update(interval95=[low, high], quality_margin='met' if meets else 'not established')
    return result


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('study', type=Path)
    cli.add_argument('--seed', type=int, default=1)
    cli.add_argument('--draws', type=int, default=5000)
    args = cli.parse_args()
    try:
        print(json.dumps(compare(json.loads(args.study.read_text(encoding='utf-8')), args.draws, args.seed), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as exc:
        cli.exit(2, f'Invalid study: {exc}\n')
