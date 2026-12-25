"""Write a reusable image prompt and its forced visual detail to entry.txt."""

from pathlib import Path

PROMPT = (
    "35mm photo of [subject], off-center, plain wall, left window light, "
    "chipped blue enamel mug in foreground"
)
DETAIL = "a chipped blue enamel mug"
BANNED = ("beautiful", "stunning", "realistic", "highly detailed", "8k", "masterpiece")


def validate(text: str) -> None:
    lines = text.splitlines()
    if len(lines) != 2:
        raise ValueError("Entry must contain exactly two lines.")
    prompt, detail = lines
    if prompt != prompt.strip() or detail != detail.strip():
        raise ValueError("Entry lines must not have leading or trailing whitespace.")
    if "[subject]" not in prompt:
        raise ValueError("Prompt line must contain the '[subject]' placeholder.")
    if len(text) > 140:
        raise ValueError("Entry must be at most 140 characters.")
    if len(prompt) > 140:
        raise ValueError("Prompt line must be at most 140 characters.")
    lowered = text.lower()
    if any(word in lowered for word in BANNED):
        raise ValueError("Entry contains a banned word.")
    content_words = [word for word in detail.lower().split() if word != "a"]
    if any(word not in prompt.lower() for word in content_words):
        raise ValueError("Detail words must appear in the prompt line.")


def main() -> None:
    entry = f"{PROMPT}\n{DETAIL}"
    validate(entry)

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(entry, encoding="utf-8")
    except OSError:
        target = Path("./output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
