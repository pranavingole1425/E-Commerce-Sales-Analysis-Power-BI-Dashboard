/*
========================================================================================
E-COMMERCE SALES ANALYSIS - POWER QUERY M CODE PIPELINE
File: PowerQuery_M_Script.m
Description: Complete, production-grade Power Query M transformations for decomposing
             the flat CSV into a clean Kimball Star Schema in Power BI Desktop.
========================================================================================
*/

// =====================================================================================
// 1. BASE STAGING QUERY: Stg_EcommerceSales
// In Power BI: Home -> Get Data -> Text/CSV -> Select "ecommerce_sales.csv"
// Rename query to: "Stg_EcommerceSales" (Uncheck "Enable Load" so it stays a staging query)
// =====================================================================================
let
    // Update path to your local directory or parameter
    Source = Csv.Document(File.Contents("C:\Users\Admin\OneDrive\Desktop\Antigravity\E - Commerce Sales Analysis Power BI Dashboard\Dataset\ecommerce_sales.csv"), [Delimiter=",", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    // Explicit Data Type Enforcement
    ChangeTypes = Table.TransformColumnTypes(PromoteHeaders,{
        {"Order ID", type text},
        {"Order Date", type date},
        {"Ship Date", type date},
        {"Customer ID", type text},
        {"Customer Name", type text},
        {"Customer Segment", type text},
        {"Gender", type text},
        {"Age", Int64.Type},
        {"Product ID", type text},
        {"Product Name", type text},
        {"Category", type text},
        {"Sub-Category", type text},
        {"Region", type text},
        {"State", type text},
        {"City", type text},
        {"Sales", Currency.Type},
        {"Quantity", Int64.Type},
        {"Discount", Percentage.Type},
        {"Profit", Currency.Type},
        {"Payment Mode", type text},
        {"Shipping Mode", type text},
        {"Order Status", type text}
    }),
    
    // Data Cleansing: Remove trailing/leading whitespaces
    TrimText = Table.TransformColumns(ChangeTypes,{
        {"Customer Name", Text.Trim, type text},
        {"Product Name", Text.Trim, type text},
        {"City", Text.Trim, type text},
        {"State", Text.Trim, type text}
    }),
    
    // Generate Location Surrogate Key: City-State-Region
    AddLocationKey = Table.AddColumn(TrimText, "Location_Key", each Text.Combine({[City], [State], [Region]}, "-"), type text)
in
    AddLocationKey


// =====================================================================================
// 2. DIMENSION TABLE: DimCustomer
// In Power BI: Right click Stg_EcommerceSales -> Reference -> Name "DimCustomer"
// =====================================================================================
let
    Source = Stg_EcommerceSales,
    SelectColumns = Table.SelectColumns(Source, {"Customer ID", "Customer Name", "Customer Segment", "Gender", "Age"}),
    RemoveDuplicates = Table.Distinct(SelectColumns, {"Customer ID"}),
    
    // Add Age Group category for demographic segmentation
    AddAgeGroup = Table.AddColumn(RemoveDuplicates, "Age Group", each 
        if [Age] < 25 then "Under 25"
        else if [Age] <= 35 then "25 - 35"
        else if [Age] <= 50 then "36 - 50"
        else "51 and Above", 
        type text
    )
in
    AddAgeGroup


// =====================================================================================
// 3. DIMENSION TABLE: DimProduct
// In Power BI: Right click Stg_EcommerceSales -> Reference -> Name "DimProduct"
// =====================================================================================
let
    Source = Stg_EcommerceSales,
    SelectColumns = Table.SelectColumns(Source, {"Product ID", "Product Name", "Category", "Sub-Category"}),
    RemoveDuplicates = Table.Distinct(SelectColumns, {"Product ID"})
in
    RemoveDuplicates


// =====================================================================================
// 4. DIMENSION TABLE: DimLocation
// In Power BI: Right click Stg_EcommerceSales -> Reference -> Name "DimLocation"
// =====================================================================================
let
    Source = Stg_EcommerceSales,
    SelectColumns = Table.SelectColumns(Source, {"Location_Key", "City", "State", "Region"}),
    RemoveDuplicates = Table.Distinct(SelectColumns, {"Location_Key"})
in
    RemoveDuplicates


// =====================================================================================
// 5. FACT TABLE: FactSales
// In Power BI: Right click Stg_EcommerceSales -> Reference -> Name "FactSales"
// =====================================================================================
let
    Source = Stg_EcommerceSales,
    SelectFactColumns = Table.SelectColumns(Source, {
        "Order ID", 
        "Order Date", 
        "Ship Date", 
        "Customer ID", 
        "Product ID", 
        "Location_Key", 
        "Sales", 
        "Quantity", 
        "Discount", 
        "Profit", 
        "Payment Mode", 
        "Shipping Mode", 
        "Order Status"
    }),
    
    // Calculated ETL Column: Delivery Lead Time (Days)
    AddDeliveryDays = Table.AddColumn(SelectFactColumns, "Delivery Days", each Duration.Days([Ship Date] - [Order Date]), Int64.Type),
    
    // Calculated ETL Column: Profit Classification Flag
    AddProfitFlag = Table.AddColumn(AddDeliveryDays, "Profit Status", each if [Profit] >= 0 then "Profitable" else "Loss Making", type text)
in
    AddProfitFlag


// =====================================================================================
// 6. DIMENSION TABLE: DimDate (Calendar Table)
// In Power BI: Home -> New Source -> Blank Query -> Advanced Editor -> Paste below code
// Name query: "DimDate"
// =====================================================================================
let
    StartDate = #date(2023, 1, 1),
    EndDate = #date(2025, 12, 31),
    NumberOfDays = Duration.Days(EndDate - StartDate) + 1,
    DateList = List.Dates(StartDate, NumberOfDays, #duration(1, 0, 0, 0)),
    TableFromList = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}, null, ExtraValues.Error),
    SetType = Table.TransformColumnTypes(TableFromList, {{"Date", type date}}),
    
    // Calendar Attributes
    AddYear = Table.AddColumn(SetType, "Year", each Date.Year([Date]), Int64.Type),
    AddQuarter = Table.AddColumn(AddYear, "Quarter", each "Q" & Text.From(Date.QuarterOfYear([Date])), type text),
    AddMonthNum = Table.AddColumn(AddQuarter, "Month Number", each Date.Month([Date]), Int64.Type),
    AddMonthName = Table.AddColumn(AddMonthNum, "Month Name", each Date.MonthName([Date]), type text),
    AddShortMonth = Table.AddColumn(AddMonthName, "Short Month", each Date.ToText([Date], "MMM"), type text),
    AddYearMonth = Table.AddColumn(AddShortMonth, "Year-Month", each Date.ToText([Date], "yyyy-MM"), type text),
    AddDayOfWeek = Table.AddColumn(AddYearMonth, "Day of Week", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),
    AddDayName = Table.AddColumn(AddDayOfWeek, "Day Name", each Date.DayOfWeekName([Date]), type text),
    AddIsWeekend = Table.AddColumn(AddDayName, "Is Weekend", each if Date.DayOfWeek([Date], Day.Monday) >= 5 then true else false, type logical)
in
    AddIsWeekend
