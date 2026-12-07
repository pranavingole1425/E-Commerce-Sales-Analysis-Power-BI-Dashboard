# Project Overview: E-Commerce Sales & Profitability Analysis

## 1. Executive Summary

This business intelligence project delivers an enterprise-grade, end-to-end analytical solution for an omni-channel e-commerce retailer. Operating across four regional geographic markets and catering to three customer segments, the enterprise generated **$7.75M in revenue** and **$1.41M in accounting profit** across **8,500 transactions** between January 2023 and December 2025.

The core objective of this project is to provide C-suite executives, sales leaders, and inventory managers with an interactive Power BI dashboard that identifies key profit drivers, highlights margin risks, evaluates regional logistics performance, and tracks customer acquisition and retention trends.

---

## 2. Business Problem Statement

Despite steady top-line sales growth across all regions, executive leadership identified several underlying operational vulnerabilities:
1. **Unmonitored Margin Erosion**: Frequent promotional discounting (up to 40%) led to severe margin degradation in specific categories, resulting in **1,147 loss-making transactions (13.5% of all orders)**.
2. **Category Profit Disparities**: While *Technology* generates over 63.9% of sales and 74.1% of profits, *Furniture* struggles with an operating margin of only **11.05%** due to bulky freight overheads and aggressive price cuts on Tables and Bookcases.
3. **Customer Concentration & Churn**: Over 54% of sales depend on individual *Consumers*, while high-volume *Corporate* and *Home Office* contracts remain underdeveloped.
4. **Logistics Latency vs. Cost**: Expedited delivery tiers (*First Class*, *Same Day*) increase freight costs significantly without proportional gains in customer basket size.

---

## 3. Project Objectives & Deliverables

| Pillar | Strategic Deliverable | Value Delivered |
|---|---|---|
| **Data Architecture** | Scalable Kimball Star Schema | Optimized VertiPaq tabular storage, query sub-second response times, and unambiguous filter relationships. |
| **ETL Pipeline** | Production Power Query M Pipeline | Strict type casting, surrogate key creation, outlier handling, and dimensional table derivation. |
| **DAX Analytics** | 20+ Optimized Measures | Dynamic time intelligence (YoY, MoM, YTD), customer cohort behavior, margin diagnostics, and conditional UI indicators. |
| **Interactive UX/UI** | 5-Page Executive Dashboard | Executive Sales Overview, Product Deep-Dive, Customer Cohort Segmentation, Regional Logistics, and Margin Risk Diagnostics. |
| **Actionable Strategy** | 10 Data-Grounded Business Insights | Concrete, quantitative recommendations to expand net profit by an estimated $180K–$250K annually. |

---

## 4. Key Performance Indicators (KPIs)

- **Total Revenue**: Invoiced sales net of discounts.
- **Net Profit & Profit Margin %**: Realized accounting operating profit after cost of goods and carrier shipping expenses.
- **Average Order Value (AOV)**: Revenue per unique purchase order.
- **Repeat Customer Rate**: Percentage of active buyers with prior historical purchases.
- **Discount Profit Threshold**: The maximum allowable discount percentage before a transaction yields negative cash flow.
- **Shipping Cycle Latency**: Days elapsed from order creation to dispatch across carrier classes.

---

## 5. Technology Stack & Tooling

- **Business Intelligence Tool**: Microsoft Power BI Desktop (VertiPaq Tabular Engine)
- **ETL & Data Transformation**: Power Query (M Language)
- **Analytical Formulas**: DAX (Data Analysis Expressions)
- **Data Engineering / Synthesis**: Python 3.12 (Pandas, NumPy)
- **Version Control & Documentation**: Git, GitHub, Markdown, Mermaid Diagrams
