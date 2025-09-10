-- Query 1: Monthly Sales Trend

SELECT
    DATE_FORMAT(sales_date, '%Y-%m') AS sales_month,
    SUM(unit_price * quantity) AS total_revenue
FROM sales_data_manual
GROUP BY sales_month
ORDER BY sales_month;

-- Query 2: Top Selling Categories

SELECT
    category,
    SUM(unit_price * quantity) AS total_revenue
FROM sales_data_manual
GROUP BY category
ORDER BY total_revenue DESC;

-- Query 3: Sales by City

SELECT
    City,
    SUM(unit_price * quantity) AS total_revenue
FROM sales_data_manual
GROUP BY City
ORDER BY total_revenue DESC;

-- Query 4: Sales by Payment Method

SELECT
    payment_method,
    SUM(unit_price * quantity) AS total_revenue,
    COUNT(*) AS total_transactions
FROM sales_data_manual
GROUP BY payment_method
ORDER BY total_transactions DESC;

-- Query 5: Overall KPIs

SELECT
    SUM(unit_price * quantity) AS total_revenue,
    COUNT(invoice_id) AS total_transactions,
    AVG(unit_price * quantity) AS average_transaction_value
FROM sales_data_manual;