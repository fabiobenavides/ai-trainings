"""Lab 02: zero-shot rewrite of a technical laptop spec into plain, non-technical language."""

from __future__ import annotations

from client import get_response, require_api_key

# Dense technical laptop description for a non-technical rewrite.
# Zero-shot: instruct plain language with no examples.
SPECS = (
    "This ultrabook ships with an Intel Core Ultra 7 155H (16 cores / 22 threads, "
    "up to 4.8 GHz turbo), 32 GB LPDDR5X-7467 soldered RAM, and a 1 TB PCIe 4.0 NVMe SSD. "
    "The 14-inch OLED panel is 2880×1800, 120 Hz, 400 nits, DCI-P3 100%, with "
    "hardware-level HDR and a 0.2 ms GtG response. Graphics are handled by Intel Arc "
    "Graphics with Xe-LPG; discrete GPU is not present. Connectivity includes "
    "2× Thunderbolt 4, 1× USB-A 3.2 Gen2, HDMI 2.1, Wi-Fi 6E, and Bluetooth 5.3. "
    "The chassis is CNC-machined aluminum, 1.3 kg, 14.9 mm thin, with a 70 Wh battery "
    "rated for ~12 hours of mixed use and 65 W USB-C PD charging."
)


def main() -> None:
    require_api_key()
    prompt = f"""
Rewrite the following laptop description for non-technical users.
Keep the same facts, but explain them in plain language and focus on everyday benefits
(speed for work and multitasking, screen quality, ports, weight, battery life).
Avoid jargon, or briefly explain any term you must keep.
Reply with only the rewritten description.

Description:
{SPECS}
""".strip()
    print(f"Prompt: {prompt}")
    print(f"Response: {get_response(prompt)}")


if __name__ == "__main__":
    main()
