import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import zipfile

from llm_eval.common import read_json, write_json
from llm_eval.launch import backend_env, launch_spec, llama_cpp_config_files, managed_backend, wait_port
from llm_eval.livebench import api_base, question_manifest, result_coverage, result_label, run_livebench, upstream_commands
from llm_eval.model_download import validate_download_spec
from llm_eval.provision import OS_IDS, execute_install, extract_archive, https_download, install_plan
from llm_eval.report import summarize, write_report
from llm_eval.runner import grade, load_suite, validate_host
from llm_eval.workflow import Prompts, build_config, main, parser_for

ROOT = Path(__file__).resolve().parents[1]


class WorkflowTests(unittest.TestCase):
    def test_interactive_defaults_preserve_each_models_config(self):
        engines={p['id']:p for p in read_json(ROOT/'catalog/platforms.json')['platforms']}
        models={m['id']:m for m in read_json(ROOT/'catalog/models.json')['models']}
        args=parser_for('run').parse_args(['--os',OS_IDS[0],'--server-mode','managed'])
        with tempfile.TemporaryDirectory() as tmp:
            for model,context,threads in [('deepseek-r1-32b',4096,8),('deepseek-r1-70b',8192,15)]:
                c=read_json(ROOT/'configs/runs/llama.cpp.example.json')
                c.update(model_id=model,context_tokens=context,max_output_tokens=1024,repeats=7,warmups=0,save_outputs=True)
                c['launch'].update(threads=threads,gpu_layers=12)
                path=Path(tmp)/(model+'.json');write_json(path,c)
                with patch('builtins.input',return_value=''),contextlib.redirect_stdout(io.StringIO()):
                    result=build_config(args,Prompts(True),ROOT,engines['llama.cpp'],models[model],{},path)
                for key in ['context_tokens','max_output_tokens','repeats','warmups','save_outputs','launch']:
                    self.assertEqual(result[key],c[key])
                args.context=2048
                with patch('builtins.input',return_value=''),contextlib.redirect_stdout(io.StringIO()):
                    result=build_config(args,Prompts(True),ROOT,engines['llama.cpp'],models[model],{},path)
                self.assertEqual(result['context_tokens'],2048)
                args.context=None

    def test_os_wrappers_execute_real_dry_runs(self):
        shell=shutil.which('pwsh' if os.name=='nt' else 'bash')
        if not shell:self.skipTest('OS wrapper interpreter unavailable')
        os_ids=[OS_IDS[1]] if os.name=='nt' else [OS_IDS[0],OS_IDS[2]]
        env=os.environ.copy();env['LLM_EVAL_PYTHON']=sys.executable
        with tempfile.TemporaryDirectory(prefix='llm eval ') as tmp:
            for platform in read_json(ROOT/'catalog/platforms.json')['platforms']:
                for os_id in os_ids:
                    c=read_json(ROOT/f'configs/runs/{platform["id"]}.example.json')
                    c.update(os_id=os_id,ram_budget_gib=46)
                    config=Path(tmp)/'config.json';write_json(config,c)
                    for action in ['setup','run']:
                        with self.subTest(platform=platform['id'],os=os_id,action=action):
                            extension='ps1' if os.name=='nt' else 'sh'
                            wrapper=ROOT/'scripts/platforms'/os_id/platform['id']/(action+'.'+extension)
                            argv=[shell,*(['-NoLogo','-NoProfile','-File'] if os.name=='nt' else []),str(wrapper),
                                  '--non-interactive','--dry-run','--prefix',str(Path(tmp)/'missing')]
                            if action=='run':argv+=['--config',str(config)]
                            result=subprocess.run(argv,cwd=tmp,env=env,text=True,encoding='utf-8',capture_output=True,timeout=30)
                            expected=2 if platform['os_support'][os_id]=='unsupported' else 0
                            self.assertEqual(result.returncode,expected,result.stderr)
                            if expected==2:
                                self.assertIn('no supported native setup',result.stderr)
                            else:
                                plan=json.loads(result.stdout)
                                selected=plan if action=='setup' else plan['runs'][0]['config']
                                self.assertEqual(selected['os_id'],os_id)
                                self.assertEqual(selected['platform'],platform['id'])
            self.assertFalse(Path(tmp,'missing').exists())

    def test_multiple_models_and_categories_run_sequentially(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp);configs=[];events=[]
            for model in ['deepseek-r1-32b','deepseek-r1-70b']:
                c=read_json(ROOT/'configs/runs/llama.cpp.example.json')
                c.update(model_id=model,backend_version='a'*40,tokenizer_revision='b'*40,
                         chat_template_sha256='c'*64,placement_notes='fixture placement',
                         hardware_attestation={'fixture':True},artifact_root=tmp,
                         artifact_lock=str(folder/(model+'.lock.json')))
                base='deepseek-ai/DeepSeek-R1-Distill-'+('Qwen-32B' if model.endswith('32b') else 'Llama-70B')
                write_json(c['artifact_lock'],{'base_model_repo':base})
                path=folder/(model+'.json');write_json(path,c);configs+=['--config',str(path)]
            write_json(folder/'prefix/state.json',{'status':'installed','fixture':True})
            @contextlib.contextmanager
            def backend(c,state,path):
                events.append(('start',c['model_id']))
                try:yield
                finally:events.append(('stop',c['model_id']))
            def evaluate(path,root,output):
                c=read_json(path);events.append(('run',c['model_id'],Path(c['suite']).stem))
                result=output/Path(c['suite']).stem
                write_json(result/'metadata.json',{'status':'completed','synthetic':False})
                return result
            with patch('llm_eval.runner.environment_kind',return_value=OS_IDS[0]), \
                    patch('llm_eval.workflow.verify_artifact'),patch('llm_eval.workflow.validate_host',return_value={}), \
                    patch('llm_eval.workflow.managed_backend',side_effect=backend),patch('llm_eval.workflow.run',side_effect=evaluate), \
                    contextlib.redirect_stdout(io.StringIO()):
                code=main('run',['--non-interactive',*configs,'--prefix',str(folder/'prefix'),
                                 '--categories','reasoning,math','--output',str(folder/'results')])
            self.assertEqual(code,0)
            self.assertEqual([e[0] for e in events],['start','run','run','stop','start','run','run','stop'])
            manifest=next((folder/'results').glob('session-*/session.json'))
            self.assertEqual(len(read_json(manifest)['runs']),4)

    def test_every_platform_os_has_setup_and_run_wrapper(self):
        platforms = read_json(ROOT / 'catalog/platforms.json')['platforms']
        for platform in platforms:
            for os_id in OS_IDS:
                with self.subTest(platform=platform['id'], os=os_id):
                    suffix = '.ps1' if os_id == 'windows-11-native' else '.sh'
                    for action in ('setup', 'run'):
                        wrapper = ROOT / 'scripts/platforms' / os_id / platform['id'] / (action + suffix)
                        content = wrapper.read_text()
                        self.assertIn(platform['id'], content)
                        self.assertIn(os_id, content)
                        self.assertIn(action + '.py', content)
                    if platform['os_support'][os_id] == 'unsupported':
                        with self.assertRaisesRegex(ValueError, 'unsupported'):
                            install_plan(ROOT, platform['id'], os_id, ROOT / '.not-created')
                    else:
                        plan = install_plan(ROOT, platform['id'], os_id, ROOT / '.not-created')
                        self.assertEqual(plan['cuda_arch'], '120')
        self.assertFalse((ROOT / '.not-created').exists())

    def test_noninteractive_setup_dry_run_is_side_effect_free(self):
        with tempfile.TemporaryDirectory() as tmp, patch('builtins.input', side_effect=AssertionError('unexpected prompt')), \
                patch('llm_eval.workflow.execute_install') as install, contextlib.redirect_stdout(io.StringIO()) as output:
            result = main('setup', ['--non-interactive', '--dry-run', '--platform', 'llama.cpp', '--os', OS_IDS[0],
                                    '--prefix', tmp + '/new', '--categories', 'reasoning,coding'])
            plan = json.loads(output.getvalue())
            self.assertEqual(result, 0)
            self.assertEqual(plan['selected_categories'], ['reasoning', 'coding'])
            self.assertFalse(Path(tmp, 'new').exists())
            install.assert_not_called()

    def test_noninteractive_missing_platform_fails_without_prompt(self):
        with patch('builtins.input', side_effect=AssertionError('unexpected prompt')), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
            main('setup', ['--non-interactive', '--dry-run'])
        self.assertEqual(exc.exception.code, 2)

    def test_interactive_selections_and_invalid_arguments(self):
        with patch('builtins.input', side_effect=['2', '', 'yes']), contextlib.redirect_stdout(io.StringIO()):
            p = Prompts(True)
            self.assertEqual(p.value('platform', choices=['a', 'b']), 'b')
            self.assertEqual(p.value('context', default=4096), 4096)
            self.assertTrue(p.yes('save'))
        with self.assertRaises(ValueError):
            Prompts(False).value('platform', value='c', choices=['a', 'b'])
        with self.assertRaises(ValueError):
            install_plan(ROOT, 'llama.cpp', OS_IDS[0], '/unused', revision='main')
        with self.assertRaises(ValueError):
            install_plan(ROOT, 'vllm', OS_IDS[0], '/unused', packages=['vllm>=1'])

    def test_run_dry_plan_all_supported_platform_os_pairs(self):
        for platform in read_json(ROOT / 'catalog/platforms.json')['platforms']:
            for os_id in OS_IDS:
                if platform['os_support'][os_id] == 'unsupported':
                    continue
                with self.subTest(platform=platform['id'], os=os_id), tempfile.TemporaryDirectory() as tmp:
                    config = read_json(ROOT / f'configs/runs/{platform["id"]}.example.json')
                    config.update(os_id=os_id, ram_budget_gib=46)
                    path = Path(tmp) / 'config.json'
                    write_json(path, config)
                    with contextlib.redirect_stdout(io.StringIO()) as out, patch('builtins.input', side_effect=AssertionError):
                        code = main('run', ['--non-interactive', '--dry-run', '--config', str(path),
                                            '--prefix', tmp + '/missing', '--categories', 'math,instruction_following'])
                    result = json.loads(out.getvalue())
                    self.assertEqual(code, 0)
                    self.assertEqual(result['runs'][0]['categories'], ['math', 'instruction_following'])
                    self.assertFalse(Path(tmp, 'missing').exists())

    def test_categories_have_original_deterministic_checks(self):
        categories = read_json(ROOT / 'catalog/benchmarks.json')['categories']
        self.assertEqual(len(categories), 7)
        self.assertEqual(sum(len(c['livebench_tasks']) for c in categories), 23)
        for category in categories:
            suite = load_suite(ROOT / category['local_suite'])
            self.assertEqual(suite['category'], category['id'])
            self.assertEqual(suite['benchmark'], 'category-smoke')
            for task in suite['tasks']:
                value = task['check']['expected']
                text = json.dumps(value) if task['check']['type'] == 'json_equal' else value
                self.assertTrue(grade(text, task))

    def test_host_preflight_rejects_missing_gpu_and_battery(self):
        config = {'hardware_profile': 'msi-raider-18-hx-ai'}
        with self.assertRaisesRegex(ValueError, 'NVIDIA GPU'):
            validate_host(config, ROOT, {'psutil_available': True, 'gpus': []})
        with self.assertRaisesRegex(ValueError, 'AC power'):
            validate_host(config, ROOT, {'psutil_available': True, 'gpus': [{'name': 'NVIDIA GeForce RTX 5090 Laptop GPU'}], 'ac_connected': False})


class InstallSafetyTests(unittest.TestCase):
    def test_archive_paths_and_symlinks_rejected(self):
        for name, symlink in [('../escaped', False), ('/absolute', False), ('C:/escape', False), ('link', True)]:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                archive = Path(tmp) / 'asset.zip'
                with zipfile.ZipFile(archive, 'w') as z:
                    info = zipfile.ZipInfo(name)
                    if symlink:
                        info.external_attr = (stat.S_IFLNK | 0o777) << 16
                    z.writestr(info, 'bad')
                with self.assertRaises(ValueError):
                    extract_archive(archive, Path(tmp) / 'output')
                self.assertFalse(Path(tmp, 'escaped').exists())

    def test_verified_download_preserves_other_partial_and_rejects_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'asset'
            existing = Path(tmp) / 'asset.partial'
            existing.write_bytes(b'owned by another operation')
            stream = io.BytesIO(b'payload')
            stream.url = 'https://example.invalid/asset'
            with patch('urllib.request.urlopen', return_value=stream):
                with self.assertRaisesRegex(ValueError, 'SHA256'):
                    https_download(stream.url, 'a' * 64, dest)
            self.assertFalse(dest.exists())
            self.assertEqual(existing.read_bytes(), b'owned by another operation')
            stream = io.BytesIO(b'payload')
            stream.url = 'https://example.invalid/asset'
            with patch('urllib.request.urlopen', return_value=stream):
                https_download(stream.url, hashlib.sha256(b'payload').hexdigest(), dest)
            self.assertEqual(dest.read_bytes(), b'payload')

    def test_model_download_requires_revision_license_and_narrow_selection(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'download.json'
            entry = dict(model_id='phi4-reasoning-plus', source_repo='microsoft/Phi-4-reasoning-plus',
                         source_revision='a' * 40, precision='BF16', artifact_root=tmp + '/model',
                         artifact_lock=tmp + '/lock.json', include=['*.safetensors', '*.json'], accept_license=True)
            write_json(path, {'models': [entry]})
            self.assertEqual(len(validate_download_spec(ROOT, path)), 1)
            for change in [dict(source_revision='main'), dict(accept_license=False), dict(include=['*']),
                           dict(artifact_lock=tmp + '/model/lock.json')]:
                write_json(path, {'models': [{**entry, **change}]})
                with self.assertRaises(ValueError):
                    validate_download_spec(ROOT, path)
            write_json(path, {'models': [entry, {**entry, 'model_id': 'mistral-small31', 'artifact_root': tmp + '/model/child'}]})
            with self.assertRaisesRegex(ValueError, 'overlap'):
                validate_download_spec(ROOT, path)

    def test_strata_build_leaves_out_the_upstream_test_suite(self):
        # Nothing is built here: every command is recorded, so the install stops where the engine binary is looked for.
        with tempfile.TemporaryDirectory() as tmp:
            plan = install_plan(ROOT, 'strata', OS_IDS[0], Path(tmp) / 'prefix')
            calls = []

            def record(argv, **kwargs):
                calls.append([str(a) for a in argv])
                return SimpleNamespace(stdout='')
            with patch('llm_eval.provision.environment_kind', return_value=OS_IDS[0]), \
                    patch('llm_eval.provision.shutil.which', return_value='present'), \
                    patch('llm_eval.provision.checkout'), patch('llm_eval.provision.invoke', side_effect=record):
                with self.assertRaisesRegex(ValueError, 'strata was not found'):
                    execute_install(plan, ROOT)
            configure = [c for c in calls if c[:2] == ['cmake', '-S']]
            self.assertEqual(len(configure), 1)
            self.assertIn('-DSTRATA_BUILD_TESTS=OFF', configure[0])
            self.assertIn('-DSTRATA_PORTABLE=ON', configure[0])
            # No requirements-build.txt in this checkout (as at the pin before v0.2.13): only the runtime file is installed.
            self.assertEqual([Path(c[-1]).name for c in calls if c[1:5] == ['-m', 'pip', 'install', '-r']], ['requirements.txt'])

    def test_strata_build_installs_the_upstream_build_helpers_when_the_pin_ships_them(self):
        # At v0.2.13 upstream keeps cmake and ninja in requirements-build.txt. Nothing is installed or built here.
        with tempfile.TemporaryDirectory() as tmp:
            plan = install_plan(ROOT, 'strata', OS_IDS[0], Path(tmp) / 'prefix')
            calls = []

            def record(argv, **kwargs):
                calls.append([str(a) for a in argv])
                return SimpleNamespace(stdout='')

            def checkout(repository, revision, source):
                Path(source).mkdir(parents=True)
                (Path(source) / 'requirements-build.txt').write_text('cmake==4.4.3\n', encoding='utf-8')
            with patch('llm_eval.provision.environment_kind', return_value=OS_IDS[0]), \
                    patch('llm_eval.provision.shutil.which', return_value='present'), \
                    patch('llm_eval.provision.checkout', side_effect=checkout), \
                    patch('llm_eval.provision.invoke', side_effect=record):
                with self.assertRaisesRegex(ValueError, 'strata was not found'):
                    execute_install(plan, ROOT)
            steps = [Path(c[-1]).name if c[0] != 'cmake' else 'configure' for c in calls
                     if c[1:5] == ['-m', 'pip', 'install', '-r'] or c[:2] == ['cmake', '-S']]
            self.assertEqual(steps, ['requirements.txt', 'requirements-build.txt', 'configure'])
            # Both files are installed by the interpreter of the environment this install created.
            created = next(Path(c[3]) for c in calls if c[1:3] == ['-m', 'venv'])
            runners = [Path(c[0]) for c in calls if c[1:5] == ['-m', 'pip', 'install', '-r']]
            self.assertEqual([r.is_relative_to(created) for r in runners], [True, True])

    def test_ollama_install_takes_the_archive_pins_from_the_catalog(self):
        # Readiness checks the extractor against the catalog's archive pins, so the install must use the same pins.
        # Nothing is downloaded or installed: every command is recorded, so the install stops at the missing executable.
        with tempfile.TemporaryDirectory() as tmp:
            plan = install_plan(ROOT, 'ollama', OS_IDS[0], Path(tmp) / 'prefix')
            calls = []

            def record(argv, **kwargs):
                calls.append([str(a) for a in argv])
                return SimpleNamespace(stdout='')
            with patch('llm_eval.provision.environment_kind', return_value=OS_IDS[0]), \
                    patch('llm_eval.provision.https_download'), patch('llm_eval.provision.invoke', side_effect=record):
                with self.assertRaisesRegex(ValueError, 'Ollama executable absent'):
                    execute_install(plan, ROOT)
            pins = read_json(ROOT / 'catalog/installers.json')['archive_packages']
            extract = next(i for i, c in enumerate(calls) if c[1:4] == ['-m', 'llm_eval.provision', 'extract'])
            self.assertTrue(pins)
            self.assertEqual(calls[extract - 1][1:], ['-m', 'pip', 'install', *pins])
            # They go into the environment this install created, whose interpreter runs the extraction.
            created = next(Path(c[3]) for c in calls if c[1:3] == ['-m', 'venv'])
            self.assertTrue(Path(calls[extract - 1][0]).is_relative_to(created))


class LaunchTests(unittest.TestCase):
    def setUp(self):
        # A llama.cpp config.ini on the developer's machine must not refuse these launches; the config-file test below puts
        # the real lookup back under its own redirected locations.
        patcher = patch('llm_eval.launch.llama_cpp_config_files', return_value=[])
        patcher.start()
        self.addCleanup(patcher.stop)

    def config(self, tmp, platform='llama.cpp'):
        c = read_json(ROOT / f'configs/runs/{platform}.example.json')
        c.update(artifact_root=tmp, served_model='local-model')
        c['launch'] = {'model_file': 'model.gguf', 'threads': 16, 'gpu_layers': 20}
        state = {'plan': {'platform': platform, 'os_id': c['os_id'], 'prefix': tmp},
                 'python': 'python', 'executable': 'engine', 'source': tmp}
        Path(tmp, 'model.gguf').write_bytes(b'fixture')
        return c, state

    def test_launch_rejects_network_override_and_outside_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp)
            spec = launch_spec(c, state, tmp)
            self.assertIn('127.0.0.1', spec['argv'])
            self.assertEqual(spec['env']['CPUINFER_ENABLE_AMX'], 'OFF')
            c['launch']['extra_args'] = ['--host=0.0.0.0']
            with self.assertRaisesRegex(ValueError, 'override'):
                launch_spec(c, state, tmp)
            c['launch']['extra_args'] = []
            c['launch']['model_file'] = '../other.gguf'
            with self.assertRaises(ValueError):
                launch_spec(c, state, tmp)

    def test_extra_args_cannot_turn_on_drafts_that_the_run_records_as_disabled(self):
        options = (('koboldcpp', ['--draftmodel', 'd.gguf']), ('llama.cpp', ['--spec_type', 'draft-mtp']), ('llama.cpp', ['-md', 'd.gguf']),
                   ('ik_llama.cpp', ['--threads-batch=8', '-mtp']))
        for platform, extra in options:
            with self.subTest(platform=platform), tempfile.TemporaryDirectory() as tmp:
                c, state = self.config(tmp, platform)
                c['launch']['extra_args'] = extra
                for setting in ('disabled', None):
                    c.pop('speculative_decoding', None)
                    if setting:
                        c['speculative_decoding'] = setting
                    with self.assertRaisesRegex(ValueError, 'cannot turn on speculative decoding'):
                        launch_spec(c, state, tmp)
                c['speculative_decoding'] = 'a draft model, up to 4 tokens'
                self.assertEqual(launch_spec(c, state, tmp)['argv'][-2:], extra)

    def test_llama_server_renders_the_gguf_template_and_extra_args_cannot_change_it(self):
        for platform in ('llama.cpp', 'ik_llama.cpp'):
            with self.subTest(platform=platform), tempfile.TemporaryDirectory() as tmp:
                c, state = self.config(tmp, platform)
                argv = launch_spec(c, state, tmp)['argv']
                self.assertEqual(argv.count('--jinja'), 1)
                self.assertNotIn('--no-jinja', argv)
                # Both servers read `_` as `-` in a long option; `--jinja` again is refused like every controlled option.
                for extra in (['--no-jinja'], ['--no_jinja'], ['--jinja'], ['--chat-template', 'chatml'], ['--chat_template=chatml'],
                              ['--chat-template-file', 'other.jinja'], ['--chat_template_file', 'other.jinja']):
                    c['launch']['extra_args'] = extra
                    with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, 'cannot override the chat template'):
                        launch_spec(c, state, tmp)
                c['launch']['extra_args'] = ['--chat-template-kwargs', '{"enable_thinking": false}', '--no-mmap']
                argv = launch_spec(c, state, tmp)['argv']
                self.assertEqual(argv[-3:], c['launch']['extra_args'])
                self.assertIn('--jinja', argv)
        with tempfile.TemporaryDirectory() as tmp:      # the other recipes are unchanged
            c, state = self.config(tmp, 'koboldcpp')
            self.assertNotIn('--jinja', launch_spec(c, state, tmp)['argv'])

    def test_llama_cpp_logs_its_model_load_and_extra_args_cannot_lower_it(self):
        # llama.cpp files its model-load lines (layers offloaded, buffer sizes) at verbosity 4, above its default of 3.
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'llama.cpp')
            argv = launch_spec(c, state, tmp)['argv']
            self.assertEqual(argv.count('-lv'), 1)
            self.assertEqual(argv[argv.index('-lv') + 1], '4')
            for extra in (['-lv', '2'], ['-lv=3'], ['--verbosity', '3'], ['--log-verbosity=1'], ['--log_verbosity', '1'],
                          ['--log-disable'], ['--log_disable']):
                c['launch']['extra_args'] = extra
                with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, 'cannot lower the log verbosity of llama.cpp'):
                    launch_spec(c, state, tmp)
            c['launch']['extra_args'] = ['--verbose']      # raising it further is allowed
            argv = launch_spec(c, state, tmp)['argv']
            self.assertEqual(argv[-1], '--verbose')
            self.assertEqual(argv[argv.index('-lv') + 1], '4')
        with tempfile.TemporaryDirectory() as tmp:      # ik_llama.cpp prints them at its default
            c, state = self.config(tmp, 'ik_llama.cpp')
            self.assertNotIn('-lv', launch_spec(c, state, tmp)['argv'])

    def test_llama_server_starts_without_llama_arg_variables_and_its_command_line_is_recorded(self):
        # llama-server takes LLAMA_ARG_* variables as options, ik_llama.cpp even after its command line: none reaches it.
        variables = {'LLAMA_ARG_CHAT_TEMPLATE': 'chatml', 'Llama_Arg_Ctx_Size': '512', 'LLM_EVAL_TEST_KEPT': 'kept'}
        for platform in ('llama.cpp', 'ik_llama.cpp', 'koboldcpp'):
            with self.subTest(platform=platform), tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as prefix:
                c, state = self.config(tmp, platform)
                state['executable'] = str(Path(prefix, 'bin', 'engine'))      # outside the artifact root
                c['launch']['extra_args'] = ['--lora=' + str(Path(tmp, 'adapter.gguf')),
                                             '--slot-save-path', str(Path(prefix, 'slots'))]
                with patch.dict(os.environ, variables), patch('llm_eval.launch.llama_cpp_config_files', return_value=[]), \
                        patch('llm_eval.launch.subprocess.Popen') as popen, patch('llm_eval.launch.stop_owned'), \
                        patch('llm_eval.launch.wait_port'), patch('llm_eval.launch.socket.socket') as sock:
                    sock.return_value.__enter__.return_value.connect_ex.return_value = 1   # port free
                    popen.return_value.pid = 4321
                    with managed_backend(c, state, Path(tmp) / 'work'):
                        pass
                env = popen.call_args.kwargs['env']
                self.assertEqual((env['LLM_EVAL_TEST_KEPT'], env['CUDA_VISIBLE_DEVICES']), ('kept', '0'))
                passed = {k.upper() for k in env if k.upper().startswith('LLAMA_ARG_')}
                if platform == 'koboldcpp':      # another recipe keeps its environment
                    self.assertLessEqual({'LLAMA_ARG_CHAT_TEMPLATE', 'LLAMA_ARG_CTX_SIZE'}, passed)
                else:
                    self.assertEqual(passed, set())
                # Beside the log: paths inside the artifact root relative to it, any other local path by its name alone.
                model, adapter = str(Path(tmp, 'model.gguf').resolve()), '--lora=' + str(Path(tmp, 'adapter.gguf'))
                names = {state['executable']: 'engine', model: 'model.gguf', adapter: '--lora=adapter.gguf',
                         str(Path(prefix, 'slots')): 'slots'}
                recorded = read_json(Path(tmp) / 'work/launch.json')
                self.assertEqual(recorded, {'argv': [names.get(a, a) for a in popen.call_args.args[0]]})

    def test_llama_server_platforms_never_inherit_llama_arg_variables(self):
        # Ollama starts a llama-server per model with the environment it inherits, so it is covered like llama.cpp and
        # ik_llama.cpp; the launch's own variables are kept, proxy settings are dropped for every platform.
        base = {'LLAMA_ARG_CHAT_TEMPLATE': 'chatml', 'llama_arg_ctx_size': '512', 'HTTP_PROXY': 'http://proxy', 'KEPT': 'kept'}
        for platform in ('llama.cpp', 'ik_llama.cpp', 'ollama'):
            with self.subTest(platform=platform):
                self.assertEqual(backend_env(platform, {'OLLAMA_HOST': '127.0.0.1:1'}, base),
                                 {'KEPT': 'kept', 'OLLAMA_HOST': '127.0.0.1:1'})
        self.assertEqual(backend_env('koboldcpp', {}, base),
                         {'LLAMA_ARG_CHAT_TEMPLATE': 'chatml', 'llama_arg_ctx_size': '512', 'KEPT': 'kept'})
        self.assertEqual(backend_env('llama.cpp', {'LLAMA_ARG_NO_MMAP': '1'}, base)['LLAMA_ARG_NO_MMAP'], '1')

    def test_llama_cpp_does_not_start_while_a_config_file_it_reads_first_exists(self):
        # llama.cpp applies a system-wide, then a user config.ini to every start, before its environment and command line.
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp)
            system, user, home = (Path(tmp, name) for name in ('system', 'user', 'home'))
            variables = {'PROGRAMDATA': str(system), 'APPDATA': str(user), 'XDG_CONFIG_HOME': str(user), 'HOME': str(home)}
            # The real lookup, with `system` in the place of /etc, which no variable redirects on POSIX.
            redirected = lambda: [system / p.relative_to('/etc') if p.is_relative_to('/etc') else p  # noqa: E731
                                  for p in llama_cpp_config_files()]
            with patch.dict(os.environ, variables), patch('llm_eval.launch.llama_cpp_config_files', redirected):
                bases = [system, user] if os.name == 'nt' else [Path('/etc'), user]
                folders = ('llama.cpp', 'llama')      # the second since llama.cpp a6e8ceb47e12
                self.assertEqual(llama_cpp_config_files(), [base / folder / 'config.ini' for base in bases for folder in folders])
                ik, ik_state = self.config(tmp, 'ik_llama.cpp')
                for found in (base / folder / 'config.ini' for base in (system, user) for folder in folders):
                    with self.subTest(found=found.relative_to(tmp).as_posix()):
                        self.assertIn('--jinja', launch_spec(c, state, tmp)['argv'])      # no such file: the start goes ahead
                        found.parent.mkdir(parents=True)
                        found.write_text('chat-template = chatml\n', encoding='utf-8')      # its content is not read: the file is refused
                        with self.assertRaises(ValueError) as refused:
                            launch_spec(c, state, tmp)
                        self.assertIn(str(found), str(refused.exception))
                        self.assertIn('--jinja', launch_spec(ik, ik_state, tmp)['argv'])      # ik_llama.cpp reads no such file
                        found.unlink()
                if os.name != 'nt':      # without XDG_CONFIG_HOME, the user file is under HOME/.config
                    del os.environ['XDG_CONFIG_HOME']
                    self.assertEqual(llama_cpp_config_files()[2:], [home / '.config' / folder / 'config.ini' for folder in folders])

    def test_ollama_imports_a_split_gguf_from_the_directory_of_its_parts(self):
        # `FROM <first part>` makes Ollama fail with "has 1 shards, expected N"; it needs the directory of all parts.
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'ollama')
            parts = Path(tmp, 'parts')
            parts.mkdir()
            for index in (1, 2):
                (parts / f'model-0000{index}-of-00002.gguf').write_bytes(b'fixture')
            c['launch']['model_file'] = 'parts/model-00001-of-00002.gguf'
            modelfile = launch_spec(c, state, tmp)['prepare'][0]['content']
            self.assertEqual(modelfile.splitlines()[0], 'FROM ' + json.dumps(str(parts.resolve())))
            # A single file is still named directly.
            c['launch']['model_file'] = 'model.gguf'
            self.assertEqual(launch_spec(c, state, tmp)['prepare'][0]['content'].splitlines()[0],
                             'FROM ' + json.dumps(str(Path(tmp, 'model.gguf').resolve())))

    def test_split_gguf_needs_every_part_and_no_other_gguf_beside_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'ollama')
            parts = Path(tmp, 'parts')
            parts.mkdir()
            (parts / 'model-00001-of-00003.gguf').write_bytes(b'fixture')
            (parts / 'model-00002-of-00003.gguf').write_bytes(b'fixture')
            c['launch']['model_file'] = 'parts/model-00001-of-00003.gguf'
            with self.assertRaisesRegex(ValueError, 'missing next to it: model-00003-of-00003.gguf'):
                launch_spec(c, state, tmp)
            (parts / 'model-00003-of-00003.gguf').write_bytes(b'fixture')
            launch_spec(c, state, tmp)
            (parts / 'other.gguf').write_bytes(b'fixture')
            with self.assertRaisesRegex(ValueError, 'no other GGUF file: other.gguf'):
                launch_spec(c, state, tmp)

    def test_strata_plan_never_includes_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'strata')
            c.update(reviewed_strata_config=True, api_key_env='LLM_EVAL_TEST_KEY')
            c['launch']['strata_config'] = 'strata.json'
            state['executable'] = str(Path(tmp) / 'engine')
            write_json(Path(tmp) / 'strata.json', {'exe': state['executable']})
            with patch.dict(os.environ, {'LLM_EVAL_TEST_KEY': 'secret-value'}):
                spec = launch_spec(c, state, tmp)
            self.assertNotIn('secret-value', json.dumps(spec))

    def test_strata_launch_selects_the_real_engine(self):
        # Upstream serve/server.py defaults --engine to its scripted mock, which would answer every request.
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'strata')
            c['reviewed_strata_config'] = True
            c.pop('api_key_env', None)
            c['launch']['strata_config'] = 'strata.json'
            state['executable'] = str(Path(tmp) / 'engine')
            write_json(Path(tmp) / 'strata.json', {'exe': state['executable']})
            argv = launch_spec(c, state, tmp)['argv']
            self.assertEqual(argv[argv.index('--engine') + 1], 'strata')
            for extra in (['--engine', 'mock'], ['--engine=mock']):
                c['launch']['extra_args'] = extra
                with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, 'override'):
                    launch_spec(c, state, tmp)

    def test_sglang_launch_uses_upstream_flags_and_whole_gigabyte_offload(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'sglang')
            c['launch'] = {'model_dir': '.', 'cpu_offload_gb': 24}
            argv = launch_spec(c, state, tmp)['argv']
            self.assertEqual(argv[:3], ['python', '-m', 'sglang.launch_server'])
            self.assertEqual(argv[argv.index('--model-path') + 1], str(Path(tmp).resolve()))
            for flag, value in [('--served-model-name', 'local-model'), ('--host', '127.0.0.1'), ('--port', '8110'),
                                ('--context-length', '8192'), ('--max-running-requests', '1'), ('--cpu-offload-gb', '24')]:
                self.assertEqual(argv[argv.index(flag) + 1], value, flag)
            self.assertTrue(0 < float(argv[argv.index('--mem-fraction-static') + 1]) < 1)
            # --kt-* options select KTransformers hybrid execution, and unreviewed model code stays out of the recipe.
            self.assertFalse([a for a in argv if a.startswith('--kt-')])
            self.assertNotIn('--trust-remote-code', argv)
            c['reviewed_model_code'] = True
            self.assertIn('--trust-remote-code', launch_spec(c, state, tmp)['argv'])
            for bad in (1.5, -1, True, '8'):
                c['launch']['cpu_offload_gb'] = bad
                with self.subTest(cpu_offload_gb=bad), self.assertRaisesRegex(ValueError, 'non-negative integer'):
                    launch_spec(c, state, tmp)

    def test_sglang_offload_is_explicit_and_off_by_default(self):
        # Any value above 0 moves that many GiB of layers to pinned host memory even when the model fits in VRAM.
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'sglang')
            c['launch'] = {'model_dir': '.'}
            argv = launch_spec(c, state, tmp)['argv']
            self.assertEqual(argv[argv.index('--cpu-offload-gb') + 1], '0')
            c['launch'] = {'model_dir': '.', 'cpu_offload_gb': 0}
            self.assertEqual(launch_spec(c, state, tmp)['argv'][-1], '0')

    def test_sglang_extra_args_cannot_override_or_abbreviate_controlled_options(self):
        # SGLang parses with argparse: any unambiguous prefix of a long option is accepted and the last occurrence wins.
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'sglang')

            def spec(*extra, offload=0):
                c['launch'] = {'model_dir': '.', 'cpu_offload_gb': offload, 'extra_args': list(extra)}
                return launch_spec(c, state, tmp)['argv']

            for extra in (['--model-path=/elsewhere'], ['--host=0.0.0.0'], ['--trust-remote'], ['--trust-remote-code'],
                          ['--context-len', '32768'], ['--hos=0.0.0.0'], ['--model-p=/elsewhere'], ['--served-model', 'x'],
                          ['--api-ke', 'k'], ['--cpu-offload', '9'], ['--cpu_offload_gb', '9'], ['--max-running-requests=8'],
                          ['--max-running', '8'], ['--mem-fraction-static', '0.99'], ['--mem-fraction', '0.99'],
                          ['--delete-ckpt-after-loading'], ['--delete-ckpt'], ['--config', 'x.yaml'], ['--conf', 'x.yaml'], ['--']):
                with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, 'override'):
                    spec(*extra)
            # Ordinary engine options, including the ones the documentation names, still pass through, in order.
            extra = ['--attention-backend', 'triton', '--disable-radix-cache', '--enable-cache-report',
                     '--reasoning-parser', 'qwen3', '--sampling-defaults', 'openai', '--chunked-prefill-size=2048']
            self.assertEqual(spec(*extra)[-len(extra):], extra)

    def test_sglang_rejects_kt_options_and_offload_conflicts(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'sglang')

            def spec(*extra, offload=0):
                c['launch'] = {'model_dir': '.', 'cpu_offload_gb': offload, 'extra_args': list(extra)}
                return launch_spec(c, state, tmp)['argv']

            # Upstream SGLang has --kt-* options of its own: a KTransformers hybrid run must not be recorded as plain SGLang.
            for extra in (['--kt-method', 'BF16'], ['--kt-num-gpu-experts=8'], ['--kt-w', 'x'], ['--kt', 'x']):
                with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, 'ktransformers platform'):
                    spec(*extra)
            # The group-offload options are ignored while --cpu-offload-gb is above 0, and paged experts are unguarded there.
            for extra in (['--offload-group-size', '4'], ['--offload-group', '4'], ['--offload-mode', 'cpu'],
                          ['--offload-prefetch-step=2'], ['--enable-paged-experts'], ['--enable-paged', '1']):
                with self.subTest(extra=extra):
                    with self.assertRaisesRegex(ValueError, 'cpu_offload_gb set to 0'):
                        spec(*extra, offload=16)
                    self.assertEqual(spec(*extra, offload=0)[-len(extra):], extra)

    def test_ktransformers_extra_args_cannot_abbreviate_controlled_options(self):
        with tempfile.TemporaryDirectory() as tmp:
            c, state = self.config(tmp, 'ktransformers')
            c['launch'] = {'model_dir': '.', 'kt_weight_path': '.', 'kt_method': 'BF16', 'extra_args': ['--hos=0.0.0.0']}
            with self.assertRaisesRegex(ValueError, 'override'):
                launch_spec(c, state, tmp)
            c['launch']['extra_args'] = ['--max-running-requests=4']
            with self.assertRaisesRegex(ValueError, 'override'):
                launch_spec(c, state, tmp)
            c['launch']['extra_args'] = ['--disable-radix-cache']
            self.assertEqual(launch_spec(c, state, tmp)['argv'][-1], '--disable-radix-cache')

    def test_sglang_is_ready_on_the_ready_route_after_its_own_warmup(self):
        # SGLang serves /v1/models before its warmup generation ends; /ready is 200 only afterwards.
        for platform, launch, route in (('sglang', {'model_dir': '.'}, '/ready'),
                                        ('llama.cpp', {'model_file': 'model.gguf'}, '/v1/models')):
            with self.subTest(platform=platform), tempfile.TemporaryDirectory() as tmp:
                c, state = self.config(tmp, platform)
                c['launch'] = launch
                seen = []
                with patch('llm_eval.launch.subprocess.Popen') as popen, patch('llm_eval.launch.stop_owned'), \
                        patch('llm_eval.launch.wait_port', side_effect=lambda *a, **k: seen.append(a)), \
                        patch('llm_eval.launch.socket.socket') as sock:
                    sock.return_value.__enter__.return_value.connect_ex.return_value = 1   # port free
                    popen.return_value.pid = 4321
                    with managed_backend(c, state, Path(tmp) / 'work'):
                        pass
                self.assertEqual([a[3] for a in seen], [route])

    def test_readiness_checks_http_and_passes_auth(self):
        process = Mock()
        process.poll.return_value = None
        conn = Mock()
        conn.getresponse.return_value.status = 200
        with patch('llm_eval.launch.http.client.HTTPConnection', return_value=conn):
            wait_port(process, 8100, 1, headers={'Authorization': 'Bearer fixture'})
        conn.request.assert_called_once_with('GET', '/v1/models', headers={'Authorization': 'Bearer fixture'})
        process.poll.return_value = 2
        with self.assertRaisesRegex(RuntimeError, 'exited'):
            wait_port(process, 8100, 1)


class LiveBenchTests(unittest.TestCase):
    def test_api_base_preserves_address_ipv6_and_route_prefix(self):
        for endpoint,expected in [
                ('http://127.0.0.2:8100/v1/chat/completions','http://127.0.0.2:8100/v1'),
                ('http://[::1]:8101/proxy/v1/chat/completions','http://[::1]:8101/proxy/v1'),
                ('http://127.0.0.1:11434/api/chat','http://127.0.0.1:11434/v1')]:
            self.assertEqual(api_base({'endpoint':endpoint}),expected)
        with self.assertRaisesRegex(ValueError,'nonstandard'):
            api_base({'endpoint':'http://127.0.0.1:8100/custom-chat'})
        with self.assertRaises(ValueError):
            api_base({'livebench_api_base':'http://192.0.2.1/v1'})

    def test_coverage_requires_all_eligible_finite_judgments(self):
        with tempfile.TemporaryDirectory() as tmp:
            data,folder=self.data(tmp)
            original=json.loads((folder/'question.jsonl').read_text())
            future={**original,'question_id':2,'livebench_release_date':'2027-01-01'}
            (folder/'question.jsonl').write_text(json.dumps(original)+'\n'+json.dumps(future)+'\n')
            manifest=question_manifest(data,['coding'],'2026-06-25')
            self.assertEqual(manifest['files'][0]['eligible_question_ids'],['1'])
            source=Path(tmp)/'copy'
            result=source/'livebench/data/live_bench/coding/task/model_judgment/ground_truth_judgment.jsonl'
            result.parent.mkdir(parents=True)
            good={'question_id':1,'model':'local-fixture','score':0.0}
            cases=[([],False),([good],True),([good,good],False),([{**good,'model':'another-model'}],False),
                   ([{**good,'score':-1}],False),([{**good,'score':float('nan')}],False),
                   ([{**good,'eval_status':'eval_error'}],False)]
            for rows,complete in cases:
                with self.subTest(rows=rows):
                    result.write_text('\n'.join(map(json.dumps,rows)))
                    coverage=result_coverage(source,manifest,'local-fixture')['coding']
                    self.assertEqual(coverage['expected'],1)
                    self.assertEqual(coverage['complete'],complete)

    def data(self, tmp, category='coding'):
        folder = Path(tmp) / 'data/live_bench' / category / 'task'
        folder.mkdir(parents=True)
        q = {'question_id': 1, 'category': category, 'livebench_release_date': '2026-06-25', 'livebench_removal_date': ''}
        (folder / 'question.jsonl').write_text(json.dumps(q) + '\n')
        (folder / 'test_cases_1.jsonl').write_text('{"question_id":1}\n')
        return Path(tmp) / 'data', folder

    def state(self, tmp):
        source = Path(tmp) / 'upstream'
        (source / 'livebench').mkdir(parents=True)
        (source / 'livebench/gen_api_answer.py').write_text('# pinned fixture\n')
        return {'livebench_source': str(source), 'livebench_python': 'python', 'livebench_revision': 'a' * 40}

    def test_snapshot_counts_tests_and_rejects_empty_or_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, folder = self.data(tmp)
            manifest = question_manifest(data, ['coding'], '2026-06-25')
            self.assertEqual(len(manifest['files']), 2)
            self.assertEqual(manifest['categories']['coding']['eligible_questions'], 1)
            with self.assertRaisesRegex(ValueError, 'No eligible'):
                question_manifest(data, ['math'], '2026-06-25')
            path = folder / 'question.jsonl'
            path.write_text(path.read_text() * 2)
            with self.assertRaisesRegex(ValueError, 'Duplicate'):
                question_manifest(data, ['coding'], '2026-06-25')

    def test_commands_disable_host_grading_and_isolate_container(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, _ = self.data(tmp)
            manifest = question_manifest(data, ['coding'], '2026-06-25')
            config = {'endpoint': 'http://127.0.0.1:8100/v1/chat/completions', 'served_model': 'local'}
            commands = upstream_commands(config, {'livebench_python': 'python'}, manifest, Path(tmp) / 'run', ['coding'], max_tokens=512, image='grader')
            generation, grading, report = commands
            self.assertIn('--no-incremental-grading', generation['argv'])
            self.assertNotIn('--grading-parallel', generation['argv'])
            self.assertIn('none', grading['argv'])
            self.assertIn('--read-only', grading['argv'])
            self.assertTrue(any(x.endswith('target=/work/source,readonly') for x in grading['argv']))
            self.assertFalse(any('docker.sock' in x for x in grading['argv']))
            self.assertEqual(report['phase'], 'report')

    def test_agentic_and_worker_gates(self):
        with self.assertRaisesRegex(ValueError, 'OpenAI-compatible'):
            run_livebench({'protocol': 'worker'}, {}, [], '/unused', '2026-06-25', '/unused', image='grader', dry_run=True)
        with self.assertRaisesRegex(ValueError, 'without the penalty fields of sampling greedy'):      # upstream sends the requests
            run_livebench({'protocol': 'openai', 'sampling': 'greedy'}, {}, [], '/unused', '2026-06-25', '/unused', image='grader', dry_run=True)
        with self.assertRaisesRegex(ValueError, 'allow-agentic-execution'):
            run_livebench({'protocol': 'openai'}, {'livebench_source': 's', 'livebench_python': 'p'}, ['agentic_coding'],
                          '/unused', '2026-06-25', '/unused', image='grader', dry_run=True)
        with tempfile.TemporaryDirectory() as tmp:
            data,folder=self.data(tmp,'agentic_coding')
            config={'protocol':'openai','endpoint':'http://127.0.0.1:8100/v1/chat/completions',
                    'served_model':'local','max_output_tokens':512}
            plan=run_livebench(config,self.state(tmp),['agentic_coding'],data,'2026-06-25',Path(tmp)/'run',
                               image='grader',allow_agentic=True,dry_run=True)
            self.assertEqual([c['phase'] for c in plan['commands']],['generate','agentic-grade','report'])
            path=folder/'question.jsonl';q=json.loads(path.read_text());q['category']='coding';path.write_text(json.dumps(q)+'\n')
            with self.assertRaisesRegex(ValueError,'category does not match'):
                question_manifest(data,['agentic_coding'],'2026-06-25')

    def test_managed_model_stops_before_grading_and_snapshot_is_copied(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, _ = self.data(tmp)
            self.data(tmp,'math')
            state = self.state(tmp)
            out = Path(tmp) / 'run'
            events = []
            @contextlib.contextmanager
            def backend():
                events.append('start')
                try:
                    yield
                finally:
                    events.append('stop')
            def invocation(argv, **kwargs):
                return SimpleNamespace(stdout=('a' * 40 if 'rev-parse' in argv else '' if 'status' in argv else 'sha256:' + 'b' * 64))
            def execute(argv, **kwargs):
                if argv[:2] == ['docker', 'run']:
                    events.append('grade')
                    bench=argv[argv.index('--bench-name')+1]
                    label=argv[argv.index('--model-display-name')+1]
                    result=out/'source/livebench/data'/bench/'task/model_judgment/ground_truth_judgment.jsonl'
                    result.write_text(json.dumps({'question_id':1,'model':label,'score':0})+'\n')
                elif any(str(x).endswith('gen_api_answer.py') for x in argv):
                    events.append('generate')
                    label=argv[argv.index('--model')+1]
                    local=read_json(out/'source/livebench/model/model_configs'/('llm_eval_'+label+'.yaml'))
                    self.assertEqual(local['api_name'],{'openai':'Case-Sensitive/Local-Model'})
                elif any(str(x).endswith('show_livebench_result.py') for x in argv):
                    bench=argv[argv.index('--bench-name')+1]
                    (out/'source/livebench/df_raw.csv').write_text(bench)
                self.assertFalse(kwargs['shell'])
                return SimpleNamespace(returncode=0)
            config = {'protocol': 'openai', 'endpoint': 'http://127.0.0.1:8100/v1/chat/completions',
                      'served_model': 'Case-Sensitive/Local-Model', 'max_output_tokens': 512}
            with patch('llm_eval.livebench.invoke', side_effect=invocation), patch('llm_eval.livebench.subprocess.run', side_effect=execute):
                run_livebench(config, state, ['coding','math'], data, '2026-06-25', out, image='grader', backend=backend())
            self.assertEqual(events, ['start', 'generate', 'generate','stop', 'grade','grade'])
            self.assertTrue((out / 'source/livebench/data/live_bench/coding/task/test_cases_1.jsonl').exists())
            self.assertEqual(read_json(out / 'livebench-run.json')['status'], 'completed')
            self.assertEqual((out/'reports/coding/df_raw.csv').read_text(),'live_bench/coding')
            self.assertEqual((out/'reports/math/df_raw.csv').read_text(),'live_bench/math')

    def test_zero_exit_codes_without_judgments_are_failed(self):
        with tempfile.TemporaryDirectory() as tmp:
            data,_=self.data(tmp);state=self.state(tmp);out=Path(tmp)/'run'
            config={'protocol':'openai','endpoint':'http://127.0.0.1:8100/v1/chat/completions',
                    'served_model':'local','max_output_tokens':512}
            responses=[SimpleNamespace(stdout='a'*40),SimpleNamespace(stdout=''),SimpleNamespace(stdout='sha256:'+'b'*64)]
            with patch('llm_eval.livebench.invoke',side_effect=responses),patch('llm_eval.livebench.subprocess.run') as run:
                with self.assertRaisesRegex(RuntimeError,'incomplete'):
                    run_livebench(config,state,['coding'],data,'2026-06-25',out,image='grader')
            metadata=read_json(out/'livebench-run.json')
            self.assertEqual(metadata['status'],'failed')
            self.assertEqual(metadata['coverage']['coding']['missing'],1)
            self.assertFalse(any(str(arg).endswith('show_livebench_result.py') for call in run.call_args_list for arg in call.args[0]))

    def test_category_reports_weight_raw_requests_and_keep_benchmark_lanes_separate(self):
        with tempfile.TemporaryDirectory() as tmp:
            for benchmark in ['category-smoke', 'other']:
                folder = Path(tmp) / benchmark
                folder.mkdir()
                write_json(folder / 'metadata.json', {'synthetic': False, 'suite_sha256': 'a',
                           'benchmark': benchmark, 'category': 'coding', 'config':
                           {'model_id': 'x', 'platform': 'p', 'os_id': 'o', 'context_tokens': 4096}})
                rows = [{'task_id': 'a', 'warmup': False, 'status': 'ok', 'elapsed_s': 2, 'quality_pass': True, 'quality_check_applicable': True},
                        {'task_id': 'b', 'warmup': False, 'status': 'error', 'quality_check_applicable': True},
                        {'task_id': 'b', 'warmup': True, 'status': 'ok', 'quality_pass': True}]
                (folder / 'requests.jsonl').write_text('\n'.join(map(json.dumps, rows)))
            records = summarize(tmp, group_by='category')
            self.assertEqual(len(records), 2)
            self.assertTrue(all(r['requests'] == 2 and r['errors'] == 1 and r['smoke_check_pass_rate'] == .5 for r in records))
            write_report(tmp, Path(tmp) / 'report')
            self.assertTrue((Path(tmp) / 'report/category-summary.csv').exists())


if __name__ == '__main__':
    unittest.main()
