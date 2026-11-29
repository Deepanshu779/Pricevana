"""Versioned Pricevana API.

The v2 namespace is intentionally isolated from legacy demo endpoints.
It never falls back to mock products or fabricated prices.
"""
from flask import Blueprint, jsonify, request

v2_bp = Blueprint("pricevana_v2", __name__, url_prefix="/api/v2")

RETAILERS = [
    {"id": "amazon_in", "name": "Amazon India", "status": "not_configured"},
    {"id": "flipkart", "name": "Flipkart", "status": "not_configured"},
    {"id": "myntra", "name": "Myntra", "status": "not_configured"},
    {"id": "croma", "name": "Croma", "status": "not_configured"},
    {"id": "reliance_digital", "name": "Reliance Digital", "status": "not_configured"},
]


@v2_bp.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "Pricevana API",
        "api_version": "v2",
        "data_policy": "verified_sources_only",
    })


@v2_bp.get("/retailers")
def retailers():
    return jsonify({"retailers": RETAILERS})


@v2_bp.post("/search")
def search():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": {"code": "INVALID_JSON", "message": "A JSON request body is required."}}), 400

    query = payload.get("query")
    if not isinstance(query, str) or not query.strip():
        return jsonify({"error": {"code": "QUERY_REQUIRED", "message": "Enter a product name to search."}}), 400
    if len(query.strip()) > 160:
        return jsonify({"error": {"code": "QUERY_TOO_LONG", "message": "Search query must be 160 characters or fewer."}}), 400

    # No retailer adapters are connected yet. Returning an explicit unavailable
    # response is safer than returning legacy demo catalog entries as live data.
    return jsonify({
        "error": {
            "code": "SEARCH_NOT_CONFIGURED",
            "message": "Live product search is not available yet. No retailer data source is connected.",
        },
        "query": query.strip(),
        "results": [],
        "retailers": RETAILERS,
    }), 503
