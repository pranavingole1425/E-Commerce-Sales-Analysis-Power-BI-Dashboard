# E-Commerce Sales Dataset Data Dictionary

This document outlines the detailed metadata, business descriptions, data types, and sample values for the 22 columns contained in [`ecommerce_sales.csv`](file:///c:/Users/Admin/OneDrive/Desktop/Antigravity/E%20-%20Commerce%20Sales%20Analysis%20Power%20BI%20Dashboard/Dataset/ecommerce_sales.csv).

---

## 1. Column Metadata & Specifications

| # | Column Name | Power BI Data Type | SQL / Storage Type | Primary / Foreign Key | Description | Example Values |
|---|-------------|--------------------|--------------------|-----------------------|-------------|----------------|
| 1 | **Order ID** | Text | VARCHAR(25) | Unique Order Identifier | Alpha-numeric unique identifier for each order transaction. | `ORD-2023-10001`, `ORD-2024-14250` |
| 2 | **Order Date** | Date | DATE | Date Dimension FK | The calendar date when the purchase transaction occurred (`YYYY-MM-DD`). | `2023-01-01`, `2024-11-24` |
| 3 | **Ship Date** | Date | DATE | - | The calendar date when the merchandise left the fulfillment center. | `2023-01-06`, `2024-11-26` |
| 4 | **Customer ID** | Text | VARCHAR(20) | Customer Dimension FK | Unique customer alphanumeric code. | `CUST-1001`, `CUST-1845` |
| 5 | **Customer Name** | Text | VARCHAR(100) | - | Full legal name of the individual customer. | `James Smith`, `Mary Johnson` |
| 6 | **Customer Segment** | Text | VARCHAR(30) | - | Customer classification tier: `Consumer`, `Corporate`, or `Home Office`. | `Consumer`, `Corporate`, `Home Office` |
| 7 | **Gender** | Text | VARCHAR(10) | - | Demographic gender attribute of the customer. | `Male`, `Female` |
| 8 | **Age** | Whole Number | INTEGER | - | Age of the customer in completed years (18 to 68). | `24`, `38`, `52` |
| 9 | **Product ID** | Text | VARCHAR(20) | Product Dimension FK | Standardized alphanumeric SKU/Product identification code. | `TEC-PH-1001`, `FUR-CH-2001` |
| 10 | **Product Name** | Text | VARCHAR(150) | - | Descriptive commercial item title with brand and model. | `Apple iPhone 15 Pro`, `Dell XPS 15 InfinityEdge` |
| 11 | **Category** | Text | VARCHAR(50) | - | Top-level product taxonomic classification. | `Technology`, `Furniture`, `Office Supplies` |
| 12 | **Sub-Category** | Text | VARCHAR(50) | - | Granular taxonomic group within Category. | `Phones`, `Laptops`, `Chairs`, `Storage` |
| 13 | **Region** | Text | VARCHAR(30) | Location Dimension FK | Broad commercial operational territory. | `West`, `East`, `Central`, `South` |
| 14 | **State** | Text | VARCHAR(50) | Location Dimension FK | Administrative province or state of customer residence. | `California`, `New York`, `Texas` |
| 15 | **City** | Text | VARCHAR(80) | Location Dimension FK | Municipality / city of customer delivery address. | `Los Angeles`, `New York City`, `Chicago` |
| 16 | **Sales** | Fixed Decimal Number | DECIMAL(10,2) | Fact Measure | Net invoiced revenue after discount (`Unit Price * Quantity * (1 - Discount)`). | `999.00`, `2398.00`, `23.80` |
| 17 | **Quantity** | Whole Number | INTEGER | Fact Measure | Number of physical units purchased per line item. | `1`, `2`, `4`, `10` |
| 18 | **Discount** | Percentage / Decimal | DECIMAL(4,2) | Fact Measure | Promotional discount rate applied to the line item (0.00 to 0.40). | `0.00`, `0.10`, `0.20`, `0.30` |
| 19 | **Profit** | Fixed Decimal Number | DECIMAL(10,2) | Fact Measure | Net accounting profit or loss generated after product & shipping cost. | `279.00`, `-45.50`, `312.40` |
| 20 | **Payment Mode** | Text | VARCHAR(30) | - | Method utilized by customer to execute payment. | `Credit Card`, `Debit Card`, `UPI`, `Cash on Delivery` |
| 21 | **Shipping Mode** | Text | VARCHAR(30) | - | Carrier delivery service tier requested by customer. | `Standard Class`, `Second Class`, `First Class`, `Same Day` |
| 22 | **Order Status** | Text | VARCHAR(30) | - | Current logistical lifecycle state of the order. | `Delivered`, `Shipped`, `In Transit`, `Cancelled` |

---

## 2. Business Logic & Calculation Formulas

### 1. Net Sales ($)
$$\text{Sales} = \text{Unit Base Price} \times \text{Quantity} \times (1 - \text{Discount})$$

### 2. Net Profit ($)
$$\text{Profit} = \text{Sales} - (\text{Unit Product Cost} \times \text{Quantity} + \text{Shipping Overhead})$$
*Note: Transactions with discounts exceeding 20% on bulky or low-margin items (e.g. Tables, Bookcases) yield negative profits, simulating real-world pricing inefficiencies.*

### 3. Shipping Duration (Days)
$$\text{Shipping Days} = \text{Ship Date} - \text{Order Date}$$
- **Same Day**: 0 Days
- **First Class**: 1–2 Days
- **Second Class**: 3–4 Days
- **Standard Class**: 4–7 Days

---

## 3. Dimensional Mapping in Star Schema

When loading this CSV into Power BI, the dataset cleanly decomposes into:
- **`FactSales`**: `Order ID`, `Order Date`, `Ship Date`, `Customer ID`, `Product ID`, `Location Key`, `Sales`, `Quantity`, `Discount`, `Profit`, `Payment Mode`, `Shipping Mode`, `Order Status`.
- **`DimCustomer`**: `Customer ID`, `Customer Name`, `Customer Segment`, `Gender`, `Age`.
- **`DimProduct`**: `Product ID`, `Product Name`, `Category`, `Sub-Category`.
- **`DimLocation`**: `Location Key`, `City`, `State`, `Region`.
- **`DimDate`**: Auto-generated continuous calendar table keyed by `Date`.
