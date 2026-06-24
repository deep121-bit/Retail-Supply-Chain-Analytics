USE retail_supply_chain;

SHOW TABLES;

DESCRIBE retail_sales;

SELECT COUNT(*) FROM retail_sales;

SELECT * FROM retail_sales
LIMIT 5;


-- 1. Total Sales
SELECT SUM(sales) AS total_sales
FROM retail_sales;

-- 2. Total Profit
SELECT SUM(profit) AS total_profit
FROM retail_sales;

-- Total Orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM retail_sales;

-- 4. Total Quantity Sold
SELECT SUM(quantity) AS total_quantity
FROM retail_sales;

-- 5. Profit Margin %
SELECT 
SUM(profit) / SUM(sales) * 100 AS profit_margin_percentage
FROM retail_sales;


--  Total Sales by Category
SELECT 
    category,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY category
ORDER BY total_sales DESC;

-- Total Profit by Category
SELECT 
    category,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY category
ORDER BY total_profit DESC;


--  Profit Margin by Category (VERY IMPORTANT)
SELECT 
    category,
    SUM(profit) AS total_profit,
    SUM(sales) AS total_sales,
    (SUM(profit) / SUM(sales)) * 100 AS profit_margin
FROM retail_sales
GROUP BY category
ORDER BY profit_margin DESC;

--  Sales by Sub-Category
SELECT 
    sub_category,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY sub_category
ORDER BY total_sales DESC;

--  Profit by Sub-Category
SELECT 
    sub_category,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY sub_category
ORDER BY total_profit DESC;

-- Profit Margin by Sub-Category (🔥 IMPORTANT)
SELECT 
    sub_category,
    SUM(profit) AS total_profit,
    SUM(sales) AS total_sales,
    (SUM(profit) / SUM(sales)) * 100 AS profit_margin
FROM retail_sales
GROUP BY sub_category
ORDER BY profit_margin DESC;

--  Top Customers by Sales
SELECT 
    customer_name,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;
-- Top Customers by Profit
SELECT 
    customer_name,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY customer_name
ORDER BY total_profit DESC
LIMIT 10;


-- Segment Analysis (VERY IMPORTANT)
SELECT 
    segment,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    (SUM(profit)/SUM(sales))*100 AS profit_margin
FROM retail_sales
GROUP BY segment
ORDER BY total_sales DESC;


-- Sales by Region
SELECT 
    region,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY region
ORDER BY total_sales DESC;


-- Profit by Region
SELECT 
    region,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY region
ORDER BY total_profit DESC;


-- State-wise Sales
SELECT 
    state,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY state
ORDER BY total_sales DESC
LIMIT 10;


-- State-wise Profit (VERY IMPORTANT)
SELECT 
    state,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY state
ORDER BY total_profit ASC
LIMIT 10;


-- 1. Orders by Ship Mode
SELECT 
    ship_mode,
    COUNT(*) AS total_orders
FROM retail_sales
GROUP BY ship_mode
ORDER BY total_orders DESC;


-- 2. Sales by Ship Mode
SELECT 
    ship_mode,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY ship_mode
ORDER BY total_sales DESC;


-- 3. Profit by Ship Mode
SELECT 
    ship_mode,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY ship_mode
ORDER BY total_profit DESC;


-- 4. Return Impact (VERY IMPORTANT 🚨)
SELECT 
    returned,
    COUNT(*) AS total_orders,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY returned;


---------------------------------------------------------------- 📉 Loss Making Products (VERY IMPORTANT)----------------------------------------------------------
-- 📉 Loss Making Products (VERY IMPORTANT)
SELECT 
    product_name,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY product_name
HAVING SUM(profit) < 0
ORDER BY total_profit ASC;

-- 💰 High Revenue, Low Profit Trap (INTERVIEW GOLD)
SELECT 
    product_name,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

-- 🧨 Discount Impact Analysis
SELECT 
    discount,
    SUM(profit) AS total_profit,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY discount
ORDER BY discount;

-- 📦 Monthly Sales Trend
SELECT 
    DATE_FORMAT(order_date, '%Y-%m') AS month,
    SUM(sales) AS monthly_sales
FROM retail_sales
GROUP BY month
ORDER BY month;










