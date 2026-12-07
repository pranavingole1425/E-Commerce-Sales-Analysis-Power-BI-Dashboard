# Data Cleaning & Power Query ETL Workflow

This document provides a comprehensive, step-by-step data engineering and cleaning workflow conducted in **Power Query (M Engine)** inside Power BI Desktop.

---

## 1. Why Data Cleaning & ETL is Critical

In real-world data analytics, raw data is rarely analysis-ready. Raw data often arrives with:
- Incorrect data types (e.g., Dates stored as text, sales stored with currency symbols).
- Redundant column duplication that inflates Power BI file size (`.pbix`).
- Leading/trailing whitespace that creates false distinct values (e.g., `" California"` vs `"California"`).
- Missing surrogate keys required to link dimensional tables to fact tables.

Cleaning data at the **Power Query / ETL layer** ensures the tabular model (VertiPaq) runs with maximum memory efficiency and prevents calculation anomalies in DAX.

---

## 2. Step-by-Step Power Query ETL Workflow

### Step 1: Ingest Data & Set Staging Architecture
1. Open **Power BI Desktop**.
2. Click **Get Data** -> **Text/CSV**.
3. Browse and select [`Dataset/ecommerce_sales.csv`](file:///c:/Users/Admin/OneDrive/Desktop/Antigravity/E%20-%20Commerce%20Sales%20Analysis%20Power%20BI%20Dashboard/Dataset/ecommerce_sales.csv).
4. In the preview dialog, click **Transform Data** (DO NOT click Load directly).
5. In the Power Query Editor, right-click the query in the left Queries pane, select **Rename**, and set the name to `Stg_EcommerceSales`.
6. Right-click `Stg_EcommerceSales` and uncheck **Enable Load**.
   * *Why?* Staging queries serve as clean intermediate data sources in memory during refresh but are not loaded into the reporting model, keeping memory lean.

---

### Step 2: Enforce Strict Data Types
By default, Power Query attempts to infer types. We explicitly cast every column:

| Column Name | Inferred Type | Enforced Power Query Type | Reason |
|---|---|---|---|
| `Order ID`, `Customer ID`, `Product ID` | Text | **Text (`type text`)** | Identifiers should never be numeric; numeric types trigger accidental aggregations (`SUM`). |
| `Order Date`, `Ship Date` | Text / DateTime | **Date (`type date`)** | Clean date type without time components allows seamless joining with `DimDate`. |
| `Sales`, `Profit` | Decimal | **Fixed Decimal Number (`Currency.Type`)** | Stores numbers to 4 decimal places with exact currency precision, avoiding floating-point rounding errors. |
| `Discount` | Decimal | **Percentage (`Percentage.Type`)** | Auto-formats to percentages (e.g., `0.10` renders as `10%`). |
| `Quantity`, `Age` | Decimal | **Whole Number (`Int64.Type`)** | Physical counts cannot be fractional. |

**Power Query GUI Action**:
Select column header -> Click data type icon in the top left of the column header -> Choose appropriate type.

---

### Step 3: Text Sanitization & Trimming
Whitespace inconsistencies cause categorical filters to misfire.
1. Multi-select columns: `Customer Name`, `Product Name`, `City`, `State`, `Region`.
2. Navigate to the **Transform** tab -> **Format** -> click **Trim**.
3. Under the same menu, click **Clean** (removes non-printable ASCII characters).

---

### Step 4: Create Location Surrogate Key
In relational dimensional modeling, joining on multiple text columns (`City`, `State`, `Region`) degrades performance. We create a single surrogate `Location_Key`:
1. Navigate to **Add Column** tab -> click **Custom Column**.
2. Name the column: `Location_Key`.
3. Formula:
   ```powerquery-m
   Text.Combine({[City], [State], [Region]}, "-")
   ```
4. Example result: `Los Angeles-California-West`.
5. Set data type to **Text**.

---

### Step 5: Dimensional Table Decomposition

To build a **Kimball Star Schema**, we derive clean dimensional tables from `Stg_EcommerceSales`:

#### A. Creating `DimCustomer`
1. Right-click `Stg_EcommerceSales` -> select **Reference**.
2. Rename query to `DimCustomer`.
3. Select columns: `Customer ID`, `Customer Name`, `Customer Segment`, `Gender`, `Age`. Right-click -> **Remove Other Columns**.
4. Select `Customer ID` -> right-click -> **Remove Duplicates**. (Ensures 100% unique primary key).
5. Add calculated demographic band:
   - Click **Add Column** -> **Conditional Column**.
   - Column Name: `Age Group`.
   - Condition:
     - If `Age` < 25 then `"Under 25"`
     - Else if `Age` <= 35 then `"25 - 35"`
     - Else if `Age` <= 50 then `"36 - 50"`
     - Else `"51 and Above"`.

#### B. Creating `DimProduct`
1. Right-click `Stg_EcommerceSales` -> select **Reference**.
2. Rename query to `DimProduct`.
3. Select columns: `Product ID`, `Product Name`, `Category`, `Sub-Category`. Right-click -> **Remove Other Columns**.
4. Select `Product ID` -> right-click -> **Remove Duplicates**.

#### C. Creating `DimLocation`
1. Right-click `Stg_EcommerceSales` -> select **Reference**.
2. Rename query to `DimLocation`.
3. Select columns: `Location_Key`, `City`, `State`, `Region`. Right-click -> **Remove Other Columns**.
4. Select `Location_Key` -> right-click -> **Remove Duplicates**.

#### D. Creating `FactSales`
1. Right-click `Stg_EcommerceSales` -> select **Reference**.
2. Rename query to `FactSales`.
3. Select columns:
   `Order ID`, `Order Date`, `Ship Date`, `Customer ID`, `Product ID`, `Location_Key`, `Sales`, `Quantity`, `Discount`, `Profit`, `Payment Mode`, `Shipping Mode`, `Order Status`.
   Right-click -> **Remove Other Columns**.
4. Add calculated column **Delivery Days**:
   - Select `Ship Date`, hold `Ctrl`, select `Order Date`.
   - Go to **Add Column** -> **Date** -> **Subtract Days**.
   - Rename to `Delivery Days` (Int64 type).
5. Add calculated column **Profit Status**:
   - **Add Column** -> **Conditional Column**: If `Profit` >= 0 then `"Profitable"` else `"Loss Making"`.

---

### Step 6: Create the Date Dimension (`DimDate`)
1. Click **Home** -> **New Source** -> **Blank Query**.
2. Rename to `DimDate`.
3. Open **Advanced Editor** and paste the date script from [`PowerBI/PowerQuery_M_Script.m`](file:///c:/Users/Admin/OneDrive/Desktop/Antigravity/E%20-%20Commerce%20Sales%20Analysis%20Power%20BI%20Dashboard/PowerBI/PowerQuery_M_Script.m).
4. Click **Done**.
5. Once loaded, mark as official Date Table in Power BI Model View.

---

## 3. Interview Talking Points: Data Cleaning & Power Query

### Q1: Why perform data transformations in Power Query instead of using DAX Calculated Columns?
> **Answer**:
> *"According to Roche's Maxim of Data Transformation: 'Data should be transformed as far upstream as possible, and as far downstream as necessary.' Transformations done in Power Query execute during data refresh, allowing Power BI's VertiPaq engine to sort, encode, and heavily compress the resulting columns into memory. DAX calculated columns, on the other hand, consume RAM, do not compress as efficiently, and re-compute upon model loading, slowing down report performance."*

### Q2: What is the difference between "Duplicate" and "Reference" in Power Query?
> **Answer**:
> *"When you **Duplicate** a query, Power Query creates an independent copy with all previous transformation steps repeated from the raw source file. When you **Reference** a query, Power Query points to the output of the source query as its starting point. We use Reference when decomposing a staging table into Dimension and Fact tables so that upstream cleaning steps in Staging are executed only once, improving maintenance and refresh performance."*

### Q3: How do you handle division by zero or errors in Power Query?
> **Answer**:
> *"We can use `try ... otherwise ...` error-handling blocks in M code, or use `Table.ReplaceErrorValues`. For numerical ratios, we typically leave the division to DAX using the `DIVIDE()` function, which inherently guards against division by zero without bloating the storage layer."*
