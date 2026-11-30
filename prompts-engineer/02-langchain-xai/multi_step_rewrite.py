"""Lab 02: multi-step rewrite — proofread, then formal-friendly tone."""

from __future__ import annotations

from client import get_response, require_api_key

# Informal draft with typos and rough phrasing for a multi-step rewrite.
DRAFT = (
    "hey team, just wanted to say the shipment for order #4821 didnt leave "
    "the warehouse on friday like we promissed. the truck broke down and we "
    "had to reschedule. customer is kinda upset so pls call them monday AM "
    "and offer a 15% discount on there next order. also update the tracking "
    "page so it dont show the old delivery date. thx"
)


def main() -> None:
    require_api_key()
    prompt = f"""
Rewrite the draft by following these steps in order.
Show the result of each step under a clear heading.

Step 1 - Proofread it without changing its structure
Fix spelling, grammar, and punctuation only. Keep the same informal wording,
sentence order, and overall structure.

Step 2 - Change the tone to be formal and friendly
Starting from the proofread version, rewrite it so the tone is formal and friendly.
Keep the same facts and intent.

Draft:
{DRAFT}
""".strip()
    print(f"Prompt: {prompt}")
    print(f"Response: {get_response(prompt)}")


if __name__ == "__main__":
    main()
