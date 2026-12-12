from unittest import TestCase
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

from tools.check_profile import request_url


class ProfileLinks(TestCase):
    def test_responses(self):
        url = "https://example.org/"
        for codes, status, methods in [
            ([503, 200], "ok", ["HEAD", "HEAD"]),
            ([502, 503, 504], "warning", ["HEAD"] * 3),
            ([404], "error", ["HEAD"]),
            ([405, 503, 200], "ok", ["HEAD", "GET", "GET"]),
            ([405, 404], "error", ["HEAD", "GET"]),
        ]:
            with self.subTest(codes=codes), patch("time.sleep"), patch("urllib.request.urlopen") as send:
                ok = MagicMock()
                ok.__enter__.return_value.getcode.return_value = 200
                send.side_effect = [
                    ok if c == 200 else HTTPError(url, c, "response", {}, None)
                    for c in codes
                ]
                self.assertEqual(request_url(url)[0], status)
                self.assertEqual([call.args[0].method for call in send.call_args_list], methods)
