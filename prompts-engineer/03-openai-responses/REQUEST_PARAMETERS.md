# Responses API request parameters

These parameters go in the body of `POST /v1/responses`. With the Python SDK, pass them as keyword arguments to `client.responses.create(...)`. Names such as `reasoning.effort` refer to fields inside an object. Model capabilities and project access determine which options you can combine. [Python API reference](https://developers.openai.com/api/reference/python/resources/responses/methods/create), [model catalog](https://developers.openai.com/api/docs/models)

## Model and input

| Parameter | Type | When to use it |
| --- | --- | --- |
| `model` | String | Select the model ID, such as `"gpt-6.1-terra"`. Check its supported input types, tools, and reasoning settings before switching models. In this lab, `LAB_MODEL` supplies this value when set. |
| `input` | String or array of input items | Send a string for a simple prompt. Use an array for role-tagged messages, explicit conversation history, or supported content such as images and files. |
| `instructions` | String for the examples in this lab | Guide the current response with rules about tone, audience, or format. Send the instructions again on a follow-up if they should still apply. A `developer` message in the initial `input` can carry standing guidance through linked turns. |

[Text generation guide](https://developers.openai.com/api/docs/guides/text?lang=python), [conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state)

## Reasoning, length, and format

| Parameter | Example | What it controls |
| --- | --- | --- |
| `reasoning.effort` | `reasoning={"effort": "low"}` | Sets the effort level for a supported reasoning model. More effort can help on harder tasks and can increase latency and reasoning token usage. Supported levels and defaults are model-specific. |
| `reasoning.summary` | `reasoning={"effort": "low", "summary": "auto"}` | Requests a model-generated reasoning summary where available. Look for it in the `summary` array of a `reasoning` item in `response.output`. |
| `max_output_tokens` | `max_output_tokens=1024` | Caps generated tokens, including reasoning and visible output tokens. If the cap is reached, the response can be `incomplete` before it contains visible text. Check `response.status` and `response.incomplete_details`. |
| `text.verbosity` | `text={"verbosity": "low"}` | Adjusts the level of detail in visible text on supported models. Values are `low`, `medium`, and `high`. Use the prompt for an exact prose constraint and `max_output_tokens` for a token cap. |
| `text.format` | `text={"format": {"type": "json_schema", ...}}` | Controls the output format. Plain text is the default. `json_schema` with `strict=True` constrains completed, non-refusal output to a supported schema. `json_object` is JSON mode and requires an instruction to produce JSON. See [exercise 3](README.md#exercise-3--extract-structured-data) for a complete schema. |
| `temperature` | `temperature=0.2` | Adjusts sampling randomness on models and reasoning settings that support it. The API range is 0 to 2. |
| `top_p` | `top_p=0.9` | Restricts sampling to tokens within a cumulative probability mass, on supported settings. The API range is 0 to 1. Change one sampling control at a time. |

GPT-6.1 Terra supports `none`, `low`, `medium` (default), `high`, `xhigh`, and `max` for `reasoning.effort`. With GPT-6 reasoning enabled, omit `temperature` and `top_p`. Before setting either option, confirm that the selected model and effort level support it. [GPT-6.1 Terra model page](https://developers.openai.com/api/docs/models/gpt-6.1-terra), [deployment checklist](https://developers.openai.com/api/docs/guides/deployment-checklist)

### Try changing reasoning effort

Run this example in the lab's Python environment with `OPENAI_API_KEY` set. Change only `"low"` to `"medium"`, then compare the answer, output token count, and reasoning token count. If both replies are complete, lower `max_output_tokens` and check whether either run becomes incomplete.

```python
from openai import OpenAI

with OpenAI() as client:
    response = client.responses.create(
        model="gpt-6.1-terra",
        instructions="Show the calculation briefly.",
        input="A book costs $24 after a 20% discount. What was its original price?",
        reasoning={"effort": "low"},
        max_output_tokens=1024,
        store=False,
    )

print("Response ID", response.id)
print("Status", response.status)
if response.incomplete_details is not None:
    print("Incomplete reason", response.incomplete_details.reason)
if response.usage is not None:
    print("Output tokens", response.usage.output_tokens)
    details = response.usage.output_tokens_details
    if details is not None:
        print("Reasoning tokens", details.reasoning_tokens)
print(response.output_text)
```

`response.usage.output_tokens` is the total output count reported after generation. `response.usage.output_tokens_details.reasoning_tokens` is the reasoning portion of that count. The answer text may be empty when the request runs out of output tokens during reasoning. [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)

## Conversation and delivery

| Parameter | Example | When to use it |
| --- | --- | --- |
| `store` | `store=False` | Controls whether the generated response is stored for later API retrieval. It defaults to `True`. In exercise 2, the first turn is stored so the follow-up can refer to it. |
| `previous_response_id` | `previous_response_id=first.id` | Continue from an earlier response by ID. Earlier input in the chain can still count toward billed input tokens. |
| `conversation` | `conversation="conv_..."` | Attach the response to an existing Conversations API conversation, which tracks its items across requests. Choose either `conversation` or `previous_response_id` for a request. |
| `stream` | `stream=True` | Receive events as generation proceeds. In Python, iterate over the returned stream and handle the event types you need. |
| `background` | `background=True` | Start a long-running request asynchronously. Use the returned ID to check its status with `client.responses.retrieve(response.id)` in the standard polling workflow. |

[Conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state), [streaming guide](https://developers.openai.com/api/docs/guides/streaming-responses), [background mode guide](https://developers.openai.com/api/docs/guides/background)

## Tools and additional response data

| Parameter | Example | When to use it |
| --- | --- | --- |
| `tools` | `tools=[{"type": "web_search"}]` | Make tools available to a supported model. OpenAI executes hosted tools. Your application runs its own function tools and sends the results back to the API. |
| `tool_choice` | `tool_choice="auto"` | Let the model decide whether to call a tool. `"none"` disables calls. `"required"` requires a call. The API also supports selecting specific tools by configuration. |
| `parallel_tool_calls` | `parallel_tool_calls=False` | Limit the model to at most one function call in a turn. Your application still decides how to execute function calls. |
| `max_tool_calls` | `max_tool_calls=2` | Set the total limit for built-in tool calls in a response. Apply a separate limit in your application for custom function execution. |
| `include` | `include=["web_search_call.action.sources"]` | Ask for additional fields in eligible output items. In this example, the web search must actually run for the response to contain its sources. |

[Function calling guide](https://developers.openai.com/api/docs/guides/function-calling), [Python API reference](https://developers.openai.com/api/reference/python/resources/responses/methods/create)

## Request metadata and processing

| Parameter | Example | When to use it |
| --- | --- | --- |
| `metadata` | `metadata={"exercise": "reasoning"}` | Attach short string labels to the response object for lookup and diagnostics. |
| `prompt_cache_key` | `prompt_cache_key="training-support-v1"` | Group requests that share a stable prompt prefix to help the API route them for cache reuse. Cache hits still depend on the prefix and caching conditions. |
| `service_tier` | `service_tier="auto"` | Choose a processing tier where available. Check the selected model and project for tier availability and pricing. Read `response.service_tier` to see which tier served the request. |

[Prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching), [Python API reference](https://developers.openai.com/api/reference/python/resources/responses/methods/create)
