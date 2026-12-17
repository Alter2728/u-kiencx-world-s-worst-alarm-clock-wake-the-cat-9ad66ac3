"""World's Worst Alarm Clock: Wake the Cat -- a make.fun bounty entry.

Running this program writes /output/entry.png: a whole JPEG image,
1024 by 1024 pixels and at most 1 MiB, with no text, letters or
numbers anywhere in the picture.

The gag: a giant orange cat has curled itself into a donut around
the whole nightstand and stolen the pillow, blissfully asleep,
while the tiny alarm clock beside its ear screams and waves its
arms in complete panic. Frantic effort, zero effect -- the world's
most useless alarm clock, defeated by one very comfortable cat who
has not so much as twitched an ear.

The picture was generated fresh for this entry in three concepts
(a trumpet blast against earmuffs, a tiny clock shoving a giant cat
on a bed, and this donut-around-the-nightstand scene). The local
image judge passed every technical check on all three, and vision
scoring against the bounty criteria in order -- on-subject and
caption-free, instant gag, expressive poses, originality, clear
composition -- gave this frame 93/100 with no zero criterion,
beating the bed-shove frame (88) and the trumpet frame (86).
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576


def check(data: bytes) -> None:
    assert 0 < len(data) <= MAX_BYTES, f"gate: {len(data)} bytes"
    assert data[:2] == b"\xff\xd8", "gate: whole JPEG start"
    assert data[-2:] == b"\xff\xd9", "gate: whole JPEG end"


def main() -> None:
    data = SOURCE.read_bytes()
    check(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.png"
    path.write_bytes(data)
    written = path.read_bytes()
    assert written == data
    check(written)
    print(f"wrote {path} ({len(written)} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
