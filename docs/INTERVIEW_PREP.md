# Interview Preparation — `ecommerce-operations-benchmark`

- **Category:** Ecommerce and Retail Operations
- **Target Role:** Ecommerce Expert
- **Architecture:** Order-to-payment reconciliation detecting missing and mismatched amounts.
- **Key Design Decision:** Using 0.01 tolerance for floating-point currency comparisons.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`1/1` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `ecommerce-operations-benchmark` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
