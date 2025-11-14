import csv, random, datetime, os

os.makedirs("synthetic_data", exist_ok=True)

def rand_date(start_year=2022, end_year=2025):
    start = datetime.date(start_year,1,1)
    end = datetime.date(end_year,12,31)
    delta = (end - start).days
    return (start + datetime.timedelta(days=random.randint(0,delta))).isoformat()

# PRODUCTS
products = []
categories = ["Electronics","Clothing","Home","Toys","Books"]
for i in range(1,21):
    products.append({
        "product_id": i,
        "name": f"Product {i}",
        "category": random.choice(categories),
        "price": round(random.uniform(50,500),2),
        "created_at": rand_date()
    })
with open("synthetic_data/products.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=products[0].keys())
    writer.writeheader(); writer.writerows(products)

# CUSTOMERS
customers = []
for i in range(1,31):
    customers.append({
        "customer_id": i,
        "first_name": f"First{i}",
        "last_name": f"Last{i}",
        "email": f"user{i}@example.com",
        "signup_date": rand_date(2020,2024)
    })
with open("synthetic_data/customers.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=customers[0].keys())
    writer.writeheader(); writer.writerows(customers)

# ORDERS + ORDER ITEMS
orders = []
order_items = []
oi_id = 1

for oid in range(1,41):
    cust = random.choice(customers)["customer_id"]
    date = rand_date(2023,2025)
    total = 0

    num_items = random.randint(1,4)
    for _ in range(num_items):
        p = random.choice(products)
        qty = random.randint(1,3)
        total += qty * p["price"]

        order_items.append({
            "order_item_id": oi_id,
            "order_id": oid,
            "product_id": p["product_id"],
            "quantity": qty,
            "unit_price": p["price"]
        })
        oi_id += 1

    orders.append({
        "order_id": oid,
        "customer_id": cust,
        "order_date": date,
        "total_amount": round(total,2)
    })

with open("synthetic_data/orders.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=orders[0].keys())
    writer.writeheader(); writer.writerows(orders)

with open("synthetic_data/order_items.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=order_items[0].keys())
    writer.writeheader(); writer.writerows(order_items)

reviews = []
rid = 1
for _ in range(50):
    p = random.choice(products)
    c = random.choice(customers)
    reviews.append({
        "review_id": rid,
        "product_id": p["product_id"],
        "customer_id": c["customer_id"],
        "rating": random.randint(1,5),
        "review_text": f"Review {rid}",
        "review_date": rand_date(2023,2025)
    })
    rid += 1

with open("synthetic_data/reviews.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=reviews[0].keys())
    writer.writeheader(); writer.writerows(reviews)

print("CSV FILES CREATED SUCCESSFULLY!")