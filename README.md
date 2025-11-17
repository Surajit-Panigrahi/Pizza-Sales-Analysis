Project : Pizza Sales Analysis
Table of Contents:
•	Problem Statement
•	Data Analysis Using MySQL
•	Data Cleaning
•	Build Dashboard or a Report using Power BI
•	Tools, Software and Libraries
Problem Statement
KPI’s REQUIREMENT

We need to analyze key indicators for our pizza sales data to gain insights into our business performance. Specifically, we want to calculate the following metrics:
1.	Total Revenue: The sum of the total price of all pizza orders.
2.	Average Order Value: The average amount spent per order, calculated by dividing the total revenue by the total number of orders.
3.	Total Pizzas Sold: The sum of the quantities of all pizzas sold.
4.	Total Orders: The total number of orders placed.
5.	Average Pizzas Per Order: The average number of pizzas sold per order, calculated by dividing the total number of pizzas sold by the total number of orders.

CHARTS REQUIREMENT

We would like to visualize various aspects of our pizza sales data to gain insights and understand key trends. We have identified the following requirements for creating charts:

1.	Weekly Trend for Total Orders: Create a line chart that illustrates the weekly trend of total orders throughout the year. This chart will allow us to identify peak weeks or periods of high order activity.

2.	Percentage of Sales by Pizza Category: Create a pie chart that shows the distribution of sales across different pizza categories. This chart will provide insights into the popularity of various pizza categories and their contribution to overall sales.

3.	Percentage of Sales by Pizza Size: Generate a pie chart that represents the percentage of sales attributed to different pizza sizes. This chart will help us understand customer preferences for pizza sizes and their impact on sales.
 
4.	Total Pizzas Sold by Pizza Category: Create a funnel chart that presents the total number of pizzas sold for each pizza category. This chart will allow us to compare the sales performance of different pizza categories.

5.	Top 5 Best Sellers by Revenue, Total Quantity and Total Orders: Create a bar chart highlighting the top 5 best-selling pizzas based on the Revenue, Total Quantity, Total Orders. This chart will help us identify the most popular pizza options.
6.	Bottom 5 Best Sellers by Revenue, Total Quantity and Total Orders: Create a bar chart showcasing the bottom 5 worst-selling pizzas based on the Revenue, Total Quantity, Total Orders. This chart will enable us to identify underperforming or less popular pizza options.

Data Analysis using MySQL
Utilized MySQL for data extraction and calculation of key metrics such as Total Revenue, Average Order Value, Total Pizzas Sold, Total Orders, and Average Pizzas Per Order.

DATA IMPORT


 
 


ANALYSIS OF DIFFERENT SQL STATEMENT ON DATA BASE
A.	KPI’s
1.	Total Revenue:
SELECT SUM(total_price) AS total_revenue FROM pizza_sales;


2.	Average Order Value:
SELECT SUM(total_price) / COUNT(DISTINCT order_id) AS avg_order_value FROM pizza_sales;
 
 
3.	Total Pizza Sold
SELECT SUM(quantity) AS total_pizza_sold FROM pizza_sales;

4.	Total Orders
SELECT COUNT(DISTINCT order_id) AS total_order FROM pizza_sales;


5.	Average Pizzas Per Order
SELECT ROUND(SUM(quantity) / COUNT(DISTINCT order_id), 2) AS avg_pizza_per_order FROM pizza_sales;

B.	Hourly Trend for Total Pizzas Sold
SELECT HOUR(order_time) AS order_hours, SUM(quantity) AS total_pizzas_sold FROM pizza_sales
GROUP BY HOUR(order_time) ORDER BY HOUR(order_time);
 
 
C.	Weekly Trend for Orders
SELECT WEEK(order_date, 3) AS WeekNumber, YEAR(order_date) AS Year, COUNT(DISTINCT order_id) AS Total_orders
FROM pizza_sales
GROUP BY WEEK(order_date, 3), YEAR(order_date) ORDER BY Year, WeekNumber;
 
 



D.	% of Sales by Pizza Category
SELECT pizza_category, ROUND(SUM(total_price), 2) AS total_revenue,
ROUND(SUM(total_price) * 100 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS PCT
FROM pizza_sales
 
GROUP BY pizza_category;

OR
SELECT pizza_category, ROUND(SUM(total_price), 2) AS total_revenue,
ROUND(SUM(total_price) * 100 / (SELECT SUM(total_price) FROM pizza_sales WHERE MONTH(order_date) = 1), 2) AS PCT
FROM pizza_sales
WHERE MONTH(order_date) = 1 GROUP BY pizza_category;
 
E.	% of Sales by Pizza Size
SELECT pizza_size,
ROUND(SUM(total_price), 2) AS total_revenue,
ROUND(SUM(total_price) * 100 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS PCT
FROM pizza_sales GROUP BY pizza_size ORDER BY pizza_size;
 
 
F.	Total Pizzas Sold by Pizza Category
SELECT pizza_category, SUM(quantity) AS Total_Quantity_Sold FROM pizza_sales
-- WHERE MONTH(order_date) = 2 GROUP BY pizza_category
ORDER BY Total_Quantity_Sold DESC;

G.	Top 5 Pizzas by Revenue
SELECT pizza_name, SUM(total_price) AS Total_Revenue FROM pizza_sales
GROUP BY pizza_name
ORDER BY Total_Revenue DESC LIMIT 5;

H.	Bottom 5 Pizzas by Revenue
SELECT pizza_name, SUM(total_price) AS Total_Revenue FROM pizza_sales
GROUP BY pizza_name
ORDER BY Total_Revenue ASC LIMIT 5;

 
H. Top 5 Pizzas by Quantity
SELECT pizza_name, SUM(quantity) AS Total_Pizza_Sold FROM pizza_sales
GROUP BY pizza_name
ORDER BY Total_Pizza_Sold ASC LIMIT 5;
 

K. Top 5 Pizzas by Total Orders
SELECT pizza_name, COUNT(DISTINCT order_id) AS Total_Orders FROM pizza_sales
GROUP BY pizza_name ORDER BY Total_Orders DESC LIMIT 5;
 
L. Borrom 5 Pizzas by Total Orders
SELECT
pizza_name,
COUNT(DISTINCT order_id) AS Total_Orders FROM pizza_sales
GROUP BY pizza_name ORDER BY Total_Orders ASC LIMIT 5;
 
 
NOTE
If you want to apply the pizza_category or pizza_size filters to the above queries you can use WHERE clause. Follow some of below examples
SELECT pizza_name, COUNT(DISTINCT order_id) AS Total_Orders FROM pizza_sales
WHERE pizza_category = 'Classic' GROUP BY pizza_name ORDER BY Total_Orders ASC LIMIT 5;

Data Cleaning
Pizza size category we have in our database is abbreviated and for dashboard we need it in full expanded form. For eg. L= large, M= medium etc, so we will create an alias to temporary change its name in required format.


Build Dashboard or a Report using Power BI
Created a comprehensive dashboard in Power BI featuring key metrics and charts, including Weekly Trend, Sales by Category, Sales by Size, Total Pizzas Sold by Category, Top 5 Best Sellers, and Bottom 5 Worst Sellers.
KPI’S

•	Total Revenue.
•	Total Orders.
•	Average Order Value.
•	Total Pizzas Sold.
•	Average Pizzas Per Order. 


DASHBOARD

 

Tools, Software, and Libraries
•	MySQL
for data analysis and storage
•	Power BI
for dashboard creation and visualization
•	Excel version 2021
for initial data exploration and manipulation
