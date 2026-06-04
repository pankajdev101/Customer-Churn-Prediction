--Total Customers

SELECT COUNT(*) AS Total_Customers
FROM customers

--Churn Rate

SELECT
ROUND(
100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)
/ COUNT(*),2) AS Churn_Rate
FROM customers

--Contract Wise Churn

SELECT Contract,
COUNT(*) AS Customers,
SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) AS Churned
FROM customers
GROUP BY Contract;

--High Risk Customers

SELECT *
FROM customers
WHERE Tenure < 6
AND MonthlyCharges > 1000