use retail_analytics;

show tables;
desc retail_sales;

-- total revenue
select sum(revenue) from retail_sales;

-- Monthly revenue
select 
month, sum(revenue)
from retail_sales
group by month
order by month;

-- monthly yearly revenue
select
year, month, sum(revenue)
from retail_sales
group by year, month
order by year, month;

-- Top 10 products by revenue
select 
Description as product,
sum(revenue) as total_rev
from retail_sales
group by Description
order by total_rev DESC
limit 10;


-- country wise revenue
SELECT
    Country,
    SUM(Revenue) AS total_revenue
FROM retail_sales
GROUP BY Country
ORDER BY total_revenue DESC;


-- Average order value
SELECT
    SUM(Revenue) / COUNT(DISTINCT Invoice)
    AS average_order_value
FROM retail_sales;


-- Daily sales
SELECT
    DATE(InvoiceDate) AS order_date,
    SUM(Revenue) AS daily_revenue
FROM retail_sales
GROUP BY DATE(InvoiceDate)
ORDER BY order_date;



