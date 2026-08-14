## 1. Mission

This project aims to replicate a risk analysis for a fictional financial firm. Its objective is to evaluate whether the portfolio's potential losses can end up consuming all available capital and to compare possible decisions to reduce this risk.

The idea comes from the dilemma in the movie *Margin Call*: a portfolio that looks acceptable under normal conditions can become unsustainable when volatility, losses, and correlations between risky assets rise simultaneously.

My objective is to learn and apply Monte Carlo simulations, VaR, CVaR, stress testing, forced liquidations, and backtesting using historical data.


## 2. Fictional Firm

This firm represents an investment desk exposed to credit and market risk. It maintains a portfolio of traded assets that act as proxies for a structured-asset portfolio.

Initial parameters:

- Initial portfolio value: $100 million.
- Own capital: $8 million.
- Risk time horizon: 10 trading days.
- Confidence level: 99%.
- Initial cash: included in the portfolio or configured separately.
- Leverage: 12.5x.


## 3. Initial Portfolio

The portfolio is formed by real ETFs with public historical data. Each ETF represents a risk exposure; they do not represent an exact equivalent of a structured product.

| Ticker | Weight | Role | Interpretation |
|---|---:|---|---|
| HYG | 45% | High-yield corporate credit | Main source of credit risk; proxy for higher-risk structured assets |
| LQD | 25% | Investment-grade corporate credit | Exposure to higher-quality corporate debt |
| SPY | 20% | US equity market | Broad market risk and investor risk appetite |
| TLT | 10% | Long-term US Treasury bonds | Defensive asset and potential portfolio diversifier |


## 4. Metrics and Models

The program will analyse the portfolio using three risk methods:

- Historical VaR and CVaR, based on observed losses within a historical window.
- Parametric VaR and CVaR, initially based on a normal distribution.
- Monte Carlo VaR and CVaR, based on simulations of correlated returns.

Additionally, it will calculate:

- Historical portfolio P&L.
- Cumulative return and drawdown.
- Updated asset value.
- Remaining firm capital.
- Updated leverage.
- Simulated probability that losses exceed capital.
- Probability of exceeding the leverage limit.
- Residual risk after each liquidation policy.

All risk metrics will be expressed in US dollars and as a percentage of available capital.


## 5. Alerts, Margin Call, and Failure Definition

| Status | Initial Rule | Interpretation and Action |
|---|---|---|
| Green | 10-day CVaR < 50% of capital and leverage ≤ 12.5x | Tolerable risk; maintain and monitor |
| Amber | CVaR between 50% and 100% of capital, or leverage > 12.5x | Elevated risk; prepare to reduce exposure |
| Red / Margin Call | CVaR > capital, 99% VaR > 75% of capital, or leverage > 16x | Survival risk; activate liquidation analysis |
| Failure | Remaining capital ≤ 0 | The firm does not have enough capital to absorb losses |


## 6. Decisions Compared by the System

When a red alert or a margin call is triggered, the system will evaluate at least the following policies:

**Maintain the portfolio**  
Do not sell assets or reduce debt.

**Reduce the riskiest credit exposure**  
Sell a configurable proportion of HYG and use the proceeds to repay debt.

**Broad liquidation**  
Sell a significant proportion of HYG, LQD, and SPY, preferably keeping the defensive TLT component.

Each policy will include:

- Proportion of each asset sold.
- Transaction cost.
- Additional illiquidity discount under stress.
- Realised loss.
- Debt repaid using sale proceeds.
- Remaining capital.
- Post-liquidation leverage.
- VaR, CVaR, and residual probability of failure.

The objective is not to find a universally optimal policy, but to compare the immediate cost of selling against the risk of maintaining an excessively leveraged portfolio.


## 7. Assumed Simplifications

The project deliberately adopts the following simplifications:

- Liquid ETFs are proxies for credit, market, and structured-product risk; mortgage securitisations and real CDO tranches are not modelled.
- Market prices represent the value of positions; OTC instruments are not valued.
- The first Monte Carlo simulation uses normally distributed returns and dependency estimated from historical data.
- Debt is initially treated as stable during each simulation horizon, unless it is repaid by a liquidation policy.
- The margin-call mechanism is based on configurable capital and leverage limits.
- Real margin contracts, daily collateral, variable financing rates, and lender-specific clauses are not modelled.
- Liquidation costs are represented by configurable percentages rather than a real order book.
- Counterparty risk, regulation, individual defaults, and bank liquidity requirements are not modelled.
- The project does not seek to build a profitable trading strategy; the priority is measuring and managing risk.
- The results are educational and analytical; they do not constitute financial advice.