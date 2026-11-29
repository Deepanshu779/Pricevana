# Existing Code Audit — Pricevana 2.0

This audit records concrete issues found in the existing code before migration. Legacy files remain untouched on the migration branch so the current app can continue to run while replacements are built.

## Confirmed issues

### Price prediction
- `backend/app/services/ml_engine.py` generates 30 prices with `numpy.random.uniform`, fits LinearRegression to those synthetic values, and predicts seven future points.
- The output is not a forecast trained on observed retailer price history. It must not be presented as real historical data or a reliable buying signal.
- The existing rule-based advice makes confident statements about likely price movement despite the synthetic input.

### Product comparison
- `backend/app/api/predictor.py` creates comparison prices by applying seeded random percentage variations to a supplied current price.
- The endpoint marks these generated entries as available and returns retailer search URLs. These are not verified retailer offers.

### Scraping
- `backend/app/services/scraper.py` contains `generate_mock_product`, which derives a title from a URL and generates a price from a URL hash.
- Scraping failures and unsupported retailers can fall back to this generated product, so a successful response does not necessarily mean a real price was extracted.
- Current scraper selectors cover Amazon and Flipkart only; Myntra is listed in configuration but does not have a dedicated extraction implementation in the inspected path.

### Search and deals
- `backend/app/api/deals.py` reads search results and deals from `backend/app/data/mock_db.py`.
- These results must not be labeled as live product discovery or current deals.

### Workspace
- `backend/app/api/workspace.py` uses in-memory lists/dictionaries for alerts, inbox, and wallet state.
- Posting an inbox item constructs a synthetic order email and credits simulated cashback/coins.
- Wallet withdrawal changes an in-memory balance without a payment provider.
- Coupon and gift-card routes use hardcoded mock data.

### Tests
- Existing `tests/test_app.py` asserts successful responses for mock search, deals, catalog prediction, wallet, coupons, gift cards, and simulated order flows.
- These tests currently validate demo behavior, not the truthfulness or persistence of real shopping data.

## Migration decisions
- Do not delete legacy endpoints during the first migration milestone.
- New core functionality lives under `/api/v2` and must never import the legacy mock database.
- New v2 search returns a clear `503 SEARCH_NOT_CONFIGURED` response until a verified retailer adapter exists. This is intentional; empty or unavailable data is better than fabricated offers.
- The v2 retailer registry currently identifies all five planned retailers as `not_configured`. Do not claim retailer support until each adapter passes source, freshness, product identity, and price validation.
