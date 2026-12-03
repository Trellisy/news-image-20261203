#!/usr/bin/env python3
"""news-image-20261203 entry: copy the bundled image to /output/entry.png.

The image (1024x1024 PNG) sums up the world news of Thursday 3 December
2026: 37 stories across 11 regions, 13 drawn scene cards, a world map with
numbered pins, a UTC timeline, a numbers strip and 24 more one-line stories,
plus a HOW SURE legend and a DATE CHECK bar naming the earlier days' stories
left out. The program is standard-library only, uses no network, and writes
the same bytes on every run.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = (
    "02201856979785773acfc78c2d31e5220c28f56bb3f61b96651f489dea6461bc"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(SRC, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != EXPECTED_SHA256:
        print("entry.png sha256 mismatch: %s" % digest, file=sys.stderr)
        return 1
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print("wrote %s sha256 %s" % (dst, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# news-image-20261203: second in-session edit; entry unchanged, output identical.
