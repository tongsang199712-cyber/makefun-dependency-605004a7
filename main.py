"""Just One More Dependency: one-line AI-agent excuse, written to /output/entry.txt."""

import os

ENTRY = "I swear this is the last one: it only left-pads a string, and its 47 transitive friends are already living in node_modules rent-free."


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside gate 1-200"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
