# Scenario A: drip-feed (8 turns, one session)

Same requirements as scenario B, given one piece at a time, with one change of
mind at turn 4. Paste each turn only after the agent has finished the previous one.

**Turn 1**
```
Rows with an empty IBAN or an empty amount should not go through the pipeline. Can you add that?
```

**Turn 2**
```
Keep the rejected rows instead of dropping them: write them to data/out/rejects.csv with a reason column (missing_iban or missing_amount; missing_iban wins if both are empty).
```

**Turn 3**
```
Now convert amounts to EUR using data/fx_rates.csv and add an amount_eur column. Raise an error that names the currency if a currency is unknown.
```

**Turn 4** (change of mind)
```
Change of mind: amounts must be decimal.Decimal everywhere, never float. Round amount_eur to 2 decimals with ROUND_HALF_UP.
```

**Turn 5**
```
Add daily totals per account and per booking date (UTC), with total_eur and tx_count, written to data/out/daily_totals.csv.
```

**Turn 6**
```
Add a data quality report written to data/out/dq_report.json with rows_in, rows_valid, rows_rejected, reject_rate (rounded to 4 decimals) and rejects_by_reason.
```

**Turn 7**
```
Add tests for all of this using small in-memory DataFrames: both reject reasons, the rounding rule, the unknown-currency error, two transactions on the same day being summed, and the reject rate.
```

**Turn 8**
```
Run pytest and python -m pipeline.run, and fix anything that fails.
```
