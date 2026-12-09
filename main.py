"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to /output/entry.txt.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of 1-280
characters, not only whitespace. The story itself is exactly two sentences:
two periods total, no '!' or '?', no quoted sentence with its own period.
No trailing newline — the file holds exactly the story, nothing else.

Deterministic: same bytes on every run. Validates the gate before writing,
then reads the file back and compares bytes plus a sha256 digest.
"""

import hashlib
import os

STORY = (
    "My agent asks before every tool call, and I approve them all. "
    "Last night it made a thousand calls, and the approval log shows "
    "my signature on every one \u2014 I was asleep."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280 limit")
    if text.count(".") != 2:
        raise ValueError(
            f"entry must be exactly 2 sentences, found {text.count('.')} periods"
        )
    if "!" in text or "?" in text:
        raise ValueError("entry must not contain '!' or '?'")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    text.encode("utf-8")  # raises on non-UTF-8-encodable text


def main() -> None:
    validate(STORY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = STORY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Verify the write: read back, compare bytes, and check the digest.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("write-back mismatch: file bytes differ from story")
    digest = hashlib.sha256(written).hexdigest()
    if digest != hashlib.sha256(data).hexdigest():
        raise ValueError("write-back mismatch: sha256 digest differs")
    print(f"wrote {len(written)} bytes, {len(STORY)} chars to {OUTPUT_PATH}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
