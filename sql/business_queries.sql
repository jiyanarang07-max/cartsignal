
-- CARTSIGNAL BUSINESS SQL QUERIES

-- Q1: What is the overall checkout conversion rate?

SELECT
    COUNT(*) AS total_sessions,
    SUM(CASE WHEN status = 'Success'
        THEN 1 ELSE 0 END) AS confirmed_orders,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'Success'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS conversion_rate
FROM checkouts;


-- Q2: Which device has the highest abandonment rate?

SELECT
    device,
    COUNT(*) AS total_sessions,
    SUM(CASE WHEN status = 'Abandoned'
        THEN 1 ELSE 0 END) AS abandoned_sessions,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'Abandoned'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS abandonment_rate
FROM checkouts
GROUP BY device
ORDER BY abandonment_rate DESC;


-- Q3: Which online payment method fails most frequently?

SELECT
    payment_method,
    COUNT(*) AS payment_attempts,
    SUM(CASE WHEN status = 'Failed'
        THEN 1 ELSE 0 END) AS failed_payments,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'Failed'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS failure_rate
FROM checkouts
WHERE payment_method IN ('UPI', 'Card')
    AND payment_attempted = 'Yes'
GROUP BY payment_method
ORDER BY failure_rate DESC;

-- Q4: How do new and returning customers compare?

SELECT
    customer_type,
    COUNT(*) AS total_sessions,
    SUM(CASE WHEN status = 'Success'
        THEN 1 ELSE 0 END) AS confirmed_orders,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'Success'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS conversion_rate
FROM checkouts
GROUP BY customer_type
ORDER BY conversion_rate DESC;

-- Q5: Which cart value band has the most value at risk?

SELECT
    order_value_band,
    COUNT(*) AS unsuccessful_sessions,
    SUM(cart_value) AS cart_value_at_risk
FROM checkouts
WHERE status IN ('Abandoned', 'Failed')
GROUP BY order_value_band
ORDER BY cart_value_at_risk DESC;

-- Q6: How do COD and prepaid orders perform after checkout?

SELECT
    CASE
        WHEN c.payment_method = 'COD' THEN 'COD'
        ELSE 'Prepaid'
    END AS payment_type,

    COUNT(*) AS confirmed_orders,

    SUM(CASE WHEN o.order_status = 'Delivered'
        THEN 1 ELSE 0 END) AS delivered_orders,

    ROUND(
        100.0 * SUM(CASE WHEN o.order_status = 'Delivered'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS delivery_rate

FROM checkouts c
INNER JOIN orders o
    ON c.checkout_id = o.checkout_id

GROUP BY payment_type;

-- Q7: Which payment methods have the highest RTO rate?

SELECT
    c.payment_method,
    COUNT(*) AS shipped_orders,

    SUM(CASE WHEN o.order_status = 'RTO'
        THEN 1 ELSE 0 END) AS rto_orders,

    ROUND(
        100.0 * SUM(CASE WHEN o.order_status = 'RTO'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS rto_rate

FROM checkouts c
INNER JOIN orders o
    ON c.checkout_id = o.checkout_id

WHERE o.order_status IN ('Delivered', 'RTO')

GROUP BY c.payment_method
ORDER BY rto_rate DESC;

-- Q8: Which dates have the lowest conversion rates?

SELECT
    date,
    COUNT(*) AS total_sessions,

    ROUND(
        100.0 * SUM(CASE WHEN status = 'Success'
            THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS conversion_rate

FROM checkouts
GROUP BY date
HAVING COUNT(*) >= 30
ORDER BY conversion_rate ASC
LIMIT 10;

-- Q9: Which device-payment segments have the most value at risk?

WITH segment_risk AS (

    SELECT
        device,
        payment_method,
        COUNT(*) AS unsuccessful_sessions,
        SUM(cart_value) AS cart_value_at_risk

    FROM checkouts

    WHERE status IN ('Abandoned', 'Failed')

    GROUP BY device, payment_method
)

SELECT
    device,
    payment_method,
    unsuccessful_sessions,
    cart_value_at_risk,

    RANK() OVER (
        ORDER BY cart_value_at_risk DESC
    ) AS risk_rank

FROM segment_risk
ORDER BY risk_rank;

-- Q10: How much order value could potentially be recovered?

WITH revenue_risk AS (

    SELECT
        SUM(cart_value) AS cart_value_at_risk

    FROM checkouts

    WHERE status IN ('Abandoned', 'Failed')
)

SELECT
    cart_value_at_risk,

    ROUND(cart_value_at_risk * 0.05, 2)
        AS recovery_at_5_percent,

    ROUND(cart_value_at_risk * 0.10, 2)
        AS recovery_at_10_percent,

    ROUND(cart_value_at_risk * 0.20, 2)
        AS recovery_at_20_percent

FROM revenue_risk;

