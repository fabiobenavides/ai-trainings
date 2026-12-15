# Lab 04 · Classify Question–Passage Pairs

Use a Hugging Face `text-classification` pipeline to score how likely a passage is to answer a question. The model was trained on Question Natural Language Inference (QNLI). [QNLI ELECTRA model card](https://huggingface.co/cross-encoder/qnli-electra-base)

From this directory, install the dependencies and run the Python example. The first run requires an internet connection to download the model.

```powershell
python -m pip install -r requirements.txt
python classify_passage.py
```

The script sends the question and the passage about Brittany in a single string and prints the model's label and score. To follow the model's paired input format, replace the `output` assignment with this example.

```python
output = classifier({
    "text": "Where is the capital of France?",
    "text_pair": "Brittany is known for its stunning coastline.",
})
```

Run it again with `Paris, the capital of France, is in the north-central part of the country.` as `text_pair` and compare the two scores. Both examples use the label `LABEL_0`. A higher score means the passage is more likely to answer the question.
