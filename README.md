# 📊 E-Commerce Sales & Profitability Analysis | Power BI Portfolio Project

![Power BI](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Advanced_Analytics-0078D4?style=for-the-badge&logoColor=white)
![Power Query](https://img.shields.io/badge/Power_Query-M_Engine-2BA14B?style=for-the-badge&logoColor=white)
![Data Modeling](https://img.shields.io/badge/Data_Model-Star_Schema-1E3A8A?style=for-the-badge&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)
[![Live Demo](https://img.shields.io/badge/Live_Dashboard-GitHub_Pages-0D9488?style=for-the-badge&logo=github&logoColor=white)](https://pranavingole1425.github.io/E-Commerce-Sales-Analysis-Power-BI-Dashboard/)

> **🚀 Live Interactive Demo**: Explore the 5-page interactive web dashboard with live Year, Region, Category, and Segment slicers at **[pranavingole1425.github.io/E-Commerce-Sales-Analysis-Power-BI-Dashboard](https://pranavingole1425.github.io/E-Commerce-Sales-Analysis-Power-BI-Dashboard/)**.

An enterprise-grade, end-to-end **Business Intelligence & Analytics Solution** developed in **Microsoft Power BI Desktop**, analyzing **$7.75M in sales**, **$1.41M in accounting profit**, and **8,500 transactions** across 4 geographical regions and 3 customer segments over a 3-year timeline (2023–2025).

Designed to showcase senior-level data analysis, Kimball Star Schema data modeling, custom DAX time intelligence, Power Query ETL pipelines, and executive storytelling for Data Analyst / BI Developer roles.

---

## 📌 Table of Contents
1. [Project Overview & Business Problem](#-project-overview--business-problem)
2. [Dataset Overview & Metadata](#-dataset-overview--metadata)
3. [ETL & Data Cleaning Workflow (Power Query)](#-etl--data-cleaning-workflow-power-query)
4. [Data Modeling Architecture (Star Schema)](#-data-modeling-architecture-star-schema)
5. [DAX Measures & Business Logic](#-dax-measures--business-logic)
6. [Interactive 5-Page Dashboard Suite](#-interactive-5-page-dashboard-suite)
7. [Key Strategic Business Insights](#-key-strategic-business-insights)
8. [Skills Demonstrated](#-skills-demonstrated)
9. [Project Repository Structure](#-project-repository-structure)
10. [Setup & Replication Instructions](#-setup--replication-instructions)
11. [Author & Interview Contact](#-author--interview-contact)

---

## 🏢 Project Overview & Business Problem

### Executive Scenario
A nationwide multi-channel e-commerce retailer operates across 4 geographical territories (*Central, South, West, East*) selling across 3 core product categories (*Technology, Furniture, Office Supplies*). 

While top-line sales had grown to **$7.75M**, executive management had critical concerns:
- **Unmonitored Margin Compression**: Despite strong order volumes, net profit margins fluctuated widely from +25.9% to -30.4%.
- **Promotional Discount Abuse**: Discounts as high as 40% were eroding EBITDA in high-overhead categories like Furniture.
- **Logistics Latency vs. Overhead**: Expedited carrier delivery fees were not fully recovering premium courier costs.
- **Customer Retention Ambiguity**: Lack of visibility into repeat-purchase cohort loyalty across *Consumer*, *Corporate*, and *Home Office* segments.

### Strategic Objective
Deliver an interactive, C-suite executive dashboard suite to monitor top-line revenue, diagnose bottom-line profitability, evaluate regional carrier efficiency, and pinpoint margin risk before quarterly board reviews.

---

## 📈 Executive Summary Scorecard

| Core Metric | Ground Truth Value | Analysis & Performance |
|---|---|---|
| **Total Invoiced Sales** | **$7,754,400.60** | Average annual run rate of ~$2.58M. |
| **Total Net Profit** | **$1,405,638.38** | Healthy blended enterprise bottom line. |
| **Operating Margin %** | **18.13%** | Retail industry benchmark healthy tier. |
| **Total Transactions (Orders)** | **8,500** | Statistically robust sample across 36 continuous months. |
| **Total Units Sold** | **21,042 units** | High inventory velocity across 42 distinct SKUs. |
| **Average Order Value (AOV)** | **$912.28** | Blended average invoice ticket size. |
| **Unique Active Customers** | **1,220** | Broad consumer and commercial customer base. |
| **Unprofitable Transactions** | **1,147 (13.49%)** | Promotional discounting leakage causing -$53.9K loss. |

---

## 📂 Dataset Overview & Metadata

The transactional dataset [`ecommerce_sales.csv`](Dataset/ecommerce_sales.csv) covers continuous dates from **January 1, 2023 to December 31, 2025**.

### Key Fields (22 Columns):
- **Transactional Identifiers**: `Order ID`, `Order Date`, `Ship Date`, `Order Status`
- **Customer Attributes**: `Customer ID`, `Customer Name`, `Customer Segment`, `Gender`, `Age`
- **Product Hierarchy**: `Product ID`, `Product Name`, `Category`, `Sub-Category`
- **Geographic Attributes**: `Region`, `State`, `City`
- **Financial Metrics**: `Sales`, `Quantity`, `Discount`, `Profit`
- **Operational Fulfillment**: `Payment Mode`, `Shipping Mode`

*Detailed column definitions and schema mappings are documented in [`Dataset/data_dictionary.md`](Dataset/data_dictionary.md).*

---

## 🧹 ETL & Data Cleaning Workflow (Power Query)

Using **Power Query (M Engine)**, raw transactional records were sanitized and transformed following enterprise best practices:

1. **Staging Isolation**: Ingested raw CSV into an isolated staging query (`Stg_EcommerceSales`) with `Enable Load = False` to prevent raw data duplication.
2. **Strict Data Type Enforcement**:
   - Primary and Foreign Keys (`Order ID`, `Customer ID`, `Product ID`) explicitly cast to **Text**.
   - Currency columns (`Sales`, `Profit`) cast to **Fixed Decimal Number (`Currency.Type`)** to eliminate floating-point rounding discrepancies.
   - Percentage columns (`Discount`) cast to **Percentage (`Percentage.Type`)**.
   - Calendar columns (`Order Date`, `Ship Date`) cast to pure **Date**.
3. **Text Sanitization**: Stripped non-printable ASCII noise and trimmed trailing whitespaces across all textual dimensions (`Customer Name`, `Product Name`, `City`, `State`).
4. **Surrogate Key Generation**: Created a deterministic `Location_Key` via `Text.Combine({[City], [State], [Region]}, "-")`.
5. **Calculated ETL Attributes**:
   - `Delivery Days`: `Duration.Days([Ship Date] - [Order Date])`
   - `Profit Status`: `"Profitable"` vs `"Loss Making"`
   - `Age Group`: Categorical cohort tiers (`Under 25`, `25-35`, `36-50`, `51 and Above`)

*Full step-by-step Power Query instructions and M scripts are located in [`Documentation/Data_Cleaning.md`](Documentation/Data_Cleaning.md) and [`PowerBI/PowerQuery_M_Script.m`](PowerBI/PowerQuery_M_Script.m).*

---

## 🏗️ Data Modeling Architecture (Star Schema)

The data model was architected according to **Ralph Kimball's Dimensional Modeling** standards:

```mermaid
erDiagram
    DimCustomer ||--o{ FactSales : "1 : N (Customer ID)"
    DimProduct ||--o{ FactSales : "1 : N (Product ID)"
    DimLocation ||--o{ FactSales : "1 : N (Location_Key)"
    DimDate ||--o{ FactSales : "1 : N (Order Date -> Date)"

    DimCustomer {
        string Customer_ID PK
        string Customer_Name
        string Customer_Segment
        string Gender
        int Age
        string Age_Group
    }

    DimProduct {
        string Product_ID PK
        string Product_Name
        string Category
        string Sub_Category
    }

    DimLocation {
        string Location_Key PK
        string City
        string State
        string Region
    }

    DimDate {
        date Date PK
        int Year
        string Quarter
        int Month_Number
        string Month_Name
        string Short_Month
        string Year_Month
        boolean Is_Weekend
    }

    FactSales {
        string Order_ID PK
        date Order_Date FK
        date Ship_Date
        string Customer_ID FK
        string Product_ID FK
        string Location_Key FK
        decimal Sales
        int Quantity
        decimal Discount
        decimal Profit
        string Payment_Mode
        string Shipping_Mode
        string Order_Status
        int Delivery_Days
        string Profit_Status
    }
```

### Architectural Highlights:
- **Relationship Cardinality**: 100% One-to-Many (`1:*`) relationships.
- **Cross-Filter Direction**: Single direction (`Dimension -> Fact`). Bi-directional filtering was strictly avoided to prevent filter context ambiguity and memory bottlenecks.
- **Role-Playing Dimensions**: `DimDate` is linked to both `Order Date` (Active) and `Ship Date` (Inactive). Inactive relationships are dynamically invoked in DAX via `USERELATIONSHIP()`.

*Read the complete modeling specifications in [`Documentation/Data_Model.md`](Documentation/Data_Model.md).*

---

## 🧮 DAX Measures & Business Logic

All business logic is centralized in a dedicated `_Measures` table. Key sample measures:

### Profit Margin %
```dax
Profit Margin % = 
DIVIDE(
    [Total Profit], 
    [Total Sales], 
    0
)
```

### Sales Year-over-Year (YoY) Growth %
```dax
Sales Growth % = 
VAR CurrentSales = [Total Sales]
VAR PriorYearSales = [Previous Year Sales]
RETURN
    IF(
        ISBLANK(PriorYearSales),
        BLANK(),
        DIVIDE(CurrentSales - PriorYearSales, PriorYearSales, 0)
    )
```

### New vs. Returning Customer Cohorts
```dax
New Customers = 
VAR CurrentCustomers = VALUES(FactSales[Customer ID])
VAR PriorCustomers = 
    CALCULATETABLE(
        VALUES(FactSales[Customer ID]),
        FILTER(
            ALL(DimDate[Date]),
            DimDate[Date] < MIN(DimDate[Date])
        )
    )
VAR NewCustomersList = EXCEPT(CurrentCustomers, PriorCustomers)
RETURN
    COUNTROWS(NewCustomersList)
```

*The complete repository of 20+ DAX measures with mathematical formulas, plain-English explanations, and interview tips is available in [`PowerBI/DAX_Measures.md`](PowerBI/DAX_Measures.md).*

---

## 🖥️ Interactive 5-Page Dashboard Suite

The dashboard is built using a custom corporate palette (**Slate Blue `#1E3A8A`**, **Teal Accent `#0D9488`**, and **Off-White Container Cards**).

### Page 1: Executive Sales Overview
- **Executive KPIs**: Total Sales ($7.75M), Total Profit ($1.41M), Profit Margin % (18.1%), Total Orders (8,500), Average Order Value ($912.28).
- **Macro Trajectory**: 36-Month Sales & Profit trend line with seasonal surge detection.
- **Category & Regional Split**: Donut and horizontal bar charts highlighting revenue contribution.

### Page 2: Product Performance & Catalog Analytics
- **Top 10 Revenue Generators**: Led by *Dell XPS 15* ($698K) and *Lenovo ThinkPad X1* ($671K).
- **Sub-Category Margin Matrix**: Scatter visual mapping sales volume against operating margins.
- **Loss-Making SKU Alert Table**: Instant drill-down on products with negative net profit.

### Page 3: Customer Behavior & Segmentation
- **Cohort Tracking**: Total Customers (1,220), New Customers (412), Returning Customers (808), Repeat Rate (66.2%).
- **Demographics Matrix**: Age Group distribution segmented by Gender.
- **Pareto Spend Analysis**: Top 10 High-Value VIP accounts driving enterprise revenue.

### Page 4: Regional Sales & Logistics Analysis
- **Geographic Bubble Map**: Revenue concentration across major metro hubs.
- **State Sales Ranking**: Top 10 states led by California ($1.12M), Texas ($985K), and New York ($910K).
- **Fulfillment Latency**: Average delivery cycle times across carrier tiers.

### Page 5: Sales & Profitability Risk Diagnostics
- **The Discount Cliff**: Bar visual exposing the collapse of margins when discounts exceed 20%.
- **Payment Method Share**: Analysis of Credit Card (44.4%), Debit Card (24.0%), UPI (21.4%), and COD (10.3%).
- **Order Fulfillment Funnel**: Status tracking from Shipped to Delivered with cancellation monitoring.

*Complete visual wireframes, formatting rules, and bookmark setups are detailed in [`Documentation/Dashboard_Guide.md`](Documentation/Dashboard_Guide.md).*

---

## 💡 Key Strategic Business Insights

Based on empirical analysis of the 8,500 transaction records:

1. **Technology Generates 74% of Enterprise Profits**: With $4.96M in sales and a 20.99% margin, Technology is the primary financial growth engine.
2. **Office Supplies is the Margin Champion (24.12%)**: Low ticket sizes yield highly stable recurring cash flows with virtually zero shipping return liability.
3. **Furniture Suffers from Margin Compression (11.05%)**: Bulky dimensional freight and aggressive promotional pricing cut Furniture margins in half relative to Technology.
4. **The 20% Discount Cliff**: Discounts between 0–10% maintain healthy margins (+18.6% to +25.9%), but discounts strictly above 20% destroy profitability, generating **-8.98% to -30.41% net losses** (-$53,930.00 total loss across 463 transactions).
5. **Central & South Lead Regional Performance**: Central is #1 in Revenue ($2.31M), while South achieves the highest regional operating margin (18.50%).
6. **Digital Payment Dominance (89.7%)**: Over 89.7% of sales are prepaid digitally (Credit Card 44.4%, Debit 24.0%, UPI 21.4%), minimizing cash-handling friction.
7. **Expedited Delivery Margin Erosion**: Same Day delivery margins dropped to 13.76% (vs. Standard Class at 19.24%), proving expedited freight surcharges are underpriced.

*Read all 10 detailed findings, strategic business recommendations, and the STAR interview walkthrough in [`Documentation/Business_Insights.md`](Documentation/Business_Insights.md).*

---

## 🛠️ Skills Demonstrated

- **Business Intelligence**: KPI Architecture, Executive Reporting, Visual Hierarchy, UX/UI Slicer Design.
- **Data Modeling**: Kimball Star Schema, 1:N Cardinality, Single Cross-Filter Direction, Role-Playing Dimensions.
- **Data Engineering / ETL**: Power Query M Language, Data Profiling, Type Casting, Surrogate Key Creation.
- **DAX Formula Authoring**: Filter Context Manipulation (`CALCULATE`), Time Intelligence (`SAMEPERIODLASTYEAR`, `TOTALYTD`), Mathematical Safety (`DIVIDE`), Cohort Analysis (`EXCEPT`, `VALUES`).
- **Data Storytelling & Strategy**: Margin Leakage Diagnostics, Pareto Analysis, Price Elasticity, Executive Recommendations.

---

## 📁 Project Repository Structure

```text
Ecommerce-Sales-Analysis-PowerBI/
│
├── Dataset/
│   ├── ecommerce_sales.csv            # 8,500-row realistic transactional dataset
│   ├── data_dictionary.md             # Complete 22-column data dictionary
│   ├── README_Dataset.md              # Dataset generation profile & ground-truth stats
│   └── generate_data.py               # Deterministic Python generation script (seed: 42)
│
├── PowerBI/
│   ├── DAX_Measures.md                # 20+ production DAX formulas & explanations
│   ├── PowerQuery_M_Script.m          # Complete Power Query M transformation code
│   ├── Theme_Configuration.json       # Custom Power BI corporate theme JSON
│   └── Dashboard_Screenshots/         # Visual layout wireframes and previews
│
├── Documentation/
│   ├── Project_Overview.md            # Problem statement, scope, and objectives
│   ├── Data_Cleaning.md               # Step-by-step ETL and Power Query guide
│   ├── Data_Model.md                  # Star Schema architecture and relationship guide
│   ├── Business_Insights.md           # 10 data-grounded strategic findings & EBITDA actions
│   ├── Dashboard_Guide.md             # 5-page dashboard design, card setup & bookmark specs
│   └── Interview_Preparation_Guide.md # Technical & behavioral interview Q&A (STAR framework)
│
├── README.md                          # Repository portfolio showcase README
├── index.html                         # Deployed interactive web dashboard demo
└── LICENSE                            # MIT Open Source License
```

---

## 🚀 Setup & Replication Instructions

To open and replicate this project on your machine:
1. Clone this repository:
   ```bash
   git clone https://github.com/pranavingole1425/E-Commerce-Sales-Analysis-Power-BI-Dashboard.git
   ```
2. Open **Power BI Desktop**.
3. Import the theme: Go to **View** -> **Themes** -> **Browse for themes** -> Select [`PowerBI/Theme_Configuration.json`](PowerBI/Theme_Configuration.json).
4. Load Data: Go to **Get Data** -> **Text/CSV** -> Select [`Dataset/ecommerce_sales.csv`](Dataset/ecommerce_sales.csv).
5. Follow the ETL steps in [`Documentation/Data_Cleaning.md`](Documentation/Data_Cleaning.md) or paste [`PowerBI/PowerQuery_M_Script.m`](PowerBI/PowerQuery_M_Script.m) into the Advanced Editor.
6. Build relationships in **Model View** as illustrated in [`Documentation/Data_Model.md`](Documentation/Data_Model.md).
7. Copy and paste the DAX measures from [`PowerBI/DAX_Measures.md`](PowerBI/DAX_Measures.md).
8. Assemble the 5 dashboard pages following the wireframes in [`Documentation/Dashboard_Guide.md`](Documentation/Dashboard_Guide.md).

---

## 📄 License
This project is licensed under the MIT License - see the [`LICENSE`](LICENSE) file for details.
