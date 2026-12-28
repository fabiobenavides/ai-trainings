# 04 OpenAI Web Search

Use GPT-6 Luna and the Responses API to look up current information and inspect the sources returned by web search.

## Setup and run

Use Python 3.11 or later, [uv](https://docs.astral.sh/uv/), and an [OpenAI API key](https://platform.openai.com/api-keys) for a project with access to GPT-6 Luna. The API request and web search may incur charges.

From the repository root, run these commands in PowerShell.

```powershell
cd prompts-engineer/04-openai-web-search
uv sync
$env:OPENAI_API_KEY = "your-api-key"
uv run python main.py
```

In Bash or Zsh, set the key with `export OPENAI_API_KEY="your-api-key"`. Keep the key out of source files and version control.

## Exercise 1 · Look up the current temperature

1. Find `model="gpt-6-luna"` and `tools=[{"type": "web_search"}]` in `responses.create`. With `tool_choice="required"` and only one available tool, the model must call web search.
2. Find `print(response.output_text)`. The script prints the assistant's text from the response.
3. Check that the reading refers to Berlin, Germany, and uses degrees Celsius. If the answer includes an observation time, check it against the cited source. Run the script again later and compare the readings and timestamps.

The result depends on the freshness of the weather sources the search finds. [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [Web search guide](https://developers.openai.com/api/docs/guides/tools-web-search)

## Exercise 2 · Inspect sources for a stock quote

```powershell
uv run python main.py sources
```

1. In `look_up_stock_sources`, find the Netflix stock price prompt, `tools=[{"type": "web_search"}]`, and `include=["web_search_call.action.sources"]`. The `include` field asks the API to return source lists from the search.
2. Loop through `response.output` and check that `item.type` is `web_search_call`. A web search call can also represent opening a page or finding text on a page, so check for the `search` action before printing `item.action.sources`. The SDK can return `None` when a search action has no source list.
3. Read the assistant's text printed after the source lists. Compare the sources consulted by the tool with any citations in the answer. Use the quote's timestamp, when available, to check its freshness. [Web search sources](https://developers.openai.com/api/docs/guides/tools-web-search#sources)
