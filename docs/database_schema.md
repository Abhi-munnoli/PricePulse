# Database schema

- users: admin identities and password hashes.
- products: catalogue, price boundaries, inventory, competitor reference price.
- orders: order header and total.
- order_items: product, quantity, transaction price and unit cost.
- sales_history: timestamped demand observations and model features.
- competitor_prices: competitor observations over time.
- pricing_recommendations: generated candidate recommendation and decision status.
- price_history: approved price changes and audit context.
- alerts: monitoring events and read status.
- model_metrics: model evaluation metrics.

Foreign keys connect order items, sales, recommendations, history, alerts and competitor observations to products.
