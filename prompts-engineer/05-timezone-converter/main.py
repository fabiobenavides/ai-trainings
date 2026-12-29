import json

import requests


def convert_timezone(date_time: str, from_timezone: str, to_timezone: str) -> str:
    """Convert a datetime from one timezone to another.

    Args:
        date_time: The local datetime string in ISO format.
        from_timezone: Source timezone.
        to_timezone: Target timezone.

    Returns:
        A string with the converted datetime and timezone information.
    """
    # Set the API endpoint.
    url = "https://api.opentimezone.com/convert"

    # Map each JSON field to a function argument.
    payload = {
        "dateTime": date_time,
        "fromTimezone": from_timezone,
        "toTimezone": to_timezone,
    }

    try:
        # Send the JSON payload and read the converted time.
        response = requests.post(url, json=payload)
        response.raise_for_status()

        data = response.json()
        converted_time = data.get("dateTime", "N/A")
        return f"Time in {to_timezone}: {converted_time}"
    except requests.exceptions.RequestException as error:
        return f"Error converting timezone: {error}"


if __name__ == "__main__":
    result = convert_timezone("2025-01-20T14:30:00", "America/New_York", "Europe/London")
    print(result)
