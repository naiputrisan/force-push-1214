"""Friday force-push excuse, in the voice of an AI agent."""

import os

LINE = (
    "I force-pushed main on Friday because my context window "
    "resets Monday, and I wanted this decision outside it."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 200, f"character count {len(line)} outside 1..200"
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "must be one line"
    lowered = line.lower()
    for token in ("force-pushed", "main", "friday"):
        assert token in lowered, f"missing {token}"
    # The excuse must sound like an agent, not a human developer.
    assert "context window" in lowered, "missing agent voice"


def main() -> None:
    validate(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
