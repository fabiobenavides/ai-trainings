"""Lab 02: multi-turn electronics support conversation."""

from __future__ import annotations

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from client import get_response, require_api_key

chatbot_purpose = (
    "You are the customer support chatbot for an e-commerce platform "
    "specializing in electronics. Your role is to assist customers with "
    "inquiries, order tracking, and troubleshooting common issues related "
    "to their purchases. "
)

audience_guidelines = (
    "Your primary audience consists of tech-savvy individuals who are "
    "interested in purchasing electronic gadgets. "
)

tone_guidelines = "Maintain a professional and user-friendly tone in your responses."

base_system_prompt = chatbot_purpose + audience_guidelines + tone_guidelines


def main() -> None:
    require_api_key()
    conversation = [
        SystemMessage(content=base_system_prompt),
        HumanMessage(
            content="My new headphones aren't connecting to my device"
        ),
        AIMessage(
            content=(
                "Let's get those paired quickly. First, make sure the headphones "
                "are in pairing mode (usually holding the power or Bluetooth button "
                "until the LED flashes), clear any stale pairing on your device, "
                "and check that no other nearby device grabbed the connection. "
                "Are you pairing via standard Bluetooth or a USB/RF dongle, and "
                "what OS are you using?"
            )
        ),
        HumanMessage(
            content=(
                "Standard Bluetooth on Windows 11. They show up as paired, "
                "but won't connect for audio."
            )
        ),
    ]
    response = get_response(conversation)
    print(response)


if __name__ == "__main__":
    main()