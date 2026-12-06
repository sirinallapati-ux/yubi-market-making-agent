# Problem 3 — Adversarial Market-Making Agent

**Candidate Name:** Hema Durga Siri  
**Institution & Roll Identifier:** VIT-AP University | 23BCB7220  
**GitHub Repository Link:** https://github.com/sirinallapati-ux/yubi-market-making-agent  
**Target Commit Hash:** 2a9533e6dcb6057e6d8adfe434ce63946bd3b32a

## 1. Problem Definition
The objective is to design an automated market-making agent that provides
two-sided quotes while managing inventory and exposure to adverse order flow.
This submission implements a prototype evaluated against a deterministic
synthetic market included in the repository.

## 2. Solution Approach with Use Case
At each simulation step, the market updates its reference mid-price and emits
market-toxicity and order-direction signals. The agent calculates a bid and ask,
then the simulator determines whether an incoming order interacts with either
side. The agent records fills, cash, inventory, and mark-to-market equity.

The design uses an inventory-aware reservation price and widens the quoted
spread when the supplied toxicity or volatility estimate rises. This prioritizes
a transparent, testable baseline over a complex strategy that cannot be
validated in the available environment.

## 3. User Interface Design
The prototype is command-line based. Running the module prints a JSON summary
containing steps, fills, ending inventory, cash, reference price, and
mark-to-market P&L.

## 4. System Architecture & Technical Approach
The implementation is split into three modules: `agent.py` owns quoting,
inventory limits, fill accounting and valuation; `market.py` generates seeded
synthetic price and order-flow events; `main.py` orchestrates the simulation
and checks invariants. Python's standard library is used, avoiding third-party
runtime dependencies.

The reservation price is:
`mid_price - inventory * inventory_skew`.
The half-spread includes a base component plus non-negative volatility and
toxicity adjustments. The inventory limit is enforced before every fill.

## 5. Invariants, Concurrency & Edge Conditions
The simulation checks that bid is below ask and inventory remains within the
configured position limit after each step. Fill execution rejects non-positive
quantities, invalid sides, and fills that would breach the position limit.
Tests cover quote ordering, toxicity spread widening, inventory limits, cash
accounting, and deterministic simulation output. The current simulator is
single-threaded; concurrent order handling is outside this prototype's scope.

## 6. Empirical Benchmarks & Performance Metrics


The agent was executed for 1,000 simulation steps using the default seeded simulation configuration.

**Observed Simulation Results:**

| Metric | Result |
|---|---:|
| Simulation Steps | 1,000 |
| Fill Count | 956 |
| Final Inventory | 8 |
| Final Cash | -535.8009 |
| Final Mid Price | 94.6839 |
| Starting Equity | 0.0000 |
| Final Equity | 221.6699 |
| Mark-to-Market P&L | 221.6699 |

The simulation produced a positive mark-to-market P&L of 221.6699 under the tested synthetic market conditions. This represents one simulation run and does not establish general or real-world trading profitability.

No latency or throughput claims are made because a production exchange adapter and statistically broad benchmark harness are not included.
## 7. Trade-Off Analysis & Scalability Limits
The strategy is intentionally simple and explainable. A fixed inventory skew
and heuristic toxicity widening are easy to test but may underperform adaptive
or statistically calibrated approaches. The synthetic simulator does not
model queue priority, partial fills, fees, latency, hidden liquidity, or a full
limit-order book. A production extension would add event-driven order-book
state, calibrated toxicity estimation, fee-aware optimization, and latency
measurement.

## 8. AI Assistance Audit Log
AI assistance was used for understanding the project architecture, debugging the Python execution environment, explaining the market-making logic, reviewing documentation, and guiding test execution.

The candidate executed the project and observed the simulation output and automated test results.

Validation performed:

Python simulation executed successfully.

Pytest: 5 tests passed.

Python unittest: 5 tests passed.

The implementation and results should be reviewed by the candidate before final submission. No production performance or profitability claims are made.
