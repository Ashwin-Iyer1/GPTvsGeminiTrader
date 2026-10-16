# GPT × Gemini · Comparison Studio

A reproducible comparison workspace for the original model-selected stock
experiment. Inspect capital, execution timing, entry costs, cash, drawdown and
position attribution before connecting a provider or broker.

**The default data is synthetic.** Invented tickers, mathematical price paths and
hand-authored selections demonstrate the software. They are not actual GPT or
Gemini responses, investment returns, or evidence that one model outperforms.

![Comparison studio](docs/comparison-studio.png)

## Run the studio

```sh
python -m http.server 4192 --bind 127.0.0.1
# Open http://127.0.0.1:4192/studio/
node --test tests/*.test.mjs
python -m unittest discover -s tests -p 'test_*.py'
```

No dependencies or credentials are needed for the UI or tests. `studio/` is a
portable static site. Change selections, capital, fees or slippage; move through
the timeline; inspect each position; and export the complete experiment and audit.
The JSON editor accepts explicit provenance and a complete price matrix. It
rejects missing prices, unknown assets, duplicate dates and invalid selections.

## Experiment contract

`studio/engine.js` is shared by the browser and Node tests. The editable fixture
shows the schema: `schemaVersion: 1`, `kind` (`synthetic` or `user-provided`), a
provenance string, `decisionAt`, unique uppercase `selections.A/B`, and at least
three increasing dated `prices` rows with a complete `close` mapping.

The decision is frozen at the first observation. Both lanes and an equal-weight
full-universe baseline get identical capital. Each position receives an equal
allocation minus one entry fee. Fills use the **next observation's close** plus
adverse slippage; shares are floored to six decimals and residual capital stays
cash. Portfolios then buy and hold. Drawdown includes initial capital and entry
cost drag. Position costs and values reconcile to portfolio P&L.

Marks exclude exit costs, taxes, cash interest and dividends beyond adjustments
already present in supplied prices. The UI cannot prove selections were generated
in advance: its timing attestation is a provenance statement, not certification.
Real studies should retain prompts, model versions, timestamped news, raw responses,
rejected runs and a documented price source, then evaluate independent periods.
A favorable replay alone does not validate a strategy.

## Legacy integration fixes

The original Python adapters remain available:

- Imports no longer connect to a broker, provider, database, news API or SMTP.
  Optional dependencies and clients initialize only when explicitly used.
- `main.py` defaults to an offline explanation. `--paper-orders` enables the
  legacy broker/database path. Notifications separately require
  `ENABLE_NOTIFICATIONS=1`. No external operation was run for this update.
- Both providers share strict parsing: commas do not merge symbols, duplicates
  are removed, and `BRK.B` / `BF-B` retain class separators.
- Whole-basket retries were removed to avoid repeating partially submitted
  orders. The manual Gemini function no longer shadows its imported module.
- HTTP reads have timeouts/status checks; database platform names are allowlisted.

The legacy path is **not a validated execution system**: its ledger still records
requested allocations rather than complete broker fill-event reconciliation. An
interrupted run needs manual reconciliation. `requirements.txt` is for that path
only. Configure provider model IDs explicitly with `OPENAI_MODEL` and
`GEMINI_MODEL`; provider SDK compatibility and live account flows were not tested.
The offline studio never imports or invokes these adapters.

## Verification

11 Node tests cover next-observation execution, attribution identities, cost drag,
known drawdown, equal-selection parity, timeline isolation, invalid data and
deterministic fixtures. Four standard-library Python tests check parsing and
import safety with network sockets blocked. GitHub Actions runs both without keys.
