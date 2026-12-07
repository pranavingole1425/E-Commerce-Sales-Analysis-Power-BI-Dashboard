# Power BI Dashboard Design & Implementation Guide

This guide details the complete visual architecture, UI/UX layout, visual container dimensions, interactive slicers, drill-through flows, and bookmark configurations across all **5 dashboard pages** in Power BI Desktop.

---

## 1. Global UI/UX Standards & Theme Configuration

- **Canvas Size**: 16:9 widescreen (`1920 x 1080` or default `1280 x 720`).
- **Color Palette (Corporate Slate & Teal)**:
  - Primary Corporate Navy: `#1E3A8A`
  - Secondary Slate Accent: `#0F172A`
  - Highlighting Teal / Cyan: `#0D9488`
  - Success Green: `#10B981`
  - Alert / Negative Red: `#EF4444`
  - Card Background: `#FFFFFF` (100% opacity, 8px border radius, soft drop shadow)
  - Canvas Background: `#F8FAFC` (Off-white / subtle slate)
- **Typography**:
  - KPI Callout Values: `Segoe UI Semibold`, 24pt, Navy `#1E3A8A`
  - Visual Titles: `Segoe UI Semibold`, 12pt, Charcoal `#0F172A`
  - Axis & Data Labels: `Segoe UI`, 9pt, Slate `#64748B`

---

## 2. Global Navigation & Slicer Header (Top 90px on Every Page)

Each page features a standardized executive top navigation banner:
- **Left**: Company Logo + Dashboard Title (`E-Commerce Sales & Profitability Executive Suite`)
- **Center / Right**:
  - `Year` Slicer (Dropdown or Tile: `2023`, `2024`, `2025`)
  - `Region` Slicer (Dropdown: `All`, `West`, `East`, `Central`, `South`)
  - `Category` Slicer (Dropdown: `All`, `Technology`, `Furniture`, `Office Supplies`)
  - Page Navigation Button Bar:
    `[Overview]` | `[Products]` | `[Customers]` | `[Regions]` | `[Profitability]`

---

## 3. Page-by-Page Layout & Visual Configurations

---

### Page 1: Executive Sales Overview

**Objective**: Provide senior leadership with a consolidated snapshot of revenue, profitability, order volume, and macro trends.

```text
+--------------------------------------------------------------------------------------------------+
|  [Logo] E-COMMERCE SALES OVERVIEW          [Year: All v]  [Region: All v]  [Category: All v]     |
|  [Overview*]  [Product Deep-Dive]  [Customer Cohorts]  [Regional Logistics]  [Profit Diagnostics]|
+--------------------------------------------------------------------------------------------------+
| [ KPI 1: Total Sales ] [ KPI 2: Total Profit ] [ KPI 3: Margin % ] [ KPI 4: Orders ] [ KPI 5: AOV] |
|   $7.75M  (+12.4% YoY)    $1.41M  (+9.8% YoY)     18.1% (Healthy)      8,500 units        $912.28|
+-------------------------------------------------------+------------------------------------------+
| VISUAL 1: Monthly Sales & Profit Trend (Line & Clust) | VISUAL 2: Revenue & Margin by Category   |
|   X-Axis: Month (Jan - Dec)                           |   Donut Chart / Clustered Bar            |
|   Column Y-Axis: Total Sales                          |   Category | Sales ($) | Margin %        |
|   Line Y-Axis: Total Profit                           |   (Technology 64%, Furniture 31%, etc.)  |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 3: Regional Sales Performance (Horizontal Bar) | VISUAL 4: Payment Mode Distribution      |
|   Y-Axis: Region (Central, South, West, East)         |   Treemap / Donut                        |
|   X-Axis: Total Sales                                 |   Credit Card (44%), Debit (24%),        |
|   Data Label: Sales ($) & Profit Margin %             |   UPI (21%), COD (10%)                   |
+-------------------------------------------------------+------------------------------------------+
```

#### Visual Component Specifications:
1. **5 Modern KPI Cards (Top Row)**:
   - Card 1: `[Total Sales]` with subtitle `[Sales Growth %]` (dynamic green/red conditional text).
   - Card 2: `[Total Profit]` with subtitle `[Profit Growth %]`.
   - Card 3: `[Profit Margin %]` with gauge or conditional background indicator.
   - Card 4: `[Total Orders]` + `[Total Quantity Sold]`.
   - Card 5: `[Average Order Value]`.
2. **Visual 1: Monthly Sales & Profit Trend**:
   - Type: *Line and Clustered Column Chart*.
   - Shared X-Axis: `DimDate[Month Name]` (sorted by `DimDate[Month Number]`).
   - Column Series: `[Total Sales]` (Navy Blue `#1E3A8A`).
   - Line Series: `[Total Profit]` (Teal `#0D9488`).
3. **Visual 2: Category Revenue Breakdown**:
   - Type: *Donut Chart* or *Clustered Bar Chart*.
   - Legend: `DimProduct[Category]`.
   - Values: `[Total Sales]`.
   - Tooltip: `[Total Profit]`, `[Profit Margin %]`.
4. **Visual 3: Regional Performance**:
   - Type: *Clustered Bar Chart*.
   - Y-Axis: `DimLocation[Region]`.
   - X-Axis: `[Total Sales]`.
   - Tooltip: `[Total Orders]`, `[Average Shipping Days]`.

---

### Page 2: Product Performance Analysis

**Objective**: Identify SKU-level revenue drivers, evaluate subcategory profit health, and isolate loss-making inventory.

```text
+--------------------------------------------------------------------------------------------------+
|  PRODUCT PERFORMANCE & CATALOG ANALYTICS   [Category Filter: All v]  [Sub-Category Filter: All v]|
+-------------------------------------------------------+------------------------------------------+
| VISUAL 1: Top 10 Products by Sales (Bar Chart)        | VISUAL 2: Top 10 Products by Profit      |
|   Dell XPS 15 ($698K)                                 |   Dell XPS 15 ($148K)                    |
|   Lenovo ThinkPad X1 ($671K)                          |   Lenovo ThinkPad ($142K)                |
|   MacBook Air M2 ($660K)                              |   MacBook Air M2 ($139K)                 |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 3: Subcategory Sales vs. Profit Matrix         | VISUAL 4: Loss-Making Products Alert     |
|   Scatter Plot / Matrix Table                         |   Table Visual (Filtered: Profit < 0)    |
|   X-Axis: Total Sales                                 |   Bush Modern Table      -$10.2K         |
|   Y-Axis: Profit Margin %                             |   Sauder 5-Shelf Bookcase -$4.4K         |
|   Size: Total Quantity Sold                           |   Uplift Standing Desk    -$2.5K         |
+-------------------------------------------------------+------------------------------------------+
```

#### Visual Component Specifications:
1. **Visual 1: Top 10 Revenue Generators**:
   - Type: *Clustered Bar Chart*.
   - Y-Axis: `DimProduct[Product Name]`.
   - X-Axis: `[Total Sales]`.
   - Filter: Top N filter applied -> Top 10 by `[Total Sales]`.
2. **Visual 2: Top 10 Profit Generators**:
   - Type: *Clustered Bar Chart*.
   - Y-Axis: `DimProduct[Product Name]`.
   - X-Axis: `[Total Profit]`.
   - Filter: Top N filter applied -> Top 10 by `[Total Profit]`.
3. **Visual 3: Category to Sub-Category Drill-Down**:
   - Type: *Matrix Table*.
   - Rows: `DimProduct[Category]`, `DimProduct[Sub-Category]`.
   - Values: `[Total Sales]`, `[Total Profit]`, `[Profit Margin %]`, `[Total Quantity Sold]`.
   - Conditional Formatting: Background gradient on `[Profit Margin %]` (Red for `< 0%`, Amber for `0-15%`, Green for `> 20%`).
4. **Visual 4: Loss-Making Inventory Callout Table**:
   - Type: *Table*.
   - Columns: `Product Name`, `Category`, `Sub-Category`, `Total Sales`, `Total Profit`, `Average Discount`.
   - Visual Filter: `[Total Profit] < 0`.

---

### Page 3: Customer Behavior & Segmentation

**Objective**: Understand customer demographics, repeat purchasing frequency, segment revenue contribution, and high-value customer accounts.

```text
+--------------------------------------------------------------------------------------------------+
|  CUSTOMER BEHAVIOR & COHORT ANALYSIS       [Customer Segment: All v]  [Age Group: All v]         |
+--------------------------------------------------------------------------------------------------+
| [ Total Customers: 1,220 ] [ New Customers: 412 ] [ Repeat Customers: 808 ] [ Repeat Rate: 66.2%]|
+-------------------------------------------------------+------------------------------------------+
| VISUAL 1: Revenue by Customer Segment (Donut)         | VISUAL 2: Customer Age Group & Gender    |
|   Consumer:    54.0% ($4.19M)                         |   Stacked Column Chart                   |
|   Corporate:   31.6% ($2.45M)                         |   X-Axis: Age Group                      |
|   Home Office: 14.4% ($1.11M)                         |   Legend: Gender (Male / Female)         |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 3: Top 10 Customers by Revenue (Bar Chart)     | VISUAL 4: Customer Spending Matrix       |
|   Customer Name | Segment | Sales | Orders | Margin % |   Scatter Plot: Total Orders vs. Sales   |
|   Highlights key enterprise B2B accounts              |   Identifies High-Value VIP accounts     |
+-------------------------------------------------------+------------------------------------------+
```

#### Visual Component Specifications:
1. **KPI Header**:
   - `[Total Customers]`, `[New Customers]`, `[Returning Customers]`, `[Customer Retention Rate %]`.
2. **Visual 1: Segment Share**:
   - Type: *Donut Chart*.
   - Legend: `DimCustomer[Customer Segment]`.
   - Values: `[Total Sales]`.
   - Data Labels: Percentage of total + Currency value.
3. **Visual 2: Demographic Distribution**:
   - Type: *Stacked Column Chart*.
   - X-Axis: `DimCustomer[Age Group]` (`Under 25`, `25-35`, `36-50`, `51 and Above`).
   - Y-Axis: `[Total Sales]`.
   - Legend: `DimCustomer[Gender]`.
4. **Visual 3: Top 10 High-Value Customers**:
   - Type: *Table Visual*.
   - Columns: `Customer Name`, `Customer Segment`, `City`, `State`, `[Total Sales]`, `[Total Orders]`, `[Profit Margin %]`.
   - Filter: Top 10 by `[Total Sales]`.

---

### Page 4: Regional Sales & Logistics Analysis

**Objective**: Map geographic revenue spread, benchmark state profitability, and monitor shipping cycle latencies.

```text
+--------------------------------------------------------------------------------------------------+
|  REGIONAL SALES & LOGISTICS SUITE          [Region: All v]  [Shipping Mode: All v]               |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 1: Geographic Sales Map                        | VISUAL 2: Top 10 States by Revenue       |
|   Map Visual (Bubbles sized by Sales,                 |   California:  $1.12M                    |
|   colored by Region)                                  |   Texas:       $985K                     |
|                                                       |   New York:    $910K                     |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 3: Shipping Mode Latency & Profitability       | VISUAL 4: Regional Margin Heatmap Matrix |
|   Clustered Column Chart                              |   State | Sales | Profit | Margin %      |
|   X-Axis: Shipping Mode                               |   Conditional Color Gradient             |
|   Y-Axis 1: Average Shipping Days                     |   Quickly spots low-margin states        |
|   Y-Axis 2: Profit Margin %                           |                                          |
+-------------------------------------------------------+------------------------------------------+
```

#### Visual Component Specifications:
1. **Visual 1: Geographic Map**:
   - Type: *Map* or *Filled Map*.
   - Location: `DimLocation[State]` and `DimLocation[City]`.
   - Bubble Size: `[Total Sales]`.
   - Tooltip: `[Total Profit]`, `[Profit Margin %]`, `[Total Orders]`.
2. **Visual 2: State Sales Leaderboard**:
   - Type: *Clustered Bar Chart*.
   - Y-Axis: `DimLocation[State]`.
   - X-Axis: `[Total Sales]`.
   - Top N Filter: Top 10 States.
3. **Visual 3: Shipping Tier Cost/Time Matrix**:
   - Type: *Line & Clustered Column Chart*.
   - X-Axis: `FactSales[Shipping Mode]`.
   - Column Y-Axis: `[Average Shipping Days]`.
   - Line Y-Axis: `[Profit Margin %]`.

---

### Page 5: Sales & Profitability Risk Diagnostics

**Objective**: Provide an audit page for the Chief Financial Officer (CFO) to isolate discount leakage, examine order cancellation rates, and evaluate payment gateway costs.

```text
+--------------------------------------------------------------------------------------------------+
|  PROFITABILITY & MARGIN RISK DIAGNOSTICS   [Discount Range v]  [Order Status v]                  |
+--------------------------------------------------------------------------------------------------+
| [ Loss Orders: 1,147 ] [ Loss Amount: -$53.9K ] [ Avg Discount: 8.4% ] [ Cancelled Orders: 128 ] |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 1: The Discount Cliff (Profit vs Discount)     | VISUAL 2: Monthly Profitability Trajectory|
|   Clustered Column Chart                              |   Area Chart / Waterfall Chart           |
|   X-Axis: Discount Range (0%, 1-10%, 11-20%, 21%+)    |   X-Axis: Month-Year                     |
|   Y-Axis: Profit Margin % (Shows red below 0 for 21%+)|   Y-Axis: Total Profit                   |
+-------------------------------------------------------+------------------------------------------+
| VISUAL 3: Profit Contribution by Payment Mode         | VISUAL 4: Order Status Fulfillment Breakdown|
|   Donut Chart / Bar Chart                             |   Funnel Chart / Stacked Bar             |
|   Credit Card ($620K)   Debit Card ($322K)            |   Delivered (92.8%)   Shipped (3.5%)     |
|   UPI ($323K)           COD ($141K)                   |   In Transit (2.1%)   Cancelled (1.6%)   |
+-------------------------------------------------------+------------------------------------------+
```

#### Visual Component Specifications:
1. **Visual 1: The Discount Margin Destroyer**:
   - Type: *Clustered Column Chart*.
   - X-Axis: `Discount Bracket` (`0%`, `1-10%`, `11-20%`, `21-30%`, `31-40%`).
   - Y-Axis: `[Profit Margin %]`.
   - Conditional Formatting: Red fill for columns with negative margin.
2. **Visual 2: Monthly Profit Trajectory**:
   - Type: *Area Chart*.
   - X-Axis: `DimDate[Year-Month]`.
   - Y-Axis: `[Total Profit]`.
3. **Visual 3: Order Fulfillment Funnel**:
   - Type: *Funnel Chart*.
   - Category: `FactSales[Order Status]`.
   - Values: `[Total Orders]`.

---

## 4. Interactive Features Setup Guide

### 4.1 Page Navigation Buttons
1. In the top banner, insert **Buttons** (`Insert -> Buttons -> Blank`).
2. Set text to: `Overview`, `Products`, `Customers`, `Regions`, `Profitability`.
3. Select button -> In Format pane, expand **Action** -> Set Type to **Page Navigation** -> Select destination page.

### 4.2 Drill-Through Setup (Product Deep-Dive)
1. On **Page 2 (Product Performance)**, open the Format pane -> **Page Information**.
2. Set page type to **Drill-through**.
3. Drag `DimProduct[Product Name]` into the Drill-through fields container.
4. Now, right-clicking any product on Page 1 or Page 5 allows users to drill through directly into this page pre-filtered for that specific SKU!

### 4.3 Custom Tooltip Page
1. Create a small canvas page (`320 x 240px`). Name it `TT_CategoryDetails`.
2. Set page type to **Tooltip**.
3. Add a mini bar chart showing Top 3 Sub-categories and margin %.
4. Link this tooltip page to the Category Donut chart on Page 1.
