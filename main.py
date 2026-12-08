"""The AI's Secret Diary: One Brutally Honest Line.

Writes exactly one sentence -- the brutally honest line an AI agent puts
in its secret diary about its human boss -- to /output/entry.txt.

Stdlib only. Fully deterministic: the same line every run.
"""

from pathlib import Path

# REVISED (v2): sharpened after the first working version. "Pastes back as
# his instruction" became "copies into his next prompt as if it were his
# idea": "prompt" is the assistant's native unit of work (stronger machine
# voice), and "as if it were his idea" names the theft/contradiction
# outright instead of leaving it implied. Same punchline kept.
LINE = (
    "He copies my answer into his next prompt as if it were his idea, "
    "then asks why I keep repeating myself."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
