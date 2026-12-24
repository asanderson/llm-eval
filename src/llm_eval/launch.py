"""Owned backend lifecycle for local benchmark runs."""
from __future__ import annotations

import contextlib
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import signal
import socket
import subprocess
import time

from .adapters import drafts_off, endpoint_parts
from .common import read_json, safe_relative, write_json

# Servers whose command line is parsed by argparse (SGLang and its KTransformers fork), which accepts unambiguous prefixes.
ARGPARSE_PLATFORMS={'sglang','ktransformers'}
# Upstream picks OffloaderV1 first whenever --cpu-offload-gb is above 0, so the group-offload options are silently ignored,
# and nothing guards --enable-paged-experts against it (their combination is undefined upstream).
SGLANG_NEEDS_NO_OFFLOAD=('--offload-group-size','--offload-num-in-group','--offload-prefetch-step','--offload-mode','--enable-paged-experts')
# Readiness routes. SGLang answers /v1/models as soon as its HTTP app is up, before its own warmup generation; /ready is 200
# only once that warmup finished (and a failed warmup ends the server), so a ready SGLang server really can serve.
READINESS_PATHS={'ollama':'/api/tags','sglang':'/ready'}
# llama-server (llama.cpp, ik_llama.cpp) starts with --jinja, so that it renders the chat template of the GGUF itself. Checked
# at llama.cpp 1579b0254527 and ik_llama.cpp 0af42f7cc83f, that is llama.cpp's default but not ik_llama.cpp's, which otherwise
# formats the prompt with its built-in versions of known templates. These options would switch it off or replace the
# template. Both servers read '_' as '-' in a long option and match whole arguments. Both also take options from LLAMA_ARG_*
# environment variables (ik_llama.cpp after its command line), which managed_backend removes, and llama.cpp from config.ini
# files that it reads before both (llama_cpp_config_files): a llama.cpp start is refused while one exists.
LLAMA_SERVER_TEMPLATE_OPTIONS={'--jinja','--no-jinja','--chat-template','--chat-template-file'}
# llama.cpp, checked at 1579b0254527, files the library's INFO messages at verbosity 4 (common_log_get_verbosity maps
# GGML_LOG_LEVEL_INFO to LOG_LEVEL_TRACE), above its default threshold of 3 (LOG_LEVEL_INFO). Started without -lv 4,
# llama-server therefore logs no model-load lines: no "offloaded N/M layers to GPU", no model, KV or compute buffer sizes.
# Hardware fit and model offloading read placement from those lines, so the managed launcher starts llama.cpp with -lv 4.
# ik_llama.cpp prints them at its default. These options would lower the verbosity again or switch the log off.
LLAMA_CPP_LOG_VERBOSITY='4'
LLAMA_CPP_LOG_OPTIONS={'-lv','--verbosity','--log-verbosity','--log-disable'}
# How the options that give an engine a draft model or method begin, with '_' read as '-': LM Studio, vLLM and SGLang
# (--speculative-*), llama-server (--spec-*, --model-draft, and --multi-token-prediction on ik_llama.cpp) and KoboldCpp
# (--draftmodel); and llama-server's short names.
DRAFT_OPTIONS=('--speculative-','--spec-','--model-draft','--draft','--multi-token-prediction')
DRAFT_SHORT_OPTIONS={'-md','-mtp'}

SPLIT_GGUF = re.compile(r'^(?P<stem>.+)-(?P<index>\d{5})-of-(?P<total>\d{5})\.gguf$')


def split_gguf_directory(model_file):
    """The directory `ollama create` must read for a GGUF split into parts, or None for a single file.

    Ollama imports a split GGUF only from a directory that holds all of its parts, so a `FROM` line naming one part
    fails with "has 1 shards, expected N". The parts are imported unchanged, so each keeps its locked SHA-256.
    Ollama reads every GGUF in the directory; one that is not a part of this model would be mixed into the import.
    """
    path = Path(model_file)
    match = SPLIT_GGUF.match(path.name)
    if not match or int(match['total']) < 2:
        return None
    parts = [f"{match['stem']}-{index:05d}-of-{match['total']}.gguf" for index in range(1, int(match['total']) + 1)]
    missing = [name for name in parts if not (path.parent / name).is_file()]
    if missing:
        raise ValueError('launch.model_file is part of a split GGUF; missing next to it: ' + ', '.join(missing))
    others = sorted(p.name for p in path.parent.glob('*.gguf') if p.name not in parts)
    if others:
        raise ValueError('Ollama imports a split GGUF from its directory, which must hold no other GGUF file: ' + ', '.join(others))
    return str(path.parent)


def llama_cpp_config_files():
    """The config.ini files llama.cpp applies to every llama-server start, system-wide first, before its environment and
    command line: common_params_apply_system_config in common/arg.cpp and fs_get_config_directory in common/common.cpp,
    checked at llama.cpp 1579b0254527, which reads the `llama.cpp` folders, and 4aec11771dac: since a6e8ceb47e12
    (2026-12-21) it also reads the `llama` folders, and moves a user file from the old folder to the new one. One can set
    any option, the chat template and the sampling defaults included, and nothing turns them off. ik_llama.cpp reads no
    such file."""
    if os.name=='nt':
        bases=[os.environ.get('PROGRAMDATA'),os.environ.get('APPDATA')]
    else:
        home=os.environ.get('HOME')
        if not home:      # as llama.cpp: the password database, and no user-level file without a home
            import pwd
            with contextlib.suppress(KeyError):home=pwd.getpwuid(os.getuid()).pw_dir
        bases=['/etc',os.environ.get('XDG_CONFIG_HOME') or (home and os.path.join(home,'.config'))]
    return [Path(base,folder,'config.ini') for base in bases if base for folder in ('llama.cpp','llama')]


# Platforms whose server is llama.cpp's llama-server: llama.cpp and ik_llama.cpp, and Ollama 0.40.21, which starts a
# llama-server per model with the environment it inherits and sets the LLAMA_ARG_* variables that server needs itself.
LLAMA_SERVER_PLATFORMS=frozenset({'llama.cpp','ik_llama.cpp','ollama'})


def backend_env(platform, launch_env, base=None):
    """The environment of a managed server: the operator's (or `base`), then the launch's own variables. Inference is local,
    so proxy settings are dropped. For llama-server platforms every inherited LLAMA_ARG_* variable is dropped as well:
    llama-server reads them as options (a chat template, the model, the context; ik_llama.cpp even after its command line),
    and only the launch may set those."""
    env={k:v for k,v in (os.environ if base is None else base).items()
         if k.lower() not in {'http_proxy','https_proxy','all_proxy'}
         and not (platform in LLAMA_SERVER_PLATFORMS and k.upper().startswith('LLAMA_ARG_'))}
    env.update(launch_env)
    return env


def recorded_argv(argv, artifact_root, workdir):
    """A managed command line without local paths: an absolute path inside the artifact root or the work directory becomes
    its relative name there, any other (the engine, the interpreter, a source checkout) its file name alone."""
    roots=[Path(artifact_root).resolve(),Path(workdir).resolve()]
    def plain(value):
        if not Path(value).is_absolute():return value
        path=Path(value).resolve()
        return next((path.relative_to(root).as_posix() for root in roots if path.is_relative_to(root)),path.name)
    def argument(value):
        name,sep,rest=value.partition('=')
        return name+sep+plain(rest) if sep and name.startswith('-') else plain(value)
    return [argument(value) for value in argv]


def launch_spec(config, state, workdir):
    from .core.hardware import limits
    bounds = limits(config)
    platform=config['platform']
    if state['plan']['platform']!=platform or state['plan']['os_id']!=config['os_id']:
        raise ValueError('Installation state does not match the run platform/OS')
    launch=config.get('launch',{})
    url=endpoint_parts(config['endpoint']) if config['protocol']!='worker' else None
    host=url.hostname if url else '127.0.0.1'
    if host!='127.0.0.1':
        raise ValueError('Managed servers use 127.0.0.1; use --server-mode external for another loopback address')
    port=url.port or 80 if url else 8100
    py=state['python']; exe=state.get('executable'); root=Path(config['artifact_root']).resolve()
    def local(name,default=None):
        value=launch.get(name,default)
        if not value:raise ValueError(f'launch.{name} must identify an artifact path')
        p=Path(value)
        p=p.resolve() if p.is_absolute() else safe_relative(root,value)
        if not p.is_relative_to(root) or not p.exists():
            raise ValueError(f'launch.{name} must exist inside the locked artifact root')
        return str(p)
    no_drafts=drafts_off(config,missing=True)      # docs/METHODOLOGY.md: no speculation unless the run records it
    ctx=str(config['context_tokens']); threads=str(launch.get('threads',min(16,bounds['threads']))); layers=str(launch.get('gpu_layers',20))
    if not threads.isdigit() or not 1<=int(threads)<=bounds['threads']:
        raise ValueError('launch.threads exceeds hardware profile capacity')
    if not layers.lstrip('-').isdigit() or not -1<=int(layers)<=999:
        raise ValueError('launch.gpu_layers must be -1 (engine-specific, often all layers) or 0–999')
    env={ 'CUDA_VISIBLE_DEVICES':str(launch.get('gpu',0)), 'OMP_NUM_THREADS':threads,'MKL_NUM_THREADS':threads,
          'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1',
          'HF_HUB_DISABLE_TELEMETRY':'1','DO_NOT_TRACK':'1','VLLM_NO_USAGE_STATS':'1',
          'CPUINFER_CPU_INSTRUCT':'AVX2','CPUINFER_ENABLE_AMX':'OFF','KT_RAWINT4_BACKEND':'avx2','KT_KERNEL_CPU_VARIANT':'avx2'}
    commands=[]; cleanup=[]; cwd=str(workdir)
    if platform in {'accelerate','airllm'}:
        return {'argv':None,'env':env,'cwd':cwd,'prepare':[]}
    if platform in {'llama.cpp','ik_llama.cpp'}:
        found=[str(p) for p in llama_cpp_config_files() if os.path.exists(p)] if platform=='llama.cpp' else []
        if found:
            raise ValueError('llama.cpp applies '+', '.join(found)+' to every llama-server start, before its command line, so it '
                             'could replace the chat template or the sampling defaults: move it away for a managed run')
        argv=[exe,'-m',local('model_file'),'--host',host,'--port',str(port),'-c',ctx,'-ngl',layers,
              '-t',threads,'--parallel','1','--alias',config['served_model'],'--jinja']
        if platform=='llama.cpp':
            argv+=['-lv',LLAMA_CPP_LOG_VERBOSITY]      # its model-load lines (LLAMA_CPP_LOG_OPTIONS)
    elif platform=='koboldcpp':
        argv=[exe,'--model',local('model_file'),'--host',host,'--port',str(port),'--contextsize',ctx,
              '--gpulayers',layers,'--threads',threads,'--usecublas','--skiplauncher']
    elif platform=='ollama':
        env.update(OLLAMA_HOST=f'{host}:{port}',OLLAMA_NO_CLOUD='1',OLLAMA_NUM_PARALLEL='1',
                   OLLAMA_MAX_LOADED_MODELS='1',OLLAMA_MODELS=str(Path(state['plan']['prefix'])/'ollama-models'))
        model_file=local('model_file')
        # A split GGUF is imported from the directory of its parts. JSON quoting also handles backslashes and spaces in Windows paths.
        modelfile='FROM '+json.dumps(split_gguf_directory(model_file) or model_file)+'\nPARAMETER num_ctx '+ctx+'\nPARAMETER num_gpu '+layers+'\nPARAMETER num_thread '+threads+'\n'
        commands=[{'file':str(Path(workdir)/'Modelfile'),'content':modelfile,
                   'argv':[exe,'create',config['served_model'],'-f',str(Path(workdir)/'Modelfile')]}]
        argv=[exe,'serve']
    elif platform=='vllm':
        argv=[py,'-m','vllm.entrypoints.openai.api_server','--model',local('model_dir','.'),
              '--served-model-name',config['served_model'],'--host',host,'--port',str(port),
              '--max-model-len',ctx,'--max-num-seqs','1','--gpu-memory-utilization',str(config['gpu_budget_gib']/bounds['gpu_total_gib']),
              '--cpu-offload-gb',str(launch.get('cpu_offload_gb',32))]
        if config.get('reviewed_model_code'):argv.append('--trust-remote-code')
    elif platform=='sglang':
        # Upstream SGLang, not the sglang-kt fork below. A --cpu-offload-gb above 0 selects upstream's OffloaderV1: it parks
        # that many GiB (value x 1024**3 bytes) of decoder-layer parameters in pinned host memory whether or not the model
        # fits in VRAM, and copies them to the GPU on every forward. 0, upstream's default, keeps every weight on the GPU.
        offload=launch.get('cpu_offload_gb',0)
        if isinstance(offload,bool) or not isinstance(offload,int) or offload<0:
            raise ValueError('launch.cpu_offload_gb must be a non-negative integer for SGLang')
        argv=[py,'-m','sglang.launch_server','--model-path',local('model_dir','.'),
              '--served-model-name',config['served_model'],'--host',host,'--port',str(port),
              '--context-length',ctx,'--max-running-requests','1',
              '--mem-fraction-static',str(config['gpu_budget_gib']/bounds['gpu_total_gib']),
              '--cpu-offload-gb',str(offload)]
        if config.get('reviewed_model_code'):argv.append('--trust-remote-code')
    elif platform=='ktransformers':
        method=launch.get('kt_method')
        if method not in {'BF16','FP8','GPTQ_INT4','RAWINT4','LLAMAFILE'}:
            raise ValueError('Select an AVX2-compatible launch.kt_method and matching artifact representation')
        argv=[py,'-m','sglang.launch_server','--model',local('model_dir','.'),
              '--kt-weight-path',local('kt_weight_path','.'),'--kt-method',method,'--kt-cpuinfer',threads,
              '--kt-threadpool-count','1','--kt-num-gpu-experts',str(launch.get('gpu_experts',2)),
              '--host',host,'--port',str(port),'--served-model-name',config['served_model'],
              '--context-length',ctx,'--max-running-requests','1','--mem-fraction-static',str(config['gpu_budget_gib']/bounds['gpu_total_gib']),
              '--attention-backend',launch.get('attention_backend','triton'),'--disable-shared-experts-fusion']
        if config.get('reviewed_model_code'):argv.append('--trust-remote-code')
    elif platform=='strata':
        engine_config=local('strata_config')
        prepared=read_json(engine_config)
        # Upstream configs can select an executable: only use this installation's verified build.
        if Path(prepared.get('exe','')).resolve()!=Path(exe).resolve():
            raise ValueError('Strata config.exe must point to the executable in installation state')
        if not config.get('reviewed_strata_config'):
            raise ValueError('Review prepared Strata engine arguments and set reviewed_strata_config=true')
        # Upstream defaults --engine to its scripted mock engine, which answers without loading the model.
        argv=[py,str(Path(state['source'])/'serve/server.py'),'--engine','strata','--config',engine_config,'--host',host,'--port',str(port)]
        if config.get('api_key_env'):
            key=os.environ.get(config['api_key_env'])
            if not key:raise ValueError('Strata API key environment variable is unset')
    elif platform=='lmstudio':
        from .lmstudio import IMPORT_MODES, gpu_offload
        gpu=gpu_offload(launch.get('gpu_offload','0.5'))
        mode=launch.get('import_mode','hard-link' if os.name=='nt' else 'symbolic-link')
        if mode not in IMPORT_MODES:raise ValueError('launch.import_mode must be symbolic-link, hard-link or copy')
        model_file=local('model_file')
        relative=Path(model_file).relative_to(root).as_posix()
        lock_path=Path(config.get('artifact_lock','') or '')
        lock=read_json(lock_path) if lock_path.is_file() else {}
        # Content-addressed import path: the locked file hash when available, else the artifact-relative path.
        sha=next((f.get('sha256') for f in lock.get('files',[]) if f.get('path')==relative),None)
        artifact_id=(sha or hashlib.sha256(relative.encode()).hexdigest())[:12]
        state_file=str(Path(workdir)/'lmstudio-supervisor.json')
        argv=[py,'-m','llm_eval.lmstudio','serve','--lms',exe,'--model-file',model_file,'--artifact-id',artifact_id,
              '--identifier',config['served_model'],'--port',str(port),'--context-length',ctx,'--gpu',gpu,
              '--import-mode',mode,'--state',state_file,'--load-timeout',str(config.get('load_timeout_s',900))]
        expected=state.get('plan',{}).get('recipe',{}).get('version')
        if expected:argv+=['--expected-version',expected]
        if not no_drafts:argv.append('--keep-drafts')      # the supervisor switches LM Studio's own drafts off otherwise
        cleanup=[[py,'-m','llm_eval.lmstudio','cleanup','--lms',exe,'--state',state_file]]
    else:raise ValueError('No launch recipe for platform')
    extra=launch.get('extra_args',[])
    if not isinstance(extra,list) or any(not isinstance(v,str) or '\x00' in v for v in extra):
        raise ValueError('launch.extra_args must be a JSON array of strings')
    protected={'--host','--port','--listen','--bind','--model','--model-path','--model_path','-m',
               '--served-model-name','--alias','--api-key','--api_key','--trust-remote-code','--config','--script',
               '--mcp-config','--before-load','--open','--websearch','--identifier','--context-length','--bind',
               '--ttl','--lms','--state','--artifact-id','--expected-version','--import-mode','--keep-drafts','--with-projector','--engine',
               # Set from launch options of the SGLang and vLLM recipes; a later duplicate would win and break the recorded
               # configuration (one request at a time, the GPU budget, the offload amount). The last one deletes the checkpoint.
               '--cpu-offload-gb','--max-running-requests','--mem-fraction-static','--delete-ckpt-after-loading'}
    names=[v.split('=',1)[0] for v in extra]
    if any(n in protected for n in names):
        raise ValueError('Extra engine arguments cannot override controlled model, network, or execution options')
    if no_drafts and any(n in DRAFT_SHORT_OPTIONS or n.replace('_','-').startswith(DRAFT_OPTIONS) for n in names):
        raise ValueError('Extra engine arguments cannot turn on speculative decoding that the run does not record: describe the '
                         'setting in speculative_decoding first')
    if platform in {'llama.cpp','ik_llama.cpp'} and any(n.replace('_','-') in LLAMA_SERVER_TEMPLATE_OPTIONS for n in names):
        raise ValueError("Extra engine arguments cannot override the chat template: llama-server runs with --jinja and the GGUF's own template")
    if platform=='llama.cpp' and any(n.replace('_','-') in LLAMA_CPP_LOG_OPTIONS for n in names):
        raise ValueError('Extra engine arguments cannot lower the log verbosity of llama.cpp: it runs with -lv 4, which logs the '
                         'model-load lines that placement is read from')
    if platform in ARGPARSE_PLATFORMS:
        # These servers parse with argparse, which accepts any unambiguous prefix of a long option and lets the last
        # occurrence win ('--trust-remote' is '--trust-remote-code', '--context-len 32768' replaces the context).
        flags=[n.replace('_','-') for n in names if n.startswith('--')]
        controlled={p.replace('_','-') for p in protected if p.startswith('--')}
        if any(f in controlled or any(p.startswith(f) for p in controlled) for f in flags):
            raise ValueError('Extra engine arguments cannot override or abbreviate controlled model, network, or execution options')
        if platform=='sglang':
            # Upstream SGLang has its own --kt-* options for KTransformers hybrid execution: that is the ktransformers platform.
            if any(f.startswith('--kt') for f in flags):
                raise ValueError('SGLang --kt-* options select KTransformers hybrid execution; use the ktransformers platform')
            if offload>0 and any(c.startswith(f) for f in flags for c in SGLANG_NEEDS_NO_OFFLOAD):
                raise ValueError('SGLang --offload-* group options and --enable-paged-experts only take effect (or are only '
                                 'defined) with launch.cpu_offload_gb set to 0')
    argv.extend(extra)
    return {'argv':argv,'cwd':cwd,'env':env,'prepare':commands,'cleanup':cleanup,'port':port}


def stop_owned(process):
    try:
        if os.name=='nt':
            if process.poll() is not None:return
            import psutil
            parent=psutil.Process(process.pid)
            children=parent.children(recursive=True)
            for child in children:child.terminate()
            parent.terminate()
            _,alive=psutil.wait_procs([parent,*children],timeout=5)
            for p in alive:p.kill()
        else:
            os.killpg(process.pid,signal.SIGTERM)
            try:process.wait(timeout=5)
            except subprocess.TimeoutExpired:pass
            # The parent can exit before its children; close the owned group too.
            try:os.killpg(process.pid,signal.SIGKILL)
            except ProcessLookupError:pass
        process.wait(timeout=10)
    except ProcessLookupError:pass


def wait_port(process, port, timeout, readiness_path='/v1/models', headers=None):
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        if process.poll() is not None:raise RuntimeError('Backend exited during startup; inspect its local log')
        connection=http.client.HTTPConnection('127.0.0.1',port,timeout=1)
        try:
            connection.request('GET',readiness_path,headers=headers or {})
            response=connection.getresponse()
            response.read(1024*1024)
            if response.status==200:return
        except (OSError,http.client.HTTPException):pass
        finally:connection.close()
        time.sleep(.25)
    raise TimeoutError('Backend startup deadline exceeded')


@contextlib.contextmanager
def managed_backend(config, state, workdir):
    workdir=Path(workdir);workdir.mkdir(parents=True,exist_ok=True)
    spec=launch_spec(config,state,workdir)
    if spec['argv'] is None:
        config['worker_python']=state['python']
        yield
        return
    with socket.socket() as check:
        if check.connect_ex(('127.0.0.1',spec['port']))==0:
            raise ValueError('Selected port is already in use; stop that server or choose another port')
    env=backend_env(config['platform'],spec['env'])
    if config['platform']=='strata' and config.get('api_key_env'):
        env['STRATA_API_KEY']=os.environ[config['api_key_env']]
    # How the server was started, beside its log; local paths are reduced to names.
    write_json(workdir/'launch.json',{'argv':recorded_argv(spec['argv'],config['artifact_root'],workdir)})
    process=None
    with (workdir/'backend.log').open('w',encoding='utf-8') as log:
        try:
            process=subprocess.Popen(spec['argv'],cwd=spec['cwd'],env=env,stdout=log,stderr=subprocess.STDOUT,
                                     start_new_session=os.name!='nt',shell=False)
            config['backend_pid']=process.pid
            key=os.environ.get(config.get('api_key_env',''))
            wait_port(process,spec['port'],config.get('load_timeout_s',900),
                      READINESS_PATHS.get(config['platform'],'/v1/models'),
                      {'Authorization':'Bearer '+key} if key else {})
            for action in spec['prepare']:
                Path(action['file']).write_text(action['content'],encoding='utf-8')
                subprocess.run(action['argv'],env=env,check=True,stdout=log,stderr=subprocess.STDOUT,
                               timeout=config.get('load_timeout_s',900),shell=False)
            if config['platform']=='lmstudio':
                # The engine runs in the detached daemon the supervisor started; sample that process tree.
                supervisor=read_json(workdir/'lmstudio-supervisor.json')
                if supervisor.get('daemon_pid'):config['backend_pid']=supervisor['daemon_pid']
            yield
        finally:
            if process is not None:stop_owned(process)
            for action in spec.get('cleanup',[]):
                # Releases detached engine state (e.g. an LM Studio daemon) that terminating the owned process cannot.
                try:subprocess.run(action,env=env,check=False,stdout=log,stderr=subprocess.STDOUT,timeout=600,shell=False)
                except (OSError,subprocess.TimeoutExpired):pass
