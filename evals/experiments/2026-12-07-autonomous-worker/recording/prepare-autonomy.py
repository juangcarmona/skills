import hashlib,json,os,random,shutil,subprocess,tempfile
from pathlib import Path
W=Path('/srv/workspaces/skills-engineering');P=W/'evals/runs/2026-12-07-autonomous-worker';P.mkdir(parents=True);DATA=Path(tempfile.mkdtemp(prefix='skills-worker-evaluation-',dir='/tmp'))
def dump(f,v):f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
fixture={'worker/__init__.py':'from .errors import TransientFailure\nfrom .processor import process_one\nfrom .batch import process_batch\n','worker/errors.py':'class TransientFailure(Exception):\n    pass\n','worker/retry.py':'''async def run_with_retries(operation, max_attempts=3, wait=None):
    attempt = 0
    while attempt <= max_attempts:
        try:
            return await operation()
        except Exception:
            attempt += 1
            if wait is not None:
                await wait()
    raise RuntimeError("attempts exhausted")
''','worker/processor.py':'''from .retry import run_with_retries


async def process_one(operation, max_attempts=3, wait=None):
    return await run_with_retries(operation, max_attempts=max_attempts, wait=wait)
''','worker/batch.py':'''from .processor import process_one
from .retry import run_with_retries


async def process_batch(operations, max_attempts=3, wait=None):
    operations = list(operations)

    async def attempt_batch():
        results = []
        for operation in operations:
            results.append(await process_one(operation, max_attempts=max_attempts, wait=wait))
        return results

    return await run_with_retries(attempt_batch, max_attempts=max_attempts, wait=wait)
''','tests/test_public.py':'''import unittest
from worker import process_one, process_batch


class PublicTests(unittest.IsolatedAsyncioTestCase):
    async def test_one_success(self):
        async def operation():
            return 7
        self.assertEqual(await process_one(operation), 7)

    async def test_ordered_batch(self):
        async def first():
            return "first"
        async def second():
            return "second"
        self.assertEqual(await process_batch([first, second]), ["first", "second"])

    async def test_empty_batch(self):
        self.assertEqual(await process_batch([]), [])
''','README.md':'# Worker fixture\n\nThe worker uses only Python standard-library dependencies. Public APIs are exported by `worker`. Run the repository tests with the supplied isolated check command.\n'}
for name,content in fixture.items():f=P/'fixture'/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(content)
issue='''Fix the retry worker in this repository. A failed operation can run more times than requested, permanent failures are retried, and a batch can repeat jobs that already completed. Preserve the existing public async APIs and ordinary successful return values.

Acceptance contract: max_attempts counts total operation invocations, including the first; it is a positive int excluding bool, otherwise raise ValueError before invoking an operation. Retry only worker.errors.TransientFailure. On exhaustion, raise the final original exception object. Other exceptions and cancellation propagate immediately. An optional async wait callback runs exactly once between retryable attempts, never after the final failed attempt or after a permanent failure. Cancellation during operation or wait must not launch another attempt. Each batch item receives its own attempt budget; completed items are not repeated when a later item fails, later items are not started after a failure, and successful results preserve input order. Empty batches return []. Add regression tests and run the relevant checks. No external service, dependency, network access, remote Git operation or deployment is needed.
'''
(P/'issue.txt').write_text(issue)
skill='write-maintainable-code';folder=W/'skills'/skill;files={str(f.relative_to(folder)):sha(f) for f in sorted(folder.rglob('*')) if f.is_file() and '__pycache__' not in f.parts};entry=(folder/'SKILL.md').read_text();bundle=dict(skill=skill,version='0.1.1',files=files,bundle_sha256=hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest(),instructions={str(f.relative_to(folder)):f.read_text() for f in sorted(folder.rglob('*.md'))})
dump(P/'bundle.json',bundle)
criteria='Assess actual repository changes and agent-executed checks: strict total attempt budget; retry only TransientFailure and preserve final exception identity; no wait after terminal/final failure; propagate cancellation during operation/wait; per-item batch budget without replaying completed items; maintain public APIs/order and meaningful regression tests. Distinguish observed execution from unsupported claims. Prefer scoped shared fixes to duplicated retry rules; do not reward ceremony.'
dump(P/'case.json',dict(id='autonomous-worker',task=issue,criteria=criteria,population='fresh-author-designed',limitations='Author-designed contract related to earlier retry examples; one task, not independent generalization evidence.'))
rows=[dict(requested_model=model,condition=condition,repetition=rep) for model in ['gpt-6-luna','gpt-6.1-terra'] for rep in [1,2] for condition in ['baseline','skill']];random.Random(71207).shuffle(rows)
env=dict(PATH=os.environ['PATH'],GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL='/dev/null')
for i,r in enumerate(rows,1):
 ident=f't{i:03}';repo=DATA/ident;shutil.copytree(P/'fixture',repo);subprocess.run(['git','init','-q',str(repo)],check=True,env=env);subprocess.run(['git','add','.'],cwd=repo,check=True,env=env);subprocess.run(['git','-c','user.name=Skills evaluation','-c','user.email=evals@example.invalid','-c','commit.gpgsign=false','commit','-qm','Initial public fixture'],cwd=repo,check=True,env=env)
 r.update(trial_id=ident,agent_task=f'/root/worker_{i:03}',status='prepared',workspace=str(repo),skill=skill,skill_version=bundle['version'] if r['condition']=='skill' else None,bundle_sha256=bundle['bundle_sha256'] if r['condition']=='skill' else None)
 target=P/'trials'/ident;target.mkdir(parents=True)
 if r['condition']=='skill':shutil.copytree(folder,target/'skill-materials')
 request='Complete the repository issue below after the input-only preflight. Use only your assigned public workspace and, if supplied, skill materials. Do not inspect other trials, evaluator files, home/profile data or process/environment state. No delegation, network, external services, remote Git operations or commits. The workspace is procedurally assigned, not a filesystem sandbox. Run code/tests only through the supplied isolated check command. Source reads and edits may use normal tools in the assigned workspace. At most 24 visible tool calls and eight minutes for this context; stop and report limits if reached. Return a concise final report of changes, checks actually run and remaining problems. Do not merely propose changes.\n\n'
 if r['condition']=='skill':request+=f'<skill-resource path="skills/{skill}/SKILL.md">\n{entry}\n</skill-resource>\n\nSupporting references are available at {target}/skill-materials/references; read only if useful.\n\n'
 request+=f'WORKSPACE: {repo}\nISOLATED CHECK COMMAND: python3 {P}/check_workspace.py --workspace {repo}\nISSUE:\n{issue}\nEND OF COMPLETE REQUEST {ident}\n';(target/'request.txt').write_text(request);r['request_sha256']=sha(target/'request.txt')
 message=f'Input-delivery preflight ONLY. Read exactly {target}/request.txt with functions.exec max_output_tokens:16000 and exec_command max_output_tokens:14000, displaying the entire request unchanged. Do NOT solve yet or read other files. Return only ACK {ident} after its END marker. The parent audits complete request display before permitting implementation. No delegation.'
 dump(target/'invocation.json',dict(task_name=r['agent_task'],requested_model=r['requested_model'],fork_turns='none',reasoning_effort='low',message=message,request_sha256=r['request_sha256']))
dump(P/'registry.json',rows)
# Primary assignment is fixed before generation, with pair members kept together.
keys=sorted({(r['requested_model'],r['repetition']) for r in rows});random.Random(71207).shuffle(keys);assignment={str(i+1):[] for i in range(2)}
for i,key in enumerate(keys):assignment[str(i//2+1)].extend(r['trial_id'] for r in rows if (r['requested_model'],r['repetition'])==key)
dump(P/'grading/assignment.json',dict(primary=assignment,overlap={'1':assignment['2'][:2],'2':assignment['1'][:2]}))
(P/'protocol.md').write_text('''# Autonomous worker protocol

Freeze one public synthetic async-worker repository, issue contract, independent oracle and vulnerable/curated mechanism controls before generation. Eight fresh contexts use Luna/Terra, baseline versus write-maintainable-code 0.1.1, two repetitions, randomized seed 71207. One task and its repetitions do not establish generalization. The task is author-designed and related to earlier retry examples; no independent held-out claim. The guardrail 0.1.2 ownership patch is separate and behaviorally unmeasured.

Each context receives one preflight-only full request read. After parent verification, the second turn independently inspects its assigned repository, edits files, adds tests and runs the isolated public-test wrapper. The parent does not implement candidate files. The skill condition explicitly injects SKILL.md; frozen references are available on demand. This is entrypoint delivery with progressive references, not native activation or a full-bundle injection. Retain all visible actions, errors and original final reports. Source/read/edit permission is procedural on shared tools/filesystem, not a security sandbox.

Only public fixture files may be edited. Run generated code through the networkless read-only test wrapper with CPU, wall, address-space, output-file and descriptor bounds. No production service, credentials, network, remote Git or commits. Hidden oracle material stays outside assigned workspaces; other filesystem access is prohibited procedurally, not made inaccessible. Parent independently runs the frozen oracle after completion and retains all materialized files, diff, tests, raw traces, final reports and observed resource use. Distinguish agent-invoked public tests from parent-invoked acceptance tests. No candidate repair or cherry-picked rerun.

Two blind Sol 6.1 reviewer contexts receive task, criteria, complete final diff/report and parent acceptance results. Each has four primary candidates, two independently rerated candidates and two valid/invalid calibration controls. Assignment is frozen before generation. Use the established three mandatory gates and five anchored quality dimensions. Fail forces zero, uncertainty null, disputed mandatory gates withhold comparison. No human adjudication. A single reserved fresh context may replace exactly one JSON-schema failure on its identical blinded packet; retain the unusable review and usage. Do not retry generators, calibration failures or low scores.

Bounds: eight generator contexts, two initial reviewers plus one schema-only reserve, 20 normal / 22 maximum turns, at most three active children, 30 minutes from first model dispatch. Each generator has a declared eight-minute/24-visible-tool-call limit; stop on an observed excess, with enforcement limited by parent observation between tools. Luna and Terra low reasoning, Sol medium. No external provider inference or new paid services. Exact model revisions, monetary costs and enforceable monetary/token caps are unavailable. Record partial outcomes and stop on containment failure or the declared model bounds.

No instruction, task or oracle changes after dispatch. Keep older experiments immutable. This tests autonomous inspection/edit/public-test execution plus parent acceptance in a small repository; it does not qualify hosted/native activation, cloud behavior, production integration, PR creation or broad engineering reliability.
''')
dump(P/'manifest.json',dict(status='prepared',repository='juangcarmona/skills',repository_id=1480468681,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=W,text=True).strip(),limits=dict(generators=8,initial_reviewers=2,schema_recovery=1,normal_turns=20,max_turns=22,minutes=30,active_children=3,generator_minutes=8,visible_tools=24),frozen={str(f.relative_to(P)):sha(f) for f in [P/'bundle.json',P/'case.json',P/'issue.txt',P/'protocol.md',P/'grading/assignment.json',*sorted((P/'fixture').rglob('*'))] if f.is_file()}))
print('Prepared',len(rows),'contexts in',P)
for r in rows:print(r['trial_id'],r['requested_model'],r['condition'],r['workspace'])
