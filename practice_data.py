order = {
    "order_id": "ORD-101",
    "customer": "Rahim",
    "status": "paid",
    "items": [
        {"name": "Keyboard", "price": 1200},
        {"name": "Mouse", "price": 600},
    ],
}

print("order ID:", order["order_id"])
print ("status:", order["status"])

total= 0
for item in order["items"]:
    print(item["name"],"->", item["price"])
    total += item["price"]

print("Total:", total)