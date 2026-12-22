import csv, random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
regions = ["Lagos", "Abuja", "Port Harcourt", "Kano", "Enugu"]
prices = {"Electronics": 85000, "Groceries": 6000, "Fashion": 15000,
          "Home": 30000, "Beauty": 9000}
channels = ["Store", "Online", "Distributor"]
reps = ["Ada", "Bello", "Chidi", "Dayo", "Efe", "Fatima"]

folder = Path.home() / "sales_project"
folder.mkdir(exist_ok=True)

with open(folder / "sales.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order_id", "order_date", "region", "category", "channel",
                "sales_rep", "quantity", "unit_price", "discount", "returned"])
    for i in range(1, 5001):
        day = date(2025, 1, 1) + timedelta(days=random.randrange(730))
        cat = random.choice(list(prices))
        w.writerow([i, day, random.choice(regions), cat,
                    random.choice(channels), random.choice(reps),
                    random.randint(1, 8),
                    round(prices[cat] * random.uniform(0.8, 1.2)),
                    random.choice([0, 0, 0, 0.05, 0.1, 0.15]),
                    int(random.random() < 0.06)])

print("Saved to", folder / "sales.csv")