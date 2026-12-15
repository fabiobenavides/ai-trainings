# Lab 03 · Build a Grammar Checking Pipeline

Use a Hugging Face `text-classification` pipeline to assess whether an English sentence is grammatically acceptable. The pipeline returns a predicted label and a confidence score. [English Grammar Checker model](https://huggingface.co/abdulmatinomotoso/English_Grammar_Checker)

From this directory, install the dependencies and run the Python example. The first run requires an internet connection to download the model. The script checks `I will walk dog` by default.

```powershell
python -m pip install -r requirements.txt
python check_grammar.py
```

Add `the` before `dog`, then compare the predicted label and score with the default example.

```powershell
python check_grammar.py "I will walk the dog"
```
