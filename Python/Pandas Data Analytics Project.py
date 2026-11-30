import pandas as pd
import numpy as np


# Load all files

Customers = pd.read_csv('../Data/olist_customers_dataset.csv')
Orders = pd.read_csv('../Data/olist_orders_dataset.csv')
Products = pd.read_csv('../Data/olist_products_dataset.csv')
Payments = pd.read_csv('../Data/olist_order_payments_dataset.csv')
Review = pd.read_csv('../Data/olist_order_reviews_dataset.csv')
Seller = pd.read_csv('../Data/olist_sellers_dataset.csv')
CategoryTranslation = pd.read_csv('../Data/product_category_name_translation.csv')
Geolocation = pd.read_csv('../Data/olist_geolocation_dataset.csv')
OrderItems = pd.read_csv('../Data/olist_order_items_dataset.csv')


# Count rows and columns in each table

print("Rows & Columns in Orders Table:", Orders.shape)
print("Rows & Columns in Customers Table:", Customers.shape)
print("Rows & Columns in OrderItems Table:", OrderItems.shape)
print("Rows & Columns in Products Table:", Products.shape)
print("Rows & Columns in Geolocation Table:", Geolocation.shape)
print("Rows & Columns in Payments Table:", Payments.shape)
print("Rows & Columns in Review Table:", Review.shape)
print("Rows & Columns in CategoryTranslation Table:", CategoryTranslation.shape)
print("Rows & Columns in Seller Table:", Seller.shape)

# Find missing values in each column

print("\nMissing Values in Orders Table:\n", Orders.isna().sum())
print("\nMissing Values in Customers Table:\n", Customers.isna().sum())
print("\nMissing Values in Products Table:\n", Products.isna().sum())
print("\nMissing Values in OrderItems Table:\n", OrderItems.isna().sum())
print("\nMissing Values in Payments Table:\n", Payments.isna().sum())
print("\nMissing Values in Review Table:\n", Review.isna().sum())
print("\nMissing Values in Geolocation Table:\n", Geolocation.isna().sum())
print("\nMissing Values in CategoryTranslation Table:\n", CategoryTranslation.isna().sum())
print("\nMissing Values in Seller Table:\n", Seller.isna().sum())


# Check for duplicate rows in each table

print("\nDuplicate Values in Orders Table are =",Orders.duplicated().sum())
print("\nDuplicate Values in Customers Table are =", Customers.duplicated().sum())
print("\nDuplicate Values in Products Table are =", Products.duplicated().sum())
print("\nDuplicate Values in OrderItems Table are =", OrderItems.duplicated().sum())
print("\nDuplicate Values in Payments Table are =", Payments.duplicated().sum())
print("\nDuplicate Values in Review Table are =", Review.duplicated().sum())
print("\nDuplicate Values in Geolocation Table are =", Geolocation.duplicated().sum())
print("\nDuplicate Values in CategoryTranslation Table are =", CategoryTranslation.duplicated().sum())
print("\nDuplicate Values in Seller Table are =", Seller.duplicated().sum())

# MERGE Orders, Customers, OrderItems TABLES

OrderDelivered  = (Orders[Orders['order_status']== 'delivered'])

DeliverOrderItems = pd.merge(OrderDelivered, OrderItems, on ='order_id')


customer_orders = pd.merge(DeliverOrderItems, Customers, on='customer_id')

# Count unique Orders for each Customer
Customerdata = customer_orders.groupby('customer_unique_id').agg(TotalOrders = ('order_id', 'nunique'))

# Calculate total spending for each customer

customer_orders['Totalcost'] = customer_orders['price'] + customer_orders['freight_value']
Customerdata['TotalSpend'] = customer_orders.groupby('customer_unique_id')['Totalcost'].sum()

# Calculate average order value for each customer

Customerdata['AverageOrderValue'] = Customerdata['TotalSpend']/Customerdata['TotalOrders']

# Finding First & Last Order for each Customer

customer_orders['order_purchase_timestamp'] = pd.to_datetime(customer_orders["order_purchase_timestamp"])
Customerdata['FirstOrderDate'] = customer_orders.groupby('customer_unique_id')['order_purchase_timestamp'].min()
Customerdata['LastOrderDate'] = customer_orders.groupby('customer_unique_id')['order_purchase_timestamp'].max()

# Calculate the number of days since each customer's last order

Latestdate = customer_orders['order_purchase_timestamp'].max()
Customerdata['Recency'] = (Latestdate - Customerdata['LastOrderDate']).dt.days

# Calculate the number of days each customer was active between their first and last order

Customerdata['ActiveTimeSpan'] = (Customerdata['LastOrderDate'] - Customerdata['FirstOrderDate']).dt.days


# Count distinct purchase days for each customer
customer_orders['PurchaseDate'] = customer_orders['order_purchase_timestamp'].dt.date

PurchaseDays = customer_orders.groupby('customer_unique_id')['PurchaseDate'].nunique()

Customerdata['PurchaseDays'] = Customerdata.index.map(PurchaseDays)


# Calculate delivery time for each order

OrderDelivery = OrderDelivered[['order_id' , 'customer_id', 'order_purchase_timestamp',
                                'order_delivered_customer_date']].copy()
OrderDelivery['DeliverDate'] = pd.to_datetime(
    OrderDelivery['order_delivered_customer_date']
)
OrderDelivery['PurchaseDate'] = pd.to_datetime(
    OrderDelivery['order_purchase_timestamp']
)
OrderDelivery['DeliveryDifference'] = (
    OrderDelivery['DeliverDate'] - OrderDelivery['PurchaseDate']
).dt.days

# Calculate average delivery time for each customer

CustomerDelivery = pd.merge(OrderDelivery, Customers, on ='customer_id')
Customerdata['AverageDeliveryTime'] = (
    CustomerDelivery.groupby('customer_unique_id')['DeliveryDifference'].mean()
)

# Calculate average review score for each product category

DelivOrderRev = pd.merge(OrderDelivered, Review, on = 'order_id')
OrderReview = DelivOrderRev.groupby('order_id')['review_score'].mean()
ReviewOrderItems = pd.merge(OrderReview, OrderItems, on = 'order_id')
ProductReview = ReviewOrderItems.groupby('product_id')['review_score'].mean()
Productmerge = pd.merge(ProductReview, Products, on = 'product_id')
CategoryReview = Productmerge.groupby('product_category_name')['review_score'].mean()
CategoryReviewTrans = pd.merge(CategoryReview, CategoryTranslation , 
                               on ='product_category_name', how = 'left')

CategoryReviewTrans['category_name'] = CategoryReviewTrans['product_category_name_english'].fillna(
    CategoryReviewTrans['product_category_name']
)
print(CategoryReviewTrans[CategoryReviewTrans['product_category_name_english'].isna()])


# CATEGORY ANALYSIS FOR POWER BI


# 1. Select delivered order items

DeliveredItems = pd.merge(
    OrderDelivered[['order_id']],
    OrderItems,
    on='order_id',
    how='inner'
)

# 2. Join Products to obtain product categories

CategoryItems = pd.merge(
    DeliveredItems,
    Products[['product_id', 'product_category_name']],
    on='product_id',
    how='left'
)

# 3. Calculate the total cost of each item

CategoryItems['Totalcost'] = (
    CategoryItems['price'] + CategoryItems['freight_value']
)

# 4. Join category translation

CategoryItems = pd.merge(
    CategoryItems,
    CategoryTranslation,
    on='product_category_name',
    how='left'
)

# 5. Get English category names
# If English translation is missing, use original category name

CategoryItems['category_name'] = (
    CategoryItems['product_category_name_english']
    .fillna(CategoryItems['product_category_name'])
    .fillna('Uncategorized')
)

# 6. Group by category and calculate revenue and items sold

CategoryRevenue = CategoryItems.groupby('category_name').agg(
    revenue=('Totalcost', 'sum'),
    items_sold=('product_id', 'count')
).reset_index()

# 7. Prepare the existing category review table

CategoryRatings = CategoryReviewTrans[
    ['category_name', 'review_score']
].copy()

CategoryRatings = CategoryRatings.rename(
    columns={'review_score': 'avg_rating'}
)

# 8. Join revenue and ratings

CategoryAnalysis = pd.merge(
    CategoryRevenue,
    CategoryRatings,
    on='category_name',
    how='left'
)

# 9. Arrange the final columns

CategoryAnalysis = CategoryAnalysis[
    ['category_name', 'revenue', 'avg_rating', 'items_sold']
]

# 10. Export CSV file

CategoryAnalysis.to_csv(
    'category_analysis.csv',
    index=False
)

print("\nFinal Category Analysis:")
print(CategoryAnalysis.head())

print("\nCategory Analysis Shape:", CategoryAnalysis.shape)
print("\nMissing Values:")
print(CategoryAnalysis.isna().sum())



# Calculate the average review score for each customer

ReviewOrders = pd.merge(OrderDelivered, Review, on = 'order_id')
OrderReviewScore = ReviewOrders.groupby('order_id')['review_score'].mean()
OrderReviewOrder = pd.merge(OrderDelivered, OrderReviewScore, on= 'order_id')
ReviewCustomer = pd.merge(OrderReviewOrder, Customers, on ='customer_id')
Customerdata['AvgCustomerReview'] = ReviewCustomer.groupby('customer_unique_id')['review_score'].mean()

print(ReviewCustomer['customer_unique_id'].nunique())

# Check missing customer review scores
print(Customerdata['AvgCustomerReview'].isna().sum())

# Identify churned customers

CustomerOrdersUnique = customer_orders.groupby(
    ['customer_unique_id', 'order_id']
).agg(
    order_purchase_timestamp=('order_purchase_timestamp', 'first')
).reset_index()

CustomerOrdersUnique = CustomerOrdersUnique.sort_values(
    ['customer_unique_id', 'order_purchase_timestamp']
)

CustomerOrdersUnique['PurchaseGap'] = (
    CustomerOrdersUnique.groupby('customer_unique_id')
    ['order_purchase_timestamp'].diff()
).dt.days

PurchaseGap1 = CustomerOrdersUnique[CustomerOrdersUnique['PurchaseGap'] > 0]
print(PurchaseGap1.describe())

print(Customerdata['Recency'].describe())

Customerdata['Churn'] = np.select(
    [
        (Customerdata['PurchaseDays'] > 1) & (Customerdata['Recency'] > 171),
        (Customerdata['PurchaseDays'] > 1) & (Customerdata['Recency'] <= 171),
        (Customerdata['PurchaseDays'] == 1) & (Customerdata['Recency'] > 171),
        (Customerdata['PurchaseDays'] == 1) & (Customerdata['Recency'] <= 171)
    ],
    ["Churned Repeat", "Active Repeat", "Lapsed One-Time", "Recent One-Time"],
    default="Unknown"
)

print(Customerdata['Churn'].value_counts())


# RFM 

# Recency Score

RecencyScore = pd.qcut ( (Customerdata['Recency']), q = 5 , labels =[5,4,3,2,1])

print(RecencyScore)

print(RecencyScore.value_counts())

# Frequency Score


FrequencyScore = pd.cut(
    Customerdata['PurchaseDays'],
    bins=[0, 1, 2, 3, 4, float('inf')],
    labels=[1, 2, 3, 4, 5]
).astype(int)


print(FrequencyScore)

print(FrequencyScore.value_counts())

# Monetary Score 

MonetaryScore= pd.qcut(
    Customerdata['TotalSpend'], 
    q = 5,
    labels = [1,2,3,4,5]
)
print(MonetaryScore)
print(MonetaryScore.value_counts())

Customerdata['RecencyScore'] = RecencyScore
Customerdata['FrequencyScore'] = FrequencyScore
Customerdata['MonetaryScore'] = MonetaryScore

Customerdata['RFM'] = ((Customerdata['RecencyScore'].astype(str)) + (Customerdata['FrequencyScore'].astype(str))+
(Customerdata['MonetaryScore'].astype(str)))

# Finding the Champion 

Customerdata['ChampionCategory'] = np.where(
    (Customerdata['RecencyScore'].astype(int) >= 4) &
    (Customerdata['FrequencyScore'].astype(int) >= 4) &
    (Customerdata['MonetaryScore'].astype(int) >= 4),
    "Champion",
    "Not Champion"
)



# Finding Loyal Customers

Customerdata['LoyalCategory'] = np.where(
    (Customerdata['RecencyScore'].astype(int)  >= 3) &
    (Customerdata['FrequencyScore'].astype(int)  >= 4) &
    (Customerdata['MonetaryScore'].astype(int)  >= 3),
    "Loyal Customer",
    "Not Loyal"

)

# Finding At Risk Customers

Customerdata['RiskCategory'] = np.where(
    (Customerdata['RecencyScore'].astype(int)  <= 2) &
    (Customerdata['FrequencyScore'].astype(int)  >= 3) &
    (Customerdata['MonetaryScore'].astype(int)  >= 3),
    "At Risk",
    "Not at Risk"

)

# Finding New Customers

Customerdata['NewCustomer'] = np.where(
    (Customerdata['RecencyScore'].astype(int)  >=4 )&
    (Customerdata['PurchaseDays'].astype(int)  ==1 ) ,
    "Yes",
    "No"
)



print(Customerdata['ChampionCategory'].value_counts())
print(Customerdata['LoyalCategory'].value_counts())
print(Customerdata['RiskCategory'].value_counts())
print(Customerdata['NewCustomer'].value_counts())



# Creating a CustomerSegment Table

conditions = [
    Customerdata['ChampionCategory'] == 'Champion',
    Customerdata['LoyalCategory'] == 'Loyal Customer',
    Customerdata['RiskCategory'] == 'At Risk',
    Customerdata['NewCustomer'] == 'Yes'
]

choices = [
    "Champion",
    "Loyal Customer",
    "At Risk",
    "New Customer"
]

Customerdata['CustomerSegment'] = np.select(
    conditions,
    choices,
    default="Other"
)

print(Customerdata)
print(Customerdata['CustomerSegment'].value_counts())

# Segment Summary 

SegmentSummary = Customerdata.groupby('CustomerSegment').agg(
    CustomerCount=('TotalOrders', 'count'),
    AverageSpend=('TotalSpend', 'mean'),
    AverageOrders=('TotalOrders', 'mean'),
    AverageRecency=('Recency', 'mean')
)


# Exporting Customerdata & SegmentSummary


Customerdata.reset_index().to_csv("Project_CustomerData.csv", index=False)

SegmentSummary.reset_index().to_csv("Project_SegmentSummary.csv", index=False)

print(Customerdata['Churn'].value_counts())