# Data Analyst Interview Preparation Guide (Power BI & Business Intelligence)

Designed specifically for **B.Tech Computer Science graduates and aspiring Data Analysts / BI Developers**. This guide prepares you to discuss every aspect of this project with recruiters and technical hiring managers.

---

## 1. 2-Minute Project Elevator Pitch (Portfolio Walkthrough)

When an interviewer asks: *"Tell me about a Power BI project you've built recently"*:

> *"For my portfolio, I built an end-to-end **E-Commerce Sales Analysis & Profitability Dashboard** in Power BI simulating an enterprise retailer generating **$7.75M in revenue** across **8,500 transactions** over a 3-year timeline.*
>
> *I designed the entire architecture from scratch:
> 1. In **Power Query**, I cleaned the raw transactional data, enforced strict types, created surrogate location keys, and decomposed the flat table into a clean **Kimball Star Schema** with dedicated dimensions for Customers, Products, Location, and Date.
> 2. In **DAX**, I authored over 20 optimized measures for core financial KPIs, time intelligence (YoY, MoM, YTD), customer cohort behavior, and margin diagnostics using safe functions like `DIVIDE()`, `CALCULATE()`, and `SAMEPERIODLASTYEAR()`.
> 3. In the **Dashboard layer**, I developed an executive-grade 5-page suite featuring an Executive Overview, Product Performance, Customer Demographics, Regional Logistics, and Margin Diagnostics.
>
> *Crucially, I uncovered a major business insight: **promotional discounts exceeding 20% caused a severe margin cliff**, resulting in negative margins of up to -30.4% and $53.9K in direct losses across 463 transactions. I formulated actionable recommendations to cap discounts at 15% and introduce dimensional freight surcharges, which would recover over $180K in annual EBITDA."*

---

## 2. Technical Interview Questions & Answers

### Domain 1: Data Modeling & Star Schema

#### Q1: Why did you choose a Star Schema instead of leaving the data in a single flat table?
> **Answer**:
> *"While a flat table seems simple, it duplicates categorical text columns (like Customer Name, City, Product Description) across all 8,500 rows. Power BI's VertiPaq engine relies on columnar compression, dictionary encoding, and run-length encoding.
> By decomposing the data into a Star Schema with a central `FactSales` table and four Dimension tables (`DimCustomer`, `DimProduct`, `DimLocation`, `DimDate`):
> 1. We drastically reduce memory footprint and increase VertiPaq compression.
> 2. Filter propagation is clean, single-directional (`1:*`), avoiding ambiguous cross-filtering loops.
> 3. DAX formulas execute significantly faster because filter contexts evaluate over smaller dimension tables rather than millions of rows in a wide fact table."*

#### Q2: What is cardinality, and what cardinality exists in your project?
> **Answer**:
> *"Cardinality refers to the uniqueness of values in a relationship. In my project, all relationships are **One-to-Many (`1:*`)**:
> - One customer in `DimCustomer` has many purchases in `FactSales`.
> - One product in `DimProduct` appears in many orders.
> - One date in `DimDate` maps to multiple transactions.
> The primary key on the One side is strictly enforced as distinct (unique), while the foreign key on the Many side contains multiple occurrences."*

#### Q3: What is a role-playing dimension, and how did you resolve it for dates?
> **Answer**:
> *"A role-playing dimension occurs when a single dimension relates to multiple attributes in a fact table. In my model, `DimDate` relates to both `FactSales[Order Date]` and `FactSales[Ship Date]`.
> Power BI only permits one active relationship between two tables to prevent circular ambiguity. I set the `Order Date` relationship as **Active** (for primary revenue recognition) and `Ship Date` as **Inactive**. In DAX, when analyzing fulfillment cycle times by dispatch date, I dynamically activate the secondary path using the `USERELATIONSHIP()` function inside `CALCULATE()`."*

---

### Domain 2: Power Query & ETL Architecture

#### Q4: What is Query Folding in Power Query, and why is it important?
> **Answer**:
> *"Query Folding is the ability of Power Query to translate user transformation steps (such as filtering rows, removing columns, or grouping) into native SQL statements and push the execution back to the source database engine.
> When folding occurs, the database server does the heavy processing, and only the required subset of data is transmitted over the network to Power BI. Although our raw file here is a CSV (where query folding does not apply), in an enterprise SQL Server or Snowflake setup, keeping steps foldable is essential for fast refresh times."*

#### Q5: What is the difference between calculated columns and DAX measures?
> **Answer**:
> *"A **Calculated Column** is computed during data refresh and stored statically in the table, occupying RAM and disk space in the `.pbix` file. It evaluates row by row (row context).
> A **DAX Measure** does not consume storage space; it is computed dynamically on the fly at query time in response to whatever slicers, filters, or visuals the user interacts with (filter context).
> As a rule of thumb, I always use measures for aggregations and KPIs (like Total Sales, Margin %), and only use calculated columns when a categorical dimension attribute is strictly required for slicers or chart axes (like `Age Group`)."*

---

### Domain 3: DAX Mastery

#### Q6: Explain what `CALCULATE()` does in DAX.
> **Answer**:
> *"`CALCULATE()` is the most powerful function in DAX. It is the only function that can modify or override the existing filter context of an expression.
> It works in three phases:
> 1. It creates a new filter context based on the filter arguments provided.
> 2. It performs context transition—transforming any existing row context into an equivalent filter context.
> 3. It evaluates the base expression under this newly modified filter context.
> In my project, I used `CALCULATE([Total Sales], SAMEPERIODLASTYEAR(DimDate[Date]))` to shift the active date filter back 365 days to compute Year-over-Year growth."*

#### Q7: Why use `DIVIDE()` instead of the standard `/` operator?
> **Answer**:
> *"The standard division operator `/` throws a division-by-zero error (`NaN` or `Infinity`) when the denominator is zero or blank, which crashes visual cards or displays unsightly error states to executives.
> The `DIVIDE()` function automatically intercepts zero denominators and returns an alternate result (or blank by default), ensuring robust, error-free visual rendering."*

#### Q8: How did you calculate New vs. Returning Customers in DAX?
> **Answer**:
> *"To calculate New Customers, I used DAX table variables:
> 1. `CurrentCustomers`: captured the list of customer IDs who bought in the currently selected time window using `VALUES()`.
> 2. `PriorCustomers`: evaluated all customers who had made any purchase strictly before the start date of the current window (`DimDate[Date] < MIN(DimDate[Date])`).
> 3. I used the `EXCEPT()` function to find the set difference: customers in `CurrentCustomers` who do not exist in `PriorCustomers`.
> 4. `Returning Customers` was simply calculated as `[Total Customers] - [New Customers]`."*

---

## 3. Business & Problem-Solving Scenarios

#### Q9: If executive leadership told you: "Sales are up, but our bank account balance isn't growing proportionally," how would you use this dashboard to diagnose the issue?
> **Answer**:
> *"I would guide them directly to **Page 5: Profitability & Margin Diagnostics**:
> 1. First, I would inspect the **Discount Bracket breakdown**. In our data, discounts over 20% caused a net loss of -$53.9K, proving that top-line sales were being artificially inflated by unprofitable promotional giveaways.
> 2. Second, I would check **Category margins**. Furniture has a low 11% margin compared to Technology's 21%, meaning if the sales mix shifted toward furniture, net cash would drop.
> 3. Third, I would examine the **Shipping Mode tier**. Expedited Same Day and First Class delivery margins dropped to 13.7%, indicating that customer freight charges weren't covering actual carrier costs.
> This diagnosis pinpoints the exact operational leaks rather than guessing."*

---

## 4. Top 5 Tips for Data Analyst Job Interviews

1. **Speak in Business Metrics First, Code Second**: Don't just say *"I wrote a SUMX function"*. Say: *"I calculated the gross operating margin to evaluate whether discounting was eroding EBITDA."*
2. **Ground Your Answers in Numbers**: Mention the exact figures from your project ($7.75M revenue, 8,500 orders, 18.1% margin, 20% discount cliff). This proves to recruiters that you actually built and analyzed the dataset.
3. **Emphasize Data Modeling**: Most junior analysts only know how to make visuals. Demonstrating that you know Kimball Star Schema, surrogate keys, and relationship cardinalities immediately places you in the top 10% of candidates.
4. **Use Roche's Maxim**: Whenever asked about ETL vs DAX, quote: *"Transform data as far upstream as possible, and as far downstream as necessary."*
5. **Prepare for the Screen Share**: Practice walking through the 5 dashboard pages smoothly, explaining the layout logic from high-level KPI cards down to granular drill-through matrices.
