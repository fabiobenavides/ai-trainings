from transformers import AutoTokenizer


def main():
    tokenizer = AutoTokenizer.from_pretrained(
        "distilbert-base-uncased-finetuned-sst-2-english"
    )
    tokens = tokenizer.tokenize("AI: Making robots smarter and humans lazier!")
    print(f"Tokenized output: {tokens}")


if __name__ == "__main__":
    main()
