import unittest
from unittest.mock import patch

from requests.exceptions import HTTPError

from main import convert_timezone


class TimezoneConverterTests(unittest.TestCase):
    def test_converts_new_york_time_to_london_time(self):
        with patch("main.requests.post") as post:
            post.return_value.json.return_value = {"dateTime": "2025-01-20T19:30:00"}
            result = convert_timezone(
                "2025-01-20T14:30:00", "America/New_York", "Europe/London"
            )

        post.assert_called_once_with(
            "https://api.opentimezone.com/convert",
            json={
                "dateTime": "2025-01-20T14:30:00",
                "fromTimezone": "America/New_York",
                "toTimezone": "Europe/London",
            },
        )
        post.return_value.raise_for_status.assert_called_once_with()
        self.assertEqual(result, "Time in Europe/London: 2025-01-20T19:30:00")

    def test_formats_http_error(self):
        with patch("main.requests.post") as post:
            post.return_value.raise_for_status.side_effect = HTTPError("Service unavailable")
            result = convert_timezone(
                "2025-01-20T14:30:00", "America/New_York", "Europe/London"
            )

        post.return_value.json.assert_not_called()
        self.assertEqual(result, "Error converting timezone: Service unavailable")
