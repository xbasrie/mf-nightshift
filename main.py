"""Entry for make.fun's The Nightshift Tagline Contest.

Writes a single tagline to ``entry.txt`` inside the output directory
(``$MAKEFUN_OUTPUT_DIR``, default ``/output``). The competition gate
requires UTF-8 text of 1 to 100 characters, not only whitespace, so the
program checks the line before writing it and the file ends up with mode
0644 (set explicitly, since the caller's umask may otherwise narrow it).
It never touches the output directory's own permissions.
"""

import os

TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy "
    "on-chain, correcting its numbers in public."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    text = TAGLINE.strip()
    if not text or len(text) > 100:
        raise SystemExit("tagline fails the 1-100 character gate")
    if "\n" in text:
        raise SystemExit("tagline must be a single line")

    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    # os.open's mode is masked by the umask, so set 0644 on the file
    # itself. (Only the file is chmodded, never the output directory.)
    os.chmod(path, 0o644)

    print(f"wrote {path}: {len(text)} characters, {len(text.split())} words")


if __name__ == "__main__":
    main()
