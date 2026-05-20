# =========================================================
# ApexPlanet Task 2 - EDA & Business Intelligence
# Walmart Sales Dataset
# =========================================================

# =========================
# IMPORT LIBRARIES
# =========================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import warnings

warnings.filterwarnings("ignore")

print("========================================")
print("TASK 2 - EDA & BUSINESS INTELLIGENCE")
print("========================================")


# =========================================================
# LOAD DATASET
# =========================================================

print("\nLoading Dataset...\n")

df = pd.read_csv("../dataset/cleaned_walmart_sales.csv")

print("Dataset Loaded Successfully!\n")

print(df.head())


# =========================================================
# DATASET INFORMATION
# =========================================================

print("\n========================================")
print("DATASET INFORMATION")
print("========================================")

print(df.info())


# =========================================================
# DESCRIPTIVE STATISTICS
# =========================================================

print("\nGenerating Descriptive Statistics...\n")

stats = df.describe(include='all')

stats.to_csv("../reports/descriptive_statistics.csv")

print("Descriptive Statistics Saved!")


# =========================================================
# KPI SUMMARY
# =========================================================

print("\nGenerating KPI Summary...\n")

total_sales = df['Weekly_Sales'].sum()
average_sales = df['Weekly_Sales'].mean()
max_sales = df['Weekly_Sales'].max()
min_sales = df['Weekly_Sales'].min()

kpi_text = f"""
========================================
KPI SUMMARY
========================================

Total Weekly Sales: {total_sales}

Average Weekly Sales: {average_sales}

Maximum Weekly Sales: {max_sales}

Minimum Weekly Sales: {min_sales}
"""

with open("../reports/kpi_summary.txt", "w") as file:
    file.write(kpi_text)

print("KPI Summary Saved!")


# =========================================================
# SALES DISTRIBUTION
# =========================================================

plt.figure(figsize=(10,5))

sns.histplot(df['Weekly_Sales'], bins=30, kde=True)

plt.title("Weekly Sales Distribution")

plt.xlabel("Weekly Sales")

plt.ylabel("Frequency")

plt.savefig("../visualizations/sales_distribution.png")

plt.close()

print("Sales Distribution Saved!")


# =========================================================
# TEMPERATURE DISTRIBUTION
# =========================================================

plt.figure(figsize=(10,5))

sns.histplot(df['Temperature'], bins=30, kde=True)

plt.title("Temperature Distribution")

plt.xlabel("Temperature")

plt.ylabel("Frequency")

plt.savefig("../visualizations/profit_distribution.png")

plt.close()

print("Temperature Distribution Saved!")


# =========================================================
# ORDERS BY STORE
# =========================================================

plt.figure(figsize=(12,6))

df['Store'].value_counts().plot(kind='bar')

plt.title("Orders by Store")

plt.xlabel("Store")

plt.ylabel("Count")

plt.savefig("../visualizations/orders_by_region.png")

plt.close()

print("Orders by Store Saved!")


# =========================================================
# SALES BY HOLIDAY FLAG
# =========================================================

plt.figure(figsize=(8,5))

df.groupby('Holiday_Flag')['Weekly_Sales'].sum().plot(kind='bar')

plt.title("Sales by Holiday Flag")

plt.xlabel("Holiday Flag")

plt.ylabel("Weekly Sales")

plt.savefig("../visualizations/sales_by_category.png")

plt.close()

print("Sales by Holiday Flag Saved!")


# =========================================================
# SALES VS TEMPERATURE
# =========================================================

plt.figure(figsize=(10,5))

sns.scatterplot(x='Temperature', y='Weekly_Sales', data=df)

plt.title("Temperature vs Weekly Sales")

plt.savefig("../visualizations/sales_vs_profit.png")

plt.close()

print("Sales vs Temperature Saved!")


# =========================================================
# FUEL PRICE VS SALES
# =========================================================

plt.figure(figsize=(10,5))

sns.scatterplot(x='Fuel_Price', y='Weekly_Sales', data=df)

plt.title("Fuel Price vs Weekly Sales")

plt.savefig("../visualizations/discount_vs_profit.png")

plt.close()

print("Fuel Price vs Sales Saved!")


# =========================================================
# CORRELATION HEATMAP
# =========================================================

plt.figure(figsize=(10,6))

numeric_df = df.select_dtypes(include=np.number)

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.savefig("../visualizations/correlation_heatmap.png")

plt.close()

print("Correlation Heatmap Saved!")


# =========================================================
# PAIRPLOT
# =========================================================

sns.pairplot(numeric_df)

plt.savefig("../visualizations/pairplot.png")

plt.close()

print("Pairplot Saved!")


# =========================================================
# CREATE SQLITE DATABASE
# =========================================================

print("\nCreating SQLite Database...\n")

conn = sqlite3.connect("../reports/superstore.db")

df.to_sql("walmart_sales", conn, if_exists="replace", index=False)

print("Database Created Successfully!")


# =========================================================
# SQL QUERIES
# =========================================================

print("\nRunning SQL Queries...\n")

queries = {

    "Top 5 Stores by Sales":
    """
    SELECT Store, SUM(Weekly_Sales) as Total_Sales
    FROM walmart_sales
    GROUP BY Store
    ORDER BY Total_Sales DESC
    LIMIT 5;
    """,

    "Average Fuel Price":
    """
    SELECT AVG(Fuel_Price) as Average_Fuel_Price
    FROM walmart_sales;
    """,

    "Maximum Weekly Sales":
    """
    SELECT MAX(Weekly_Sales) as Maximum_Weekly_Sales
    FROM walmart_sales;
    """,

    "Holiday Sales":
    """
    SELECT Holiday_Flag, SUM(Weekly_Sales) as Total_Sales
    FROM walmart_sales
    GROUP BY Holiday_Flag;
    """
}


with open("../reports/sql_query_results.txt", "w") as file:

    for title, query in queries.items():

        result = pd.read_sql_query(query, conn)

        file.write(f"\n{'='*50}\n")
        file.write(f"{title}\n")
        file.write(f"{'='*50}\n")

        file.write(result.to_string())

        file.write("\n\n")

print("SQL Query Results Saved!")


# =========================================================
# SAVE SQL FILE
# =========================================================

sql_text = ""

for title, query in queries.items():

    sql_text += f"\n-- {title}\n"
    sql_text += query + "\n"

with open("sql_queries.sql", "w") as file:
    file.write(sql_text)

print("SQL Queries File Saved!")


# =========================================================
# EDA REPORT
# =========================================================

eda_report = f"""
================================================
EDA REPORT
================================================

1. Total Weekly Sales: {total_sales}

2. Average Weekly Sales: {average_sales}

3. Maximum Weekly Sales: {max_sales}

4. Minimum Weekly Sales: {min_sales}

5. Correlation analysis completed.

6. Visualizations generated successfully.
"""

with open("../reports/eda_report.txt", "w") as file:
    file.write(eda_report)

print("EDA Report Saved!")


# =========================================================
# DASHBOARD MOCKUP
# =========================================================

plt.figure(figsize=(12,8))

plt.suptitle("Business Intelligence Dashboard Mockup", fontsize=18)

plt.text(0.1, 0.8, f"Total Sales: {round(total_sales,2)}", fontsize=14)

plt.text(0.1, 0.7, f"Average Sales: {round(average_sales,2)}", fontsize=14)

plt.text(0.1, 0.6, f"Maximum Sales: {round(max_sales,2)}", fontsize=14)

plt.text(0.1, 0.5, f"Minimum Sales: {round(min_sales,2)}", fontsize=14)

plt.axis('off')

plt.savefig("../dashboard_mockup/dashboard_mockup.png")

plt.close()

print("Dashboard Mockup Saved!")


# =========================================================
# README FILE
# =========================================================

readme_content = """
# Task 2 - EDA & Business Intelligence

## Objective
Perform Exploratory Data Analysis and Business Intelligence on Walmart Sales dataset.

## Tasks Performed
- Descriptive Statistics
- Data Visualization
- SQL Analysis
- KPI Analysis
- Correlation Analysis
- Dashboard Mockup

## Tools Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLite

## Outputs Generated
- Visualizations
- SQL Query Results
- KPI Summary
- Dashboard Mockup
- SQLite Database
- EDA Report
"""

with open("../README.md", "w") as file:
    file.write(readme_content)

print("README File Created!")


# =========================================================
# CLOSE DATABASE
# =========================================================

conn.close()


# =========================================================
# TASK COMPLETED
# =========================================================

print("\n========================================")
print("TASK 2 COMPLETED SUCCESSFULLY")
print("========================================")