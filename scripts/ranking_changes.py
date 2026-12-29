"""Compare rankings, coverage and evidence availability across nightly refreshes."""
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote


PAGE = 'docs/RANKINGS.md'
REPORT = re.compile(r'\[([^]]+)\]\((results/[^ )]+)(?: "Job [^"]*")?\)')
STATUS = ('No published jobs', 'Synthetic fixtures only.', 'No complete, eligible measurement',
          'No recommendation.', 'No model and server combination', 'No aggregate.')
# Paragraphs that stand between the workload description and its table: the proxy calibration paragraph in its three forms,
# the tie label, the Suite line and the Not ranked line.
PARAGRAPHS = ('**Proxy not calibrated.**', '**Candidates only; proxy not validated.**', 'Proxy calibrated:',
              '**Tied on quality; ordered by speed.**', 'Suite: ', 'Not ranked:')


def tables(text, *, docs=None):
    def evidence(match):
        # Equivalent reruns can keep their existing citations only while the reports exist.
        if docs is not None and not (docs / unquote(match[2])).is_file():
            return match[0]
        return match[1]

    groups = {}
    experiment = profile = scope = None
    for line in text.splitlines():
        if line.startswith('## '):
            experiment, profile, scope = line[3:], 'all environments', None
        elif line.startswith('### '):
            profile, scope = line[4:], None
        elif line.startswith(STATUS):
            groups.setdefault((experiment, profile), []).append(line)
        elif line.startswith(PARAGRAPHS):
            # The pairs without a row are coverage, and the label, the suite and the state of the proxy describe the test:
            # each is compared as a line of its own. The workload description stays the scope.
            groups.setdefault((experiment, profile), []).append(line)
        elif line.startswith('| Rank |'):
            # The preceding workload description identifies the inputs underlying the scores.
            groups.setdefault((experiment, profile), []).append((scope, line))
        elif re.match(r'^\| [1-5] \| ', line):
            # Keep the per-workload percentages. A new report with the same scores
            # and time does not change the recommendations.
            row = REPORT.sub(evidence, line)
            groups[experiment, profile].append(re.sub(r'\| \d{4}-\d{2}-\d{2} \|$', '|', row))
        elif line.strip():
            scope = line
    return groups


def changes(before, after, *, docs=None):
    old, new = tables(before, docs=docs), tables(after, docs=docs)
    if '| Rank |' in before and '| Rank |' not in after:
        raise ValueError('Refusing to remove every ranking table. Check the archive and generator.')
    return sorted(key for key in old.keys() | new.keys() if old.get(key) != new.get(key))


def main():
    previous = subprocess.check_output(['git', 'show', f'HEAD:{PAGE}']).decode('utf-8')
    changed = changes(previous, Path(PAGE).read_text(encoding='utf-8'), docs=Path(PAGE).parent)
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as summary:
        if not changed:
            print('\nRankings, coverage and evidence availability are unchanged.', file=summary)
            return
        print('\n## Changed rankings\n', file=summary)
        for experiment, profile in changed:
            print(f'- {experiment} on {profile}', file=summary)
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as output:
        print('changed=true', file=output)


if __name__ == '__main__':
    main()
