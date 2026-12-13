#!/usr/bin/env python3
import os

LINE = "At 6:58 my cat knocked my alarm clock into her water bowl and watched it drown, calm as a tiny lifeguard."


def main():
    assert 1 <= len(LINE) <= 200
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
