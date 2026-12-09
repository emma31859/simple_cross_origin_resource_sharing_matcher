import unittest

from simple_cross_origin_resource_sharing_matcher import match_origin


class MatchOriginTests(unittest.TestCase):
    def test_exact_match(self):
        self.assertTrue(match_origin("https://example.org", "https://example.org"))

    def test_exact_mismatch(self):
        self.assertFalse(match_origin("https://example.org", "https://other.example"))

    def test_wildcard_allows_anonymous(self):
        self.assertTrue(match_origin("https://example.org", "*"))

    def test_wildcard_rejects_credentials(self):
        # The Fetch standard forbids ``*`` when credentials are included.
        self.assertFalse(match_origin("https://example.org", "*", credentials=True))

    def test_empty_origin_matches_only_empty_allow(self):
        self.assertTrue(match_origin("", ""))
        self.assertFalse(match_origin("", "https://example.org"))

    def test_case_sensitive(self):
        # Origins are compared byte-for-byte; ``HTTPS://EXAMPLE.ORG`` is a
        # different serialization and must not match.
        self.assertFalse(match_origin("HTTPS://EXAMPLE.ORG", "https://example.org"))

    def test_trailing_slash_is_not_ignored(self):
        self.assertFalse(match_origin("https://example.org/", "https://example.org"))

    def test_default_port_is_not_ignored(self):
        self.assertFalse(match_origin("https://example.org:443", "https://example.org"))

    def test_null_origin(self):
        # ``null`` is a valid serialized origin for opaque origins.
        self.assertTrue(match_origin("null", "null"))
        self.assertFalse(match_origin("null", "https://example.org"))

    def test_multiple_origins_in_allow_header_are_not_supported(self):
        # The spec does not allow a space-separated list; we treat the
        # whole string as one origin and therefore reject it.
        self.assertFalse(
            match_origin(
                "https://example.org",
                "https://example.org https://other.example",
            )
        )

    def test_credentials_with_exact_match(self):
        self.assertTrue(
            match_origin(
                "https://example.org",
                "https://example.org",
                credentials=True,
            )
        )


if __name__ == "__main__":
    unittest.main()
