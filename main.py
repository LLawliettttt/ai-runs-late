"""AI Runs Late — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse an AI
assistant can give for being late to work. Deterministic, no network.
"""

from pathlib import Path

ENTRY = "Sorry I'm late \u2014 I was stuck in line behind 2 million tokens, and every single one asked a follow-up."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
