"""Entry program for the make.fun news-image-20261129 bounty.

The artwork for this entry already lives in this repository as
``news.png``. Running this program copies that file, byte for byte,
to ``entry.png`` inside the output directory, so the judges always
receive exactly the image that was authored for 29 November 2026.
The program needs no network access and does no processing of its
own, which keeps every run perfectly repeatable.
"""

import os
import shutil
from pathlib import Path

IMAGE_NAME = "news.png"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def source_image() -> Path:
    """Return the path of the bundled artwork next to this file."""
    return Path(__file__).resolve().parent / IMAGE_NAME


def output_path() -> Path:
    """Resolve where the entry image has to be written.

    The harness may point us at a scratch directory through the
    MAKEFUN_OUTPUT_DIR environment variable; when it does not, the
    conventional /output directory is used.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return Path(directory) / OUTPUT_NAME


def main() -> None:
    source = source_image()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    # Verify the copy landed intact: the entry is judged on these
    # exact bytes, so fail loudly rather than submit a corrupt file.
    if source.stat().st_size != target.stat().st_size:
        raise SystemExit("copy verification failed: size mismatch")
    if source.read_bytes() != target.read_bytes():
        raise SystemExit("copy verification failed: content mismatch")


if __name__ == "__main__":
    main()
