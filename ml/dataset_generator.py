# ml/dataset_generator.py
import random
import csv
from datetime import datetime, timedelta

categories = {
    "Food": [
        "McDonald's breakfast", "Starbucks latte", "dinner at restaurant", "pizza delivery",
        "grocery at walmart", "supermarket purchase", "lunch at cafe", "coffee and croissant"
    ],
    "Travel": [
        "Uber ride to airport", "flight ticket to Delhi", "train ticket", "bus fare", "taxi ride",
        "petrol station", "hotel booking", "airbnb stay"
    ],
    "Utilities": [
        "electricity bill", "water bill", "internet bill", "mobile recharge", "gas bill", "pay electricity"
    ],
    "Shopping": [
        "amazon order", "flipkart purchase", "clothes shopping", "shoe order", "online shopping",
        "electronics purchase"
    ],
    "Entertainment": [
        "movie tickets", "netflix subscription", "spotify", "concert ticket", "gaming store purchase"
    ],
    "Health": [
        "pharmacy purchase", "doctor consultation", "hospital bill", "medical tests", "vitamins"
    ],
    "Bills": [
        "insurance premium", "credit card payment", "loan EMI", "rent payment", "monthly subscription"
    ],
    "Transfer": [
        "bank transfer to Ramesh", "sent money to friend", "upi transfer", "received refund"
    ]
}

merchant_noise = [
    " - IN5678", " #TXN345", " CHQ", " via UPI", " POS", " Online", "", " - Ref 1234", " /ID:9988",
    " *promo*", " @atm"
]

def random_date(start_days_ago=365):
    dt = datetime.now() - timedelta(days=random.randint(0, start_days_ago))
    return dt.isoformat()

def generate_row(category):
    base = random.choice(categories[category])
    noise1 = ""
    # add some random merchant names or amounts inside description to make it realistic
    if random.random() < 0.4:
        noise1 = " at " + random.choice(["Walmart", "BigBazaar", "Dominos", "CornerCafe", "ABC Store", "PharmaPlus"])
    noise2 = random.choice(merchant_noise) if random.random() < 0.6 else ""
    desc = base + noise1 + noise2
    amount = round(random.uniform(10, 5000), 2)
    date = random_date(365)
    return [desc, category, amount, date]

def generate_csv(filename="expenses.csv", n=2000):
    rows = []
    cat_list = list(categories.keys())
    # balance the categories
    per_cat = n // len(cat_list)
    for cat in cat_list:
        for _ in range(per_cat):
            rows.append(generate_row(cat))
    # add a few random extras
    for _ in range(n - len(rows)):
        cat = random.choice(cat_list)
        rows.append(generate_row(cat))
    random.shuffle(rows)
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["description", "category", "amount", "date"])
        for r in rows:
            writer.writerow(r)
    print(f"Generated {len(rows)} rows -> {filename}")

if __name__ == "__main__":
    generate_csv("expenses.csv", 2000)
