import unittest

from matrix import build_matrix


class MatrixTest(unittest.TestCase):
    def test_only_selected_channels_and_default_aliases(self):
        releases = [
            {"channel-version": "11.0", "latest-runtime": "11.0.1", "latest-sdk": "11.0.101"},
            {"channel-version": "10.0", "latest-runtime": "10.0.16", "latest-sdk": "10.0.405"},
            {"channel-version": "9.0", "latest-runtime": "9.0.23", "latest-sdk": "9.0.316"},
        ]
        rows = build_matrix({"versions": [10, 11], "default": 10}, releases)
        self.assertEqual(rows, [
            {"runtime": "10.0.16", "sdk": "10.0.405",
             "base": "10.0.16 10.0 10 latest",
             "chrome": "10.0.16-chrome-deps 10.0-chrome-deps 10-chrome-deps latest-chrome-deps"},
            {"runtime": "11.0.1", "sdk": "11.0.101",
             "base": "11.0.1 11.0 11",
             "chrome": "11.0.1-chrome-deps 11.0-chrome-deps 11-chrome-deps"},
        ])

    def test_missing_channel_or_non_stable_version_blocks_publication(self):
        for releases in ([], [{"channel-version": "11.0", "latest-runtime": "11.0.0-rc.1",
                               "latest-sdk": "11.0.100"}]):
            with self.subTest(releases=releases), self.assertRaises(ValueError):
                build_matrix({"versions": [11], "default": 11}, releases)
