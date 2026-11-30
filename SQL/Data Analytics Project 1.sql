
-----------------------CREATING A DATABASE NAME AnalyticProj1------------

CREATE DATABASE Analyticproj1;
USE AnalyticProj1;


-----------------------RENAMING COLUMN NAMES OF TABLE CategoryTranslation---------


EXEC sp_rename 'CategoryTranslation.column1', 'product_category_name', 'COLUMN';
EXEC sp_rename 'CategoryTranslation.column2', 'product_category_trans', 'COLUMN';


------------------------SHOWING ALL 9 TABLES---------------------------------

SELECT * FROM Customers;
SELECT * FROM Orders;
SELECT * FROM OrderItems;
SELECT * FROM Payments;
SELECT * FROM Products;
SELECT * FROM Review;
SELECT * FROM Seller;
SELECT * FROM Geolocation;
SELECT * FROM CategoryTranslation;

--------------------------------QUERIES-----------------------------------------------

---- 1)---------- HOW MANY ORDERS DOES EACH CUSTOMERS HAVE?

SELECT Customers.customer_unique_id, COUNT(Orders.order_id) AS TotalOrders
FROM Customers 
JOIN Orders
ON Customers.customer_id = Orders.Customer_id
WHERE Orders.order_status = 'delivered'
GROUP BY Customers.customer_unique_id;


---- 2)-----------  WHAT'S THE TOTAL REVENUE PER CUSTOMER?

SELECT Customers.customer_unique_id, 
SUM (OrderItems.price+ OrderItems.freight_value) AS TotalRevenue
FROM Customers
JOIN Orders
ON Orders.customer_id = Customers.customer_id
Join OrderItems
ON Orders.order_id = OrderItems.order_id
WHERE Orders.order_status = 'delivered'
GROUP BY Customers.customer_unique_id;


-------3 )-------------  WHAT'S THE AVERAGE DELIVERY TIME?

SELECT Orders.order_id ,
DATEDIFF(DAY,Orders.order_purchase_timestamp, Orders.order_delivered_customer_date)
AS DeliveryTime
FROM Orders
 WHERE Orders.order_status = 'delivered';

SELECT AVG(
    DATEDIFF(DAY, Orders.order_purchase_timestamp,
             Orders.order_delivered_customer_date)
) AS AvgDeliveryTimeDays
FROM Orders
WHERE Orders.order_status = 'delivered';


------ 4)------------- WHICH PRODUCT CATEGORY GENERATES THE MOST REVENUE?

SELECT TOP 1  Products.product_category_name,CategoryTranslation.product_category_trans,
SUM(OrderItems.price + OrderItems.freight_value) AS Revenue 
FROM OrderItems
JOIN Orders
ON OrderItems.order_id = Orders.order_id
JOIN Products
ON Products.product_id = OrderItems.product_id
JOIN CategoryTranslation
ON Products.product_category_name = CategoryTranslation.product_category_name
WHERE Orders.order_status = 'delivered'
GROUP BY Products.product_category_name, CategoryTranslation.product_category_trans
ORDER BY Revenue DESC;

------- 5)------------- AVERAGE RATING SCORE PER CATEGORY

SELECT Products.product_category_name, CategoryTranslation.product_category_trans,
       AVG(ProductRating.AvgProductScore) AS CategoryRating
FROM (
    -- Layer 2: per-product average
    SELECT OrderItems.product_id,
           AVG(OrderRating.AvgOrderScore) AS AvgProductScore
    FROM (
        -- Layer 1: per-order average
        SELECT Orders.order_id, AVG(CAST(review_score AS DECIMAL(4,2))) AS AvgOrderScore
        FROM Review
        JOIN Orders 
        ON Review.order_id= Orders.order_id
        WHERE Orders.order_status = 'delivered'
        GROUP BY Orders.order_id
    ) AS OrderRating
    JOIN OrderItems
        ON OrderItems.order_id = OrderRating.order_id
    GROUP BY OrderItems.product_id
) AS ProductRating
JOIN Products
    ON ProductRating.product_id = Products.product_id
JOIN CategoryTranslation
    ON Products.product_category_name = CategoryTranslation.product_category_name

GROUP BY Products.product_category_name, CategoryTranslation.product_category_trans;

/* Note: Products with missing category names or no matching translation are excluded
          because of the INNER JOIN to CategoryTranslation.*/


------ 6)  WHICH SELLER HAS THE MOST ORDERS?

SELECT TOP 1 Seller.seller_id , COUNT( DISTINCT Orders.order_id) AS TotalOrders
FROM Seller
JOIN OrderItems
ON Seller.seller_id = OrderItems.seller_id
JOIN Orders
ON OrderItems.order_id = Orders.order_id
WHERE Orders.order_status ='delivered'
GROUP BY Seller.seller_id
ORDER BY TotalOrders DESC;

------- 7)------------------  SELLER WITH HIGHEST REVENUE

SELECT TOP 1 Seller.seller_id, 
SUM (OrderItems.price + OrderItems.freight_value) AS TotalRevenue
FROM Seller
JOIN OrderItems
ON Seller.seller_id = OrderItems.seller_id
JOIN Orders
ON OrderItems.order_id = Orders.order_id
WHERE Orders.order_status = 'delivered'
GROUP BY Seller.seller_id
ORDER BY TotalRevenue DESC;




-------- 8)-----------------  Payment type vs order value


SELECT payment_type, AVG(OrderValue) AS AvgOrderValue
FROM(
    SELECT Payments.order_id,payment_type, SUM(Payments.payment_value) AS OrderValue
    FROM Payments
    JOIN Orders
ON Payments.order_id = Orders.order_id
WHERE Orders.order_status = 'delivered'
    GROUP BY Payments.Order_id, payment_type) AS PaymentSum
GROUP BY payment_type;

SELECT Orders.order_id, COUNT(DISTINCT(Payments.payment_type)) AS DistinctPaymentTypes
FROM Orders
JOIN Payments
ON Orders.order_id = Payments.order_id
GROUP BY Orders.order_id
HAVING COUNT(DISTINCT(Payments.payment_type)) > 1;

/* Note: Orders with multiple payment types contribute to the average for 
         each payment type used in that order.*/


---------9)-----------------   CUSTOMER FIRST AND LAST ORDER GAP

SELECT Customers.customer_unique_id,
MAX(order_purchase_timestamp) AS LastPurchaseTime,
MIN(order_purchase_timestamp) AS FirstPurchaseTime,
DATEDIFF(day,MIN(order_purchase_timestamp), MAX(order_purchase_timestamp)) AS OrderGap
FROM Customers
JOIN Orders
ON Customers.customer_id = Orders.customer_id
WHERE Orders.order_status = 'delivered'
GROUP BY Customers.customer_unique_id;



