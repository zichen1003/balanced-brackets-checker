import os

MATCH = {40: 41, 91: 93, 123: 125}
# Delete every byte except the six bracket bytes. Working on raw bytes is
# safe for UTF-8 input: multibyte sequences never contain ASCII bytes, so
# other scripts, emoji, a BOM and NULs are simply ignored, as required.
DELETE = bytes(i for i in range(256) if i not in b"()[]{}")


def balanced(line):
    # Strip non-brackets in C, then scan only brackets with an explicit
    # stack (no recursion, so arbitrarily deep nesting is fine). Lines are
    # split only on LF by the caller, never on other separator characters.
    stack = []
    append = stack.append
    pop = stack.pop
    match_get = MATCH.get
    for b in line.translate(None, DELETE):
        closer = match_get(b)
        if closer is not None:
            append(closer)
        elif not stack or pop() != b:
            return False
    return not stack


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()
    else:
        lines = []
    out = [b"true\n" if balanced(line) else b"false\n" for line in lines]
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(b"".join(out))


if __name__ == "__main__":
    main()
