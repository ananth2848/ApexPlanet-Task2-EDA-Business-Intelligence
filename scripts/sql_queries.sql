
-- Top 5 Stores by Sales

    SELECT Store, SUM(Weekly_Sales) as Total_Sales
    FROM walmart_sales
    GROUP BY Store
    ORDER BY Total_Sales DESC
    LIMIT 5;
    

-- Average Fuel Price

    SELECT AVG(Fuel_Price) as Average_Fuel_Price
    FROM walmart_sales;
    

-- Maximum Weekly Sales

    SELECT MAX(Weekly_Sales) as Maximum_Weekly_Sales
    FROM walmart_sales;
    

-- Holiday Sales

    SELECT Holiday_Flag, SUM(Weekly_Sales) as Total_Sales
    FROM walmart_sales
    GROUP BY Holiday_Flag;
    
