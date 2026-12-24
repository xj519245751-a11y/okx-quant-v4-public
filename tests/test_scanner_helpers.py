import unittest

import market_scan_v4 as okx
import market_scan_v4_binance as binance

SCANNERS = (okx, binance)

class ScannerHelperTests(unittest.TestCase):
    def test_safe_float_rejects_non_finite_values(self):
        for scanner in SCANNERS:
            self.assertEqual(scanner.safe_float('12.5'), 12.5)
            self.assertEqual(scanner.safe_float('nan', 7), 7)
            self.assertEqual(scanner.safe_float('not-a-number', 3), 3)

    def test_percentage_change_handles_zero_previous_value(self):
        for scanner in SCANNERS:
            self.assertEqual(scanner.percentage_change(10, 0), 0.0)
            self.assertAlmostEqual(scanner.percentage_change(110, 100), 10.0)

    def test_ema_and_rsi(self):
        for scanner in SCANNERS:
            self.assertEqual(scanner.calculate_ema([], 20), [])
            ema = scanner.calculate_ema([1.0, 2.0, 3.0], 2)
            self.assertEqual(len(ema), 3)
            self.assertGreater(ema[-1], ema[0])
            self.assertEqual(scanner.calculate_rsi(list(range(1, 20))), 100.0)

    def test_closed_candle_filter_drops_open_and_duplicate_candles(self):
        timeframe, now = 60_000, 300_000
        candles = [[0, 1, 2, 0.5, 1.5, 10], [0, 1, 2, 0.5, 1.6, 11], [240_000, 1, 2, 0.5, 1.7, 12], [300_000, 1, 2, 0.5, 1.8, 13]]
        for scanner in SCANNERS:
            result = scanner.filter_closed_candles(candles, timeframe, now)
            self.assertEqual([row[0] for row in result], [0, 240_000])
            self.assertEqual(result[0][4], 1.6)

    def test_okx_turnover_prefers_quote_volume(self):
        ticker = {'last': 10, 'info': {'volCcyQuote24h': '12345', 'volCcy24h': '100'}}
        self.assertEqual(okx.get_turnover(ticker, {'contractSize': 1}), 12345.0)

    def test_binance_turnover_prefers_quote_volume(self):
        ticker = {'last': 10, 'quoteVolume': '12345', 'baseVolume': 100}
        self.assertEqual(binance.get_turnover(ticker, {'contractSize': 1}), 12345.0)

    def test_binance_turnover_uses_raw_quote_volume_when_normalized_missing(self):
        ticker = {'last': 10, 'info': {'quoteVolume': '12345', 'volume': '100'}}
        self.assertEqual(binance.get_turnover(ticker, {'contractSize': 1}), 12345.0)

if __name__ == '__main__':
    unittest.main()