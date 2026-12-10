#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — entry program.

Writes one line, the sentence the entrant's mom repeats most often,
to /output/entry.txt. Deterministic, offline, no network, no secrets.
The line is a fixed constant: mom's phone-call opener — suspicious,
then guilty, then loving — the sentence that starts every call.
"""

import hashlib
import os
import sys

LINE = (
    "Hello? Who's this? Oh \u2014 it's you. I thought you were a "
    "scammer, you never call your mother."
)

OUTPUT_NAME = "entry.txt"


def output_dir():
    """Grader output dir, falling back to /output, then ./output."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def valid(text):
    """Gate: UTF-8 text, 1-200 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 200):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if "http://" in text or "https://" in text or "www." in text:
        return False
    return True


def main():
    if not valid(LINE):
        print("entry fails gate validation", file=sys.stderr)
        return 1
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not valid(written):
        print("read-back validation failed", file=sys.stderr)
        return 1
    # Determinism: an independent second write must be byte-identical.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        probe = os.path.join(tmp, OUTPUT_NAME)
        with open(probe, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        with open(probe, "rb") as f:
            probe_bytes = f.read()
    with open(path, "rb") as f:
        final_bytes = f.read()
    if probe_bytes != final_bytes:
        print("non-deterministic output", file=sys.stderr)
        return 1
    print(LINE)
    print("chars:", len(LINE))
    print("sha256:", hashlib.sha256(written.encode("utf-8")).hexdigest())
    print("wrote:", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
