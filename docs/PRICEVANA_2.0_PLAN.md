# Pricevana 2.0 — Product & Engineering Plan

## Product direction
Pricevana is an AI-powered shopping intelligence platform. Its core job is to help shoppers discover products, compare trustworthy offers, understand price history, and make informed buying decisions.

The product name **Pricevana** remains unchanged.

## Product principles
1. Real data only. Never invent prices, discounts, availability, reviews, price history, or transactions.
2. Show provenance. Every offer should identify its retailer, source URL, observation time, and freshness.
3. Be honest about uncertainty. Forecasts are unavailable until sufficient genuine historical observations exist.
4. Fail safely. If a retailer blocks access or data is stale, explain that instead of fabricating a fallback.
5. Privacy by design. Collect only the account and alert data needed for the product.
6. Keep the experience focused. Shopping intelligence is the core; simulated wallet, gift-card, inbox, and cashback features are out of scope unless backed by real providers and a clear user need.

## Initial retailer scope
- Amazon India
- Flipkart
- Myntra
- Croma
- Reliance Digital

Retailer integrations must be implemented only through permitted, reliable data sources and must respect each retailer's terms and access controls. A retailer is not considered supported until its product identity, price, availability, source URL, and observation timestamp can be validated.

## Core product journeys
1. Search for a product by name or paste a product URL.
2. View normalized product details and verified offers from supported retailers.
3. Compare total prices and availability with source links and timestamps.
4. Save a product and set a target-price alert.
5. Review observed price history when enough genuine observations exist.
6. Ask the shopping assistant for recommendations using explicit user constraints such as budget, use case, and preferences.

## Rebuild strategy: hybrid migration
- Preserve the existing Flask application and useful validation/scraping modules while auditing each one.
- Keep the current production experience intact during the migration.
- Build the new experience in an isolated versioned frontend path.
- Replace mock-backed endpoints incrementally with persistent, tested services.
- Do not delete legacy modules until their replacement is verified.

## Initial architecture direction
- Frontend: React + TypeScript + Vite (introduced as a separate app; legacy HTML frontend remains available during migration).
- Backend: Python + Flask initially, with modular service boundaries. Do not migrate frameworks without a demonstrated need.
- Database: PostgreSQL for users, products, offers, observations, watchlists, and alerts.
- Data access: retailer-specific adapters behind a common interface; no silent mock fallback.
- AI: a provider-agnostic assistant service. AI responses must be grounded in retrieved product/offer data and clearly distinguish facts from suggestions.
- Deployment: retain current deployment until the replacement passes tests and smoke checks.

## Data model baseline
- Product: canonical identity, title, brand, model/variant, category, image URL when verified.
- Retailer: retailer identity and supported integration status.
- Offer: product, retailer, current observed price, currency, availability, product URL, source, observed timestamp.
- PriceObservation: offer, price, availability, observed timestamp, collection status.
- User: authentication identity and preferences.
- WatchlistItem: user, product/offer, target price, active status.
- Alert: user, watchlist item, trigger reason, delivery status, timestamps.

## Milestones
### M0 — Foundation
- Create an isolated migration branch.
- Document product principles, scope, architecture, and acceptance criteria.
- Inventory existing endpoints, mock data, persistence, and tests.

### M1 — Trustworthy core
- Establish database schema and migrations.
- Implement product/offer/observation contracts.
- Remove random price forecasts and mock fallbacks from any new core path.
- Add health/readiness endpoints and meaningful tests.

### M2 — New frontend
- Build responsive light/dark application shell.
- Add search, product comparison, product detail, watchlist, and assistant surfaces.
- Connect only to verified backend contracts.

### M3 — Retailer integrations
- Add and validate retailer adapters one by one.
- Display source and freshness metadata.
- Mark unavailable integrations clearly; never return fabricated data.

### M4 — Alerts and assistant
- Add persistent target-price alerts and delivery.
- Ground assistant recommendations in current verified offers and observed history.

### M5 — Release readiness
- Run automated tests, security checks, accessibility checks, and deployment smoke tests.
- Switch production only after the replacement meets acceptance criteria.

## Acceptance criteria
- No hardcoded/mock prices are presented as live offers.
- No random synthetic observations are used for price history or forecasts.
- Every displayed offer has a retailer, source URL, observed timestamp, and explicit availability state.
- Unsupported or blocked retailer requests return a clear unavailable state.
- User watchlists and alerts persist across restarts.
- Tests cover success, stale data, missing data, blocked sources, and invalid input.
- Existing production is not overwritten during migration.
