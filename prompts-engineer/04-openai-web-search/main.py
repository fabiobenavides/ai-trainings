"""Run a web search exercise with the OpenAI Responses API."""

import argparse
import os

from openai import OpenAI
from openai.types.responses import Response


def look_up_temperature(client: OpenAI) -> Response:
    return client.responses.create(
        model="gpt-6-luna",
        input=(
            "What is the current temperature in Berlin, Germany, in degrees Celsius? "
            "Cite your source and include the local observation time if available. "
            "If you cannot verify a current reading, say so."
        ),
        tools=[{"type": "web_search"}],
        tool_choice="required",
        store=False,
    )


def look_up_stock_sources(client: OpenAI) -> Response:
    response = client.responses.create(
        model="gpt-6-luna",
        tools=[{"type": "web_search"}],
        tool_choice="required",
        input="What is the current stock price of Netflix?",
        include=["web_search_call.action.sources"],
        store=False,
    )

    for item in response.output:
        if item.type == "web_search_call" and item.action.type == "search":
            print(item.action.sources)

    return response


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "exercise",
        nargs="?",
        choices=("weather", "sources"),
        default="weather",
        help="Look up the temperature (weather) or print stock quote sources (sources).",
    )
    args = parser.parse_args()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY in your environment before running this lab.")

    with OpenAI(api_key=api_key) as client:
        if args.exercise == "sources":
            response = look_up_stock_sources(client)
        else:
            response = look_up_temperature(client)

    if not response.output_text:
        raise SystemExit("The response did not include text.")
    print(response.output_text)


if __name__ == "__main__":
    main()
