import unittest

from H2X_HOURLY_DOUBLE.collect_market_snapshot import API_HOSTS, parse_closed_klines, spread_bps


class SnapshotValidationTests(unittest.TestCase):
    def test_documented_public_market_data_host_is_primary(self):
        self.assertEqual(API_HOSTS[0], "https://data-api.binance.vision")

    def test_closed_candle_filter_excludes_active_candle(self):
        rows = []
        for minute in range(61):
            open_time = minute * 60_000
            close_time = open_time + 59_999
            rows.append([open_time, "10", "11", "9", "10.5", "2", close_time, "21"])
        parsed = parse_closed_klines(rows, server_time_ms=60 * 60_000)
        self.assertEqual(len(parsed), 60)
        self.assertEqual(parsed[-1]["open_time_ms"], 59 * 60_000)

    def test_spread_bps(self):
        self.assertEqual(spread_bps(100.0, 100.1), 9.995002)

    def test_invalid_bid_ask_rejected(self):
        with self.assertRaises(ValueError):
            spread_bps(101.0, 100.0)

    def test_malformed_kline_rejected(self):
        with self.assertRaises(ValueError):
            parse_closed_klines([[1, "broken"]], server_time_ms=100_000)


if __name__ == "__main__":
    unittest.main()
