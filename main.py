"""Sausages, grapes, rosemary — the grapes become the sauce."""

import os

SAUSAGES = 4
GRAPES_G = 300
ROSEMARY = 2
TEMP_C = 220
MINUTES = 25


def recipe_line():
    first = (
        f"Roast {SAUSAGES} pork sausages with {GRAPES_G}g red grapes "
        f"and {ROSEMARY} rosemary sprigs at {TEMP_C}°C for {MINUTES} min; "
    )
    second = "spoon burst grapes over crisp skins: jammy, wine-braised taste."
    line = first + second
    assert len(line) <= 160
    return line


def emit():
    folder = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(folder, exist_ok=True)
    payload = (recipe_line() + "\n").encode("utf-8")
    with open(os.path.join(folder, "entry.txt"), "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    emit()
