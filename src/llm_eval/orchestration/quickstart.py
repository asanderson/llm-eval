"""A short path from a portable campaign plan to verified local reports."""
from pathlib import Path

from llm_eval.common import read_json
from llm_eval.reporting.publish import inspect_local_report
from .planner import compile_campaign
from .scheduler import initialize, run_campaign
from .setup import setup_campaign

PRESETS = {
    'decision-models': 'campaigns/routing-smoke.json',
    'hardware-fit': 'campaigns/hardware-fit-smoke.json',
    'legal-models': 'campaigns/legal-smoke.json',
    'summarization': 'campaigns/summarization-smoke.json',
    'categorization': 'campaigns/categorization-smoke.json',
    'visual-analysis': 'configs/examples/visual-analysis/fixture-campaign.json',
    'transcription': 'campaigns/transcription-smoke.json',
    'embedding-models': 'campaigns/embedding-models-smoke.json',
    'financial-analysis': 'campaigns/financial-analysis-smoke.json',
    'entity-recognition': 'campaigns/entity-recognition-smoke.json',
    'code-generation': 'campaigns/code-generation-smoke.json',
    'tool-use': 'campaigns/tool-use-smoke.json',
}


def configure(parser):
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--preset', choices=PRESETS, help='Checked-in fixture or capacity projection')
    group.add_argument('--campaign', type=Path, help='Prepared local campaign JSON')
    parser.add_argument('--run', action='store_true', help='Execute after showing the plan')
    parser.add_argument('--setup', action='store_true', help='Run configured platform setup before execution')
    parser.add_argument('--check-ready', action='store_true', help='Verify this local target’s prerequisites before proceeding')
    parser.add_argument('--hardware-config', help='Local campaign hardware ID for --check-ready')
    parser.add_argument('--output', type=Path, default=Path('results'))
    parser.add_argument('--require-no-publish', action='store_true',
                        help='Reject a campaign that enables automatic results publication')
    parser.add_argument('--run-path-file', type=Path, metavar='FILE',
                        help='With --run, save the absolute campaign directory to a new UTF-8 file before jobs start')


def quickstart(args):
    if args.setup and not args.run:
        raise ValueError('--setup needs --run. The default operation only plans.')
    if args.hardware_config and not args.check_ready:
        raise ValueError('--hardware-config selects the target for --check-ready')
    if args.run_path_file:
        if not args.run:
            raise ValueError('--run-path-file needs --run')
        if args.run_path_file.exists() or args.run_path_file.is_symlink():
            raise ValueError('Choose a new --run-path-file or resume the existing campaign')
        if any(c in str(args.output.resolve()) for c in '\r\n'):
            raise ValueError('--run-path-file requires a single-line output path')
    root = args.project_root
    campaign = args.campaign or root / PRESETS[args.preset or 'decision-models']
    plan = compile_campaign(campaign, root)
    print(f"Campaign {plan['campaign_id']} · {len(plan['jobs'])} planned jobs")
    if args.campaign is None:
        print('Protocol fixture or capacity projection. This preset does not measure model performance.')
    for job in plan['jobs']:
        print(f"  {job['experiment_id']} / {job['case_id']} / {job['hardware_config_id']} / {job['mode']} / {job['status']}")
    publication = plan['reporting'].get('publish', {})
    print('Publication mode:', publication.get('mode', 'disabled'))
    if args.require_no_publish and publication.get('mode', 'none') != 'none':
        raise ValueError('--require-no-publish refuses automatic results publication')
    if args.check_ready:
        from llm_eval.readiness import main as check_readiness
        options = ['--project-root', str(root), '--campaign', str(campaign), '--check-only']
        if args.hardware_config:
            options.extend(['--hardware-config', args.hardware_config])
        code = check_readiness(options)
        if code:
            return code
    if not args.run:
        print('Plan only. Add --run to execute this campaign.')
        return 0
    if args.setup:
        code = setup_campaign(plan)
        if code:
            return code
    directory = initialize(plan, args.output)
    print('Campaign directory:', directory, flush=True)
    if args.run_path_file:
        args.run_path_file.parent.mkdir(parents=True, exist_ok=True)
        # A competing launch may have claimed the same file during setup.
        with args.run_path_file.open('x', encoding='utf-8', newline='\n') as handle:
            handle.write(str(directory) + '\n')
    code = run_campaign(directory)
    state = read_json(directory / 'campaign.json')
    print('Campaign status:', state['status'])
    for name, receipt in state['reports'].items():
        if receipt.get('report'):
            path = inspect_local_report(directory / receipt['report'])
            print(f'{name}: verified report at {path}')
        else:
            print(f"{name}: {receipt['status']} ({receipt.get('reason') or receipt.get('error_type') or 'see campaign.json'})")
    if code:
        print(f'Inspect: llm-eval status --campaign-dir "{directory}"')
        print(f'Retry after fixing the cause: llm-eval resume --campaign-dir "{directory}" --retry-failed')
    return code
