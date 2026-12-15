from transformers import pipeline

from summarize_greece import GREECE_TEXT


def main():
    summarizer = pipeline(task="summarization", model="cnicu/t5-small-booksum")
    length_settings = [("Short", 20, 36), ("Long", 60, 100)]

    for label, min_new_tokens, max_new_tokens in length_settings:
        result = summarizer(
            GREECE_TEXT,
            min_new_tokens=min_new_tokens,
            max_new_tokens=max_new_tokens,
        )
        summary = result[0]["summary_text"]
        print(f"{label} summary ({min_new_tokens} to {max_new_tokens} new tokens)")
        print(summary)
        print(f"{len(summary.split())} words, {len(summary)} characters\n")


if __name__ == "__main__":
    main()
