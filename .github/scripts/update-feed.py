#!/usr/bin/env python3
"""Regenerate feed/ from packages/*.ipk (skips *-test.ipk)."""
import gzip, hashlib, io, os, shutil, tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PKG = os.path.join(ROOT, "packages")
FEED = os.path.join(ROOT, "feed")

def read_control(path):
    with open(path, "rb") as f:
        data = f.read()
    assert data[:8] == b"!<arch>\n", path
    off = 8
    while off < len(data):
        header = data[off:off+60]
        name = header[:16].decode().strip().rstrip("/")
        size = int(header[48:58].decode().strip())
        body = data[off+60:off+60+size]
        if name.startswith("control.tar"):
            tf = tarfile.open(fileobj=io.BytesIO(body))
            for m in tf.getmembers():
                if m.name.endswith("control"):
                    return tf.extractfile(m).read().decode()
        off += 60 + size + (size % 2)
    raise SystemExit(f"no control in {path}")

os.makedirs(FEED, exist_ok=True)
for old in os.listdir(FEED):
    if old.endswith(".ipk"):
        os.remove(os.path.join(FEED, old))

entries = []
for fn in sorted(os.listdir(PKG)):
    if not fn.endswith(".ipk") or fn.endswith("-test.ipk"):
        continue
    src = os.path.join(PKG, fn)
    control = read_control(src).strip()
    fields = dict(l.split(": ", 1) for l in control.splitlines() if ": " in l)
    dest_name = f"{fields['Package']}_{fields['Version']}_{fields.get('Architecture','all')}.ipk"
    dest = os.path.join(FEED, dest_name)
    shutil.copyfile(src, dest)
    blob = open(dest, "rb").read()
    entries.append(control + f"\nFilename: {dest_name}\nSize: {len(blob)}"
                   f"\nMD5Sum: {hashlib.md5(blob).hexdigest()}"
                   f"\nSHA256sum: {hashlib.sha256(blob).hexdigest()}")
    print("feed:", dest_name)

index = "\n\n".join(entries) + "\n"
open(os.path.join(FEED, "Packages"), "w").write(index)
with gzip.open(os.path.join(FEED, "Packages.gz"), "wt") as f:
    f.write(index)
print(f"{len(entries)} packages in feed")
