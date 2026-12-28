# 03 OpenAI Responses API

Use the official Python SDK to call `POST /v1/responses`. Each command runs a working example and gives you one change to try in `main.py`.

The [request parameters guide](REQUEST_PARAMETERS.md) describes what you can pass to `responses.create` and includes a Python example for comparing reasoning effort and token usage.

## Setup

Use Python 3.11 or later, [uv](https://docs.astral.sh/uv/), and an [OpenAI API key](https://platform.openai.com/api-keys) for a project with API access. Requests use the project's API quota and may incur charges.

From the repository root, run the following commands in PowerShell.

```powershell
cd prompts-engineer/03-openai-responses
uv sync
$env:OPENAI_API_KEY = "your-api-key"
# Optional model override
# $env:LAB_MODEL = "gpt-6.1-terra"
```

In Bash or Zsh, set the key with `export OPENAI_API_KEY="your-api-key"`. Keep the key out of source files and version control. Exercise 5 defaults to GPT-6 Luna. All other exercises default to GPT-6.1 Terra. For the structured exercise, choose an available model that supports Structured Outputs. [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)

## Exercise 1 · Generate text

```powershell
uv run python main.py text --prompt "Explain HTTP 404 in one sentence."
```

Find `model`, `instructions`, and `input` in the request. Check that `output_text` explains that the requested resource could not be found. The script also prints the response ID and token counts when usage is available. Keep the prompt and model fixed, then change `instructions` to ask for an analogy. Compare the wording and output token count.

## Exercise 2 · Continue a conversation

```powershell
uv run python main.py conversation
```

The first turn introduces the fictional bookstore Paper Lantern. The follow-up sends a new question and the first response's ID as `previous_response_id`. Check whether the reply recalls the name. Remove that parameter and rerun the exercise to see what happens when the follow-up has no earlier context.

This exercise stores the first response so OpenAI can resolve its ID. Use fictional data. Earlier input in the chain still contributes to billed input tokens, and top-level `instructions` apply only to the request that supplies them. [Conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state)

## Exercise 3 · Extract structured data

```powershell
uv run python main.py structured
```

Read the strict JSON Schema in `text.format`. Check that the output parses as an object with a `category` of `billing` and a `summary` mentioning the duplicate charge and refund request. Change `SUPPORT_TICKET` to describe an error when uploading a file and check whether the category changes to `technical`. Review the summary against the original input. The schema constrains the fields and category values, while the model determines the classification and wording. [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs)

## Exercise 4 · Inspect the response object

```powershell
uv run python main.py inspect --prompt "Explain HTTP 404 in one sentence."
```

1. Read `response.usage.output_tokens` to get the API's output token count. If `response.usage` is absent, the script prints `unavailable`.
2. Read `response.id` to identify this response. Run the command twice and compare the IDs.
3. Iterate over `response.output` in order. The script prints each item's index and type, then serializes it as indented JSON with `item.to_json(indent=2)`. In a `message` item, find the `content` array and its `output_text` entry.

Run the `text` exercise with the same prompt and compare how it presents the reply. `response.output_text` combines text from the response, while `response.output` exposes the individual items and their nested fields. Item types and order can vary by response. [Text generation guide](https://developers.openai.com/api/docs/guides/text?lang=python)

## Exercise 5 · Run an interactive conversation

```powershell
uv run python main.py chat
```

Start with these three turns at the `You:` prompt.

1. `My fictional exhibit is called Tiny Oceans.`
2. `It opens on Saturday. Suggest a subtitle.`
3. `What is the name of my exhibit, and when does it open?`

Check that the third reply mentions **Tiny Oceans** and **Saturday**. Type `exit` to end the session.

Trace how `latest_response_id` starts as `None` and is updated after each reply. Each request sends the new message and the previous response ID. The loop resends `instructions` because top-level instructions apply to one request at a time. Restart the command and ask the third question first to see whether a new session has the earlier context.

The exercise stores every response so the next turn can reference it. Use fictional data and keep in mind that earlier turns can still contribute to billed input tokens. [Conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state)

## Exercise 6 · Detect reasoning items and extract message text

```powershell
uv run python main.py filter-output --prompt "A book costs 24 dollars after a 20 percent discount. What was the original price? Answer in one sentence."
```

1. Loop over each item in `response.output` in the order the API returned it.
2. When `item.type` is `reasoning`, print `Found reasoning item`.
3. When `item.type` is `message`, loop over `item.content` and print `content.text` for each part whose type is `output_text`.

Check that the answer gives 30 dollars. The marker appears once per reasoning item, so it can be absent. If you override `LAB_MODEL`, check that the selected model supports reasoning. Run `inspect` with the same prompt to see the full item structure and locate the fields this exercise reads. [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)

## Exercise 7 · Display reasoning summaries and assistant messages

```powershell
uv run python main.py reasoning-summary --prompt "A book costs 24 dollars after a 20 percent discount. What was the original price? Answer in one sentence."
```

1. Request a reasoning summary with `reasoning={"effort": "low", "summary": "auto"}` and loop over `response.output` in the order the API returned it.
2. For a `reasoning` item, join the text of its summary parts and print it under `Reasoning summary:` when text is available.
3. For a `message` item, join the text of its `output_text` parts and print it under `Assistant:`.

Run `filter-output` with the same prompt and compare what each command prints for reasoning items. Check that the assistant message gives 30 dollars. If you set `LAB_MODEL`, choose a model that supports reasoning summaries and low reasoning effort. The assistant message can still appear when the API returns no summary text. [Reasoning summaries guide](https://developers.openai.com/api/docs/guides/reasoning#reasoning-summaries)

## Troubleshooting

- Use `uv run python main.py --help` to list exercises without making an API call.
- For HTTP 401, check the API key. For HTTP 429, use the error code to distinguish rate limits from insufficient quota.
- If the selected model is unavailable to your project, set `LAB_MODEL` to a compatible model your project can access.

See the [Responses API reference](https://developers.openai.com/api/reference/resources/responses/methods/create) for request fields and response types.
