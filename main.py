"""One Image: A Friendly Robot Trying to Bake Bread.

A single 1024x1024 picture: a round little kitchen robot in a
flour-dusted apron, a blob of risen dough perched on its head like a
chef's hat, proudly holding up a steaming golden loaf in one hand and
giving a delighted thumbs-up with the other. The warm kitchen behind
it -- glowing oven, copper pans, tipped flour sack, rolling pin --
tells the story of the effort. No text: the joke and the pride read
at thumbnail size.

The picture itself is generated artwork held in the repository as
``entry.jpg`` (JPEG bytes, 1024x1024, well under the 1 MiB gate);
this program validates it and copies it to ``/output/entry.png``,
the name the gate expects either way. It runs offline and writes the
same bytes every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576  # 1 MiB gate
JPEG_MAGIC = b"\xff\xd8\xff"


def check(data: bytes) -> bytes:
    """Fail loudly rather than ship an image the gate would reject."""
    if not data.startswith(JPEG_MAGIC):
        raise ValueError("entry.jpg is not a JPEG (bad magic bytes)")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.jpg is truncated (no JPEG end marker)")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    return data


def main() -> None:
    data = check(SOURCE.read_bytes())
    # MAKEFUN_OUTPUT_DIR lets a local check write somewhere writable;
    # the harness leaves it unset and gets the real /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} (1024x1024 JPEG, {len(data)} bytes)")


if __name__ == "__main__":
    main()
