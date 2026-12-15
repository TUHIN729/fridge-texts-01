#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line from the fridge to its owner."""

import os

# The fridge as dry accomplice: it watched the 3am crime and is
# keeping the secret — fresher than the usual "stop opening me" angle.
LINE = (
    "3:04am. You just put the empty cake box back so morning-you "
    "takes the blame. I saw everything. Your secret's safe in the crisper."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
