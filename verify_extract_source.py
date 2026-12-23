"""DRAFT: GitHub Actions-friendly offline verification and extraction.
Run only after reviewing the exact ZIP and whitelist in a trusted checkout.
This script neither publishes nor commits files. Use a fresh staging directory.
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, stat, zipfile
from pathlib import Path, PurePosixPath

EXPECTED_ZIP_SHA256 = "ea55483ff371e16ffd4748f88e15151e0e2a307943a865b2b050450561c4fa0c"
EXPECTED_ZIP_BYTES = 359101
EXPECTED_FILES = 164
EXPECTED_UNCOMPRESSED = 882179
ALLOWED_TOP = frozenset({"BUILD.txt","DEPENDENCIES.md","DEPENDENCY-SOURCES.json","DISTRIBUTION.md","LICENSE","NOTICE.txt","README.md","Windows使用说明.txt","app","build-manifest.json","open-source","requirements-win-lock.txt","third-party-licenses","构建验证.json"})
FORBIDDEN_SUFFIX = (".exe",".dll",".whl",".zip",".gz",".a",".7z",".pyc",".pyd",".so",".dylib")
def sha(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def valid(n):
    p=PurePosixPath(n)
    return (bool(n) and not p.is_absolute() and p.as_posix()==n and
            n.split("/")[0] in ALLOWED_TOP and
            not any(s in ("",".","..") or s.startswith(".") or
                    s.endswith((" ",".")) or re.fullmatch(r"(?i)(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?",s)
                    for s in p.parts) and
            not any(c in n for c in ("\\",":","\0","\r","\n")) and
            not n.casefold().endswith(FORBIDDEN_SUFFIX))
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("archive",type=Path)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("fresh_output",type=Path)
    a=parser.parse_args()
    if a.archive.stat().st_size!=EXPECTED_ZIP_BYTES or sha(a.archive)!=EXPECTED_ZIP_SHA256:
        raise SystemExit("archive does not match independently pinned SHA")
    if a.fresh_output.exists() or a.fresh_output.is_symlink():
        raise SystemExit("output must be an unused staging directory")
    m=json.loads(a.manifest.read_text(encoding="utf-8"))
    allow=m["files"]
    if (m["archive_sha256"]!=EXPECTED_ZIP_SHA256 or m["archive_bytes"]!=EXPECTED_ZIP_BYTES or
        len(allow)!=EXPECTED_FILES or m["total_uncompressed_bytes"]!=EXPECTED_UNCOMPRESSED):
        raise SystemExit("manifest count or identity mismatch")
    seen=set();fold=set();validated={}
    with zipfile.ZipFile(a.archive) as z:
        for i in z.infolist():
            n=i.filename
            if (not valid(n) or n not in allow or n in seen or n.casefold() in fold or
                i.is_dir() or (i.external_attr>>16)&0o170000!=stat.S_IFREG or
                i.flag_bits&1 or i.file_size!=allow[n]["bytes"] or
                i.file_size>1024*1024):
                raise SystemExit("unexpected or unsafe member: "+repr(n))
            seen.add(n);fold.add(n.casefold())
            data=z.read(i) # includes standard ZIP CRC verification
            if hashlib.sha256(data).hexdigest()!=allow[n]["sha256"]:
                raise SystemExit("member SHA mismatch")
            validated[n]=data
    if seen!=set(allow) or sum(map(len,validated.values()))!=EXPECTED_UNCOMPRESSED:
        raise SystemExit("missing member or total size mismatch")
    if a.fresh_output.exists() or a.fresh_output.is_symlink():
        raise SystemExit("output appeared during verification")
    a.fresh_output.mkdir(parents=False)
    for n,data in validated.items():
        dest=a.fresh_output.joinpath(*PurePosixPath(n).parts)
        dest.parent.mkdir(parents=True,exist_ok=True)
        if dest.parent.is_symlink() or not dest.resolve().is_relative_to(a.fresh_output.resolve()):
            raise SystemExit("unsafe output path")
        with dest.open("xb") as f:f.write(data)
    print(f"Verified {EXPECTED_FILES} allowlisted source files in a fresh staging tree.")
if __name__=="__main__":main()
