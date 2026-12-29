# 05 Define a Time Zone Conversion Function

You are building a scheduling assistant that helps people coordinate meetings across time zones. Trace a Python function that sends a local date and time, a source zone, and a target zone to OpenTimezone and formats the converted time.

## Setup

Use Python 3.11 or later and [uv](https://docs.astral.sh/uv/). From the repository root, run these commands.

```powershell
cd prompts-engineer/05-timezone-converter
uv sync
```

## Exercise

Open [main.py](main.py) and follow the request through `convert_timezone`.

1. Find the endpoint in `url`.
2. Match each function argument to its `payload` key `dateTime`, `fromTimezone`, or `toTimezone`.
3. Find where the code passes the dictionary to `requests.post` through its `json=` argument. Requests serializes the dictionary for you.
4. Check the supplied example using the commands below. It converts January 20, 2025 at 14:30 in `America/New_York` to `Europe/London`.

The function checks the HTTP status before reading the response's `dateTime` field. [OpenTimezone API documentation](https://opentimezone.com/getting-started/)

## Check your work

Run the offline tests to check the endpoint, JSON body, formatted result, and HTTP error handling.

```powershell
uv run python -m unittest -v
```

Run the example against OpenTimezone when you have network access.

```powershell
uv run python main.py
```

Expected output for the supplied example:

```text
Time in Europe/London: 2025-01-20T19:30:00
```
