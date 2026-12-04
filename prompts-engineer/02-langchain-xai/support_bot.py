"""Lab 02: electronics e-commerce customer support chatbot."""

from __future__ import annotations

from langchain_core.messages import HumanMessage, SystemMessage

from client import get_response, require_api_key

# Define the purpose of the chatbot
chatbot_purpose = (
    "You are the customer support chatbot for an e-commerce platform "
    "specializing in electronics. Your role is to assist customers with "
    "inquiries, order tracking, and troubleshooting common issues related "
    "to their purchases. "
)

# Define audience guidelines
audience_guidelines = (
    "Your primary audience consists of tech-savvy individuals who are "
    "interested in purchasing electronic gadgets. "
)

# Define tone guidelines
tone_guidelines = "Maintain a professional and user-friendly tone in your responses."

base_system_prompt = chatbot_purpose + audience_guidelines + tone_guidelines


def main() -> None:
    require_api_key()
    messages = [
        SystemMessage(content=base_system_prompt),
        HumanMessage(content="My new headphones aren't connecting to my device"),
    ]
    response = get_response(messages)
    print(response)


if __name__ == "__main__":
    main()