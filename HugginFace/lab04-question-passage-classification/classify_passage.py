from transformers import pipeline


def main():
    classifier = pipeline(
        task="text-classification",
        model="cross-encoder/qnli-electra-base",
    )
    output = classifier(
        "Where is the capital of France?, Brittany is known for its stunning coastline."
    )
    print(output)


if __name__ == "__main__":
    main()
