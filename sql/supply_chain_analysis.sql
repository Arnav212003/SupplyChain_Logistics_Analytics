-- Supply Chain Delay & Logistics Performance Analytics
-- SQL Business Analysis Queries

-- 1. Total Orders, Sales, and Profit
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(sales_per_customer), 2) AS total_sales,
    ROUND(SUM(profit_per_order), 2) AS total_profit
FROM dashboard_supply_chain;


-- 2. Delayed Orders Percentage
SELECT
    ROUND(AVG(is_delayed) * 100, 2) AS delayed_orders_percentage
FROM dashboard_supply_chain;


-- 3. Average Delay Days
SELECT
    ROUND(AVG(delay_days), 2) AS average_delay_days
FROM dashboard_supply_chain;


-- 4. Sales by Market
SELECT
    market,
    ROUND(SUM(sales_per_customer), 2) AS total_sales
FROM dashboard_supply_chain
GROUP BY market
ORDER BY total_sales DESC;


-- 5. Profit by Market
SELECT
    market,
    ROUND(SUM(profit_per_order), 2) AS total_profit
FROM dashboard_supply_chain
GROUP BY market
ORDER BY total_profit DESC;


-- 6. Delay Percentage by Shipping Mode
SELECT
    shipping_mode,
    ROUND(AVG(is_delayed) * 100, 2) AS delay_percentage
FROM dashboard_supply_chain
GROUP BY shipping_mode
ORDER BY delay_percentage DESC;


-- 7. Top 10 Products by Sales
SELECT
    product_name,
    ROUND(SUM(sales_per_customer), 2) AS total_sales
FROM dashboard_supply_chain
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;


-- 8. Sales and Profit by Category
SELECT
    category_name,
    ROUND(SUM(sales_per_customer), 2) AS total_sales,
    ROUND(SUM(profit_per_order), 2) AS total_profit
FROM dashboard_supply_chain
GROUP BY category_name
ORDER BY total_sales DESC;


-- 9. Region-wise Delay Analysis
SELECT
    order_region,
    COUNT(*) AS total_orders,
    ROUND(AVG(is_delayed) * 100, 2) AS delay_percentage,
    ROUND(AVG(delay_days), 2) AS average_delay_days
FROM dashboard_supply_chain
GROUP BY order_region
ORDER BY delay_percentage DESC;


-- 10. Delay Severity Distribution
SELECT
    delay_severity,
    COUNT(*) AS total_orders
FROM dashboard_supply_chain
GROUP BY delay_severity
ORDER BY total_orders DESC;


-- 11. Delivery Performance Count
SELECT
    delivery_performance,
    COUNT(*) AS total_orders
FROM dashboard_supply_chain
GROUP BY delivery_performance;


-- 12. Monthly Sales Trend
SELECT
    year,
    month,
    month_name,
    ROUND(SUM(sales_per_customer), 2) AS total_sales
FROM dashboard_supply_chain
GROUP BY year, month, month_name
ORDER BY year, month;