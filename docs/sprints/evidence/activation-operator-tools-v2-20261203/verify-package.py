import ast,hashlib,json,pathlib,subprocess,sys
P=pathlib.Path(__file__).resolve().parent
for n,h in json.loads((P/'FILE-SHA256.json').read_text()).items():assert hashlib.sha256((P/n).read_bytes()).hexdigest()==h,n
for p in P.rglob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
r=subprocess.run([sys.executable,'-m','unittest','-v','test_restore_policy.py','test_coordination_policy.py'],cwd=P/'activation-tools',capture_output=True,text=True)
assert r.returncode==0,r.stderr
print(r.stderr)
print('File hashes/AST/pure24policytests pass; no Cloud/SQL/approval generated')
