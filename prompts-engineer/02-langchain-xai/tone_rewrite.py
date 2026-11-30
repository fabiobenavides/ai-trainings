"""Lab 02: zero-shot rewrite of a cold support notice into a positive, user-centric tone."""

from __future__ import annotations

from client import get_response, require_api_key

# Different source text from translate_review.py: a blunt, company-centric notice.
# Zero-shot: instruct a positive, user-centric rewrite with no examples.
NOTICE = (
    "Your refund request has been denied. "
    "Our policy clearly states that returns are only accepted within 7 days "
    "and the product must be unopened. "
    "You waited 12 days and opened the box, so there is nothing we can do. "
    "Do not reply to this message."
)


def main() -> None:
    require_api_key()
    prompt = f"""
Rewrite the following customer-support notice so the tone is positive and user-centric.
Keep the same facts (refund denied, 7-day unopened-return policy, 12 days elapsed, box opened).
Address the customer directly, show empathy, explain the decision clearly, and suggest a helpful next step.
Do not invent new policies. Reply with only the rewritten notice.

Notice:
{NOTICE}
""".strip()
    print(f"Prompt: {prompt}")
    print(f"Response: {get_response(prompt)}")


if __name__ == "__main__":
    main()
