"""Prepare isolated tracked report sources. Does not render or run the product."""
from pathlib import Path
import argparse, hashlib, io, json, os, subprocess, tarfile

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root', required=True, type=Path)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parent
    repo = packet.parents[2]
    receipt = json.loads((packet / 'preview-receipt.json').read_text(encoding='utf-8'))
    patch = packet / 'report-preview.patch'
    if hashlib.sha256(patch.read_bytes()).hexdigest() != receipt['patchSha256']:
        raise ValueError('Patch digest differs from inspected preview')
    destination = args.output_root.resolve()
    if destination.exists():
        raise ValueError('Output root already exists; choose a new isolated directory')
    archive = subprocess.check_output(['git', 'archive', receipt['patchBase']], cwd=repo)
    git_dir = subprocess.check_output(['git', 'rev-parse', '--absolute-git-dir'], cwd=repo, text=True).strip()
    destination.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(destination, filter='data')
    env = dict(os.environ, GIT_DIR=git_dir, GIT_WORK_TREE=str(destination))
    for options in [['--check'], []]:
        subprocess.run(['git', 'apply', *options, str(patch)], cwd=destination, env=env, check=True)
    for name, expected in receipt['previewInputsSha256'].items():
        data = (destination / 'docs/final-delivery' / name).read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError('Prepared source differs: ' + name)
    print(json.dumps({'result': 'PASS', 'patchBase': receipt['patchBase'], 'verifiedFiles': len(receipt['previewInputsSha256']), 'rendered': False, 'outputRoot': str(destination)}))

if __name__ == '__main__':
    main()
