# Lab 08 · Answer a Question from a PDF

Read a fictional US employee policy with `pypdf` and use DistilBERT to find the passage that answers “What is the notice period for resignation?”

From this lab directory, run the following commands. The first run downloads the model and tokenizer from Hugging Face.

```powershell
python -m pip install -r requirements.txt
python answer_question.py
```

The script prints the text of every page, then prints the answer selected from that text. The sample policy gives a resignation notice period of **two weeks**. Compare the model's answer with the sentence under “Resignation”.

For a second question, change `question` to `"Who approves vacation requests?"` and check the answer against the “Time off” section.
