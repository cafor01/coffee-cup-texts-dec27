"""Write the empty desk mug's 3 PM text message to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MESSAGE = (
    "u up? it's 3pm. u watered the plant instead of me. "
    "the plant is hydrated. i am a mug-shaped void. "
    "refill me or we need to talk."
)


def check_contract(line: str) -> None:
    """Fail loudly unless the message fits the 1-160 char single-line contract."""
    assert 1 <= len(line) <= 160, f"message length {len(line)} outside 1..160"
    assert "\n" not in line and "\r" not in line, "message must be one line"
    assert line.strip(), "message must not be blank"


def write_entry(output_path: Path = OUTPUT_PATH) -> None:
    check_contract(MESSAGE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(MESSAGE, encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
