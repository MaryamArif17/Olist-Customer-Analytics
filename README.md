# 🛒 Olist Customer Analytics

<p align="center">
  **Exploring customer behaviour, sales performance, and churn in Brazilian e-commerce**
</p>

<p align="center">
  <img src="https://img.shields.io/badge/SQL%20Server-Data%20Analysis-blue?style=for-the-badge&logo=microsoftsqlserver" />
  <img src="https://img.shields.io/badge/Python-Pandas%20%7C%20NumPy-yellow?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Power%20BI-Dashboards-orange?style=for-the-badge&logo=powerbi" />
</p>

---

## 📌 About the Project

This project explores the **Brazilian Olist e-commerce dataset** to understand how customers shop, how products perform, and what customer purchasing behaviour reveals about retention and churn.

I used SQL for business analysis, Python for customer-level data analysis, and Power BI to present the results through interactive dashboards.

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Tools Used](#-tools-used)
- [Project Workflow](#-project-workflow)
- [Power BI Dashboards](#-power-bi-dashboards)
- [Key Analysis](#-key-analysis)
- [Project Structure](#-project-structure)
- [Dataset](#-dataset)
- [How to Run](#-how-to-run)
- [What I Learned](#-what-i-learned)

---

## 🎯 Project Overview

The analysis focuses on four main areas:

- **Customer Behaviour:** Purchasing patterns, spending, and customer activity.
- **Sales Performance:** Revenue, order values, and product category performance.
- **Customer Retention:** Customer segmentation and churn analysis.
- **Customer Experience:** Delivery performance and customer review ratings.

## 🛠️ Tools Used

| Tool | Purpose |
|---|---|
| SQL Server | Data exploration, joins, aggregations, and business queries |
| Python | Data cleaning and customer-level analysis |
| Pandas & NumPy | Data manipulation and calculations |
| Power BI | Interactive dashboards and visualizations |
| Git & GitHub | Project management and version control |

---

## 🔄 Project Workflow

### 1. SQL Analysis

Created a database containing nine tables and explored business performance using SQL queries.

Some of the questions investigated:

- How many orders does each customer have?
- Which customers generate the most revenue?
- What is the average delivery time?
- Which product category generates the highest revenue?
- Which sellers have the highest order volume and revenue?
- How do payment methods compare in terms of average order value?
- What is the average product rating across categories?
- How much time passes between a customer's first and last purchase?

**SQL concepts used:**
`JOINs` · `GROUP BY` · `Aggregate Functions` · `Subqueries` · `DATEDIFF` · `ORDER BY`

### 2. Python Analysis

Used Pandas and NumPy to perform further analysis and prepare customer-level datasets.

- Explored all nine dataset files.
- Checked missing values and duplicate records.
- Filtered delivered orders and combined relevant tables.
- Calculated customer metrics:
  - Total orders
  - Total spending
  - Average order value
  - Recency
  - Purchase days
- Analysed delivery times and customer reviews.
- Examined product category performance.
- Created customer segments.
- Identified different customer churn categories.
- Exported processed datasets for further analysis.

### 3. Power BI Visualization

Built four dashboard pages to explore the results interactively.

---

## 📊 Power BI Dashboards

### 1. Overview Dashboard

*An overview of sales and customer performance.*

![Overview Dashboard](Screenshots/overview.png)

### 2. Churn Analysis

*Exploring customer activity, retention, and churn categories.*

![Churn Dashboard](Screenshots/Churn.png)

### 3. Customer Experience

*Analysing delivery performance and customer review ratings.*
![Customer Experience](Screenshots/Experience.png)


### 4. Products & Payments

*Exploring product category performance and payment patterns.*

![Products and Payments](Screenshots/Payments%20and%20Products.png)



---

## 🔍 Key Analysis Areas

| Business Area | Analysis |
|---|---|
| Customer Analysis | Orders, spending, and purchasing activity |
| Sales Analysis | Revenue and average order value |
| Segmentation | Customer groups based on purchasing behaviour |
| Churn Analysis | Recency and repeat purchasing patterns |
| Product Analysis | Category revenue, items sold, and ratings |
| Delivery Analysis | Average delivery time |
| Payment Analysis | Payment types and order values |
| Seller Analysis | Seller order volume and revenue |

---

## 📁 Project Structure

```text

Olist-Customer-Analytics/
│
├── PowerBI/
│   └── Your-PowerBI-File.pbix
│
├── Processed_Data/
│   ├── category_analysis.csv
│   ├── Project_CustomerData.csv
│   └── Project_SegmentSummary.csv
│
├── Python/
│   └── Pandas Data Analytics Project.py
│
├── SQL/
│   └── Data Analytics Project 1.sql
│
├── Screenshots/
│   ├── overview.png
│   ├── Churn.png
│   ├── Experience.png
│   └── Payments and Products.png
│
├── .gitignore
|
└── README.md
```

---


## 📦 Dataset

**Brazilian E-Commerce Public Dataset by Olist**

This project uses the Brazilian E-Commerce Public Dataset by Olist, a real-world dataset containing approximately 100,000 orders placed between 2016 and 2018.

The dataset provides information about customers, orders, products, sellers, payments, deliveries, and customer reviews.

🔗 **[Download the Original Dataset from Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)**

### Dataset Files

The analysis uses the following nine CSV files:

| File Name | Description |
|---|---|
| `olist_customers_dataset.csv` | Customer information and location |
| `olist_geolocation_dataset.csv` | Geographical coordinates and zip codes |
| `olist_order_items_dataset.csv` | Products purchased, prices, freight, and sellers |
| `olist_order_payments_dataset.csv` | Payment methods and payment values |
| `olist_order_reviews_dataset.csv` | Customer review scores and comments |
| `olist_orders_dataset.csv` | Order status and important order dates |
| `olist_products_dataset.csv` | Product details and categories |
| `olist_sellers_dataset.csv` | Seller information and location |
| `product_category_name_translation.csv` | Portuguese-to-English product category translations |

### Dataset Setup

The original CSV files are not included in this repository.

To run the Python analysis:

1. Open the Kaggle dataset link above.
2. Download the dataset and extract the ZIP file.
3. Create a folder named `Data` in the project directory.
4. Place all nine CSV files inside the `Data` folder.
5. Run the Python script from the `Python` folder.

The processed analysis files are provided separately in the `Processed_Data` folder.

### Dataset Attribution

The dataset used in this project was originally provided by Olist.

- **Dataset:** Brazilian E-Commerce Public Dataset by Olist
- **Provider:** Olist
- **Source:** [Kaggle – Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

This dataset is used for educational and analytical purposes. All rights to the original dataset belong to their respective owners.
## ⚙️ How to Run

1. Clone this repository.
2. Download the Olist dataset and place the CSV files in the `Data` folder.
3. Open the SQL script in SQL Server Management Studio and execute the queries.
4. Install the required Python libraries:

   ```bash
   pip install pandas numpy
   ```

5. Run the Python analysis script.
6. Open the Power BI file to explore the dashboards.

## 📚 What I Learned

Working on this project helped me gain practical experience in:

- Querying relational databases using SQL.
- Cleaning and analysing real-world datasets with Python.
- Calculating customer-level metrics and creating segments.
- Exploring customer retention and churn.
- Building interactive dashboards in Power BI.
- Presenting data analysis in a structured way.

---

<p align="center">
  **Built as a hands-on data analytics portfolio project.**
</p>
