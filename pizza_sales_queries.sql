
-- ============================================================================
-- PIZZA SALES ANALYSIS - SQL QUERIES
-- Database: Pizza Sales
-- Tool: SQL Server
-- ============================================================================

-- Q1. TOTAL REVENUE
-- Calculate the total revenue from all pizza sales
SELECT CAST(SUM(total_price) AS DECIMAL(10,2)) AS Total_Revenue
FROM Pizza.dbo.pizza_sales;
-- Result: $817,860.05

-- Q2. AVERAGE ORDER VALUE
-- Calculate the average amount spent per order
SELECT CAST((SUM(total_price) / COUNT(DISTINCT order_id)) AS DECIMAL(10,2)) AS Avg_Order_Value
FROM Pizza.dbo.pizza_sales;
-- Result: $38.31

-- Q3. TOTAL PIZZAS SOLD
-- Calculate total quantity of pizzas sold
SELECT SUM(quantity) AS Total_Pizza_Sold
FROM Pizza.dbo.pizza_sales;
-- Result: 49,574 pizzas

-- Q4. TOTAL ORDERS
-- Count distinct orders placed
SELECT COUNT(DISTINCT order_id) AS Total_Orders
FROM Pizza.dbo.pizza_sales;
-- Result: 21,350 orders

-- Q5. AVERAGE PIZZAS PER ORDER
-- Calculate average number of pizzas per order
SELECT CAST(CAST(SUM(quantity) AS DECIMAL(10,2)) / 
            CAST(COUNT(DISTINCT order_id) AS DECIMAL(10,2)) AS DECIMAL(10,2))
AS Avg_Pizzas_per_order
FROM Pizza.dbo.pizza_sales;
-- Result: 2.32 pizzas per order

-- Q6. DAILY TREND FOR TOTAL ORDERS
-- Analyze order patterns by day of week
SELECT DATENAME(DW, order_date) AS Order_Day, 
       COUNT(DISTINCT order_id) AS Total_Orders
FROM Pizza.dbo.pizza_sales
GROUP BY DATENAME(DW, order_date)
ORDER BY Total_Orders DESC;

-- Q7. MONTHLY TREND FOR ORDERS
-- Analyze order patterns by month
SELECT DATENAME(MONTH, order_date) AS Month_Name, 
       COUNT(DISTINCT order_id) AS Total_Orders
FROM Pizza.dbo.pizza_sales
GROUP BY DATENAME(MONTH, order_date)
ORDER BY Total_Orders DESC;

-- Q8. PERCENTAGE OF SALES BY PIZZA CATEGORY
-- Calculate sales distribution across pizza categories
SELECT pizza_category, 
       CAST(SUM(total_price) AS DECIMAL(10,2)) AS Total_Revenue,
       CAST(SUM(total_price) * 100 / 
            (SELECT SUM(total_price) FROM Pizza.dbo.pizza_sales) 
            AS DECIMAL(10,2)) AS PCT
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_category
ORDER BY Total_Revenue DESC;

-- Q9. PERCENTAGE OF SALES BY PIZZA SIZE
-- Calculate sales distribution by pizza size
SELECT pizza_size, 
       CAST(SUM(total_price) AS DECIMAL(10,2)) AS Total_Revenue,
       CAST(SUM(total_price) * 100 / 
            (SELECT SUM(total_price) FROM Pizza.dbo.pizza_sales) 
            AS DECIMAL(10,2)) AS PCT
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_size
ORDER BY Total_Revenue DESC;

-- Q10. TOTAL PIZZAS SOLD BY PIZZA CATEGORY (FOR FEBRUARY)
-- Filter by specific month to analyze category performance
SELECT pizza_category, 
       SUM(quantity) AS Total_Quantity_Sold
FROM Pizza.dbo.pizza_sales
WHERE MONTH(order_date) = 2
GROUP BY pizza_category
ORDER BY Total_Quantity_Sold DESC;

-- Q11. TOP 5 PIZZAS BY REVENUE
-- Identify highest revenue generating pizzas
SELECT TOP 5 pizza_name, 
       CAST(SUM(total_price) AS DECIMAL(10,2)) AS Total_Revenue
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_name
ORDER BY Total_Revenue DESC;

-- Q12. BOTTOM 5 PIZZAS BY REVENUE
-- Identify lowest revenue generating pizzas
SELECT TOP 5 pizza_name, 
       CAST(SUM(total_price) AS DECIMAL(10,2)) AS Total_Revenue
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_name
ORDER BY Total_Revenue ASC;

-- Q13. TOP 5 PIZZAS BY TOTAL ORDERS
-- Identify most frequently ordered pizzas
SELECT TOP 5 pizza_name, 
       COUNT(DISTINCT order_id) AS Total_Orders
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_name
ORDER BY Total_Orders DESC;

-- Q14. BOTTOM 5 PIZZAS BY TOTAL ORDERS
-- Identify least frequently ordered pizzas
SELECT TOP 5 pizza_name, 
       COUNT(DISTINCT order_id) AS Total_Orders
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_name
ORDER BY Total_Orders ASC;

-- Q15. TOP 5 PIZZAS BY QUANTITY
-- Identify pizzas with highest quantity sold
SELECT TOP 5 pizza_name, 
       SUM(quantity) AS Total_Pizza_Sold
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_name
ORDER BY Total_Pizza_Sold DESC;

-- Q16. BOTTOM 5 PIZZAS BY QUANTITY
-- Identify pizzas with lowest quantity sold
SELECT TOP 5 pizza_name, 
       SUM(quantity) AS Total_Pizza_Sold
FROM Pizza.dbo.pizza_sales
GROUP BY pizza_name
ORDER BY Total_Pizza_Sold ASC;

-- ============================================================================
-- ADDITIONAL ANALYSIS QUERIES
-- ============================================================================

-- HOURLY ANALYSIS
-- Create calculated field for hour of day in Tableau:
-- Hour of Day = DATEPART('hour', [Time])

-- DAY OF WEEK ANALYSIS
-- Create calculated field for day of week in Tableau:
-- Day of Week = DATEPART('weekday', [Date])
