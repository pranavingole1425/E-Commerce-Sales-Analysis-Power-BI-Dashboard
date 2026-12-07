# Data Modeling Architecture: Kimball Star Schema

This document details the relational data model design, entity relationships, cardinality rules, filter propagation, and performance justifications for the **E-Commerce Sales Analysis Power BI Dashboard**.

---

## 1. Star Schema Architecture Diagram

The data model adheres strictly to the **Kimball Dimensional Modeling methodology**, organizing the reporting model into a single central Fact table surrounded by four dedicated Dimension tables:

```mermaid
erDiagram
    DimCustomer ||--o{ FactSales : "1 : N (Customer ID)"
    DimProduct ||--o{ FactSales : "1 : N (Product ID)"
    DimLocation ||--o{ FactSales : "1 : N (Location_Key)"
    DimDate ||--o{ FactSales : "1 : N (Order Date -> Date)"

    DimCustomer {
        string Customer_ID PK "Unique Customer ID"
        string Customer_Name "Customer Full Name"
        string Customer_Segment "Consumer / Corporate / Home Office"
        string Gender "Male / Female"
        int Age "Age (Years)"
        string Age_Group "Demographic Age Tier"
    }

    DimProduct {
        string Product_ID PK "Unique SKU Code"
        string Product_Name "Full Product Title"
        string Category "Technology / Furniture / Office Supplies"
        string Sub_Category "Granular Product Category"
    }

    DimLocation {
        string Location_Key PK "Surrogate City-State-Region Key"
        string City "Municipality Name"
        string State "State / Province Name"
        string Region "West / East / Central / South"
    }

    DimDate {
        date Date PK "Continuous Calendar Date"
        int Year "Calendar Year (2023 - 2025)"
        string Quarter "Q1 - Q4"
        int Month_Number "1 - 12"
        string Month_Name "January - December"
        string Short_Month "Jan - Dec"
        string Year_Month "yyyy-MM"
        int Day_of_Week "1 (Mon) - 7 (Sun)"
        string Day_Name "Monday - Sunday"
        boolean Is_Weekend "True / False"
    }

    FactSales {
        string Order_ID PK "Transaction ID"
        date Order_Date FK "Purchase Date"
        date Ship_Date "Dispatch Date"
        string Customer_ID FK "Customer Reference"
        string Product_ID FK "Product Reference"
        string Location_Key FK "Location Reference"
        decimal Sales "Net Transaction Revenue"
        int Quantity "Units Purchased"
        decimal Discount "Discount Percentage"
        decimal Profit "Accounting Profit"
        string Payment_Mode "Credit / Debit / UPI / COD"
        string Shipping_Mode "Standard / Second / First / Same Day"
        string Order_Status "Delivered / Shipped / In Transit / Cancelled"
        int Delivery_Days "Calculated Shipping Latency"
        string Profit_Status "Profitable / Loss Making"
    }
```

---

## 2. Table Specifications & Keys

| Table Name | Role | Primary Key (PK) | Foreign Keys (FK) | Granularity |
|---|---|---|---|---|
| **`FactSales`** | Fact Table | `Order ID` (or Composite Line ID) | `Customer ID`, `Product ID`, `Location_Key`, `Order Date` | One record per individual transaction line item. |
| **`DimCustomer`** | Dimension | `Customer ID` | None | One record per unique customer. |
| **`DimProduct`** | Dimension | `Product ID` | None | One record per unique product SKU. |
| **`DimLocation`** | Dimension | `Location_Key` | None | One record per unique city/state/region geographic node. |
| **`DimDate`** | Dimension | `Date` | None | One record per unique calendar day (contiguous, no gaps). |

---

## 3. Relationships, Cardinality & Filter Propagation

In Power BI Desktop, navigate to **Model View** and establish the following relationships by dragging the Primary Key from the Dimension table to the corresponding Foreign Key in `FactSales`:

| From Dimension (PK) | To Fact (FK) | Cardinality | Cross Filter Direction | Active / Inactive |
|---|---|---|---|---|
| `DimCustomer[Customer ID]` | `FactSales[Customer ID]` | **One-to-Many (`1 : *`)** | **Single (`Dim -> Fact`)** | Active |
| `DimProduct[Product ID]` | `FactSales[Product ID]` | **One-to-Many (`1 : *`)** | **Single (`Dim -> Fact`)** | Active |
| `DimLocation[Location_Key]` | `FactSales[Location_Key]` | **One-to-Many (`1 : *`)** | **Single (`Dim -> Fact`)** | Active |
| `DimDate[Date]` | `FactSales[Order Date]` | **One-to-Many (`1 : *`)** | **Single (`Dim -> Fact`)** | Active |
| `DimDate[Date]` | `FactSales[Ship Date]` | **One-to-Many (`1 : *`)** | **Single (`Dim -> Fact`)** | Inactive (`USERELATIONSHIP`) |

### Critical Architectural Rules:
1. **Single Cross-Filter Direction**: 
   Filters should flow exclusively **from Dimension tables to the Fact table** (`1 -> *`).
   *Never set relationships to Both/Bi-directional unless solving a specific M2M matrix problem*, as bi-directional filtering introduces ambiguous calculation paths, unexpected slicer interactions, and severe performance penalties.
2. **Handling Role-Playing Dimensions (Ship Date vs. Order Date)**:
   A date dimension often relates to multiple date attributes in a fact table (`Order Date` and `Ship Date`).
   Power BI permits only **one active relationship** between any two tables.
   - We keep `Order Date` as the **Active** relationship.
   - We connect `Ship Date` as an **Inactive** relationship.
   - When an executive requires analysis by Ship Date, we activate it on-demand in DAX via:
     ```dax
     Sales by Ship Date = 
     CALCULATE(
         [Total Sales],
         USERELATIONSHIP(FactSales[Ship Date], DimDate[Date])
     )
     ```

---

## 4. Why Star Schema is Preferred Over Flat or Snowflake Models

| Architecture | Description | VertiPaq Performance | DAX Complexity | Maintenance & Scalability |
|---|---|---|---|---|
| **Flat Table (Single CSV)** | Everything in 1 wide table (22+ columns duplicated 8,500 times). | **Poor**. High column cardinality reduces compression ratios. | Simple initially, but time intelligence and cross-segment analysis becomes complex. | Vulnerable to data anomalies; hard to scale as table grows to millions of rows. |
| **Snowflake Schema** | Dimensions normalized into multiple tiers (e.g., `Product -> SubCategory -> Category`). | **Moderate**. More tables require more relationship joins in memory during query execution. | Moderate. Requires traversing multiple relationship hops. | High operational complexity. |
| **Star Schema (Chosen)** | 1 centralized Fact table surrounded by de-normalized Dimension tables. | **Optimal**. VertiPaq engine achieves maximum compression and sub-second query performance. | **Clean & Predictable**. Standard filter context rules work seamlessly. | **Industry standard**. Highly extensible for enterprise reporting. |

---

## 5. Interview Talking Points: Data Modeling

### Q1: What is a Star Schema, and why does Microsoft recommend it for Power BI?
> **Answer**:
> *"A Star Schema is a dimensional modeling architecture where a central Fact table containing quantitative metrics (e.g., Sales, Profit, Quantity) is linked directly to multiple Dimension tables containing descriptive context (e.g., Customers, Products, Dates, Locations). Power BI's underlying VertiPaq in-memory columnar database is specifically engineered and heavily optimized for Star Schemas. It ensures clean single-direction filter propagation, minimizes table joins, simplifies DAX calculations, and prevents circular relationship dependencies."*

### Q2: What is the risk of using Bi-directional cross-filtering?
> **Answer**:
> *"Bi-directional filtering allows filters on the Fact table to propagate back into Dimension tables. While it may seem convenient for synchronizing slicers, it introduces major risks: it can create ambiguous filter paths where DAX cannot determine which relationship path to follow, causes unexpected results in time-intelligence calculations, and forces the VertiPaq engine to perform expensive joins that drastically increase memory consumption and slow down visual rendering."*

### Q3: How do you handle multiple dates in a single Fact table?
> **Answer**:
> *"In our e-commerce model, we have `Order Date` and `Ship Date`. We link both to `DimDate[Date]`. Power BI enforces that only one relationship can be active (which we assign to `Order Date` for primary revenue recognition). The second relationship to `Ship Date` remains inactive. In DAX, whenever we need to measure performance by dispatch date, we use the `USERELATIONSHIP()` function inside `CALCULATE()` to dynamically activate the secondary path without disrupting the primary model."*
