"""Lab 02: zero-shot translation of an English monitor review into FR, ES, and JA."""

from __future__ import annotations

from client import get_response, require_api_key

# English monitor review to translate into French, Spanish, and Japanese.
# Zero-shot: only the instruction and the input. No translation examples.
REVIEW = (
    "I've been using this 27-inch 4K monitor for two weeks. "
    "The colors look sharp and the stand adjusts easily, "
    "but the brightness is a bit low for a sunny room "
    "and the built-in speakers are weak. "
    "Overall I'd still recommend it for office work."
)


def main() -> None:
    require_api_key()
    prompt = f"""
Translate this product review into French, Spanish, and Japanese.
Use exactly this format:

FR: <French translation>
ES: <Spanish translation>
JA: <Japanese translation>

Do not add any other text.

Review:
{REVIEW}
""".strip()
    print(f"Prompt: {prompt}")
    print(f"Response: {get_response(prompt)}")


if __name__ == "__main__":
    main()
