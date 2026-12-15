# Lab 05 · Classify Topics with a Zero-Shot Pipeline

Use a Hugging Face `zero-shot-classification` pipeline to classify a sentence about robots assisting in brain surgery. The pipeline ranks the candidate labels `politics`, `science`, and `sports` without additional training on those topics. The script prints the top label and its score. [BART Large MNLI model card](https://huggingface.co/facebook/bart-large-mnli)

From this directory, install the dependencies and run the Python example. The first run requires an internet connection to download the model.

```powershell
python -m pip install -r requirements.txt
python classify_topic.py
```

Add `medicine` to `categories` and run the script again. Compare the top label and score with the first run.
