# Dataset Overview: E-Commerce Retail Transactions

This directory contains the core transactional dataset [`ecommerce_sales.csv`](file:///c:/Users/Admin/OneDrive/Desktop/Antigravity/E%20-%20Commerce%20Sales%20Analysis%20Power%20BI%20Dashboard/Dataset/ecommerce_sales.csv) created specifically for this project.

---

## 1. Executive Summary & Statistical Profile

| Metric | Ground Truth Value | Business Interpretation |
|---|---|---|
| **Total Transactions (Rows)** | **8,500** | Statistically robust sample simulating 3 full fiscal years. |
| **Date Range** | **Jan 1, 2023 – Dec 31, 2025** | Continuous 36-month timeline supporting YoY, MoM, and YTD analysis. |
| **Total Gross Revenue (Sales)** | **$7,754,400.60** | Average annual top-line revenue of ~$2.58M. |
| **Total Accounting Profit** | **$1,405,638.38** | Healthy enterprise operating profit. |
| **Blended Operating Margin** | **18.13%** | Benchmark e-commerce operating margin. |
| **Total Quantity Sold** | **21,042 units** | Units moved across 42 unique SKUs. |
| **Total Unique Customers** | **1,220** | Active customer pool across 3 defined segments. |
| **Average Order Value (AOV)** | **$912.28** | Blended average invoice size across tech and supplies. |
| **Loss-Making Transactions** | **1,147 (13.49%)** | Realistic promotional leakage and high-discount friction. |

---

## 2. Category Breakdown

| Category | Sales ($) | Profit ($) | Quantity Sold | Margin % |
|---|---|---|---|---|
| **Technology** | $4,961,498.65 | $1,041,349.65 | 7,197 | **20.99%** |
| **Furniture** | $2,367,370.70 | $261,652.70 | 5,869 | **11.05%** |
| **Office Supplies** | $425,531.25 | $102,636.03 | 7,976 | **24.12%** |
| **Total** | **$7,754,400.60** | **$1,405,638.38** | **21,042** | **18.13%** |

### Strategic Category Takeaways:
- **Technology** is the primary growth engine, commanding **63.98% of total enterprise sales** and generating **74.08% of total enterprise net profit**.
- **Office Supplies** exhibits the highest margin rate (**24.12%**), functioning as a reliable cash-flow cushion with high transaction frequency and low return rates.
- **Furniture** suffers from margin compression (**11.05%**), largely caused by high shipping costs on heavy items and aggressive promotional discounts.

---

## 3. Customer Segment Profile

| Customer Segment | Sales ($) | Profit ($) | Customer Count | Sales Contribution % |
|---|---|---|---|---|
| **Consumer** | $4,190,659.70 | $755,578.03 | 657 | **54.04%** |
| **Corporate** | $2,451,097.10 | $447,156.36 | 373 | **31.61%** |
| **Home Office** | $1,112,643.80 | $202,903.99 | 190 | **14.35%** |

---

## 4. Discount Impact & Profitability Tiers

The dataset demonstrates an inverse correlation between excessive discounts and net margins:

| Discount Range | Transaction Count | Gross Sales ($) | Net Profit ($) | Effective Margin % |
|---|---|---|---|---|
| **0% (No Discount)** | 3,595 | $3,447,371.00 | $893,082.00 | **+25.91%** |
| **1% – 10%** | 2,818 | $2,524,073.35 | $469,074.35 | **+18.58%** |
| **11% – 20%** | 1,624 | $1,473,259.35 | $97,412.00 | **+6.61%** |
| **21% – 30%** | 269 | $187,809.30 | -$16,859.57 | **-8.98% (Net Loss)** |
| **31% – 40%** | 194 | $121,887.60 | -$37,070.40 | **-30.41% (Severe Loss)** |

> [!WARNING]
> **Key Finding**: Discounts strictly above 20% destroy EBITDA, turning aggregate profitability negative (-8.98% to -30.41%). This provides candidates with a compelling business narrative for portfolio presentations.

---

## 5. How to Regenerate or Modify the Dataset

The dataset was generated using the deterministic script [`generate_data.py`](file:///c:/Users/Admin/OneDrive/Desktop/Antigravity/E%20-%20Commerce%20Sales%20Analysis%20Power%20BI%20Dashboard/Dataset/generate_data.py).

To regenerate the dataset or adjust row counts:
```bash
python Dataset/generate_data.py
```
Random seed `42` is fixed to preserve consistency across documentation, DAX calculations, and screenshot layouts.
