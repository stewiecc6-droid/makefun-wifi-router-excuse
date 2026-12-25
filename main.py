"""Write a one-line Wi-Fi router excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry, I disconnected your call for security reasons - "
    "it knew my password was still 'admin'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
