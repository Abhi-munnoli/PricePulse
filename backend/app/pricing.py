import numpy as np
from .ml import predict_demand

def optimize_price(product, objective="profit", max_change_pct=15.0, competitor_cap=True):
    if product.stock <= 0:
        raise ValueError("Product is out of stock; pricing recommendation is disabled.")
    lower = max(float(product.min_price), float(product.cost_price))
    upper = float(product.max_price)
    change = max(float(product.current_price) * max_change_pct / 100, .01)
    lower = max(lower, float(product.current_price) - change)
    upper = min(upper, float(product.current_price) + change)
    if competitor_cap and product.competitor_price > 0:
        upper = min(upper, max(lower, float(product.competitor_price) * 1.15))
    if upper < lower:
        raise ValueError("No feasible candidate price under configured restrictions.")
    candidates = np.linspace(lower, upper, 41)
    best = None
    for price in candidates:
        features = {
            "category": product.category, "price": float(price),
            "competitor_price": float(product.competitor_price or price),
            "stock": int(product.stock), "day_of_week": 2, "month": 11,
            "festival": 0, "recent_avg": 5.0, "discount_pct": max(0, (product.max_price-price)/max(product.max_price,1)*100)
        }
        try:
            demand = predict_demand(features)["demand"]
            source = "machine_learning"
        except Exception:
            # Transparent deterministic fallback when model artifacts are unavailable.
            base = max(1.0, 5.0 + product.stock * .025)
            demand = base * (max(product.cost_price, 1) / max(price, 1)) ** 1.2
            source = "rule_based_fallback"
        units = min(float(product.stock), max(0.0, demand))
        revenue = float(price) * units
        profit = (float(price) - float(product.cost_price)) * units
        score = revenue if objective == "revenue" else profit
        if objective == "balanced":
            stock_utilization = units / max(product.stock, 1)
            score = .65 * profit + .25 * revenue + .10 * revenue * stock_utilization
        item = {"price": round(float(price), 2), "demand": round(demand, 2), "units": round(units, 2), "revenue": round(revenue, 2), "profit": round(profit, 2), "score": score, "source": source}
        if best is None or item["score"] > best["score"]:
            best = item
    return {
        "current_price": float(product.current_price), "recommended_price": best["price"],
        "price_change": round(best["price"] - product.current_price, 2),
        "change_pct": round((best["price"] / product.current_price - 1) * 100, 2),
        "predicted_demand": best["demand"], "expected_units": best["units"],
        "expected_revenue": best["revenue"], "expected_profit": best["profit"],
        "objective": objective, "model_source": best["source"],
        "explanation": f"Selected price ₹{best['price']:.2f} using {objective} objective. Demand source: {best['source']}. Price, cost, stock and change constraints were applied."
    }
