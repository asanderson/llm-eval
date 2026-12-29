"""How a measured request ended, and why a job failed: one definition for the experiments, the reports and the index.

A request belongs to exactly one class. `cap_exhausted` and `invalid_output_contract` are the two kinds of an `invalid`
reply: the first was cut for length (finish reason `length`, as when the reply reaches the output cap), the second is a
complete reply in the wrong format. `error` is a request without a usable reply: status `error`, `missing`, or none.
A reply that met its contract is `correct` or `wrong` by its quality check, and `unscored` when no check applies to it.
This module reads rows only and imports no experiment or reporting module.
"""

CLASSES = ('correct', 'wrong', 'cap_exhausted', 'invalid_output_contract', 'error', 'unscored')
# The cause of a failed job, in the order the reports list them. `other`: no measured request is cut, invalid or in error.
CAUSE_LABELS = {'cap': 'cut at cap', 'invalid': 'invalid output', 'cap_and_invalid': 'cut at cap and invalid output',
                'errors': 'request errors', 'other': 'other'}
# The same causes after a count of jobs or pairs, as in `2 with request errors`.
COUNT_LABELS = {**CAUSE_LABELS, 'errors': 'with request errors'}


def outcome(row):
    """The class of one request row."""
    status = row.get('status')
    if status == 'invalid':
        return 'cap_exhausted' if row.get('finish_reason') == 'length' else 'invalid_output_contract'
    if status != 'ok':
        return 'error'
    if not row.get('quality_check_applicable', row.get('quality_pass') is not None):      # the test the report uses
        return 'unscored'
    return 'correct' if row.get('quality_pass') is True else 'wrong'


def counts(rows):
    """{class: requests} over `rows`, every class present, in the order of CLASSES. The values add up to the rows."""
    found = dict.fromkeys(CLASSES, 0)
    for row in rows:
        found[outcome(row)] += 1
    return found


def failure_cause(found):
    """Why a job with these request counts failed: `errors` when any request is in error, else `cap_and_invalid`, `cap` or
    `invalid` by the kinds of invalid reply it holds, and None when no request is in one of the three classes."""
    if found.get('error'):
        return 'errors'
    cap, invalid = found.get('cap_exhausted'), found.get('invalid_output_contract')
    if cap and invalid:
        return 'cap_and_invalid'
    return 'cap' if cap else 'invalid' if invalid else None
