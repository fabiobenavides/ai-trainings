# 02 — LangChain + xAI Grok

Minimal lab: a Python helper that sends a prompt to Grok via LangChain `ChatXAI`.

```text
02-langchain-xai/
  client.py        # shared get_response(prompt, temperature=0)
  main.py          # hello demo
  books.py         # 10 Christian books (title, author, year)
  vacation.py      # multi-step beach vacation plan
  ages_cot.py      # chain-of-thought age problem
  self_consistency.py  # self-consistency: several CoT samples, majority vote
  zero_shot.py     # zero-shot sentiment of a Spanish review
  one_shot.py      # one-shot version of the same review
  few_shot.py      # few-shot version of the same review
  translate_review.py  # zero-shot translation of an English monitor review (FR, ES, JA)
  tone_rewrite.py  # zero-shot rewrite of a cold support notice (positive, user-centric)
  simplify_specs.py  # zero-shot rewrite of technical laptop specs for non-technical users
  multi_step_rewrite.py  # multi-step: proofread, then formal-friendly tone
  support_bot.py   # electronics e-commerce support chatbot (single turn)
  support_bot_chat.py  # multi-turn electronics support conversation
  pyproject.toml
  .env.example
```

The three `*_shot.py` scripts classify the same mixed product review. Run them in order and compare: zero-shot has no examples (free-form answer), one-shot shows a single positive example of a strict label format, and few-shot adds positive, negative, and mixed examples.

`translate_review.py` is a zero-shot translation example: it translates an English monitor review into French, Spanish, and Japanese with a format instruction only (no examples).

`tone_rewrite.py` is a zero-shot tone rewrite: it turns a blunt refund-denial notice into a positive, user-centric message while keeping the same facts.

`simplify_specs.py` is a zero-shot plain-language rewrite: it turns a dense technical laptop description into wording non-technical users can understand.

`multi_step_rewrite.py` is a multi-step rewrite: Step 1 proofreads a messy shipment note without changing its structure; Step 2 changes the tone to formal and friendly.

`self_consistency.py` complements `ages_cot.py`: it asks the same chain-of-thought question several times at a higher temperature and keeps the majority final answer.

---

## Español

### Requisitos

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Una API key de [xAI](https://console.x.ai/)

### Setup

```bash
cd prompts-engineer/02-langchain-xai
uv sync
```

### Variables de entorno

Copia `.env.example` o exporta la key en tu shell:

```powershell
$env:XAI_API_KEY = "xai-..."
# Opcional:
# $env:LAB_MODEL = "grok-4"
```

```bash
export XAI_API_KEY="xai-..."
# Optional:
# export LAB_MODEL="grok-4"
```

### Ejecutar

```bash
uv run python main.py
uv run python books.py
uv run python vacation.py
uv run python ages_cot.py
uv run python self_consistency.py
uv run python zero_shot.py
uv run python one_shot.py
uv run python few_shot.py
uv run python translate_review.py
uv run python tone_rewrite.py
uv run python simplify_specs.py
uv run python multi_step_rewrite.py
uv run python support_bot.py
uv run python support_bot_chat.py
```

`client.get_response(prompt, temperature=0)` usa LangChain `ChatXAI` y lo reutilizan los scripts del lab. El parámetro `temperature` es opcional y no cambia el comportamiento de los demás scripts.

Los scripts `zero_shot.py`, `one_shot.py` y `few_shot.py` clasifican la misma reseña de producto en español. Compáralos: sin ejemplos la respuesta suele ser libre; con un ejemplo (positivo) el modelo copia el formato `SENTIMIENTO` / `CONFIANZA` / `MOTIVO`; con varios ejemplos (positivo, negativo y mixto) también cubre el caso mixto.

`translate_review.py` es un ejemplo zero-shot de traducción: traduce una reseña de monitor en inglés a francés, español y japonés con instrucción de formato, sin ejemplos.

`tone_rewrite.py` es un ejemplo zero-shot de cambio de tono: reescribe un aviso frío de rechazo de reembolso para que sea positivo y centrado en el usuario, sin cambiar los hechos.

`simplify_specs.py` es un ejemplo zero-shot de lenguaje sencillo: reescribe una descripción técnica densa de una laptop para usuarios no técnicos.

`multi_step_rewrite.py` es un ejemplo multi-paso: Step 1 corrige un borrador informal sin cambiar su estructura; Step 2 cambia el tono a formal y amable.

`self_consistency.py` complementa `ages_cot.py`: hace la misma pregunta de razonamiento varias veces con temperatura más alta, extrae cada `RESPUESTA FINAL` y se queda con la que más se repite. El problema es un caracol en un pozo (sube de día y resbala de noche); un error común es dividir la profundidad entre el avance neto y olvidar que el último día ya no resbala.

`support_bot.py` configura un chatbot de soporte para una tienda de electrónica usando `SystemMessage` (rol, audiencia y tono) y `HumanMessage` a través de `client.get_response()`.

`support_bot_chat.py` amplía el mismo rol de soporte a una conversación multi-turno incluyendo `AIMessage` y un segundo `HumanMessage` para dar seguimiento al problema.

### Si `uv` no se reconoce (Windows)

```powershell
$env:Path = "$env:USERPROFILE\.local\bin;$env:Path"
uv run python .\main.py
```

Sin `uv` (después de `uv sync`):

```powershell
.\.venv\Scripts\python.exe .\main.py
```

---

## English

### Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- An [xAI](https://console.x.ai/) API key

### Setup

```bash
cd prompts-engineer/02-langchain-xai
uv sync
```

### Environment variables

Copy `.env.example` or set the key in your shell:

```powershell
$env:XAI_API_KEY = "xai-..."
# Optional:
# $env:LAB_MODEL = "grok-4"
```

```bash
export XAI_API_KEY="xai-..."
# Optional:
# export LAB_MODEL="grok-4"
```

### Run

```bash
uv run python main.py
uv run python books.py
uv run python vacation.py
uv run python ages_cot.py
uv run python self_consistency.py
uv run python zero_shot.py
uv run python one_shot.py
uv run python few_shot.py
uv run python translate_review.py
uv run python tone_rewrite.py
uv run python simplify_specs.py
uv run python multi_step_rewrite.py
uv run python support_bot.py
uv run python support_bot_chat.py
```

`client.get_response(prompt, temperature=0)` calls LangChain `ChatXAI` and is shared by the lab scripts. The `temperature` parameter is optional and leaves the other scripts unchanged.

`zero_shot.py`, `one_shot.py`, and `few_shot.py` classify the same Spanish product review. Compare them: with no examples the answer is usually free-form; one positive example teaches the strict `SENTIMIENTO` / `CONFIANZA` / `MOTIVO` format; a few examples (positive, negative, and mixed) also cover the mixed case.

`translate_review.py` is a zero-shot translation example: it translates an English monitor review into French, Spanish, and Japanese with a format instruction only (no examples).

`tone_rewrite.py` is a zero-shot tone rewrite: it turns a blunt refund-denial notice into a positive, user-centric message while keeping the same facts.

`simplify_specs.py` is a zero-shot plain-language rewrite: it turns a dense technical laptop description into wording non-technical users can understand.

`multi_step_rewrite.py` is a multi-step rewrite: Step 1 proofreads a messy shipment note without changing its structure; Step 2 changes the tone to formal and friendly.

`self_consistency.py` complements `ages_cot.py`: it asks the same reasoning question several times at a higher temperature, extracts each `RESPUESTA FINAL`, and keeps the majority answer. The problem is a snail in a well (it climbs by day and slips at night); a common mistake is dividing depth by the net daily gain and forgetting that it does not slip on the last day.

`support_bot.py` sets up an electronics e-commerce support chatbot using `SystemMessage` (role, audience, and tone) and `HumanMessage` via `client.get_response()`.

`support_bot_chat.py` extends the support scenario into a multi-turn conversation by including `AIMessage` and a follow-up `HumanMessage`.

### If `uv` is not recognized (Windows)

```powershell
$env:Path = "$env:USERPROFILE\.local\bin;$env:Path"
uv run python .\main.py
```

Without `uv` (after `uv sync`):

```powershell
.\.venv\Scripts\python.exe .\main.py
```
