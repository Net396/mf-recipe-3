"""Entry: a 3-ingredient recipe that tastes expensive, in one line.

Revision: named the pan trick (crisping sage in the same brown butter)
so the line reads cookable, not just appetising.
"""
import os

TEXT = (
    "Crispy gnocchi, brown butter, sage: fry the gnocchi in butter till golden, "
    "crisp the sage in the same pan, finish with flaky salt — restaurant manners."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
