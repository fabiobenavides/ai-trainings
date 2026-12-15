from transformers import AutoModelForSequenceClassification, AutoTokenizer, pipeline


def main():
    checkpoint = "distilbert-base-uncased-finetuned-sst-2-english"
    my_model = AutoModelForSequenceClassification.from_pretrained(checkpoint)
    my_tokenizer = AutoTokenizer.from_pretrained(checkpoint)

    my_pipeline = pipeline(
        task="sentiment-analysis", model=my_model, tokenizer=my_tokenizer
    )

    output = my_pipeline("This course is pretty good, I guess.")
    print(f"Sentiment using AutoClasses: {output[0]['label']}")


if __name__ == "__main__":
    main()
