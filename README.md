# Supply Chain Delay & Logistics Performance Analytics

## Project Overview

This project analyzes supply chain and logistics performance using real-world shipment/order data.  
The main objective is to identify delivery delays, sales performance, profit trends, regional delay patterns, and product/category-level business insights.

The project uses Python for data cleaning and analysis, SQL for business queries, and Power BI for dashboard visualization.

---

## Business Problem

In supply chain operations, companies often face issues such as delayed shipments, high logistics costs, poor regional performance, and low-profit product categories.

This project answers important business questions such as:

- What percentage of orders are delayed?
- Which shipping modes have the highest delay rate?
- Which regions face the most delivery delays?
- Which markets generate the highest sales and profit?
- Which products and categories contribute most to sales?
- How can logistics performance be monitored using dashboards?

---

## Tools & Technologies Used

- Python
- Pandas
- NumPy
- Power BI
- SQL
- Excel / CSV
- VS Code
- GitHub

---

## Dataset

Dataset used:

**DataCo SMART Supply Chain Dataset**

Main data fields used:

- Order Region
- Market
- Shipping Mode
- Delivery Status
- Late Delivery Risk
- Sales per Customer
- Benefit per Order
- Product Name
- Category Name
- Shipping Date
- Actual Shipping Days
- Scheduled Shipping Days

---

## Project Workflow

### 1. Data Collection

The original supply chain dataset was downloaded and placed inside the `data/` folder.

### 2. Data Overview

Initial dataset inspection was done using Python.

Checked:

- Dataset shape
- Column names
- First few rows
- Missing values

Script:

```text
notebooks/01_data_overview.py
---

## Dashboard Screenshots

### Executive Overview
![Executive Overview](image/executive_overview.png)

### Regional Delay Analysis
![Regional Delay Analysis](image/regional_delay_analysis.png)

### Product & Sales Analysis
![Product & Sales Analysis](image/product_sales_analysis.png)

