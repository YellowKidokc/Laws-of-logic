"""Check ZIP contents and reproduce the reference receipts without dependencies."""
from hashlib import sha256
from pathlib import Path
import subprocess, sys

root=Path(__file__).resolve().parent
ref=root/'01_Foundational_Logic'/'reference'
manifest=root/'SHA256SUMS.txt'
entries=[]
for line in manifest.read_text(encoding='utf8').splitlines():
    expected, filename=line.split('  ',1)
    p=(root/filename).resolve()
    if not p.is_relative_to(root): raise SystemExit('unexpected path outside pack')
    if sha256(p.read_bytes()).hexdigest()!=expected:
        raise SystemExit(f'Checksum mismatch: {filename}')
    entries.append(filename)
print(f'SHA-256 checked: {len(entries)} files',flush=True)
for base in (root,ref):
    subprocess.run([sys.executable,'-B','-m','unittest','discover','-v'],
                   env={**__import__('os').environ,'PYTHONDONTWRITEBYTECODE':'1'},
                   cwd=base,check=True)
for base, script,receipt in ((root,'run_atlas.py','eleven_sections.json'),(ref,'run_logic.py','reference_logic.json')):
    got=subprocess.check_output([sys.executable,'-B',script],cwd=base)
    if got.replace(b'\r\n',b'\n')!=(root/'receipts'/receipt).read_bytes().replace(b'\r\n',b'\n'):
        raise SystemExit(f'Unexpected demo output: {receipt}')
print('Both demo receipts reproduced.',flush=True)
