import random
import datetime
import pandas as pd
import numpy as np

# Set random seed for reproducibility
random.seed(42)
np.random.seed(42)

TOTAL_ROWS = 8500

# 1. Geography Setup: Regions, States, Cities
LOCATIONS = [
    {"Region": "West", "State": "California", "City": "Los Angeles"},
    {"Region": "West", "State": "California", "City": "San Francisco"},
    {"Region": "West", "State": "California", "City": "San Diego"},
    {"Region": "West", "State": "Washington", "City": "Seattle"},
    {"Region": "West", "State": "Washington", "City": "Spokane"},
    {"Region": "West", "State": "Oregon", "City": "Portland"},
    {"Region": "West", "State": "Colorado", "City": "Denver"},
    {"Region": "West", "State": "Arizona", "City": "Phoenix"},
    {"Region": "West", "State": "Nevada", "City": "Las Vegas"},
    
    {"Region": "East", "State": "New York", "City": "New York City"},
    {"Region": "East", "State": "New York", "City": "Buffalo"},
    {"Region": "East", "State": "Pennsylvania", "City": "Philadelphia"},
    {"Region": "East", "State": "Pennsylvania", "City": "Pittsburgh"},
    {"Region": "East", "State": "Massachusetts", "City": "Boston"},
    {"Region": "East", "State": "New Jersey", "City": "Newark"},
    {"Region": "East", "State": "Ohio", "City": "Columbus"},
    {"Region": "East", "State": "Ohio", "City": "Cleveland"},
    
    {"Region": "Central", "State": "Illinois", "City": "Chicago"},
    {"Region": "Central", "State": "Illinois", "City": "Springfield"},
    {"Region": "Central", "State": "Texas", "City": "Houston"},
    {"Region": "Central", "State": "Texas", "City": "Austin"},
    {"Region": "Central", "State": "Texas", "City": "Dallas"},
    {"Region": "Central", "State": "Michigan", "City": "Detroit"},
    {"Region": "Central", "State": "Minnesota", "City": "Minneapolis"},
    {"Region": "Central", "State": "Wisconsin", "City": "Milwaukee"},
    {"Region": "Central", "State": "Missouri", "City": "St. Louis"},
    
    {"Region": "South", "State": "Florida", "City": "Miami"},
    {"Region": "South", "State": "Florida", "City": "Orlando"},
    {"Region": "South", "State": "Florida", "City": "Tampa"},
    {"Region": "South", "State": "Georgia", "City": "Atlanta"},
    {"Region": "South", "State": "North Carolina", "City": "Charlotte"},
    {"Region": "South", "State": "North Carolina", "City": "Raleigh"},
    {"Region": "South", "State": "Virginia", "City": "Richmond"},
    {"Region": "South", "State": "Tennessee", "City": "Nashville"},
    {"Region": "South", "State": "Kentucky", "City": "Louisville"}
]

# 2. Product Catalog Setup
PRODUCTS = [
    # Technology
    {"Category": "Technology", "Sub-Category": "Phones", "Product_ID": "TEC-PH-1001", "Product_Name": "Apple iPhone 15 Pro", "Base_Price": 999.00, "Cost": 720.00},
    {"Category": "Technology", "Sub-Category": "Phones", "Product_ID": "TEC-PH-1002", "Product_Name": "Samsung Galaxy S24 Ultra", "Base_Price": 899.00, "Cost": 640.00},
    {"Category": "Technology", "Sub-Category": "Phones", "Product_ID": "TEC-PH-1003", "Product_Name": "Google Pixel 8 Pro", "Base_Price": 699.00, "Cost": 510.00},
    {"Category": "Technology", "Sub-Category": "Phones", "Product_ID": "TEC-PH-1004", "Product_Name": "OnePlus 12 5G", "Base_Price": 599.00, "Cost": 450.00},
    {"Category": "Technology", "Sub-Category": "Laptops", "Product_ID": "TEC-LP-1005", "Product_Name": "Apple MacBook Air M2", "Base_Price": 1199.00, "Cost": 880.00},
    {"Category": "Technology", "Sub-Category": "Laptops", "Product_ID": "TEC-LP-1006", "Product_Name": "Dell XPS 15 InfinityEdge", "Base_Price": 1399.00, "Cost": 1050.00},
    {"Category": "Technology", "Sub-Category": "Laptops", "Product_ID": "TEC-LP-1007", "Product_Name": "Lenovo ThinkPad X1 Carbon", "Base_Price": 1249.00, "Cost": 930.00},
    {"Category": "Technology", "Sub-Category": "Laptops", "Product_ID": "TEC-LP-1008", "Product_Name": "HP Spectre x360", "Base_Price": 1099.00, "Cost": 820.00},
    {"Category": "Technology", "Sub-Category": "Accessories", "Product_ID": "TEC-AC-1009", "Product_Name": "Logitech MX Master 3S Mouse", "Base_Price": 99.00, "Cost": 55.00},
    {"Category": "Technology", "Sub-Category": "Accessories", "Product_ID": "TEC-AC-1010", "Product_Name": "Keychron Q1 Pro Mechanical Keyboard", "Base_Price": 189.00, "Cost": 110.00},
    {"Category": "Technology", "Sub-Category": "Accessories", "Product_ID": "TEC-AC-1011", "Product_Name": "Sony WH-1000XM5 Headphones", "Base_Price": 349.00, "Cost": 220.00},
    {"Category": "Technology", "Sub-Category": "Accessories", "Product_ID": "TEC-AC-1012", "Product_Name": "Anker 737 Power Bank 24000mAh", "Base_Price": 129.00, "Cost": 75.00},
    {"Category": "Technology", "Sub-Category": "Copiers", "Product_ID": "TEC-CO-1013", "Product_Name": "Canon Color imageCLASS Multifunction", "Base_Price": 489.00, "Cost": 350.00},
    {"Category": "Technology", "Sub-Category": "Copiers", "Product_ID": "TEC-CO-1014", "Product_Name": "HP LaserJet Pro Enterprise Copier", "Base_Price": 850.00, "Cost": 600.00},
    
    # Furniture
    {"Category": "Furniture", "Sub-Category": "Chairs", "Product_ID": "FUR-CH-2001", "Product_Name": "Herman Miller Aeron Ergonomic Chair", "Base_Price": 1150.00, "Cost": 850.00},
    {"Category": "Furniture", "Sub-Category": "Chairs", "Product_ID": "FUR-CH-2002", "Product_Name": "Steelcase Gesture Executive Chair", "Base_Price": 980.00, "Cost": 720.00},
    {"Category": "Furniture", "Sub-Category": "Chairs", "Product_ID": "FUR-CH-2003", "Product_Name": "Secretlab TITAN Evo Gaming Chair", "Base_Price": 549.00, "Cost": 410.00},
    {"Category": "Furniture", "Sub-Category": "Chairs", "Product_ID": "FUR-CH-2004", "Product_Name": "Alera Elusion Mesh Mid-Back Chair", "Base_Price": 185.00, "Cost": 130.00},
    {"Category": "Furniture", "Sub-Category": "Tables", "Product_ID": "FUR-TA-2005", "Product_Name": "Uplift V2 Commercial Standing Desk", "Base_Price": 750.00, "Cost": 650.00},
    {"Category": "Furniture", "Sub-Category": "Tables", "Product_ID": "FUR-TA-2006", "Product_Name": "Bush Furniture Modern Conference Table", "Base_Price": 620.00, "Cost": 560.00},
    {"Category": "Furniture", "Sub-Category": "Tables", "Product_ID": "FUR-TA-2007", "Product_Name": "IKEA Bekant Height Adjustable Desk", "Base_Price": 399.00, "Cost": 340.00},
    {"Category": "Furniture", "Sub-Category": "Bookcases", "Product_ID": "FUR-BO-2008", "Product_Name": "Sauder Heritage 5-Shelf Bookcase", "Base_Price": 240.00, "Cost": 210.00},
    {"Category": "Furniture", "Sub-Category": "Bookcases", "Product_ID": "FUR-BO-2009", "Product_Name": "Bush Furniture Salinas 5-Shelf Bookcase", "Base_Price": 310.00, "Cost": 270.00},
    {"Category": "Furniture", "Sub-Category": "Furnishings", "Product_ID": "FUR-FU-2010", "Product_Name": "BenQ ScreenBar e-Reading LED Lamp", "Base_Price": 109.00, "Cost": 68.00},
    {"Category": "Furniture", "Sub-Category": "Furnishings", "Product_ID": "FUR-FU-2011", "Product_Name": "Deflect-O Anti-Fatigue Floor Mat", "Base_Price": 75.00, "Cost": 42.00},
    {"Category": "Furniture", "Sub-Category": "Furnishings", "Product_ID": "FUR-FU-2012", "Product_Name": "Eldon Executive Desktop Organizer", "Base_Price": 48.00, "Cost": 26.00},

    # Office Supplies
    {"Category": "Office Supplies", "Sub-Category": "Storage", "Product_ID": "OFF-ST-3001", "Product_Name": "Fellowes Bankers Heavy Duty Storage Box 12pk", "Base_Price": 52.00, "Cost": 30.00},
    {"Category": "Office Supplies", "Sub-Category": "Storage", "Product_ID": "OFF-ST-3002", "Product_Name": "Akro-Mils Hardware Storage Cabinet", "Base_Price": 45.00, "Cost": 25.00},
    {"Category": "Office Supplies", "Sub-Category": "Storage", "Product_ID": "OFF-ST-3003", "Product_Name": "Iris 6-Drawer Scrapbook Cart", "Base_Price": 68.00, "Cost": 38.00},
    {"Category": "Office Supplies", "Sub-Category": "Paper", "Product_ID": "OFF-PA-3004", "Product_Name": "Hammermill Copy Plus 20lb Paper 10 Ream Case", "Base_Price": 49.00, "Cost": 24.00},
    {"Category": "Office Supplies", "Sub-Category": "Paper", "Product_ID": "OFF-PA-3005", "Product_Name": "HP Premium Choice Color Heavy Laser Paper", "Base_Price": 28.00, "Cost": 12.00},
    {"Category": "Office Supplies", "Sub-Category": "Paper", "Product_ID": "OFF-PA-3006", "Product_Name": "Amazon Basics Multipurpose Copy Paper 5 Ream", "Base_Price": 26.00, "Cost": 14.00},
    {"Category": "Office Supplies", "Sub-Category": "Binders", "Product_ID": "OFF-BI-3007", "Product_Name": "Avery Heavy Duty View 3-Ring Binder 2-inch", "Base_Price": 14.00, "Cost": 6.00},
    {"Category": "Office Supplies", "Sub-Category": "Binders", "Product_ID": "OFF-BI-3008", "Product_Name": "Wilson Jones Heavy-Duty Locking Binder 4-inch", "Base_Price": 24.00, "Cost": 11.00},
    {"Category": "Office Supplies", "Sub-Category": "Appliances", "Product_ID": "OFF-AP-3009", "Product_Name": "Breville Compact Smart Toaster Oven", "Base_Price": 179.00, "Cost": 120.00},
    {"Category": "Office Supplies", "Sub-Category": "Appliances", "Product_ID": "OFF-AP-3010", "Product_Name": "Keurig K-Elite Commercial Coffee Maker", "Base_Price": 149.00, "Cost": 95.00},
    {"Category": "Office Supplies", "Sub-Category": "Appliances", "Product_ID": "OFF-AP-3011", "Product_Name": "Fellowes Powershred 12-Sheet Cross-Cut Shredder", "Base_Price": 119.00, "Cost": 72.00},
    {"Category": "Office Supplies", "Sub-Category": "Art", "Product_ID": "OFF-AR-3012", "Product_Name": "Prismacolor Premier Colored Pencils 72-Set", "Base_Price": 62.00, "Cost": 32.00},
    {"Category": "Office Supplies", "Sub-Category": "Art", "Product_ID": "OFF-AR-3013", "Product_Name": "Bostitch Professional Heavy Duty Desktop Stapler", "Base_Price": 34.00, "Cost": 16.00},
    {"Category": "Office Supplies", "Sub-Category": "Envelopes", "Product_ID": "OFF-EN-3014", "Product_Name": "Quality Park Columbian Clasp Envelopes 100pk", "Base_Price": 22.00, "Cost": 10.00},
    {"Category": "Office Supplies", "Sub-Category": "Labels", "Product_ID": "OFF-LA-3015", "Product_Name": "Avery Easy Peel Address Labels 750pk", "Base_Price": 18.00, "Cost": 7.00},
    {"Category": "Office Supplies", "Sub-Category": "Fasteners", "Product_ID": "OFF-FA-3016", "Product_Name": "ACCO Ideal Heavy Metal Butterfly Paper Clips", "Base_Price": 12.00, "Cost": 4.00}
]

# 3. Customer Pool Generation (~1250 unique customers)
FIRST_NAMES_MALE = ["James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph", "Thomas", "Charles", "Daniel", "Matthew", "Anthony", "Mark", "Donald", "Steven", "Paul", "Andrew", "Joshua", "Kevin", "Brian", "George", "Timothy", "Ronald", "Jason", "Edward", "Jeffrey", "Ryan", "Jacob", "Gary"]
FIRST_NAMES_FEMALE = ["Mary", "Patricia", "Jennifer", "Linda", "Elizabeth", "Barbara", "Susan", "Jessica", "Sarah", "Karen", "Lisa", "Nancy", "Betty", "Margaret", "Sandra", "Ashley", "Kimberly", "Emily", "Donna", "Michelle", "Carol", "Amanda", "Dorothy", "Melissa", "Deborah", "Stephanie", "Rebecca", "Sharon", "Laura", "Cynthia"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores", "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts"]

SEGMENTS = ["Consumer", "Corporate", "Home Office"]
SEGMENT_WEIGHTS = [0.52, 0.30, 0.18]

CUSTOMERS = []
NUM_CUSTOMERS = 1250
for i in range(1, NUM_CUSTOMERS + 1):
    gender = random.choice(["Male", "Female"])
    first_name = random.choice(FIRST_NAMES_MALE if gender == "Male" else FIRST_NAMES_FEMALE)
    last_name = random.choice(LAST_NAMES)
    name = f"{first_name} {last_name}"
    segment = random.choices(SEGMENTS, weights=SEGMENT_WEIGHTS)[0]
    age = int(np.clip(random.gauss(38, 12), 18, 68))
    loc = random.choice(LOCATIONS)
    
    CUSTOMERS.append({
        "Customer_ID": f"CUST-{1000 + i}",
        "Customer_Name": name,
        "Customer_Segment": segment,
        "Gender": gender,
        "Age": age,
        "Region": loc["Region"],
        "State": loc["State"],
        "City": loc["City"]
    })

# 4. Generate Transactions
START_DATE = datetime.date(2023, 1, 1)
END_DATE = datetime.date(2025, 12, 31)
TOTAL_DAYS = (END_DATE - START_DATE).days

SHIPPING_MODES = ["Standard Class", "Second Class", "First Class", "Same Day"]
SHIPPING_WEIGHTS = [0.58, 0.22, 0.15, 0.05]
SHIPPING_DAYS_MAP = {
    "Standard Class": (4, 7),
    "Second Class": (3, 4),
    "First Class": (1, 2),
    "Same Day": (0, 0)
}

PAYMENT_MODES = ["Credit Card", "Debit Card", "UPI", "Cash on Delivery"]
PAYMENT_WEIGHTS = [0.44, 0.24, 0.22, 0.10]

STATUS_CHOICES = ["Delivered", "Shipped", "In Transit", "Cancelled"]
STATUS_WEIGHTS = [0.93, 0.035, 0.02, 0.015]

# Discount values and weights
DISCOUNTS = [0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40]
DISCOUNT_WEIGHTS = [0.45, 0.18, 0.15, 0.10, 0.07, 0.03, 0.02]

records = []
order_seq = 10001

for _ in range(TOTAL_ROWS):
    day_offset = random.randint(0, TOTAL_DAYS)
    order_date = START_DATE + datetime.timedelta(days=day_offset)
    
    # Pareto customer distribution
    if random.random() < 0.60:
        cust = random.choice(CUSTOMERS[:int(NUM_CUSTOMERS * 0.25)])
    else:
        cust = random.choice(CUSTOMERS[int(NUM_CUSTOMERS * 0.25):])
        
    prod = random.choice(PRODUCTS)
    
    qty = random.choices([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], weights=[0.40, 0.25, 0.15, 0.08, 0.04, 0.03, 0.02, 0.015, 0.01, 0.005])[0]
    
    ship_mode = random.choices(SHIPPING_MODES, weights=SHIPPING_WEIGHTS)[0]
    day_range = SHIPPING_DAYS_MAP[ship_mode]
    ship_days = random.randint(day_range[0], day_range[1])
    ship_date = order_date + datetime.timedelta(days=ship_days)
    
    # Discount logic
    if prod["Sub-Category"] in ["Tables", "Bookcases"]:
        disc = random.choices(DISCOUNTS, weights=[0.20, 0.15, 0.20, 0.20, 0.15, 0.06, 0.04])[0]
    else:
        disc = random.choices(DISCOUNTS, weights=DISCOUNT_WEIGHTS)[0]
        
    unit_base = prod["Base_Price"]
    unit_cost = prod["Cost"]
    
    gross_sales = unit_base * qty
    net_sales = round(gross_sales * (1.0 - disc), 2)
    
    # Shipping overhead impact
    shipping_cost = 0.0
    if ship_mode == "First Class":
        shipping_cost = 14.00 * qty
    elif ship_mode == "Same Day":
        shipping_cost = 24.00 * qty
    elif ship_mode == "Second Class":
        shipping_cost = 6.00 * qty
    else:
        shipping_cost = 3.00 * qty
        
    total_cost = (unit_cost * qty) + shipping_cost
    profit = round(net_sales - total_cost, 2)
    
    # Edge-case: high discounts erode profit heavily
    if disc >= 0.20 and prod["Sub-Category"] in ["Tables", "Bookcases", "Appliances"]:
        if profit > 0:
            profit = round(-1.0 * random.uniform(15.0, 95.0) * qty, 2)
            
    pay_mode = random.choices(PAYMENT_MODES, weights=PAYMENT_WEIGHTS)[0]
    
    days_from_end = (END_DATE - order_date).days
    if days_from_end < 5:
        order_status = random.choice(["In Transit", "Shipped"])
    else:
        order_status = random.choices(STATUS_CHOICES, weights=STATUS_WEIGHTS)[0]
        
    order_id = f"ORD-{order_date.year}-{order_seq}"
    order_seq += 1
    
    records.append({
        "Order ID": order_id,
        "Order Date": order_date.strftime("%Y-%m-%d"),
        "Ship Date": ship_date.strftime("%Y-%m-%d"),
        "Customer ID": cust["Customer_ID"],
        "Customer Name": cust["Customer_Name"],
        "Customer Segment": cust["Customer_Segment"],
        "Gender": cust["Gender"],
        "Age": cust["Age"],
        "Product ID": prod["Product_ID"],
        "Product Name": prod["Product_Name"],
        "Category": prod["Category"],
        "Sub-Category": prod["Sub-Category"],
        "Region": cust["Region"],
        "State": cust["State"],
        "City": cust["City"],
        "Sales": net_sales,
        "Quantity": qty,
        "Discount": disc,
        "Profit": profit,
        "Payment Mode": pay_mode,
        "Shipping Mode": ship_mode,
        "Order Status": order_status
    })

df = pd.DataFrame(records)

# Sort chronologically by Order Date
df["Order Date DT"] = pd.to_datetime(df["Order Date"])
df = df.sort_values(by="Order Date DT").reset_index(drop=True)
df = df.drop(columns=["Order Date DT"])

# Save to CSV in Dataset directory
csv_path = "Dataset/ecommerce_sales.csv"
df.to_csv(csv_path, index=False)
print(f"Dataset successfully created: {csv_path} with {len(df)} rows.")

# Print statistical profile
print("\n=== DATASET SUMMARY METRICS ===")
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_qty = df["Quantity"].sum()
margin_pct = (total_profit / total_sales) * 100
aov = total_sales / total_orders
total_customers = df["Customer ID"].nunique()
loss_rows = len(df[df["Profit"] < 0])

print(f"Total Transactions: {len(df)}")
print(f"Date Range: {df['Order Date'].min()} to {df['Order Date'].max()}")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Profit Margin: {margin_pct:.2f}%")
print(f"Total Orders: {total_orders:,}")
print(f"Total Quantity Sold: {total_qty:,}")
print(f"Average Order Value: ${aov:.2f}")
print(f"Total Unique Customers: {total_customers:,}")
print(f"Loss-Making Orders: {loss_rows:,} ({loss_rows/len(df)*100:.2f}%)")

print("\n=== CATEGORY PERFORMANCE ===")
cat_df = df.groupby("Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Quantity=("Quantity", "sum")
)
cat_df["Margin %"] = (cat_df["Profit"] / cat_df["Sales"]) * 100
print(cat_df.round(2))

print("\n=== REGIONAL PERFORMANCE ===")
reg_df = df.groupby("Region").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order ID", "nunique")
)
reg_df["Margin %"] = (reg_df["Profit"] / reg_df["Sales"]) * 100
print(reg_df.round(2))

print("\n=== TOP 5 PRODUCTS BY REVENUE ===")
print(df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(5).round(2))

print("\n=== TOP 3 LOSS-MAKING PRODUCTS ===")
print(df.groupby("Product Name")["Profit"].sum().sort_values().head(3).round(2))

print("\n=== SALES BY CUSTOMER SEGMENT ===")
seg_df = df.groupby("Customer Segment").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Unique_Customers=("Customer ID", "nunique")
)
seg_df["Sales Share %"] = (seg_df["Sales"] / total_sales) * 100
print(seg_df.round(2))

print("\n=== YEAR OVER YEAR SALES ===")
df["Year"] = pd.to_datetime(df["Order Date"]).dt.year
print(df.groupby("Year").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")).round(2))
