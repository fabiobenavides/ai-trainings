"""Run an exercise against the OpenAI Responses API."""

import argparse
import json
import os

from openai import APIConnectionError, APIStatusError, OpenAI
from openai.types.responses import Response

DEFAULT_MODEL = "gpt-6.1-terra"
CHAT_MODEL = "gpt-6-luna"
DEFAULT_PROMPT = "Explain an API endpoint in one sentence."
SUPPORT_TICKET = "I paid for my subscription twice this morning. Please refund one charge."


def read_text(response: Response) -> str:
    if response.status != "completed":
        details = response.incomplete_details
        reason = f" ({details.reason})" if details else ""
        raise SystemExit(f"Response status was {response.status}{reason}.")
    if not response.output_text:
        for item in response.output:
            if item.type == "message":
                for content in item.content:
                    if content.type == "refusal":
                        raise SystemExit(f"The model refused the request. {content.refusal}")
        raise SystemExit("The response did not include text.")
    return response.output_text


def request_text(client: OpenAI, model: str, prompt: str) -> Response:
    return client.responses.create(
        model=model,
        instructions="Use plain English for a beginner.",
        input=prompt,
        store=False,
    )


def generate_text(client: OpenAI, model: str, prompt: str) -> None:
    response = request_text(client, model, prompt)
    print(read_text(response))
    print(f"Response ID: {response.id}")
    if response.usage:
        print(f"Input tokens: {response.usage.input_tokens}")
        print(f"Output tokens: {response.usage.output_tokens}")


def continue_conversation(client: OpenAI, model: str) -> None:
    first = client.responses.create(
        model=model,
        input="My fictional bookstore is called Paper Lantern. Acknowledge its name.",
        store=True,
    )
    print(f"First reply ({first.id}): {read_text(first)}")

    second = client.responses.create(
        model=model,
        previous_response_id=first.id,
        input="What is the name of my fictional bookstore? Reply with only its name.",
        store=False,
    )
    print(f"Follow-up ({second.id}): {read_text(second)}")


def chat(client: OpenAI, model: str) -> None:
    instructions = (
        "You are a helpful conversation partner. Reply in plain English in one or two sentences."
    )
    latest_response_id = None

    print("Type exit to end the conversation.")
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_input.lower() == "exit":
            break
        if not user_input:
            continue

        response = client.responses.create(
            model=model,
            instructions=instructions,
            input=user_input,
            previous_response_id=latest_response_id,
            store=True,
        )
        print(f"Assistant: {read_text(response)}")
        latest_response_id = response.id


def extract_ticket(client: OpenAI, model: str) -> None:
    response = client.responses.create(
        model=model,
        instructions="Classify the support ticket and summarize the requested action in English.",
        input=SUPPORT_TICKET,
        store=False,
        text={
            "format": {
                "type": "json_schema",
                "name": "support_ticket",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "category": {
                            "type": "string",
                            "enum": ["billing", "technical", "other"],
                        },
                        "summary": {"type": "string"},
                    },
                    "required": ["category", "summary"],
                    "additionalProperties": False,
                },
            },
        },
    )
    ticket = json.loads(read_text(response))
    print(json.dumps(ticket, indent=2))


def inspect_response(client: OpenAI, model: str, prompt: str) -> None:
    response = request_text(client, model, prompt)

    if response.usage is None:
        print("Output tokens: unavailable")
    else:
        print(f"Output tokens: {response.usage.output_tokens}")
    print(f"Response ID: {response.id}")

    for position, item in enumerate(response.output, start=1):
        print(f"Output item {position} ({item.type})")
        print(item.to_json(indent=2))


def filter_output(client: OpenAI, model: str, prompt: str) -> None:
    response = request_text(client, model, prompt)

    for item in response.output:
        if item.type == "reasoning":
            print("Found reasoning item")
        elif item.type == "message":
            for content in item.content:
                if content.type == "output_text":
                    print(content.text)


def show_reasoning_summary(client: OpenAI, model: str, prompt: str) -> None:
    response = client.responses.create(
        model=model,
        instructions="Use plain English for a beginner.",
        input=prompt,
        reasoning={"effort": "low", "summary": "auto"},
        store=False,
    )

    for item in response.output:
        if item.type == "reasoning":
            summary = "\n".join(part.text for part in item.summary if part.text)
            if summary:
                print(f"Reasoning summary:\n{summary}")
        elif item.type == "message":
            text = "\n".join(
                part.text for part in item.content if part.type == "output_text"
            )
            if text:
                print(f"Assistant:\n{text}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    exercises = parser.add_subparsers(dest="exercise", required=True)
    text_exercise = exercises.add_parser("text", help="Generate text and inspect usage.")
    text_exercise.add_argument("--prompt", default=DEFAULT_PROMPT, help="Input to send.")
    exercises.add_parser("conversation", help="Link two turns using a response ID.")
    exercises.add_parser("structured", help="Extract a support ticket as JSON.")
    inspect_exercise = exercises.add_parser("inspect", help="Inspect each response output item.")
    inspect_exercise.add_argument("--prompt", default=DEFAULT_PROMPT, help="Input to send.")
    exercises.add_parser("chat", help="Run an interactive conversation in the terminal.")
    filter_exercise = exercises.add_parser(
        "filter-output", help="Detect reasoning items and print message text."
    )
    filter_exercise.add_argument("--prompt", default=DEFAULT_PROMPT, help="Input to send.")
    summary_exercise = exercises.add_parser(
        "reasoning-summary", help="Print reasoning summaries and assistant messages."
    )
    summary_exercise.add_argument("--prompt", default=DEFAULT_PROMPT, help="Input to send.")
    args = parser.parse_args()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY in your environment before running an exercise.")
    default_model = CHAT_MODEL if args.exercise == "chat" else DEFAULT_MODEL
    model = os.getenv("LAB_MODEL", "").strip() or default_model

    try:
        with OpenAI(api_key=api_key) as client:
            if args.exercise == "text":
                generate_text(client, model, args.prompt)
            elif args.exercise == "conversation":
                continue_conversation(client, model)
            elif args.exercise == "inspect":
                inspect_response(client, model, args.prompt)
            elif args.exercise == "chat":
                chat(client, model)
            elif args.exercise == "filter-output":
                filter_output(client, model, args.prompt)
            elif args.exercise == "reasoning-summary":
                show_reasoning_summary(client, model, args.prompt)
            else:
                extract_ticket(client, model)
    except APIStatusError as error:
        raise SystemExit(
            f"OpenAI returned HTTP {error.status_code} "
            f"({error.code or 'unknown error code'}). Request ID: {error.request_id}"
        ) from None
    except APIConnectionError:
        raise SystemExit("Could not reach OpenAI. Check your connection and try again.") from None


if __name__ == "__main__":
    main()
