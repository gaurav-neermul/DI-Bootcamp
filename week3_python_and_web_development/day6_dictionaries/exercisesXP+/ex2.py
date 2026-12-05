# 🌟 Exercise 2 : Advanced Data Manipulation and Analysis
# Instructions
# In this exercise, you will analyze data from a hypothetical online retail company to gain insights into sales trends and customer behavior. The data is represented as a list of dictionaries, where each dictionary contains information about a single purchase.



# sales_data = [
#     {"customer_id": 1, "product": "Smartphone", "price": 600, "quantity": 1, "date": "2023-04-03"},
#     {"customer_id": 2, "product": "Laptop", "price": 1200, "quantity": 1, "date": "2023-04-04"},
#     {"customer_id": 1, "product": "Laptop", "price": 1000, "quantity": 1, "date": "2023-04-05"},
#     {"customer_id": 2, "product": "Smartphone", "price": 500, "quantity": 2, "date": "2023-04-06"},
#     {"customer_id": 3, "product": "Headphones", "price": 150, "quantity": 4, "date": "2023-04-07"},
#     {"customer_id": 3, "product": "Smartphone", "price": 550, "quantity": 1, "date": "2023-04-08"},
#     {"customer_id": 1, "product": "Headphones", "price": 100, "quantity": 2, "date": "2023-04-09"},
# ]


# Tasks:
# Total Sales Calculation: Calculate the total sales for each product category (i.e., the total revenue generated from each type of product). Use a loop to iterate through the data and a dictionary to store the total sales for each product.

# Customer Spending Profile: Determine the total amount spent by each customer. Use a dictionary to maintain the sum of amounts each customer has spent.

# Sales Data Enhancement:

# Add a new field to each transaction called “total_price” that represents the total price for that transaction (quantity * price).
# Use a loop to modify the sales_data list with this new information.
# High-Value Transactions:

# Using list comprehension, create a list of all transactions where the total price is greater than $500.
# Sort this list by the total price in descending order.
# Customer Loyalty Identification:

# Identify any customer who has made more than one purchase, suggesting potential loyalty.
# Use a dictionary to count purchases per customer, then use a loop or comprehension to identify customers meeting the loyalty criterion.
# Bonus: Insights and Analysis:

# Calculate the average transaction value for each product category.
# Identify the most popular product based on the quantity sold.
# Provide insights into how these analyses could inform the company’s marketing strategies.
sales_data = [
    {"customer_id": 1, "product": "Smartphone", "price": 600, "quantity": 1, "date": "2023-04-03"},
    {"customer_id": 2, "product": "Laptop", "price": 1200, "quantity": 1, "date": "2023-04-04"},
    {"customer_id": 1, "product": "Laptop", "price": 1000, "quantity": 1, "date": "2023-04-05"},
    {"customer_id": 2, "product": "Smartphone", "price": 500, "quantity": 2, "date": "2023-04-06"},
    {"customer_id": 3, "product": "Headphones", "price": 150, "quantity": 4, "date": "2023-04-07"},
    {"customer_id": 3, "product": "Smartphone", "price": 550, "quantity": 1, "date": "2023-04-08"},
    {"customer_id": 1, "product": "Headphones", "price": 100, "quantity": 2, "date": "2023-04-09"}
]

product_sales = {}
customer_spending = {}
customer_purchases = {}
product_quantities = {}
product_transactions = {}

for transaction in sales_data:
    customer_id = transaction["customer_id"]
    product = transaction["product"]
    price = transaction["price"]
    quantity = transaction["quantity"]

    total_price = price * quantity

    transaction["total_price"] = total_price

    if product in product_sales:
        product_sales[product] += total_price
    else:
        product_sales[product] = total_price

    if customer_id in customer_spending:
        customer_spending[customer_id] += total_price
    else:
        customer_spending[customer_id] = total_price

    if customer_id in customer_purchases:
        customer_purchases[customer_id] += 1
    else:
        customer_purchases[customer_id] = 1

    if product in product_quantities:
        product_quantities[product] += quantity
    else:
        product_quantities[product] = quantity

    if product in product_transactions:
        product_transactions[product].append(total_price)
    else:
        product_transactions[product] = [total_price]

high_value_transactions = [
    transaction for transaction in sales_data
    if transaction["total_price"] > 500
]

high_value_transactions.sort(
    key=lambda transaction: transaction["total_price"],
    reverse=True
)

loyal_customers = []

for customer_id, purchases in customer_purchases.items():
    if purchases > 1:
        loyal_customers.append(customer_id)

product_average = {}

for product, transactions in product_transactions.items():
    product_average[product] = sum(transactions) / len(transactions)

most_popular_product = max(product_quantities, key=product_quantities.get)

print("===== TOTAL SALES PER PRODUCT =====")
print(product_sales)

print("\n===== CUSTOMER SPENDING =====")
print(customer_spending)

print("\n===== ENHANCED SALES DATA =====")
for transaction in sales_data:
    print(transaction)

print("\n===== HIGH-VALUE TRANSACTIONS =====")
for transaction in high_value_transactions:
    print(transaction)

print("\n===== LOYAL CUSTOMERS =====")
print(loyal_customers)

print("\n===== AVERAGE TRANSACTION VALUE =====")
print(product_average)

print("\n===== MOST POPULAR PRODUCT =====")
print(most_popular_product)
print("Quantity sold:", product_quantities[most_popular_product])