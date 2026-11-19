from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import shutil
import subprocess
import tempfile
import json

source = Path(__file__).resolve().parents[1]
test = Path(tempfile.mkdtemp(prefix='coora-memory-check-'))

def run(cwd, *args, check=True):
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    if check and result.returncode:
        raise AssertionError((args, result.stdout, result.stderr))
    return result

bare = test / 'remote.git'
run(test, 'git', 'init', '--bare', '--initial-branch=main', str(bare))
seed = test / 'seed'
shutil.copytree(source, seed, ignore=shutil.ignore_patterns('.git', '.obsidian'))
run(seed, 'git', 'init', '-b', 'main')
run(seed, 'git', 'config', 'user.name', 'Coora Local Verification')
run(seed, 'git', 'config', 'user.email', 'verification@example.invalid')
run(seed, 'git', 'add', '--all')
run(seed, 'git', 'commit', '-m', 'test seed')
run(seed, 'git', 'remote', 'add', 'origin', str(bare))
run(seed, 'git', 'push', '-u', 'origin', 'main')
rejected = run(seed, 'python3', 'tools/new_memory.py', '--area', 'frontend', '--title', 'should reject main', check=False)
assert rejected.returncode != 0
writers = {}
for area in ['frontend', 'backend']:
    clone = test / ('clone-' + area)
    run(test, 'git', 'clone', str(bare), str(clone))
    run(clone, 'git', 'config', 'user.name', 'Coora Local Verification')
    run(clone, 'git', 'config', 'user.email', 'verification@example.invalid')
    wt = test / ('writer-' + area)
    run(clone, 'git', 'worktree', 'add', str(wt), '-b', 'memory/' + area + '/verification', 'origin/main')
    writers[area] = wt

def create(item):
    area, number = item
    return run(writers[area], 'python3', 'tools/new_memory.py', '--area', area,
               '--title', 'Concurrent handoff ' + str(number)).stdout.strip()

with ThreadPoolExecutor(max_workers=8) as pool:
    paths = list(pool.map(create, [(a, i) for a in writers for i in range(8)]))
assert len(set(paths)) == 16
for area, wt in writers.items():
    assert len(list((wt/'Memori'/area).glob('*-concurrent-handoff-*.md'))) == 8
    run(wt, 'python3', 'tools/check_vault.py')
    run(wt, 'git', 'add', 'Memori/' + area)
    run(wt, 'git', 'commit', '-m', 'test ' + area + ' memory')
run(writers['frontend'], 'git', 'push', 'origin', 'HEAD:main')
behind = run(writers['backend'], 'git', 'push', 'origin', 'HEAD:main', check=False)
assert behind.returncode != 0, 'Stale push should be rejected'
run(writers['backend'], 'git', 'fetch', 'origin')
run(writers['backend'], 'git', 'rebase', 'origin/main')
run(writers['backend'], 'git', 'push', 'origin', 'HEAD:main')
verify = test / 'verify'
run(test, 'git', 'clone', str(bare), str(verify))
all_notes = list((verify/'Memori').glob('*/*-concurrent-handoff-*.md'))
assert len(all_notes) == 16, len(all_notes)
run(verify, 'python3', 'tools/check_vault.py')
# Conflict semantics must stop rather than silently overwrite shared content.
clashes = {}
for lane in ['a', 'b']:
    clone = test / ('conflict-' + lane)
    run(test, 'git', 'clone', str(bare), str(clone))
    run(clone, 'git', 'config', 'user.name', 'Coora Local Verification')
    run(clone, 'git', 'config', 'user.email', 'verification@example.invalid')
    p = clone/'PRD.md'
    p.write_text(p.read_text().replace('# PRD — Coora Student Space', '# PRD — conflict writer ' + lane, 1))
    run(clone, 'git', 'add', 'PRD.md')
    run(clone, 'git', 'commit', '-m', 'test semantic conflict ' + lane)
    clashes[lane] = clone
run(clashes['a'], 'git', 'push', 'origin', 'main')
run(clashes['b'], 'git', 'fetch', 'origin')
conflict = run(clashes['b'], 'git', 'rebase', 'origin/main', check=False)
assert conflict.returncode != 0
assert '<<<<<<<' in (clashes['b']/'PRD.md').read_text()
report = {
    'test_root': str(test),
    'notes_created_concurrently': 16,
    'notes_after_sync': len(all_notes),
    'main_write_rejected': True,
    'stale_push_rejected': True,
    'independent_notes_rebased_without_loss': True,
    'same_file_conflict_stopped': True,
}
(test / 'test-report.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
