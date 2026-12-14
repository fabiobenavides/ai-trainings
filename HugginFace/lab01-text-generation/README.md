# Lab 01 · Build a Text Generation Pipeline

Use GPT-2 to generate two continuations of the same prompt. Each continuation can contain up to 10 new tokens. Only tokens generated after the prompt count toward this limit.

From this directory, install the dependencies and run the Python example. The first run requires an internet connection to download GPT-2.

```powershell
python -m pip install -r requirements.txt
python generar_texto.py
```

Try your own English prompt and compare the two outputs.

```powershell
python generar_texto.py "How to grow tomatoes in space?"
```

In `generar_texto.py`, `max_new_tokens=10` limits the length of each continuation, and `num_return_sequences=2` requests two outputs. With `do_sample=True`, the model samples each new token, so the text can vary between runs.
