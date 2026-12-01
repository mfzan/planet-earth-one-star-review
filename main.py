"""One-line 1-star review of Planet Earth.

Writes the entry text to /output/entry.txt as plain UTF-8, one line,
no trailing newline. Deterministic: no network, no clock, no randomness.
Only the entry file is chmodded (0644); the /output directory is never
chmodded, because it is root-owned and merely writable.
"""

import os

# The entry: Earth reviewed as a badly kept rental flat. Great views,
# broken heating, a leaking roof, and a landlord who never replies —
# the whole planet as one negligent-landlord complaint.
LINE = (
    "One star. Great views, but the heating dies every winter, "
    "the roof leaks every spring, and the landlord hasn't answered "
    "a repair request in 4.5 billion years."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
