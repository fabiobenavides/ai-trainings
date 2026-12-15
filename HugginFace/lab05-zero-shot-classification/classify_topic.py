from transformers import pipeline


def main():
    text = "AI-powered robots assist in complex brain surgeries with precision."
    classifier = pipeline(
        task="zero-shot-classification",
        model="facebook/bart-large-mnli",
    )
    categories = ["politics", "science", "sports"]

    output = classifier(text, categories)
    print(f"Top Label: {output['labels'][0]} with score: {output['scores'][0]}")


if __name__ == "__main__":
    main()
