# Lab 07 · Tokenize Text with AutoTokenizer

Load the tokenizer for a DistilBERT sentiment checkpoint and inspect how it splits an English sentence into tokens. The first run requires an internet connection to download the tokenizer files. [DistilBERT checkpoint](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english)

```powershell
python -m pip install -r requirements.txt
python tokenize_text.py
```

Look for lowercasing, punctuation tokens, and subwords. A token that starts with `##` continues the preceding part of a word. Try replacing `lazier` with another word and compare the output.

## AutoTokenizer and AutoModel

| Class | Role |
| --- | --- |
| `AutoTokenizer` | Loads tokenization rules and vocabulary for the checkpoint. `tokenizer.tokenize(text)` shows token strings, while `tokenizer(text)` prepares model inputs such as numeric token IDs and an attention mask. |
| `AutoModel` | Loads the base neural network and its pretrained weights. It consumes the tokenizer's encoded inputs and returns hidden representations. |
| `AutoModelForSequenceClassification` | Loads the neural network with a sequence classification head. For this checkpoint, it returns logits for the positive and negative sentiment labels. |

`tokenize_text.py` loads only the tokenizer. For sentiment prediction, the tokenizer and `AutoModelForSequenceClassification` use the same checkpoint so the model interprets the token IDs with the expected vocabulary. [Transformers Auto classes](https://huggingface.co/docs/transformers/en/model_doc/auto)

## Predict sentiment with a pipeline

Run the second script to classify `This course is pretty good, I guess.` The first run downloads the DistilBERT model weights. If you installed the dependencies for the tokenization example earlier, rerun the installation command above to install PyTorch.

```powershell
python analyze_sentiment.py
```

The script loads the model and tokenizer explicitly and passes both objects to `pipeline()`. The pipeline encodes the sentence, runs inference, and returns the top sentiment label, which the script prints. [Transformers pipelines](https://huggingface.co/docs/transformers/en/main_classes/pipelines)
