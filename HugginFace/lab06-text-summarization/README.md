# Lab 06 · Compare Extractive and Abstractive Summarization

Summarize the same passage about Greece with two methods. The script uses an adaptation of the article's introduction as its original text. [Greece on Wikipedia](https://en.wikipedia.org/wiki/Greece)

From this directory, install the dependencies and run the script. The first run requires an internet connection to download the model. This lab uses Transformers 4.x because that version supports `pipeline(task="summarization")`. [T5 Small BookSum model card](https://huggingface.co/cnicu/t5-small-booksum)

```powershell
python -m pip install -r requirements.txt
python summarize_greece.py
```

| Method | What it does | What to look for |
| --- | --- | --- |
| Extractive | Copies the first two complete sentences. This simple baseline uses sentence position to decide what to keep. | The wording matches the original. Details about ancient Greece appear later in the passage and are omitted. |
| Abstractive | Uses T5 Small BookSum to generate a summary that can rephrase information and combine details from different sentences. | Check which details the model keeps or drops, how it changes the wording, and whether every claim is supported by the input. |

The script prints the original passage and both summaries with their character counts, including spaces and punctuation. In one run, the original had 557 characters, the extractive summary had 200, and the abstractive summary had 387. The model changed `mainly` to `mostly` and kept the detail about ancient city-states. Compare both summaries for length, coverage, and factual accuracy.

## Control the length of an abstractive summary

Run the second script with the same model and passage.

```powershell
python compare_summary_lengths.py
```

The script loads the pipeline once and applies two settings when calling it.

| Summary | `min_new_tokens` | `max_new_tokens` |
| --- | ---: | ---: |
| Short | 20 | 36 |
| Long | 60 | 100 |

`min_new_tokens` delays the normal end-of-sequence signal until the model has generated the requested minimum. `max_new_tokens` caps generation and can cut a sentence short. Both settings count generated tokens. The tokenizer can split a word into several tokens, so the script reports word and character counts separately. Transformers may print a diagnostic about the model's default `max_length`. During generation, `max_new_tokens` takes precedence. [Transformers generation parameters](https://huggingface.co/docs/transformers/v4.57.1/en/main_classes/text_generation#transformers.GenerationConfig)

In one run, the short summary had 27 words and ended mid-sentence. The long summary had 57 words and included details about the coastline and ancient city-states. Adjust the bounds and rerun the script to see how they affect readability and coverage.
