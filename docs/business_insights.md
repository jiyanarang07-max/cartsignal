
# CartSignal — Business Insights

## Dataset

- 5,000 synthetic checkout sessions
- Python and SQLite-based analysis
- Findings are illustrative, not validated merchant behaviour.

## Insight 1: Online payment friction

UPI failure rate: 9.78%
Card failure rate: 4.64%

UPI has approximately 2.11 times the failure rate
of card payments in the simulation.

Potential intervention:
Test payment retry flows and alternative payment options.

## Insight 2: COD fulfilment risk

COD conversion rate: 69.00%
Prepaid conversion rate: 65.25%

COD RTO rate: 24.81%
Prepaid RTO rate: 6.29%

Checkout conversion alone does not reflect successful
order fulfilment.

Potential intervention:
Test COD verification and prepaid incentives.

## Insight 3: Checkout value at risk

Total cart value at risk: INR 3,615,475

At an assumed 10% recovery rate, the estimated
recoverable order value is INR 361,547.50.

This is a hypothetical scenario, not actual revenue.

## Insight 4: Outlier sensitivity

Cart value at risk excluding outliers: INR 3,465,347

Difference attributable to outliers: INR 150,128

Unusual transaction values can materially influence
financial metrics.

## Limitations

- Synthetic data rather than actual merchant records.
- Simulated relationships do not establish causality.
- Recovery rates are illustrative assumptions.
- Fulfilled order value does not equal net profit.
- Recommendations require real-world testing.
