"""Write the one-line 3-ingredient recipe entry."""

import os
from pathlib import Path

LINE = (
    "Crisp 500g fresh gnocchi 4 min over medium in 80g butter "
    "browned hazelnut-dark; fry 12 sage leaves 20s in the foam, "
    "toss: nutty, crisp-pillowy, trattoria-rich."
)


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
