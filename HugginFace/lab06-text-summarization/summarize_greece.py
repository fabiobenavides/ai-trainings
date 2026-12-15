import re

from transformers import pipeline


# Adapted from the introduction to Wikipedia's article on Greece.
GREECE_TEXT = (
    "Greece lies in southeastern Europe, mainly on the Balkan Peninsula, "
    "with thousands of islands stretching toward Asia Minor. "
    "Athens is the capital and largest city, followed by Thessaloniki and Patras. "
    "The country has about ten million residents and the longest coastline "
    "in the Mediterranean basin. "
    "The Ionian Sea lies west of the mainland, and the Aegean Sea lies to the east. "
    "Ancient Greeks lived in independent city-states around the Mediterranean "
    "and Black seas. "
    "Their contributions include democracy, Western philosophy, theater, "
    "and the Olympic Games."
)


def main():
    original_text = GREECE_TEXT
    sentences = re.split(r"(?<=[.!?])\s+", original_text)
    extractive_summary = " ".join(sentences[:2])

    summarizer = pipeline(task="summarization", model="cnicu/t5-small-booksum")
    summary_text = summarizer(original_text)
    abstractive_summary = summary_text[0]["summary_text"]

    print(f"Original text ({len(original_text)} characters)\n{original_text}")
    print(f"\nExtractive summary ({len(extractive_summary)} characters)\n{extractive_summary}")
    print(f"\nAbstractive summary ({len(abstractive_summary)} characters)\n{abstractive_summary}")


if __name__ == "__main__":
    main()
