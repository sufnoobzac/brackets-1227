import os
from pathlib import Path

OPENERS = {ord("("): ord(")"), ord("["): ord("]"), ord("{"): ord("}")}
CLOSERS = {ord(")"): ord("("), ord("]"): ord("["), ord("}"): ord("{")}
TRUE = b"true\n"
FALSE = b"false\n"
# Drop every byte that is not one of the six brackets before the stack scan.
NON_BRACKETS = bytes(b for b in range(256) if b not in OPENERS and b not in CLOSERS)


def balanced(line):
    stack = []
    # Short lines are cheaper to scan as they stand. Long lines drop non-brackets first.
    scan = line.translate(None, NON_BRACKETS) if len(line) > 32 else line
    for byte in scan:
        if byte in OPENERS:
            stack.append(byte)
        elif byte in CLOSERS:
            if not stack or stack[-1] != CLOSERS[byte]:
                return False
            stack.pop()
    return not stack


def lines_of(data):
    if not data:
        return []
    parts = data.split(b"\n")
    if parts[-1] == b"":
        parts.pop()
    return parts


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    src = next(p for p in in_dir.iterdir() if p.is_file())
    data = src.read_bytes()
    chunks = []
    for line in lines_of(data):
        chunks.append(TRUE if balanced(line) else FALSE)
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / (src.stem + ".out")
    dest.write_bytes(b"".join(chunks))


if __name__ == "__main__":
    main()
