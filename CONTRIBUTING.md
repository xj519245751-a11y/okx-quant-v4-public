# Contributing

Thanks for considering a contribution.

## Before opening a pull request

1. Keep changes focused and explain the problem they solve.
2. Do not include API keys, notification tokens, account credentials, private configuration, generated reports, or personal data.
3. Run the local checks:

   ```bash
   python -m pip install -r requirements.txt
   python -m compileall -q market_scan_v4.py market_scan_v4_binance.py tests
   python -m unittest discover -s tests -v
   ```

4. Describe assumptions about exchange data, candle boundaries, and market filters.
5. Do not describe a score or scan result as a probability of profit.

## Pull requests

Include a concise summary, test evidence, and known limitations. Changes affecting screening behavior should include tests.
