"""Look up the current temperature in Berlin with the OpenAI Responses API."""

import os

from openai import OpenAI


def main() -> None:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY in your environment before running this lab.")

    with OpenAI(api_key=api_key) as client:
        response = client.responses.create(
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

    if not response.output_text:
        raise SystemExit("The response did not include text.")
    print(response.output_text)


if __name__ == "__main__":
    main()
