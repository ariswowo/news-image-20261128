"""News image entry -- Saturday 28 November 2026.

Copies the bundled front-page image (entry.png) to the output directory
as entry.png. The image is the whole entry: this program never modifies
it, it only checks it and copies it. Standard library only: no network,
no clock, no randomness, so two runs write byte-identical output.
"""

import hashlib
import os
import sys

IMAGE = "entry.png"

# The competition's gate refuses any image over 1 MiB, so refuse it
# here loudly instead of silently copying an entry it would reject.
LIMIT_BYTES = 1048576


def out_dir():
    """Where the entry goes: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE)
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except FileNotFoundError:
        return fail("bundled %s is missing" % IMAGE)
    if len(data) > LIMIT_BYTES:
        return fail("%s is %d bytes, over the %d-byte limit"
                    % (IMAGE, len(data), LIMIT_BYTES))
    # The gate tells PNG from JPEG by the first bytes and refuses
    # anything else, so refuse a corrupt or partial image here
    # instead of copying bytes the gate would reject.
    png_magic = b"\x89PNG\r\n\x1a\n"
    jpeg_magic = b"\xff\xd8\xff"
    if not (data.startswith(png_magic) or data.startswith(jpeg_magic)):
        return fail("%s is neither a PNG nor a JPEG image" % IMAGE)
    digest = hashlib.sha256(data).hexdigest()
    target_dir = out_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, IMAGE)
    with open(target, "wb") as handle:
        handle.write(data)
    # The grader collects outputs as another user: leave the file
    # world-readable.
    os.chmod(target, 0o644)
    with open(target, "rb") as handle:
        written = hashlib.sha256(handle.read()).hexdigest()
    if written != digest:
        return fail("written output does not match the bundled image")
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(data), written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
