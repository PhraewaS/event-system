#!/usr/bin/env python3
"""Read-only Git blob/mode equivalence check; no network, Cloud, DB or subprocess mutation."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ref",default="HEAD")
    p.add_argument("--output",help="Optional JSON result path")
    p.add_argument("--directory",help="Read exported files instead of a Git commit; records no commit identity")
    args=p.parse_args()
    manifest_path=Path(__file__).with_name("runtime-manifest.json")
    data=json.loads(manifest_path.read_text(encoding="utf-8"))
    root=subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip() if not args.directory else args.directory
    ref=subprocess.check_output(["git","rev-parse","--verify",args.ref+"^{commit}"],cwd=root,text=True).strip() if not args.directory else None
    raw=subprocess.check_output(["git","ls-tree","-r","-z",ref],cwd=root) if ref else b""
    actual={}
    for entry in raw.split(b"\0"):
        if not entry: continue
        left,path=entry.split(b"\t",1)
        mode,kind,sha=left.decode().split(" ")
        actual[path.decode()]=(mode,kind,sha)
    if args.directory:
        for row in data["verificationInputs"]:
            f=Path(root)/row["path"]
            if f.is_file():
                contents=f.read_bytes()
                sha=hashlib.sha1(b"blob "+str(len(contents)).encode()+b"\0"+contents).hexdigest()
                actual[row["path"]]=(row["mode"],"blob",sha)
        for prefix in ["client", "server", "tests", "deploy", "scripts", ".github"]:
            for f in (Path(root)/prefix).rglob("*"):
                if f.is_file():
                    relative=f.relative_to(Path(root)).as_posix()
                    if relative not in actual: actual[relative]=("unknown","blob","unexpected")
    def check(rows):
        mismatches=[]
        for row in rows:
            observed=actual.get(row["path"])
            expected=(row["mode"],"blob",row["gitBlobSha1"])
            if observed!=expected:
                mismatches.append({"path":row["path"],"expected":expected,"actual":observed})
        runtime_scope=rows is data["inputs"]
        roots=("client/","server/") if runtime_scope else ("client/","server/","tests/","deploy/","scripts/",".github/")
        expected_paths={row["path"] for row in rows}
        unexpected=sorted(path for path in actual if path.startswith(roots) and path not in expected_paths)
        return {"checked":len(rows),"mismatches":mismatches,"unexpectedInputs":unexpected,"sourceEquivalent":not mismatches and not unexpected}
    result={"reference":args.ref if ref else str(Path(root).resolve()),"resolvedCommit":ref,"fileModesVerified":bool(ref),"sourceCommit":data["sourceCommit"],
            "manifestSha256":hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
            "runtimeInputs":check(data["inputs"]),"verificationInputs":check(data["verificationInputs"]),
            "scope":data["scope"],"notVerified":["binary equivalence","runtime configuration","DB state","human UAT","deployment provenance"]}
    result["sourceEquivalent"]=result["runtimeInputs"]["sourceEquivalent"] and result["verificationInputs"]["sourceEquivalent"]
    text=json.dumps(result,ensure_ascii=False,indent=2)
    print(text)
    if args.output: Path(args.output).write_text(text+"\n",encoding="utf-8")
    return 0 if result["sourceEquivalent"] else 1
if __name__=="__main__": sys.exit(main())
