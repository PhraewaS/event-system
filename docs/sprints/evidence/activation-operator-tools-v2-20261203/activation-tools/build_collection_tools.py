"""Static tools are authoritative. This former builder is verification-only after R1/R2."""
import ast,pathlib
B=pathlib.Path(__file__).resolve().parents[1]
for name in ('activation-collect.py','activation-current-channels.py','activation-current-delta.py','activation-assemble.py','activation-retain-review.py'):
    ast.parse((B/name).read_text(encoding='utf-8'))
print('STATIC_TOOLS_SYNTAX_VERIFIED; no regeneration, authorization or live action')
