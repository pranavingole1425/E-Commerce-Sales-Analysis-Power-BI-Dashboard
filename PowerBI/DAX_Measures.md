# E-Commerce Sales Analysis: DAX Measures Repository

This document contains production-grade, optimized DAX (Data Analysis Expressions) measures organized into logical display folders. Every measure includes its mathematical concept, DAX code, plain-English breakdown, and common technical interview questions.

---

## Best Practice Organization: Dedicated Measures Table

> [!TIP]
> In Power BI, never scatter measures across dimension and fact tables. Always create an empty dedicated table (e.g., `_Measures`) to centralize business calculations.
> 
> **How to create in Power BI Desktop**:
> 1. In the **Home** tab, click **Enter Data**.
> 2. Name the table `_Measures` and column `Column1`, then click **Load**.
> 3. Create your first measure in `_Measures`.
> 4. Delete `Column1`. The table icon will transform into a calculator icon and automatically jump to the top of your Data pane!

---

## 1. Core Financial & Transactional KPIs

### 1.1 Total Sales
```dax
Total Sales = 
SUM(FactSales[Sales])
```
- **Plain English**: Iterates through the `FactSales` table and adds up the net revenue of every transaction.
- **Data Formatting**: Currency (`$#,##0.00`)
- **Interview Note**: Mention why `SUM` is preferred over `SUMX` for a single column: `SUM` leverages the VertiPaq engine's columnar compression for maximum performance, while `SUMX` is an iterator needed only when computing row-by-row expressions like `[Quantity] * [Price]`.

---

### 1.2 Total Profit
```dax
Total Profit = 
SUM(FactSales[Profit])
```
- **Plain English**: Adds up the profit (revenue minus cost and logistics overhead) across all sales records. Can be positive or negative depending on discounts and shipping tiers.
- **Data Formatting**: Currency (`$#,##0.00`)

---

### 1.3 Total Orders
```dax
Total Orders = 
DISTINCTCOUNT(FactSales[Order ID])
```
- **Plain English**: Counts the unique number of order IDs. If one order contains multiple line items/products, it is still counted as only 1 order.
- **Data Formatting**: Whole Number (`#,##0`)
- **Interview Note**: Contrast `DISTINCTCOUNT` (ignores duplicates, accurate for unique orders) with `COUNTROWS` (counts total transaction line items).

---

### 1.4 Total Quantity Sold
```dax
Total Quantity Sold = 
SUM(FactSales[Quantity])
```
- **Plain English**: Totals the physical units of products shipped to customers.
- **Data Formatting**: Whole Number (`#,##0`)

---

### 1.5 Profit Margin %
```dax
Profit Margin % = 
DIVIDE(
    [Total Profit], 
    [Total Sales], 
    0
)
```
- **Plain English**: Measures how much profit is retained for every dollar of revenue earned ($\frac{\text{Profit}}{\text{Sales}}$).
- **Data Formatting**: Percentage (`0.0%` or `0.00%`)
- **Interview Note**: Why use `DIVIDE([Total Profit], [Total Sales], 0)` instead of `[Total Profit] / [Total Sales]`?
  *Answer*: The native `/` operator throws a division-by-zero error (`NaN` or `Infinity`) when Sales is 0 or null. `DIVIDE()` handles division by zero safely and allows a third alternate result argument (defaulting to blank or 0), preventing visual crashes.

---

### 1.6 Average Order Value (AOV)
```dax
Average Order Value = 
DIVIDE(
    [Total Sales], 
    [Total Orders], 
    0
)
```
- **Plain English**: The average dollar amount spent each time a customer places an order.
- **Data Formatting**: Currency (`$#,##0.00`)

---

### 1.7 Average Discount Rate
```dax
Average Discount = 
AVERAGE(FactSales[Discount])
```
- **Plain English**: Calculates the mean discount percentage applied across all line items.
- **Data Formatting**: Percentage (`0.0%`)

---

## 2. Time Intelligence & Growth Analytics

> [!IMPORTANT]
> Time intelligence functions require a contiguous Date table (`DimDate`) marked as an official Date Table in Power BI (`Model View -> Mark as Date Table`).

### 2.1 Previous Month Sales (PM)
```dax
Previous Month Sales = 
CALCULATE(
    [Total Sales], 
    DATEADD(DimDate[Date], -1, MONTH)
)
```
- **Plain English**: Re-evaluates `[Total Sales]` by shifting the date filter context exactly 1 month backwards.
- **Data Formatting**: Currency (`$#,##0.00`)

---

### 2.2 Previous Year Sales (PY)
```dax
Previous Year Sales = 
CALCULATE(
    [Total Sales], 
    SAMEPERIODLASTYEAR(DimDate[Date])
)
```
- **Plain English**: Calculates the total sales for the exact same calendar period in the prior year (e.g., Nov 2024 vs Nov 2023).
- **Data Formatting**: Currency (`$#,##0.00`)

---

### 2.3 Sales YoY Growth %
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
- **Plain English**: Calculates the percentage change in sales relative to the same period last year. Returns Blank for the baseline year (2023) to avoid misleading spikes.
- **Data Formatting**: Percentage (`+0.0%;-0.0%;0.0%`)

---

### 2.4 Profit Growth % (YoY)
```dax
Profit Growth % = 
VAR CurrentProfit = [Total Profit]
VAR PriorProfit = CALCULATE([Total Profit], SAMEPERIODLASTYEAR(DimDate[Date]))
RETURN
    IF(
        ISBLANK(PriorProfit),
        BLANK(),
        DIVIDE(CurrentProfit - PriorProfit, ABS(PriorProfit), 0)
    )
```
- **Plain English**: Measures annual profit growth. Uses `ABS(PriorProfit)` in the denominator so that growth rates compute correctly when the prior period was near-zero or negative.
- **Data Formatting**: Percentage (`+0.0%;-0.0%;0.0%`)

---

### 2.5 Year-to-Date Sales (YTD)
```dax
Year-to-Date Sales = 
TOTALYTD(
    [Total Sales], 
    DimDate[Date]
)
```
- **Plain English**: Cumulatively sums sales from January 1st of the selected year up to the current date context.
- **Data Formatting**: Currency (`$#,##0.00`)

---

### 2.6 Month-to-Date Sales (MTD)
```dax
Month-to-Date Sales = 
TOTALMTD(
    [Total Sales], 
    DimDate[Date]
)
```
- **Plain English**: Cumulatively sums sales from the first day of the active month up to the current day.
- **Data Formatting**: Currency (`$#,##0.00`)

---

## 3. Customer Cohort & Behavior Analytics

### 3.1 Total Customers
```dax
Total Customers = 
DISTINCTCOUNT(FactSales[Customer ID])
```
- **Plain English**: Counts the unique number of individual customers who purchased during the selected filter context.
- **Data Formatting**: Whole Number (`#,##0`)

---

### 3.2 New Customers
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
- **Plain English**: Identifies customers whose very first purchase occurred within the currently filtered time period. Anyone who bought prior to the period is excluded.
- **Data Formatting**: Whole Number (`#,##0`)
- **Interview Note**: Explain `EXCEPT(TableA, TableB)`: It performs a set difference in DAX, returning rows that exist in TableA but not in TableB.

---

### 3.3 Returning Customers
```dax
Returning Customers = 
[Total Customers] - [New Customers]
```
- **Plain English**: Subtracts first-time buyers from the total active customer count to identify repeat buyers.
- **Data Formatting**: Whole Number (`#,##0`)

---

### 3.4 Customer Retention Rate %
```dax
Customer Retention Rate % = 
DIVIDE([Returning Customers], [Total Customers], 0)
```
- **Plain English**: The proportion of active shoppers who have previously purchased from the store.
- **Data Formatting**: Percentage (`0.0%`)

---

### 3.5 Sales per Customer
```dax
Sales per Customer = 
DIVIDE([Total Sales], [Total Customers], 0)
```
- **Plain English**: Average revenue generated per unique active customer.
- **Data Formatting**: Currency (`$#,##0.00`)

---

## 4. Operational & Diagnostic Measures

### 4.1 Average Shipping Days
```dax
Average Shipping Days = 
AVERAGE(FactSales[Delivery Days])
```
- **Plain English**: Computes the mean duration (in calendar days) from order placement to dispatch.
- **Data Formatting**: Decimal (`0.0 Days`)

---

### 4.2 Loss-Making Orders Count
```dax
Loss Making Orders = 
CALCULATE(
    DISTINCTCOUNT(FactSales[Order ID]),
    FactSales[Profit] < 0
)
```
- **Plain English**: Counts orders where total cost exceeded revenue, generating a net financial loss.
- **Data Formatting**: Whole Number (`#,##0`)

---

### 4.3 Total Unprofitable Amount ($ Loss)
```dax
Total Loss Amount = 
CALCULATE(
    SUM(FactSales[Profit]),
    FactSales[Profit] < 0
)
```
- **Plain English**: The total dollar loss incurred strictly on unprofitable sales.
- **Data Formatting**: Currency (`$#,##0.00`)

---

### 4.4 Top Selling Product (Dynamic Ranking)
```dax
Top Selling Product = 
TOPN(
    1, 
    VALUES(DimProduct[Product Name]), 
    [Total Sales], 
    DESC
)
```
- **Plain English**: Returns the name of the SKU that generated the highest total revenue in the active filter context.

---

### 4.5 Best Performing Category
```dax
Best Performing Category = 
TOPN(
    1, 
    VALUES(DimProduct[Category]), 
    [Total Profit], 
    DESC
)
```
- **Plain English**: Returns the category with the highest total net profit.

---

## 5. UI Conditional Formatting Measures

### 5.1 Profit Status Color Indicator
```dax
Profit Margin Color = 
SWITCH(
    TRUE(),
    [Profit Margin %] >= 0.20, "#10B981",   -- Vibrant Green
    [Profit Margin %] >= 0.10, "#3B82F6",   -- Solid Blue
    [Profit Margin %] >= 0.00, "#F59E0B",   -- Warning Amber
    "#EF4444"                               -- Alert Red (Negative Margin)
)
```
- **Plain English**: Returns dynamic hex color codes for background or font conditional formatting on KPI cards and matrix visuals.
