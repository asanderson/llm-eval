"""Compare the visible ranking data and ignore date or source-link churn on equivalent reruns."""
import os
from pathlib import Path
import re
import subprocess


PAGE = 'docs/RANKINGS.md'


def tables(text):
    groups = {}
    experiment = profile = scope = None
    for line in text.splitlines():
        if line.startswith('## '):
            experiment = line[3:]
        elif line.startswith('### '):
            profile = line[4:]
        elif line.startswith('| Rank |'):
            # The preceding workload description identifies the inputs underlying the scores.
            groups.setdefault((experiment, profile), []).append((scope, line))
        elif re.match(r'^\| [1-5] \| ', line):
            # Keep the per-workload percentages. A new report with the same scores
            # and time does not change the recommendations.
            row = re.sub(r'\[([^]]+)\]\(results/[^)]+\)', r'\1', line)
            groups[experiment, profile].append(re.sub(r'\| \d{4}-\d{2}-\d{2} \|$', '|', row))
        elif line.strip():
            scope = line
    return groups


def changes(before, after):
    old, new = tables(before), tables(after)
    if old and not new:
        raise ValueError('Refusing to remove every ranking table. Check the archive and generator.')
    return sorted(key for key in old.keys() | new.keys() if old.get(key) != new.get(key))


def main():
    previous = subprocess.check_output(['git', 'show', f'HEAD:{PAGE}']).decode('utf-8')
    changed = changes(previous, Path(PAGE).read_text(encoding='utf-8'))
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as summary:
        if not changed:
            print('\nThe top five and their displayed measurements are unchanged.', file=summary)
            return
        print('\n## Changed rankings\n', file=summary)
        for experiment, profile in changed:
            print(f'- {experiment} on {profile}', file=summary)
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as output:
        print('changed=true', file=output)


if __name__ == '__main__':
    main()
