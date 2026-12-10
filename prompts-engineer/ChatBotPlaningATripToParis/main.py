import os
import sys

from openai import OpenAI


model = "openai/gpt-oss-20b"
questions = [
    "How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?",
    "Where is the Arc de Triomphe?",
    "What are the must-see artworks at the Louvre Museum?",
]


def plan_trip(client: OpenAI) -> list[dict[str, str]]:
    conversation = [
        {
            "role": "system",
            "content": (
                "You are a Paris tour guide. Answer directly in one short English "
                "sentence. For artwork recommendations, list three titles only. "
                "For driving distances, give an estimate in miles and mention "
                "that the distance depends on the route."
            ),
        }
    ]
    for question in questions:
        conversation.append({"role": "user", "content": question})
        response = client.chat.completions.create(
            model=model,
            messages=conversation,
            temperature=0.0,
            reasoning_effort="low",
            max_tokens=100,
        )
        answer = response.choices[0].message.content
        if not answer or not answer.strip():
            raise RuntimeError("The Groq API returned an empty response.")
        response_message = {"role": "assistant", "content": answer}
        conversation.append(response_message)
    return conversation


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    if not os.getenv("GROQ_API_KEY"):
        raise SystemExit("Set GROQ_API_KEY before running the chatbot.")
    client = OpenAI(
        api_key=os.environ["GROQ_API_KEY"],
        base_url="https://api.groq.com/openai/v1",
    )
    conversation = plan_trip(client)
    for message in conversation[1:]:
        print(f"{message['role']}: {message['content']}\n")
