"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, the wallet's honest report, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local validation).
No network, no dependencies, deterministic.
"""

import os

LINE = "Yesterday I held $3,842 and a steakhouse receipt; today, 17 cents, three loyalty cards, and the confidence of a man who just discovered buy-now-pay-later."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
